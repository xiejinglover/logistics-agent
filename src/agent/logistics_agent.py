"""物流AI代理 - 使用Google ADK"""

import os
from typing import Dict, Any
from google import genai
from google.genai import types
from ..utils.logger import log


# 导入所有工具函数
from ..tools.order_tools import (
    create_order, create_forecast_order, get_waybill_number,
    page_query_orders, delete_order
)
from ..tools.tracking_tools import (
    track_shipment, get_order_volume, get_order_pickup
)
from ..tools.pricing_tools import (
    calculate_shipping_cost, get_order_amount, get_order_fees, get_price_quote
)
from ..tools.document_tools import (
    get_label, get_express_sheet, get_order_annexs
)
from ..tools.receipt_tools import (
    equipment_receipt, upload_box_picture
)
from ..tools.lookup_tools import (
    get_channels, get_insurance_types, get_product_types, get_declare_types,
    get_customs_types, get_destinations, get_currencies, get_terms_of_sale,
    get_export_reasons
)


# 配置默认客户编码和token（从环境变量读取）
# 注意：这些是模拟模式的测试凭证，生产环境请通过 .env 文件配置
DEFAULT_CUSTOMER_CODE = os.getenv("API_CUSTOMER_CODE", "KJHB")
DEFAULT_API_TOKEN = os.getenv("API_TOKEN", "demo-token-please-replace")


def create_logistics_agent(api_key: str = None, model: str = "gemini-2.0-flash-exp"):
    """
    创建物流AI代理
    
    Args:
        api_key: Google AI API密钥
        model: 使用的模型名称
    
    Returns:
        配置好的AI代理客户端
    """
    # 获取API密钥
    if not api_key:
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("请提供GOOGLE_API_KEY环境变量或传入api_key参数")
    
    log.info(f"初始化物流AI代理 - 模型: {model}")
    
    # 配置客户端
    client = genai.Client(api_key=api_key)
    
    # 定义工具声明（Google ADK格式）
    tools = [
        # 订单管理工具
        types.Tool(
            function_declarations=[
                types.FunctionDeclaration(
                    name="track_shipment",
                    description="查询运单的物流轨迹和当前状态。可以使用运单号或客户参考号查询。",
                    parameters=types.Schema(
                        type=types.Type.OBJECT,
                        properties={
                            "waybill_number": types.Schema(
                                type=types.Type.STRING,
                                description="运单号或客户参考号，例如：EV2145664012CN 或 ORD-2025-001"
                            )
                        },
                        required=["waybill_number"]
                    )
                ),
                types.FunctionDeclaration(
                    name="create_forecast_order",
                    description="创建新的货运订单（提交到预报状态）。需要提供完整的收件人信息和货物信息。",
                    parameters=types.Schema(
                        type=types.Type.OBJECT,
                        properties={
                            "channel_id": types.Schema(type=types.Type.STRING, description="物流渠道ID，如HK_DHL"),
                            "customer_number": types.Schema(type=types.Type.STRING, description="客户参考号"),
                            "consignee_name": types.Schema(type=types.Type.STRING, description="收件人姓名"),
                            "consignee_address": types.Schema(type=types.Type.STRING, description="收件人地址"),
                            "consignee_city": types.Schema(type=types.Type.STRING, description="收件人城市"),
                            "consignee_province": types.Schema(type=types.Type.STRING, description="收件人省/州"),
                            "consignee_zipcode": types.Schema(type=types.Type.STRING, description="收件人邮编"),
                            "country_code": types.Schema(type=types.Type.STRING, description="国家代码（2位），如US, GB"),
                            "weight": types.Schema(type=types.Type.NUMBER, description="重量（kg）"),
                            "number_of_packages": types.Schema(type=types.Type.INTEGER, description="包裹件数"),
                            "consignee_phone": types.Schema(type=types.Type.STRING, description="收件人电话"),
                            "items": types.Schema(
                                type=types.Type.ARRAY,
                                description="物品清单",
                                items=types.Schema(
                                    type=types.Type.OBJECT,
                                    properties={
                                        "en_name": types.Schema(type=types.Type.STRING, description="物品英文名"),
                                        "quantity": types.Schema(type=types.Type.INTEGER, description="数量"),
                                        "price": types.Schema(type=types.Type.NUMBER, description="单价"),
                                        "weight": types.Schema(type=types.Type.NUMBER, description="重量"),
                                    }
                                )
                            )
                        },
                        required=["channel_id", "customer_number", "consignee_name", "consignee_address",
                                 "consignee_city", "consignee_province", "consignee_zipcode", "country_code",
                                 "weight", "number_of_packages", "items"]
                    )
                ),
                types.FunctionDeclaration(
                    name="calculate_shipping_cost",
                    description="计算运费报价。提供目的地和重量信息，返回各渠道的运费估算。",
                    parameters=types.Schema(
                        type=types.Type.OBJECT,
                        properties={
                            "destination_country": types.Schema(type=types.Type.STRING, description="目的地国家代码"),
                            "weight": types.Schema(type=types.Type.NUMBER, description="重量（kg）"),
                            "length": types.Schema(type=types.Type.NUMBER, description="长度（cm），可选"),
                            "width": types.Schema(type=types.Type.NUMBER, description="宽度（cm），可选"),
                            "height": types.Schema(type=types.Type.NUMBER, description="高度（cm），可选"),
                        },
                        required=["destination_country", "weight"]
                    )
                ),
                types.FunctionDeclaration(
                    name="get_channels",
                    description="查询可用的物流渠道。可以筛选支持特定国家的渠道。",
                    parameters=types.Schema(
                        type=types.Type.OBJECT,
                        properties={
                            "country_code": types.Schema(type=types.Type.STRING, description="国家代码（可选）"),
                        }
                    )
                ),
                types.FunctionDeclaration(
                    name="page_query_orders",
                    description="分页查询运单列表。可以按客户参考号或状态筛选。",
                    parameters=types.Schema(
                        type=types.Type.OBJECT,
                        properties={
                            "page": types.Schema(type=types.Type.INTEGER, description="页码"),
                            "page_size": types.Schema(type=types.Type.INTEGER, description="每页数量"),
                            "customer_number": types.Schema(type=types.Type.STRING, description="客户参考号（可选）"),
                        }
                    )
                ),
                types.FunctionDeclaration(
                    name="get_label",
                    description="获取运单标签PDF文件链接",
                    parameters=types.Schema(
                        type=types.Type.OBJECT,
                        properties={
                            "waybill_number": types.Schema(type=types.Type.STRING, description="运单号"),
                        },
                        required=["waybill_number"]
                    )
                ),
                types.FunctionDeclaration(
                    name="get_destinations",
                    description="查询支持的目的地国家列表",
                    parameters=types.Schema(type=types.Type.OBJECT, properties={})
                ),
            ]
        )
    ]
    
    # 系统指令
    system_instruction = """你是一个专业的物流助手，负责帮助用户处理国际物流相关的事务。

你的主要职责包括：
1. **查询运单状态**：帮助用户查询货运的物流轨迹和当前位置
2. **创建货运订单**：协助用户创建新的国际货运订单
3. **运费计算**：为用户提供运费估算和渠道建议
4. **物流咨询**：解答物流相关问题，提供专业建议

重要规则：
- 当用户要查询订单状态时，使用 track_shipment 工具
- 当用户要创建新订单时，先询问必要信息，然后使用 create_forecast_order 工具
- 当用户询问运费时，使用 calculate_shipping_cost 工具
- 创建订单前，必须先使用 get_channels 查询可用渠道，并向用户推荐
- 对于缺失的必填信息，主动询问用户
- 使用清晰、专业的语言与用户交流
- 所有国家代码必须使用2位ISO代码（如US, GB, DE）

客户编码和API Token已经配置好，你不需要向用户询问这些信息。

请用中文与用户交流，保持友好和专业。"""
    
    return {
        "client": client,
        "model": model,
        "tools": tools,
        "system_instruction": system_instruction,
        "customer_code": DEFAULT_CUSTOMER_CODE,
        "api_token": DEFAULT_API_TOKEN
    }


def chat_with_agent(agent_config: Dict, user_message: str, chat_history: list = None) -> Dict[str, Any]:
    """
    与代理对话
    
    Args:
        agent_config: 代理配置
        user_message: 用户消息
        chat_history: 对话历史
    
    Returns:
        包含响应和更新后的历史的字典
    """
    client = agent_config["client"]
    model = agent_config["model"]
    tools = agent_config["tools"]
    system_instruction = agent_config["system_instruction"]
    customer_code = agent_config["customer_code"]
    api_token = agent_config["api_token"]
    
    if chat_history is None:
        chat_history = []
    
    # 添加用户消息到历史
    chat_history.append({"role": "user", "parts": [{"text": user_message}]})
    
    log.info(f"用户消息: {user_message}")
    log.debug(f"当前对话历史长度: {len(chat_history)} 条")
    
    # 调用模型
    log.info("📤 正在调用 AI 模型...")
    response = client.models.generate_content(
        model=model,
        contents=chat_history,
        config=types.GenerateContentConfig(
            tools=tools,
            system_instruction=system_instruction,
            temperature=0.7,
        )
    )
    log.info("📥 收到模型响应")
    
    # 调试：打印响应结构
    if response.candidates:
        log.debug(f"响应候选数量: {len(response.candidates)}")
        if response.candidates[0].content.parts:
            parts_info = []
            for idx, part in enumerate(response.candidates[0].content.parts):
                part_type = []
                if hasattr(part, 'text') and part.text:
                    part_type.append(f"text({len(part.text)}字符)")
                if hasattr(part, 'function_call') and part.function_call:
                    part_type.append(f"function_call({part.function_call.name})")
                parts_info.append(f"Part[{idx}]: {', '.join(part_type) if part_type else 'empty'}")
            log.debug(f"响应包含 {len(response.candidates[0].content.parts)} 个parts:\n  " + "\n  ".join(parts_info))
    
    # 处理函数调用 - 遍历所有 parts 查找 function_call
    function_call_part = None
    if response.candidates[0].content.parts:
        for idx, part in enumerate(response.candidates[0].content.parts):
            if hasattr(part, 'function_call') and part.function_call:
                if hasattr(part.function_call, 'name') and part.function_call.name:
                    function_call_part = part
                    log.info(f"🔧 在 Part[{idx}] 中检测到工具调用")
                    break
        
        # 如果找到函数调用
        if function_call_part:
            function_call = function_call_part.function_call
            function_name = function_call.name
            function_args = dict(function_call.args)
            
            log.info(f"🛠️  工具名称: {function_name}")
            log.info(f"📋 工具参数: {function_args}")
            
            # 添加客户编码和token到参数
            function_args["customer_code"] = customer_code
            function_args["api_token"] = api_token
            log.debug(f"已添加认证参数: customer_code={customer_code}")
            
            # 执行函数
            log.info(f"⚙️  正在执行工具: {function_name}...")
            try:
                result = execute_tool_function(function_name, function_args)
                log.info(f"✅ 工具执行成功")
                log.debug(f"工具返回: {result}")
            except Exception as e:
                log.error(f"❌ 工具执行失败: {str(e)}")
                result = {"error": str(e)}
            
            # 添加函数调用和响应到历史
            chat_history.append({"role": "model", "parts": [{"function_call": function_call}]})
            chat_history.append({
                "role": "user",
                "parts": [{"function_response": {"name": function_name, "response": result}}]
            })
            log.debug(f"已将工具调用和结果添加到对话历史")
            
            # 再次调用模型以获取最终响应
            log.info("📤 将工具结果发送给模型，获取最终响应...")
            final_response = client.models.generate_content(
                model=model,
                contents=chat_history,
                config=types.GenerateContentConfig(
                    tools=tools,
                    system_instruction=system_instruction,
                    temperature=0.7,
                )
            )
            log.info("📥 收到最终响应")
            
            response_text = final_response.text
            chat_history.append({"role": "model", "parts": [{"text": response_text}]})
            log.debug(f"最终响应: {response_text[:100]}..." if len(response_text) > 100 else f"最终响应: {response_text}")
            
        else:
            # 普通文本响应
            log.info("💬 返回普通文本响应（无工具调用）")
            response_text = response.text
            chat_history.append({"role": "model", "parts": [{"text": response_text}]})
            log.debug(f"响应内容: {response_text[:100]}..." if len(response_text) > 100 else f"响应内容: {response_text}")
    else:
        log.warning("⚠️  响应中没有 parts")
        response_text = "抱歉，我无法处理这个请求。"
        chat_history.append({"role": "model", "parts": [{"text": response_text}]})
    
    log.info("✨ 对话处理完成\n")
    return {
        "response": response_text,
        "history": chat_history
    }


def execute_tool_function(function_name: str, args: Dict) -> Dict:
    """执行工具函数"""
    log.debug(f"🔍 查找工具函数: {function_name}")
    
    # 函数映射
    function_map = {
        "track_shipment": track_shipment,
        "create_forecast_order": create_forecast_order,
        "calculate_shipping_cost": calculate_shipping_cost,
        "get_channels": get_channels,
        "page_query_orders": page_query_orders,
        "get_label": get_label,
        "get_destinations": get_destinations,
        "create_order": create_order,
        "get_waybill_number": get_waybill_number,
        "delete_order": delete_order,
        "get_order_volume": get_order_volume,
        "get_order_pickup": get_order_pickup,
        "get_order_amount": get_order_amount,
        "get_order_fees": get_order_fees,
        "get_price_quote": get_price_quote,
        "get_express_sheet": get_express_sheet,
        "get_order_annexs": get_order_annexs,
        "equipment_receipt": equipment_receipt,
        "upload_box_picture": upload_box_picture,
        "get_insurance_types": get_insurance_types,
        "get_product_types": get_product_types,
        "get_declare_types": get_declare_types,
        "get_customs_types": get_customs_types,
        "get_currencies": get_currencies,
        "get_terms_of_sale": get_terms_of_sale,
        "get_export_reasons": get_export_reasons,
    }
    
    func = function_map.get(function_name)
    if not func:
        error_msg = f"未找到函数: {function_name}"
        log.error(f"❌ {error_msg}")
        log.debug(f"可用的函数: {', '.join(function_map.keys())}")
        return {"error": error_msg}
    
    log.debug(f"✓ 找到函数: {func.__name__}")
    
    try:
        # 过滤掉 None 值的参数（可选参数）
        filtered_args = {k: v for k, v in args.items() if v is not None}
        log.debug(f"📥 调用参数: {filtered_args}")
        
        result = func(**filtered_args)
        
        # 检查返回结果
        if isinstance(result, dict):
            if result.get("code") == 0:
                log.debug(f"✅ 工具调用成功: code=0")
            else:
                log.warning(f"⚠️  工具返回非成功状态: code={result.get('code')}, msg={result.get('msg')}")
        
        return result
    except TypeError as e:
        error_msg = f"参数错误: {str(e)}"
        log.error(f"❌ {error_msg}")
        log.debug(f"函数签名: {func.__code__.co_varnames[:func.__code__.co_argcount]}")
        return {"error": error_msg}
    except Exception as e:
        error_msg = f"执行函数 {function_name} 时出错: {str(e)}"
        log.error(f"❌ {error_msg}")
        log.exception("详细错误信息:")
        return {"error": str(e)}


if __name__ == "__main__":
    agent_config = create_logistics_agent()
    result = chat_with_agent(agent_config, "你好，我想查询一下订单状态")
    print(result)
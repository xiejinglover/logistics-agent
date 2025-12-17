"""订单管理工具"""

from typing import Dict, List, Optional
from ..api.api_client import LogisticsAPIClient
from ..api.models import OrderRequest, OrderData, OrderInfo, ItemInfo, VolumeInfo, Authorization
from ..utils.logger import log
from ..utils.validators import OrderValidator


def create_order(
    customer_code: str,
    api_token: str,
    channel_id: str,
    customer_number: str,
    consignee_name: str,
    consignee_address: str,
    consignee_city: str,
    consignee_province: str,
    consignee_zipcode: str,
    country_code: str,
    weight: float,
    number_of_packages: int,
    items: List[Dict],
    consignee_phone: Optional[str] = None,
    consignee_email: Optional[str] = None,
    **kwargs
) -> Dict:
    """
    创建订单（草稿状态）
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
        channel_id: 物流渠道ID
        customer_number: 客户参考号
        consignee_name: 收件人姓名
        consignee_address: 收件人地址
        consignee_city: 收件人城市
        consignee_province: 收件人省/州
        consignee_zipcode: 收件人邮编
        country_code: 收件人国家代码（2位）
        weight: 预报重量(kg)
        number_of_packages: 包裹件数
        items: 物品清单
        consignee_phone: 收件人电话
        consignee_email: 收件人邮箱
        **kwargs: 其他可选参数
    
    Returns:
        订单创建结果
    """
    log.info(f"创建订单（草稿） - 客户参考号: {customer_number}")
    
    # 验证必填字段
    validator = OrderValidator()
    
    # 验证国家代码
    if not validator.validate_country_code(country_code):
        return {"code": -1, "msg": f"无效的国家代码: {country_code}"}
    
    # 验证邮编
    if not validator.validate_zipcode(consignee_zipcode, country_code):
        log.warning(f"邮编格式可能不正确: {consignee_zipcode}")
    
    # 验证电话
    if consignee_phone and not validator.validate_phone(consignee_phone):
        return {"code": -1, "msg": f"无效的电话号码: {consignee_phone}"}
    
    # 验证邮箱
    if consignee_email and not validator.validate_email(consignee_email):
        return {"code": -1, "msg": f"无效的邮箱地址: {consignee_email}"}
    
    # 验证重量
    if not validator.validate_weight(weight):
        return {"code": -1, "msg": f"重量超出有效范围: {weight}kg"}
    
    # 构建物品信息
    item_list = []
    for item in items:
        item_list.append(ItemInfo(
            cnname=item.get("cn_name"),
            enname=item.get("en_name"),
            quantity=item.get("quantity", 1),
            price=item.get("price", 0),
            weight=item.get("weight", 0),
            declarecurrency=item.get("currency", "USD"),
            **{k: v for k, v in item.items() if k not in ["cn_name", "en_name", "quantity", "price", "weight", "currency"]}
        ))
    
    # 构建订单信息
    order_info = OrderInfo(
        channelid=channel_id,
        customernumber1=customer_number,
        number=number_of_packages,
        forecastweight=weight,
        countrycode=country_code.upper(),
        consigneename=consignee_name,
        consigneeaddress1=consignee_address,
        consigneecity=consignee_city,
        consigneeprovince=consignee_province,
        consigneezipcode=consignee_zipcode,
        consigneetel=consignee_phone or "",
        consigneemobile=consignee_phone or "",
        consigneeemail=consignee_email or "",
        isbattery=kwargs.get("is_battery", 0),
        ismagnet=kwargs.get("is_magnet", 0),
        isliquid=kwargs.get("is_liquid", 0),
        ispowder=kwargs.get("is_powder", 0),
        packagetypecode=kwargs.get("package_type", "O"),
        goodstypecode=kwargs.get("goods_type", "WPX"),
    )
    
    # 构建订单数据
    order_data = OrderData(
        order=order_info,
        items=item_list
    )
    
    # 构建请求
    order_request = OrderRequest(
        authorization=Authorization(code=customer_code, token=api_token),
        datas=[order_data]
    )
    
    # 调用API
    client = LogisticsAPIClient(customer_code=customer_code, api_token=api_token)
    response = client.create_order(order_request, to_forecast=False)
    
    return response.model_dump()


def create_forecast_order(
    customer_code: str,
    api_token: str,
    channel_id: str,
    customer_number: str,
    consignee_name: str,
    consignee_address: str,
    consignee_city: str,
    consignee_province: str,
    consignee_zipcode: str,
    country_code: str,
    weight: float,
    number_of_packages: int,
    items: List[Dict],
    consignee_phone: Optional[str] = None,
    **kwargs
) -> Dict:
    """
    创建订单（预报状态）
    
    与 create_order 参数相同，但订单直接提交到预报状态
    """
    log.info(f"创建订单（预报） - 客户参考号: {customer_number}")
    
    # 重用create_order的验证逻辑
    # 这里可以直接构建请求，简化代码
    
    # 构建物品信息
    item_list = []
    for item in items:
        item_list.append(ItemInfo(
            cnname=item.get("cn_name"),
            enname=item.get("en_name"),
            quantity=item.get("quantity", 1),
            price=item.get("price", 0),
            weight=item.get("weight", 0),
            declarecurrency=item.get("currency", "USD"),
        ))
    
    # 构建订单信息
    order_info = OrderInfo(
        channelid=channel_id,
        customernumber1=customer_number,
        number=number_of_packages,
        forecastweight=weight,
        countrycode=country_code.upper(),
        consigneename=consignee_name,
        consigneeaddress1=consignee_address,
        consigneecity=consignee_city,
        consigneeprovince=consignee_province,
        consigneezipcode=consignee_zipcode,
        consigneetel=consignee_phone or "",
        consigneemobile=consignee_phone or "",
        isbattery=kwargs.get("is_battery", 0),
        ismagnet=kwargs.get("is_magnet", 0),
        isliquid=kwargs.get("is_liquid", 0),
        ispowder=kwargs.get("is_powder", 0),
        packagetypecode=kwargs.get("package_type", "O"),
        goodstypecode=kwargs.get("goods_type", "WPX"),
    )
    
    # 构建订单数据
    order_data = OrderData(
        order=order_info,
        items=item_list
    )
    
    # 构建请求
    order_request = OrderRequest(
        authorization=Authorization(code=customer_code, token=api_token),
        datas=[order_data]
    )
    
    # 调用API（to_forecast=True）
    client = LogisticsAPIClient(customer_code=customer_code, api_token=api_token)
    response = client.create_order(order_request, to_forecast=True)
    
    return response.model_dump()


def get_waybill_number(customer_code: str, api_token: str, system_number: str) -> Dict:
    """
    获取运单号
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
        system_number: 系统单号
    
    Returns:
        包含运单号的结果
    """
    log.info(f"获取运单号 - 系统单号: {system_number}")
    
    client = LogisticsAPIClient(customer_code=customer_code, api_token=api_token)
    result = client.get_waybill_number(system_number)
    
    return result


def page_query_orders(
    customer_code: str,
    api_token: str,
    page: int = 1,
    page_size: int = 20,
    customer_number: Optional[str] = None,
    status: Optional[str] = None
) -> Dict:
    """
    分页查询运单
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
        page: 页码
        page_size: 每页数量
        customer_number: 客户参考号（可选）
        status: 订单状态（可选）
    
    Returns:
        订单列表
    """
    log.info(f"分页查询运单 - 页码: {page}, 客户参考号: {customer_number or '全部'}")
    
    client = LogisticsAPIClient(customer_code=customer_code, api_token=api_token)
    result = client.page_query_orders(page, page_size, customer_number, status)
    
    return result


def delete_order(customer_code: str, api_token: str, waybill_number: str) -> Dict:
    """
    删除运单
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
        waybill_number: 运单号
    
    Returns:
        删除结果
    """
    log.info(f"删除运单 - 运单号: {waybill_number}")
    
    client = LogisticsAPIClient(customer_code=customer_code, api_token=api_token)
    result = client.delete_order(waybill_number)
    
    return result


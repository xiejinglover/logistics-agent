"""费用与报价工具"""

from typing import Dict, List, Optional
from ..api.api_client import LogisticsAPIClient
from ..api.models import PricingRequest
from ..utils.logger import log


def calculate_shipping_cost(
    customer_code: str,
    api_token: str,
    destination_country: str,
    weight: float,
    length: Optional[float] = None,
    width: Optional[float] = None,
    height: Optional[float] = None,
    declared_value: Optional[float] = None
) -> List[Dict]:
    """
    运费试算
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
        destination_country: 目的地国家代码
        weight: 重量(kg)
        length: 长度(cm)
        width: 宽度(cm)
        height: 高度(cm)
        declared_value: 申报价值
    
    Returns:
        各渠道报价列表
    """
    log.info(f"运费试算 - 目的地: {destination_country}, 重量: {weight}kg")
    
    pricing_request = PricingRequest(
        destination_country=destination_country,
        weight=weight,
        length=length,
        width=width,
        height=height,
        declared_value=declared_value
    )
    
    client = LogisticsAPIClient(customer_code=customer_code, api_token=api_token)
    quotes = client.calculate_shipping_cost(pricing_request)
    
    return [quote.model_dump() for quote in quotes]


def get_order_amount(customer_code: str, api_token: str, waybill_number: str) -> Dict:
    """
    获取运单预扣金额
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
        waybill_number: 运单号
    
    Returns:
        预扣金额信息
    """
    log.info(f"获取预扣金额 - 运单号: {waybill_number}")
    
    # 模拟返回
    return {
        "code": 0,
        "msg": "查询成功",
        "waybillnumber": waybill_number,
        "amount": {
            "freight": 85.50,
            "fuel_surcharge": 12.75,
            "remote_fee": 0.00,
            "total": 98.25,
            "currency": "USD"
        }
    }


def get_order_fees(customer_code: str, api_token: str, waybill_number: str) -> Dict:
    """
    获取运单费用
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
        waybill_number: 运单号
    
    Returns:
        费用明细
    """
    log.info(f"获取运单费用 - 运单号: {waybill_number}")
    
    # 模拟返回
    return {
        "code": 0,
        "msg": "查询成功",
        "waybillnumber": waybill_number,
        "fees": [
            {"name": "运费", "amount": 85.50, "currency": "USD"},
            {"name": "燃油附加费", "amount": 12.75, "currency": "USD"},
            {"name": "操作费", "amount": 5.00, "currency": "USD"}
        ],
        "total": 103.25,
        "currency": "USD"
    }


def get_price_quote(
    customer_code: str,
    api_token: str,
    destination_country: str,
    weight: float
) -> List[Dict]:
    """
    查询报价（简化版本）
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
        destination_country: 目的地国家代码
        weight: 重量(kg)
    
    Returns:
        报价列表
    """
    log.info(f"查询报价 - 目的地: {destination_country}, 重量: {weight}kg")
    
    # 复用运费试算功能
    return calculate_shipping_cost(
        customer_code, api_token, destination_country, weight
    )


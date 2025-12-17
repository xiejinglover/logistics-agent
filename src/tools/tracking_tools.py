"""物流追踪工具"""

from typing import Dict
from ..api.api_client import LogisticsAPIClient
from ..utils.logger import log


def track_shipment(customer_code: str, api_token: str, waybill_number: str) -> Dict:
    """
    查询运单物流轨迹
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
        waybill_number: 运单号或客户参考号
    
    Returns:
        物流轨迹信息
    """
    log.info(f"查询物流轨迹 - 运单号: {waybill_number}")
    
    client = LogisticsAPIClient(customer_code=customer_code, api_token=api_token)
    response = client.track_shipment(waybill_number)
    
    return response.model_dump()


def get_order_volume(customer_code: str, api_token: str, waybill_number: str) -> Dict:
    """
    获取运单收货材积信息
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
        waybill_number: 运单号
    
    Returns:
        材积信息
    """
    log.info(f"获取材积信息 - 运单号: {waybill_number}")
    
    # 模拟返回
    return {
        "code": 0,
        "msg": "查询成功",
        "waybillnumber": waybill_number,
        "volumes": [
            {
                "length": 30.0,
                "width": 20.0,
                "height": 15.0,
                "weight": 2.5,
                "volume_weight": 2.25
            }
        ]
    }


def get_order_pickup(customer_code: str, api_token: str, waybill_number: str) -> Dict:
    """
    获取运单提货信息
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
        waybill_number: 运单号
    
    Returns:
        提货信息
    """
    log.info(f"获取提货信息 - 运单号: {waybill_number}")
    
    # 模拟返回
    return {
        "code": 0,
        "msg": "查询成功",
        "waybillnumber": waybill_number,
        "pickup_info": {
            "status": "已提货",
            "pickup_date": "2025-12-16 14:30:00",
            "pickup_location": "深圳仓库",
            "handler": "张三"
        }
    }


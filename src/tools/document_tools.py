"""单据与标签工具"""

from typing import Dict
from ..api.api_client import LogisticsAPIClient
from ..utils.logger import log


def get_label(customer_code: str, api_token: str, waybill_number: str) -> Dict:
    """
    获取运单标签
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
        waybill_number: 运单号
    
    Returns:
        标签信息（包含PDF链接）
    """
    log.info(f"获取标签 - 运单号: {waybill_number}")
    
    client = LogisticsAPIClient(customer_code=customer_code, api_token=api_token)
    result = client.get_label(waybill_number)
    
    return result


def get_express_sheet(customer_code: str, api_token: str, waybill_number: str) -> Dict:
    """
    获取面单
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
        waybill_number: 运单号
    
    Returns:
        面单信息（包含PDF链接）
    """
    log.info(f"获取面单 - 运单号: {waybill_number}")
    
    client = LogisticsAPIClient(customer_code=customer_code, api_token=api_token)
    result = client.get_express_sheet(waybill_number)
    
    return result


def get_order_annexs(customer_code: str, api_token: str, waybill_number: str) -> Dict:
    """
    获取运单附件
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
        waybill_number: 运单号
    
    Returns:
        附件列表
    """
    log.info(f"获取运单附件 - 运单号: {waybill_number}")
    
    # 模拟返回
    return {
        "code": 0,
        "msg": "查询成功",
        "waybillnumber": waybill_number,
        "annexs": [
            {
                "name": "商业发票",
                "type": "invoice",
                "url": f"http://example.com/annexs/{waybill_number}_invoice.pdf"
            },
            {
                "name": "装箱单",
                "type": "packing_list",
                "url": f"http://example.com/annexs/{waybill_number}_packing.pdf"
            }
        ]
    }


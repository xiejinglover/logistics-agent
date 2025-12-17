"""收货管理工具"""

from typing import Dict
from ..utils.logger import log


def equipment_receipt(
    customer_code: str,
    api_token: str,
    waybill_number: str,
    actual_weight: float,
    actual_packages: int,
    receiver_name: str
) -> Dict:
    """
    设备收货
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
        waybill_number: 运单号
        actual_weight: 实际重量
        actual_packages: 实际件数
        receiver_name: 收货人姓名
    
    Returns:
        收货结果
    """
    log.info(f"设备收货 - 运单号: {waybill_number}, 实际重量: {actual_weight}kg")
    
    # 模拟返回
    return {
        "code": 0,
        "msg": "收货成功",
        "waybillnumber": waybill_number,
        "receipt_info": {
            "actual_weight": actual_weight,
            "actual_packages": actual_packages,
            "receiver": receiver_name,
            "receipt_time": "2025-12-16 15:30:00"
        }
    }


def upload_box_picture(
    customer_code: str,
    api_token: str,
    waybill_number: str,
    image_data: str,
    image_type: str = "jpg"
) -> Dict:
    """
    上传收货图片
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
        waybill_number: 运单号
        image_data: 图片数据（Base64编码）
        image_type: 图片类型（jpg, png等）
    
    Returns:
        上传结果
    """
    log.info(f"上传收货图片 - 运单号: {waybill_number}, 图片类型: {image_type}")
    
    # 模拟返回
    return {
        "code": 0,
        "msg": "上传成功",
        "waybillnumber": waybill_number,
        "image_url": f"http://example.com/images/{waybill_number}.{image_type}"
    }


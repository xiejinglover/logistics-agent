"""基础查询工具"""

from typing import Dict, List, Optional
from ..api.api_client import LogisticsAPIClient
from ..utils.logger import log


def get_channels(
    customer_code: str, 
    api_token: str, 
    country_code: Optional[str] = None
) -> Dict:
    """
    查询可用渠道
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
        country_code: 国家代码（可选，用于筛选）
    
    Returns:
        渠道列表
    """
    log.info(f"查询渠道 - 国家代码: {country_code or '全部'}")
    
    client = LogisticsAPIClient(customer_code=customer_code, api_token=api_token)
    result = client.get_channels(country_code)
    
    return result


def get_insurance_types(customer_code: str, api_token: str) -> Dict:
    """
    查询投保类型
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
    
    Returns:
        投保类型列表
    """
    log.info("查询投保类型")
    
    # 模拟返回
    return {
        "code": 0,
        "msg": "查询成功",
        "data": [
            {"id": 1, "name": "基础保险", "max_value": 1000, "rate": 0.01},
            {"id": 2, "name": "全额保险", "max_value": 10000, "rate": 0.015},
            {"id": 3, "name": "高价值保险", "max_value": 50000, "rate": 0.02}
        ]
    }


def get_product_types(customer_code: str, api_token: str) -> Dict:
    """
    查询物品类别
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
    
    Returns:
        物品类别列表
    """
    log.info("查询物品类别")
    
    # 模拟返回
    return {
        "code": 0,
        "msg": "查询成功",
        "data": [
            {"id": "ELECTRONICS", "name": "电子产品"},
            {"id": "CLOTHING", "name": "服装鞋帽"},
            {"id": "BOOKS", "name": "图书文具"},
            {"id": "TOYS", "name": "玩具礼品"},
            {"id": "FOOD", "name": "食品保健品"},
            {"id": "COSMETICS", "name": "化妆品"},
            {"id": "OTHER", "name": "其他"}
        ]
    }


def get_declare_types(customer_code: str, api_token: str) -> Dict:
    """
    查询报关类型
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
    
    Returns:
        报关类型列表
    """
    log.info("查询报关类型")
    
    # 模拟返回
    return {
        "code": 0,
        "msg": "查询成功",
        "data": [
            {"id": 1, "code": "NORMAL", "name": "一般贸易"},
            {"id": 2, "code": "SAMPLE", "name": "样品"},
            {"id": 3, "code": "GIFT", "name": "礼品"},
            {"id": 4, "code": "PERSONAL", "name": "个人物品"}
        ]
    }


def get_customs_types(customer_code: str, api_token: str) -> Dict:
    """
    查询清关方式
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
    
    Returns:
        清关方式列表
    """
    log.info("查询清关方式")
    
    # 模拟返回
    return {
        "code": 0,
        "msg": "查询成功",
        "data": [
            {"code": "DDU", "name": "未完税交货"},
            {"code": "DDP", "name": "完税后交货"},
            {"code": "DAP", "name": "目的地交货"}
        ]
    }


def get_destinations(customer_code: str, api_token: str) -> Dict:
    """
    查询目的地
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
    
    Returns:
        目的地列表
    """
    log.info("查询目的地")
    
    # 模拟返回（返回常见国家）
    return {
        "code": 0,
        "msg": "查询成功",
        "data": [
            {"code": "US", "name": "美国", "en_name": "United States"},
            {"code": "GB", "name": "英国", "en_name": "United Kingdom"},
            {"code": "DE", "name": "德国", "en_name": "Germany"},
            {"code": "FR", "name": "法国", "en_name": "France"},
            {"code": "CA", "name": "加拿大", "en_name": "Canada"},
            {"code": "AU", "name": "澳大利亚", "en_name": "Australia"},
            {"code": "JP", "name": "日本", "en_name": "Japan"},
            {"code": "KR", "name": "韩国", "en_name": "South Korea"}
        ]
    }


def get_currencies(customer_code: str, api_token: str) -> Dict:
    """
    查询币别
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
    
    Returns:
        币别列表
    """
    log.info("查询币别")
    
    # 模拟返回
    return {
        "code": 0,
        "msg": "查询成功",
        "data": [
            {"code": "USD", "name": "美元", "symbol": "$"},
            {"code": "EUR", "name": "欧元", "symbol": "€"},
            {"code": "GBP", "name": "英镑", "symbol": "£"},
            {"code": "CNY", "name": "人民币", "symbol": "¥"},
            {"code": "JPY", "name": "日元", "symbol": "¥"},
            {"code": "AUD", "name": "澳元", "symbol": "A$"},
            {"code": "CAD", "name": "加元", "symbol": "C$"}
        ]
    }


def get_terms_of_sale(customer_code: str, api_token: str) -> Dict:
    """
    查询销售条款
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
    
    Returns:
        销售条款列表
    """
    log.info("查询销售条款")
    
    # 模拟返回
    return {
        "code": 0,
        "msg": "查询成功",
        "data": [
            {"code": "FOB", "name": "离岸价（FOB）"},
            {"code": "CIF", "name": "到岸价（CIF）"},
            {"code": "EXW", "name": "工厂交货（EXW）"},
            {"code": "FCA", "name": "货交承运人（FCA）"}
        ]
    }


def get_export_reasons(customer_code: str, api_token: str) -> Dict:
    """
    查询出口原因
    
    Args:
        customer_code: 客户编码
        api_token: API授权码
    
    Returns:
        出口原因列表
    """
    log.info("查询出口原因")
    
    # 模拟返回
    return {
        "code": 0,
        "msg": "查询成功",
        "data": [
            {"code": "SALE", "name": "销售"},
            {"code": "GIFT", "name": "赠送"},
            {"code": "SAMPLE", "name": "样品"},
            {"code": "REPAIR", "name": "维修"},
            {"code": "RETURN", "name": "退货"}
        ]
    }


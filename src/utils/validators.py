"""数据验证工具"""

import re
from typing import Optional
from pydantic import BaseModel, field_validator, ValidationError
from .logger import log


class OrderValidator:
    """订单数据验证器"""
    
    # 国家代码正则（2位ISO代码）
    COUNTRY_CODE_PATTERN = re.compile(r'^[A-Z]{2}$')
    
    # 邮编正则（支持多种格式）
    ZIPCODE_PATTERNS = {
        'US': re.compile(r'^\d{5}(-\d{4})?$'),
        'GB': re.compile(r'^[A-Z]{1,2}\d[A-Z\d]?\s?\d[A-Z]{2}$', re.IGNORECASE),
        'CA': re.compile(r'^[A-Z]\d[A-Z]\s?\d[A-Z]\d$', re.IGNORECASE),
        'CN': re.compile(r'^\d{6}$'),
        'DEFAULT': re.compile(r'^[A-Z0-9\s-]{3,10}$', re.IGNORECASE),
    }
    
    # 电话号码正则
    PHONE_PATTERN = re.compile(r'^[\d\s\-\+\(\)]{7,20}$')
    
    # 邮箱正则
    EMAIL_PATTERN = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
    
    @staticmethod
    def validate_country_code(code: str) -> bool:
        """验证国家代码"""
        if not code or not isinstance(code, str):
            return False
        return bool(OrderValidator.COUNTRY_CODE_PATTERN.match(code.upper()))
    
    @staticmethod
    def validate_zipcode(zipcode: str, country_code: str = 'DEFAULT') -> bool:
        """验证邮编格式"""
        if not zipcode or not isinstance(zipcode, str):
            return False
        
        pattern = OrderValidator.ZIPCODE_PATTERNS.get(
            country_code.upper(), 
            OrderValidator.ZIPCODE_PATTERNS['DEFAULT']
        )
        return bool(pattern.match(zipcode))
    
    @staticmethod
    def validate_phone(phone: str) -> bool:
        """验证电话号码"""
        if not phone or not isinstance(phone, str):
            return False
        return bool(OrderValidator.PHONE_PATTERN.match(phone))
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """验证邮箱地址"""
        if not email or not isinstance(email, str):
            return False
        return bool(OrderValidator.EMAIL_PATTERN.match(email))
    
    @staticmethod
    def validate_weight(weight: float, min_weight: float = 0.01, max_weight: float = 10000) -> bool:
        """验证重量范围"""
        try:
            w = float(weight)
            return min_weight <= w <= max_weight
        except (ValueError, TypeError):
            return False
    
    @staticmethod
    def validate_dimensions(length: float, width: float, height: float, 
                          min_size: float = 1, max_size: float = 500) -> bool:
        """验证尺寸范围"""
        try:
            l, w, h = float(length), float(width), float(height)
            return all(min_size <= dim <= max_size for dim in [l, w, h])
        except (ValueError, TypeError):
            return False
    
    @staticmethod
    def validate_order_number(order_number: str, max_length: int = 50) -> bool:
        """验证订单号格式"""
        if not order_number or not isinstance(order_number, str):
            return False
        return 1 <= len(order_number) <= max_length
    
    @staticmethod
    def validate_required_fields(data: dict, required_fields: list) -> tuple[bool, list]:
        """
        验证必填字段
        
        Returns:
            (is_valid, missing_fields)
        """
        missing = [field for field in required_fields if not data.get(field)]
        return len(missing) == 0, missing
    
    @staticmethod
    def check_remote_area(country_code: str, zipcode: str, remote_postcodes: list) -> bool:
        """检查是否为偏远地区"""
        if not remote_postcodes:
            return False
        
        zipcode_upper = zipcode.upper()
        for prefix in remote_postcodes:
            if zipcode_upper.startswith(prefix):
                log.info(f"检测到偏远地区: {country_code} - {zipcode}")
                return True
        return False


class AddressValidator(BaseModel):
    """地址验证模型"""
    name: str
    address1: str
    city: str
    province: str
    zipcode: str
    country_code: str
    phone: Optional[str] = None
    email: Optional[str] = None
    
    @field_validator('country_code')
    @classmethod
    def validate_country(cls, v):
        if not OrderValidator.validate_country_code(v):
            raise ValueError(f'无效的国家代码: {v}')
        return v.upper()
    
    @field_validator('phone')
    @classmethod
    def validate_phone_number(cls, v):
        if v and not OrderValidator.validate_phone(v):
            raise ValueError(f'无效的电话号码: {v}')
        return v
    
    @field_validator('email')
    @classmethod
    def validate_email_address(cls, v):
        if v and not OrderValidator.validate_email(v):
            raise ValueError(f'无效的邮箱地址: {v}')
        return v


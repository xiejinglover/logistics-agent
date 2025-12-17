"""模拟数据生成器"""

import random
import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict
from .models import TrackEvent, ChannelInfo


class MockDataGenerator:
    """模拟数据生成器"""
    
    def __init__(self):
        self.data_dir = Path(__file__).parent.parent.parent / "data"
        self.channels = self._load_channels()
        self.countries = self._load_countries()
        self.sample_orders = self._load_sample_orders()
        
        # 物流状态列表
        self.tracking_statuses = [
            "已下单", "已揽收", "运输中", "到达转运中心", 
            "清关中", "派送中", "已签收", "异常"
        ]
        
        # 常见地点
        self.locations_cn = [
            "深圳", "深圳转运中心", "香港国际机场", "广州", "上海"
        ]
        
        self.locations_international = {
            "US": ["洛杉矶国际机场", "纽约肯尼迪机场", "芝加哥", "达拉斯", "派送中心"],
            "GB": ["伦敦希思罗机场", "曼彻斯特", "伯明翰", "派送中心"],
            "DE": ["法兰克福机场", "慕尼黑", "柏林", "派送中心"],
            "CA": ["多伦多机场", "温哥华", "蒙特利尔", "派送中心"],
            "AU": ["悉尼机场", "墨尔本", "布里斯班", "派送中心"],
        }
    
    def _load_channels(self) -> List[Dict]:
        """加载渠道数据"""
        try:
            with open(self.data_dir / "channels.json", "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    
    def _load_countries(self) -> List[Dict]:
        """加载国家数据"""
        try:
            with open(self.data_dir / "countries.json", "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    
    def _load_sample_orders(self) -> List[Dict]:
        """加载示例订单"""
        try:
            with open(self.data_dir / "sample_orders.json", "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    
    def generate_waybill_number(self) -> str:
        """生成运单号"""
        # 格式：EV + 10位数字 + CN
        number = random.randint(1000000000, 9999999999)
        return f"EV{number}CN"
    
    def generate_tracking_number(self) -> str:
        """生成追踪号"""
        # 格式：1Z + 16位字母数字组合
        chars = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        tracking = "1Z" + "".join(random.choice(chars) for _ in range(16))
        return tracking
    
    def generate_system_number(self) -> str:
        """生成系统单号"""
        # 使用时间戳
        return str(int(datetime.now().timestamp() * 1000))
    
    def generate_short_number(self, waybill_number: str) -> str:
        """生成短单号"""
        # 取运单号的后8位
        return waybill_number[-10:-2] if len(waybill_number) > 10 else waybill_number
    
    def is_remote_area(self, country_code: str, zipcode: str) -> bool:
        """判断是否偏远地区"""
        country = next((c for c in self.countries if c["code"] == country_code), None)
        if not country or not country.get("remote_postcodes"):
            return False
        
        zipcode_upper = zipcode.upper()
        for prefix in country["remote_postcodes"]:
            if zipcode_upper.startswith(prefix):
                return True
        return False
    
    def generate_tracking_history(
        self, 
        waybill_number: str, 
        country_code: str = "US",
        status: str = "in_transit"
    ) -> List[TrackEvent]:
        """生成物流轨迹历史"""
        events = []
        base_time = datetime.now() - timedelta(days=random.randint(1, 5))
        
        # 根据状态生成不同的轨迹
        if status == "delivered":
            # 已签收
            stages = [
                ("已下单", self.locations_cn[0]),
                ("已揽收", self.locations_cn[0]),
                ("运输中", self.locations_cn[1]),
                ("到达转运中心", self.locations_cn[2]),
                ("清关中", self.locations_international.get(country_code, ["国际机场"])[0]),
                ("派送中", "派送中心"),
                ("已签收", "收件人地址"),
            ]
        elif status == "in_transit":
            # 运输中
            stages = [
                ("已下单", self.locations_cn[0]),
                ("已揽收", self.locations_cn[0]),
                ("运输中", self.locations_cn[1]),
                ("到达转运中心", self.locations_cn[2]),
            ]
        else:
            # 其他状态
            stages = [
                ("已下单", self.locations_cn[0]),
                ("已揽收", self.locations_cn[0]),
            ]
        
        for i, (status_text, location) in enumerate(stages):
            event_time = base_time + timedelta(hours=i * random.randint(6, 24))
            events.append(TrackEvent(
                time=event_time.strftime("%Y-%m-%d %H:%M:%S"),
                location=location,
                status=status_text,
                description=f"{status_text} - {location}"
            ))
        
        return events
    
    def get_channel_by_id(self, channel_id: str) -> Dict:
        """根据ID获取渠道信息"""
        return next((c for c in self.channels if c["id"] == channel_id), None)
    
    def get_available_channels(self, country_code: str, weight: float = None) -> List[Dict]:
        """获取可用渠道"""
        available = []
        for channel in self.channels:
            if country_code in channel.get("supported_countries", []):
                if weight is None or weight <= channel.get("max_weight", float('inf')):
                    available.append(channel)
        return available
    
    def calculate_price(self, channel_id: str, weight: float) -> float:
        """计算运费"""
        channel = self.get_channel_by_id(channel_id)
        if not channel:
            return 0.0
        
        base_rate = channel.get("base_rate", 0)
        per_kg_rate = channel.get("per_kg_rate", 0)
        
        # 基础费用 + 重量费用
        total = base_rate + (weight * per_kg_rate)
        return round(total, 2)
    
    def get_country_info(self, country_code: str) -> Dict:
        """获取国家信息"""
        return next((c for c in self.countries if c["code"] == country_code), None)


# 全局实例
mock_generator = MockDataGenerator()


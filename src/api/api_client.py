"""物流API客户端（模拟实现）"""

import time
from typing import Dict, List, Optional
from .models import (
    OrderRequest, OrderResponse, APIResponse, TrackingResponse,
    ChannelInfo, PriceQuote, PricingRequest
)
from .mock_data import mock_generator
from ..utils.logger import log
from ..utils.retry_handler import retry_with_backoff


class LogisticsAPIClient:
    """物流API客户端（模拟版本）"""
    
    def __init__(self, base_url: str = "http://www.cntodd.top", customer_code: str = "KJHB", 
                 api_token: str = "demo-token-please-replace", mock_mode: bool = True):
        """
        初始化API客户端
        
        Args:
            base_url: API基础URL
            customer_code: 客户编码
            api_token: API授权码
            mock_mode: 是否使用模拟模式
        """
        self.base_url = base_url
        self.customer_code = customer_code
        self.api_token = api_token
        self.mock_mode = mock_mode
        
        log.info(f"物流API客户端初始化 - 模拟模式: {mock_mode}")
    
    def _simulate_api_delay(self):
        """模拟API延迟"""
        time.sleep(0.1 + (0.3 * (1 if self.mock_mode else 0)))
    
    @retry_with_backoff(max_retries=2)
    def create_order(self, order_request: OrderRequest, to_forecast: bool = False) -> APIResponse:
        """
        创建订单
        
        Args:
            order_request: 订单请求
            to_forecast: 是否提交到预报（True）或草稿（False）
        
        Returns:
            API响应
        """
        endpoint = "/api/order/createForecast" if to_forecast else "/api/order/create"
        log.info(f"创建订单 - 端点: {endpoint}, 订单数: {len(order_request.datas)}")
        
        self._simulate_api_delay()
        
        # 模拟响应
        order_responses = []
        
        for order_data in order_request.datas:
            order_info = order_data.order
            
            # 生成运单号和系统单号
            waybill_number = mock_generator.generate_waybill_number()
            system_number = mock_generator.generate_system_number()
            short_number = mock_generator.generate_short_number(waybill_number)
            
            # 检查是否偏远地区
            is_remote = mock_generator.is_remote_area(
                order_info.countrycode, 
                order_info.consigneezipcode
            )
            
            # 生成子单号
            child_orders = []
            if order_data.volumes:
                for i, volume in enumerate(order_data.volumes):
                    child_orders.append({
                        "customernumber": volume.customerchildnumber or f"{order_info.customernumber1}-{i+1}",
                        "systemnumber": f"{system_number}-{i+1}",
                        "tracknumber": mock_generator.generate_tracking_number()
                    })
            
            msg = "下单成功"
            if is_remote:
                msg += " (检测到偏远地区，可能产生附加费)"
            
            order_response = OrderResponse(
                code=0,
                msg=msg,
                customernumber=order_info.customernumber1,
                systemnumber=system_number,
                waybillnumber=waybill_number,
                shortnumber=short_number,
                isRemote=is_remote,
                childs=child_orders
            )
            
            order_responses.append(order_response)
            log.info(f"订单创建成功 - 客户单号: {order_info.customernumber1}, 运单号: {waybill_number}")
        
        return APIResponse(
            code=0,
            msg="调用成功",
            data=order_responses
        )
    
    @retry_with_backoff(max_retries=2)
    def get_waybill_number(self, system_number: str) -> Dict:
        """
        获取运单号
        
        Args:
            system_number: 系统单号
        
        Returns:
            包含运单号的字典
        """
        log.info(f"获取运单号 - 系统单号: {system_number}")
        self._simulate_api_delay()
        
        waybill_number = mock_generator.generate_waybill_number()
        
        return {
            "code": 0,
            "msg": "查询成功",
            "systemnumber": system_number,
            "waybillnumber": waybill_number
        }
    
    @retry_with_backoff(max_retries=2)
    def track_shipment(self, waybill_number: str) -> TrackingResponse:
        """
        查询物流轨迹
        
        Args:
            waybill_number: 运单号或客户参考号
        
        Returns:
            物流轨迹响应
        """
        log.info(f"查询物流轨迹 - 运单号: {waybill_number}")
        self._simulate_api_delay()
        
        # 随机生成状态
        statuses = ["in_transit", "delivered", "processing"]
        status = "in_transit"  # 默认运输中
        
        # 生成轨迹历史
        tracks = mock_generator.generate_tracking_history(
            waybill_number=waybill_number,
            country_code="US",
            status=status
        )
        
        return TrackingResponse(
            code=0,
            msg="查询成功",
            waybillnumber=waybill_number,
            status=status,
            tracks=tracks
        )
    
    @retry_with_backoff(max_retries=2)
    def calculate_shipping_cost(self, pricing_request: PricingRequest) -> List[PriceQuote]:
        """
        运费试算
        
        Args:
            pricing_request: 运费计算请求
        
        Returns:
            运费报价列表
        """
        log.info(
            f"运费试算 - 目的地: {pricing_request.destination_country}, "
            f"重量: {pricing_request.weight}kg"
        )
        self._simulate_api_delay()
        
        # 获取可用渠道
        available_channels = mock_generator.get_available_channels(
            pricing_request.destination_country,
            pricing_request.weight
        )
        
        quotes = []
        for channel in available_channels:
            cost = mock_generator.calculate_price(channel["id"], pricing_request.weight)
            
            quotes.append(PriceQuote(
                channelid=channel["id"],
                channel_name=channel["name"],
                total_cost=cost,
                currency="USD",
                estimated_days=channel["estimated_days"],
                is_available=True
            ))
        
        log.info(f"找到 {len(quotes)} 个可用渠道")
        return quotes
    
    @retry_with_backoff(max_retries=2)
    def get_channels(self, country_code: Optional[str] = None) -> List[Dict]:
        """
        查询可用渠道
        
        Args:
            country_code: 国家代码（可选，用于筛选）
        
        Returns:
            渠道列表
        """
        log.info(f"查询渠道 - 国家代码: {country_code or '全部'}")
        self._simulate_api_delay()
        
        if country_code:
            channels = mock_generator.get_available_channels(country_code)
        else:
            channels = mock_generator.channels
        
        return {
            "code": 0,
            "msg": "查询成功",
            "data": channels
        }
    
    def delete_order(self, waybill_number: str) -> Dict:
        """
        删除运单
        
        Args:
            waybill_number: 运单号
        
        Returns:
            删除结果
        """
        log.info(f"删除运单 - 运单号: {waybill_number}")
        self._simulate_api_delay()
        
        return {
            "code": 0,
            "msg": "删除成功",
            "waybillnumber": waybill_number
        }
    
    def page_query_orders(
        self, 
        page: int = 1, 
        page_size: int = 20,
        customer_number: Optional[str] = None,
        status: Optional[str] = None
    ) -> Dict:
        """
        分页查询运单
        
        Args:
            page: 页码
            page_size: 每页数量
            customer_number: 客户参考号（可选）
            status: 订单状态（可选）
        
        Returns:
            订单列表
        """
        log.info(f"分页查询运单 - 页码: {page}, 每页: {page_size}")
        self._simulate_api_delay()
        
        # 返回示例订单
        orders = mock_generator.sample_orders
        
        # 简单过滤
        if customer_number:
            orders = [o for o in orders if o.get("customernumber1") == customer_number]
        
        return {
            "code": 0,
            "msg": "查询成功",
            "data": {
                "total": len(orders),
                "page": page,
                "page_size": page_size,
                "orders": orders
            }
        }
    
    def get_label(self, waybill_number: str) -> Dict:
        """获取运单标签"""
        log.info(f"获取标签 - 运单号: {waybill_number}")
        self._simulate_api_delay()
        
        return {
            "code": 0,
            "msg": "获取成功",
            "waybillnumber": waybill_number,
            "label_url": f"http://example.com/labels/{waybill_number}.pdf"
        }
    
    def get_express_sheet(self, waybill_number: str) -> Dict:
        """获取面单"""
        log.info(f"获取面单 - 运单号: {waybill_number}")
        self._simulate_api_delay()
        
        return {
            "code": 0,
            "msg": "获取成功",
            "waybillnumber": waybill_number,
            "express_sheet_url": f"http://example.com/sheets/{waybill_number}.pdf"
        }


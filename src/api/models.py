"""数据模型定义（基于物流API文档）"""

from typing import List, Optional
from datetime import datetime
from pydantic import BaseModel, Field


# ========== 认证模型 ==========

class Authorization(BaseModel):
    """API 认证信息"""
    code: str = Field(..., description="客户编码", min_length=5, max_length=20)
    token: str = Field(..., description="API授权码", max_length=50)


# ========== 订单相关模型 ==========

class ItemInfo(BaseModel):
    """物品信息"""
    skucode: Optional[str] = Field(None, max_length=50, description="商品SKU")
    cnname: Optional[str] = Field(None, max_length=100, description="物品中文名")
    enname: Optional[str] = Field(None, max_length=100, description="物品英文名")
    weight: Optional[float] = Field(None, description="净重(KG)")
    mweight: Optional[float] = Field(None, description="毛重(KG)")
    quantity: Optional[int] = Field(None, description="数量")
    quantityunit: Optional[str] = Field(None, max_length=10, description="数量单位")
    price: Optional[float] = Field(None, description="申报单价")
    declarecurrency: Optional[str] = Field(None, max_length=10, description="申报币别")
    hscode: Optional[str] = Field(None, max_length=50, description="海关编码")
    destinationhscode: Optional[str] = Field(None, max_length=50, description="目的地海关编码")
    norms: Optional[str] = Field(None, max_length=50, description="规格")
    category: Optional[str] = Field(None, max_length=50, description="类别")
    note: Optional[str] = Field(None, max_length=200, description="配货信息")
    usage: Optional[str] = Field(None, max_length=100, description="用途(中文)")
    enusage: Optional[str] = Field(None, max_length=100, description="用途(英文)")
    material: Optional[str] = Field(None, max_length=100, description="材质（中文）")
    enmaterial: Optional[str] = Field(None, max_length=100, description="材质(英文)")
    salesllink: Optional[str] = Field(None, max_length=200, description="销售链接")
    origin: Optional[str] = Field(None, max_length=20, description="产地")
    brand: Optional[str] = Field(None, max_length=50, description="品牌")
    model: Optional[str] = Field(None, max_length=50, description="型号")
    image: Optional[str] = Field(None, description="产品图片(Base64)")
    imgext: Optional[str] = Field(None, description="产品图片格式")
    isbatterys: Optional[int] = Field(0, description="是否带电(0：否，1：是)")
    ismagnets: Optional[int] = Field(0, description="是否带磁(0：否，1：是)")
    isliquids: Optional[int] = Field(0, description="是否液体(0：否，1：是)")
    ispowders: Optional[int] = Field(0, description="是否粉末(0：否，1：是)")
    priceexport: Optional[float] = Field(None, description="出口国申报单价")


class VolumeInfo(BaseModel):
    """材积信息"""
    customerchildnumber: Optional[str] = Field(None, max_length=50, description="客户子单号")
    prenum: Optional[int] = Field(None, description="预报件数")
    prewidth: Optional[float] = Field(None, description="预报宽度(CM)")
    prelength: Optional[float] = Field(None, description="预报长度(CM)")
    preheight: Optional[float] = Field(None, description="预报高度(CM)")
    prerweight: Optional[float] = Field(None, description="预报重量(KG)")


class OrderInfo(BaseModel):
    """订单信息"""
    channelid: str = Field(..., max_length=20, description="收货渠道")
    customernumber1: str = Field(..., max_length=50, description="客户参考号1")
    customernumber2: Optional[str] = Field(None, max_length=50, description="客户参考号2")
    fbanumber: Optional[str] = Field(None, max_length=50, description="FBA ID")
    number: int = Field(..., description="总件数")
    forecastweight: float = Field(..., description="预报总重量(KG)")
    forecastsquare: Optional[float] = Field(None, description="预报方数")
    isbattery: int = Field(0, description="是否带电(0：否，1：是)")
    ismagnet: int = Field(0, description="是否带磁(0：否，1：是)")
    isliquid: int = Field(0, description="是否液体(0：否，1：是)")
    ispowder: int = Field(0, description="是否粉末(0：否，1：是)")
    packagetypecode: Optional[str] = Field(None, max_length=1, description="包裹类型")
    goodstypecode: Optional[str] = Field(None, max_length=3, description="货物类型")
    isinsurance: Optional[int] = Field(0, description="是否投保(0：否，1：是)")
    insurancevalue: Optional[float] = Field(None, description="投保金额")
    insurancetypepkid: Optional[int] = Field(None, description="投保类型")
    insurancecurrency: Optional[str] = Field(None, description="投保币别")
    declaretypepkid: Optional[int] = Field(None, description="报关类型")
    customstype: Optional[str] = Field(None, description="清关方式")
    termsofsalecode: Optional[str] = Field(None, max_length=3, description="销售条款")
    exportreasoncode: Optional[str] = Field(None, max_length=20, description="出口原因")
    producttypepkid: Optional[str] = Field(None, max_length=20, description="物品类别")
    feepaytype: Optional[str] = Field(None, max_length=2, description="运费支付方式")
    feepayname: Optional[str] = Field(None, max_length=100, description="运费支付公司或名称")
    feepayaccountnumber: Optional[str] = Field(None, max_length=50, description="运费支付账号")
    feepaycountrycode: Optional[str] = Field(None, max_length=5, description="运费支付账号对应国家")
    feepaypostcode: Optional[str] = Field(None, max_length=20, description="运费支付账号对应邮编")
    taxpaytype: Optional[str] = Field(None, max_length=2, description="税金支付方式")
    taxpayname: Optional[str] = Field(None, max_length=100, description="税金支付公司或名称")
    taxpayaccountnumber: Optional[str] = Field(None, max_length=50, description="税金支付账号")
    taxpaycountrycode: Optional[str] = Field(None, max_length=5, description="税金支付账号对应国家")
    taxpayzipcode: Optional[str] = Field(None, max_length=20, description="税金支付账号对应邮编")
    note: Optional[str] = Field(None, max_length=255, description="运单备注")
    othernote: Optional[str] = Field(None, max_length=255, description="其他备注")
    countrycode: str = Field(..., max_length=2, description="收件人国家编码")
    fbawarehousecode: Optional[str] = Field(None, max_length=20, description="FBA仓码")
    consigneeaddresstype: Optional[str] = Field(None, max_length=20, description="收件人地址类型")
    consigneename: str = Field(..., max_length=100, description="收件人名称")
    consigneecorpname: Optional[str] = Field(None, max_length=100, description="收件人公司")
    consigneeaddress1: str = Field(..., max_length=100, description="收件人地址1")
    consigneeaddress2: Optional[str] = Field(None, max_length=100, description="收件人地址2")
    consigneeaddress3: Optional[str] = Field(None, max_length=100, description="收件人地址3")
    consigneecity: str = Field(..., max_length=50, description="收件人城市")
    consigneezipcode: str = Field(..., max_length=10, description="收件人邮编")
    consigneeprovince: str = Field(..., max_length=50, description="收件人省州")
    consigneearea: Optional[str] = Field(None, max_length=50, description="收件人区")
    consigneetel: Optional[str] = Field(None, max_length=50, description="收件人电话")
    consigneemobile: Optional[str] = Field(None, max_length=50, description="收件人手机")
    consigneehousenumber: Optional[str] = Field(None, max_length=50, description="收件人门牌号")
    consigneetaxnumber: Optional[str] = Field(None, max_length=50, description="收件人税号")
    consigneeemail: Optional[str] = Field(None, max_length=50, description="收件人邮箱")
    deliverysitecode: Optional[str] = Field(None, max_length=10, description="送货点代码")


class OrderData(BaseModel):
    """订单数据"""
    order: OrderInfo
    volumes: Optional[List[VolumeInfo]] = []
    items: Optional[List[ItemInfo]] = []


class OrderRequest(BaseModel):
    """创建订单请求"""
    authorization: Authorization
    datas: List[OrderData]


# ========== 响应模型 ==========

class ChildOrderResponse(BaseModel):
    """子单号响应"""
    customernumber: Optional[str] = Field(None, description="客户子单号")
    systemnumber: Optional[str] = Field(None, description="系统子单号")
    tracknumber: Optional[str] = Field(None, description="转单子单号")


class OrderResponse(BaseModel):
    """订单响应"""
    code: int = Field(..., description="0表示成功，-1表示失败")
    msg: str = Field(..., description="说明信息")
    customernumber: Optional[str] = Field(None, description="客户参考号1")
    systemnumber: Optional[str] = Field(None, description="系统单号")
    waybillnumber: Optional[str] = Field(None, description="运单号")
    shortnumber: Optional[str] = Field(None, description="短单号")
    isRemote: Optional[bool] = Field(False, description="是否偏远")
    childs: Optional[List[ChildOrderResponse]] = []


class APIResponse(BaseModel):
    """API 通用响应"""
    code: int = Field(..., description="0表示成功，其他表示失败")
    msg: str = Field(..., description="说明信息")
    data: Optional[List[OrderResponse]] = None


# ========== 追踪相关模型 ==========

class TrackEvent(BaseModel):
    """物流轨迹事件"""
    time: str = Field(..., description="事件时间")
    location: str = Field(..., description="事件地点")
    status: str = Field(..., description="事件状态")
    description: Optional[str] = Field(None, description="详细描述")


class TrackingResponse(BaseModel):
    """物流追踪响应"""
    code: int = 0
    msg: str = "查询成功"
    waybillnumber: str
    customernumber: Optional[str] = None
    channelid: Optional[str] = None
    status: str
    tracks: List[TrackEvent] = []


# ========== 查询相关模型 ==========

class ChannelInfo(BaseModel):
    """渠道信息"""
    id: str
    name: str
    type: str
    supported_countries: List[str]
    max_weight: float
    base_rate: float
    per_kg_rate: float
    estimated_days: str


class PriceQuote(BaseModel):
    """运费报价"""
    channelid: str
    channel_name: str
    total_cost: float
    currency: str = "USD"
    estimated_days: str
    is_available: bool = True


class PricingRequest(BaseModel):
    """运费计算请求"""
    origin_country: str = "CN"
    destination_country: str
    weight: float
    length: Optional[float] = None
    width: Optional[float] = None
    height: Optional[float] = None
    declared_value: Optional[float] = None


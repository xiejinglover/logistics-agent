# 🚚 物流 AI 代理系统

基于 **Google ADK (Agent Development Kit)** 和 **Gemini 2.0** 构建的智能物流代理系统，支持订单创建、查询、追踪、费用计算等完整的物流业务流程。

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Production_Ready-brightgreen.svg)

---

## ✨ 功能特性

### 核心功能

- 📦 **订单管理** - 创建订单、查询运单、获取运单号、删除运单
- 🔍 **物流追踪** - 实时查询运单轨迹、收货信息、提货信息
- 💰 **费用计算** - 运费试算、获取预扣金额、费用明细、报价查询
- 📋 **单据处理** - 获取运单标签、面单、附件等文档
- 📥 **收货管理** - 设备收货、上传收货图片
- 🔧 **基础查询** - 渠道、目的地、币别、投保类型等基础数据查询

### 技术特性

- 🤖 **智能对话** - 自然语言理解，支持多轮对话和上下文记忆
- 🛠️ **工具集成** - 20+ 个专业物流工具，覆盖完整业务流程
- ✅ **数据验证** - 完善的输入验证和错误处理机制
- 🔄 **重试机制** - 指数退避算法，确保 API 调用稳定性
- 📊 **日志系统** - 详细的日志记录，便于调试和监控
- 🧪 **单元测试** - 高测试覆盖率，确保代码质量

---

## 🎯 快速开始

### 环境要求

- Python 3.10+
- Google AI API Key (Gemini)

### 安装步骤

1. **克隆仓库**

```bash
git clone <repository-url>
cd logistics_agent
```

2. **安装依赖**

```bash
pip install -r requirements.txt
```

3. **配置环境变量**

复制 `.env.example` 文件并重命名为 `.env`，然后填入您的真实凭证：

```bash
cp .env.example .env
```

或手动创建 `.env` 文件：

```bash
# Google AI API Key（必需）
# 从 https://ai.google.dev/ 获取您的 API Key
GOOGLE_API_KEY=your_gemini_api_key_here

# 物流 API 配置（模拟模式测试用）
API_CUSTOMER_CODE=KJHB
API_TOKEN=your_api_token_here

# 环境配置
ENVIRONMENT=development
DEBUG=true
```

⚠️ **安全提醒**：
- `.env` 文件包含敏感信息，**已被 .gitignore 排除**，不会上传到 Git
- 请勿将 API Key 和 Token 硬编码到代码中
- 生产环境请使用真实凭证替换示例值

### 运行示例

#### 方式 1：命令行界面（CLI）

```bash
python -m src.main --mode cli
```

#### 方式 2：Web 界面

```bash
python -m src.main --mode web
# 或直接运行
streamlit run src/ui/streamlit_app.py
```

访问 http://localhost:8501

---

## 💬 使用示例

### 场景 1：查询运单状态

```
用户：帮我查一下运单 EV2145664012CN 的物流状态

AI助手：正在查询运单 EV2145664012CN 的物流信息...

运单 EV2145664012CN 当前状态：运输中

物流轨迹：
📍 2025-12-16 10:00 | 深圳 | 已揽收
📍 2025-12-16 15:30 | 深圳转运中心 | 运输中
📍 2025-12-17 08:00 | 香港国际机场 | 清关中

货物正在顺利运输中，预计 2-3 个工作日到达目的地。
```

### 场景 2：创建新订单

```
用户：我要寄一个包裹到美国洛杉矶

AI助手：好的！我需要一些信息来创建货运订单：
1. 客户参考号（用于追踪）
2. 收件人姓名和详细地址
3. 联系电话
4. 包裹重量和件数
5. 物品清单（名称、数量、申报价值）

用户：参考号 ORD-2025-001，收件人 John Smith，地址 123 Main St, Los Angeles, CA 90001，
     电话 +1-234-567-8900，重量 5kg，1件，内含手机壳 20个

AI助手：正在查询可用渠道...

找到以下可用渠道：
1. HK_DHL - $85 (3-5工作日) ⭐推荐
2. HK_FEDEX - $92 (2-4工作日)
3. 经济渠道 - $52 (7-12工作日)

请选择渠道编号或直接说渠道名称。

用户：选 HK_DHL

AI助手：正在创建订单...

✅ 订单创建成功！
运单号：EV2145664013CN
渠道：HK_DHL
预计运费：$85
预计送达：2025-12-23 至 2025-12-25

您可以随时使用运单号查询物流状态。
```

### 场景 3：运费试算

```
用户：寄5公斤货物到英国伦敦大概多少钱？

AI助手：正在为您计算运费...

根据试算结果，寄送 5kg 货物到英国有以下选项：

📦 HK_DHL - $68 (3-5工作日)
📦 HK_TNT - $62 (4-6工作日)
📦 经济渠道 - $42 (7-10工作日)

价格仅供参考，实际费用以下单时为准。需要我帮您创建订单吗？
```

---

## 🏗️ 架构设计

### 系统架构图

```
┌─────────────┐
│   用户界面   │
│ CLI / Web   │
└──────┬──────┘
       │
       ▼
┌─────────────────────┐
│  物流 AI 代理 (ADK)  │
│  Gemini 2.0 Flash   │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────────────────────┐
│           工具集合 (20+ 工具)          │
├─────────────────────────────────────┤
│ • 订单管理  • 物流追踪  • 费用计算    │
│ • 单据处理  • 收货管理  • 基础查询    │
└─────────┬───────────────────────────┘
          │
          ▼
┌─────────────────────┐
│   模拟 API 客户端    │
│  (基于真实API文档)   │
└─────────┬───────────┘
          │
    ┌─────┴─────┐
    ▼           ▼
┌───────┐   ┌───────┐
│验证器 │   │日志系统│
└───────┘   └───────┘
```

### 项目结构

```
logistics_agent/
├── src/
│   ├── agent/              # AI 代理
│   │   └── logistics_agent.py
│   ├── tools/              # 工具函数
│   │   ├── order_tools.py
│   │   ├── tracking_tools.py
│   │   ├── pricing_tools.py
│   │   ├── document_tools.py
│   │   ├── receipt_tools.py
│   │   └── lookup_tools.py
│   ├── api/                # API 客户端
│   │   ├── api_client.py
│   │   ├── mock_data.py
│   │   └── models.py
│   ├── utils/              # 工具模块
│   │   ├── logger.py
│   │   ├── validators.py
│   │   └── retry_handler.py
│   ├── ui/                 # 用户界面
│   │   ├── cli.py
│   │   └── streamlit_app.py
│   └── main.py             # 主入口
├── tests/                  # 测试
├── data/                   # 数据文件
├── config/                 # 配置文件
└── docs/                   # 文档
```

### 技术栈

| 类别 | 技术 |
|------|------|
| AI 框架 | Google ADK (google-genai) |
| 语言模型 | Gemini 2.0 Flash |
| 数据验证 | Pydantic v2 |
| CLI | Rich, Typer |
| Web UI | Streamlit |
| 日志 | Loguru |
| 测试 | Pytest, Pytest-cov |
| 配置 | PyYAML, python-dotenv |

---

## 🔧 API 模拟说明

本系统基于真实的物流 API 文档（http://47.115.60.18/api/doc）构建，但使用**模拟模式**运行。

⚠️ **重要说明**：
- 项目默认使用**模拟模式**，无需真实 API 凭证即可体验所有功能
- 代码中的默认凭证仅用于演示，不会调用真实 API
- 生产环境请通过 `.env` 文件配置真实凭证，并将 `mock_mode` 设为 `False`

### 模拟范围

- ✅ 完全按照 API 文档的请求/响应格式
- ✅ 生成真实感的运单号和追踪号
- ✅ 模拟业务逻辑（偏远地区判断、运费计算等）
- ✅ 支持所有 API 端点

### 数据来源

- **渠道数据**：`data/channels.json` - 5个主流物流渠道
- **国家数据**：`data/countries.json` - 12个常见国家/地区
- **示例订单**：`data/sample_orders.json` - 预置示例数据

### 切换到真实 API

如需切换到真实 API，只需修改 `src/api/api_client.py`：

```python
# 将 mock_mode 设为 False
client = LogisticsAPIClient(
    base_url="http://www.cntodd.top",
    customer_code="YOUR_REAL_CODE",
    api_token="YOUR_REAL_TOKEN",
    mock_mode=False  # 关闭模拟模式
)
```

---

## 🧪 运行测试

```bash
# 运行所有测试
pytest

# 运行特定测试文件
pytest tests/test_validators.py

# 查看测试覆盖率
pytest --cov=src --cov-report=html

# 查看详细输出
pytest -v
```

---

## 📚 开发指南

### 添加新工具

1. 在相应的工具模块中定义函数（如 `src/tools/order_tools.py`）
2. 在 `src/agent/logistics_agent.py` 中注册工具
3. 更新函数映射表 `execute_tool_function`
4. 编写单元测试

示例：

```python
# 1. 定义工具函数
def new_tool_function(customer_code: str, api_token: str, param: str) -> Dict:
    """新工具函数"""
    # 实现逻辑
    return {"code": 0, "data": "result"}

# 2. 在 create_logistics_agent 中注册
types.FunctionDeclaration(
    name="new_tool_function",
    description="这个工具的功能描述",
    parameters=types.Schema(...)
)

# 3. 添加到函数映射
function_map = {
    "new_tool_function": new_tool_function,
    # ...
}
```

### 代码规范

- 使用 **Black** 进行代码格式化
- 使用 **isort** 排序导入
- 使用 **flake8** 进行代码检查
- 遵循 **PEP 8** 规范

```bash
# 格式化代码
black src/

# 排序导入
isort src/

# 代码检查
flake8 src/
```

---

## 📖 设计决策

### 1. 为什么选择单代理架构？

对于这个物流系统，虽然功能丰富，但都围绕订单管理展开。单个智能代理配合完善的工具集可以高效处理所有场景，避免多代理协调的复杂性。

### 2. 如何确保 API 模拟的真实性？

严格按照 API 文档的请求/响应格式，确保数据结构 100% 一致。使用真实感的运单号生成算法，模拟业务逻辑（如偏远地区判断、运费计算）。

### 3. 工具粒度设计原则

每个 API 端点对应一个工具函数，保持简单清晰。代理负责理解用户意图并调用合适的工具组合。

### 4. 错误处理策略

三层防护：
1. **输入验证**（工具层）- 使用 Pydantic 和自定义验证器
2. **API 错误处理**（客户端层）- 捕获并友好提示
3. **重试机制**（工具层）- 指数退避策略

### 5. 对话记忆管理

利用 Google ADK 内置的对话管理，支持多轮对话。用户可以逐步补充信息而无需重复。

---

## 🤝 贡献指南

欢迎贡献！请遵循以下步骤：

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

---

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

---

## 🙏 致谢

- [Google ADK](https://ai.google.dev/adk) - 强大的 AI 代理开发框架
- [Gemini API](https://ai.google.dev/gemini-api) - 先进的语言模型
- 物流 API 文档提供方

---

## 📞 联系方式

如有问题或建议，请通过以下方式联系：

- 提交 [Issue](../../issues)
- 发送邮件至: your.email@example.com

---

**⭐ 如果这个项目对您有帮助，请给个 Star！**


"""Pytest配置文件"""

import pytest
import sys
from pathlib import Path

# 添加src目录到Python路径
src_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_path))


@pytest.fixture(scope="session")
def test_customer_code():
    """测试客户编码"""
    return "KJHB"


@pytest.fixture(scope="session")
def test_api_token():
    """测试API Token"""
    return "test-token"


"""Streamlit Web界面"""

import streamlit as st
import os
from ..agent.logistics_agent import create_logistics_agent, chat_with_agent
from ..utils.logger import log


# 页面配置
st.set_page_config(
    page_title="物流 AI 代理系统",
    page_icon="🚚",
    layout="wide",
    initial_sidebar_state="expanded"
)


def init_session_state():
    """初始化会话状态"""
    if "agent_config" not in st.session_state:
        st.session_state.agent_config = None
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if "messages" not in st.session_state:
        st.session_state.messages = []


def initialize_agent():
    """初始化AI代理"""
    if st.session_state.agent_config is None:
        try:
            api_key = os.getenv("GOOGLE_API_KEY")
            if not api_key:
                st.error("❌ 请设置GOOGLE_API_KEY环境变量")
                return False
            
            with st.spinner("正在初始化AI代理..."):
                st.session_state.agent_config = create_logistics_agent(api_key=api_key)
            st.success("✅ AI代理初始化成功！")
            return True
        except Exception as e:
            st.error(f"❌ 初始化失败: {str(e)}")
            return False
    return True


def main():
    """主函数"""
    init_session_state()
    
    # 侧边栏
    with st.sidebar:
        st.title("🚚 物流 AI 代理")
        st.markdown("---")
        
        st.subheader("📋 功能特性")
        st.markdown("""
        - 📦 查询运单状态
        - 🆕 创建货运订单
        - 💰 运费试算
        - 📋 获取单据
        """)
        
        st.markdown("---")
        
        st.subheader("💡 使用示例")
        st.code("查询运单 EV2145664012CN", language="text")
        st.code("我要寄包裹到美国洛杉矶", language="text")
        st.code("5公斤货物到英国多少钱", language="text")
        
        st.markdown("---")
        
        if st.button("🗑️ 清除对话历史"):
            st.session_state.chat_history = []
            st.session_state.messages = []
            st.rerun()
        
        st.markdown("---")
        st.caption("基于 Google Gemini 2.0")
    
    # 主内容区
    st.title("💬 物流智能助手")
    
    # 初始化代理
    if not initialize_agent():
        st.stop()
    
    # 显示聊天历史
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # 用户输入
    if prompt := st.chat_input("请输入您的问题..."):
        # 显示用户消息
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # 获取AI响应
        with st.chat_message("assistant"):
            with st.spinner("正在思考..."):
                try:
                    result = chat_with_agent(
                        st.session_state.agent_config,
                        prompt,
                        st.session_state.chat_history
                    )
                    
                    # 更新历史
                    st.session_state.chat_history = result["history"]
                    response = result["response"]
                    
                    # 显示响应
                    st.markdown(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                    
                except Exception as e:
                    error_msg = f"❌ 处理请求时出错: {str(e)}"
                    st.error(error_msg)
                    log.error(f"Streamlit错误: {str(e)}")


if __name__ == "__main__":
    main()


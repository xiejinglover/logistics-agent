"""主入口文件"""

import sys
import argparse
from src.ui.cli import run_cli
from src.utils.logger import log, setup_logger
from dotenv import load_dotenv

load_dotenv()
def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="物流 AI 代理系统")
    parser.add_argument(
        "--mode",
        choices=["cli", "web"],
        default="cli",
        help="运行模式: cli (命令行) 或 web (Web界面)"
    )
    parser.add_argument(
        "--log-level",
        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
        default="INFO",
        help="日志级别"
    )
    
    args = parser.parse_args()
    
    # 配置日志
    setup_logger(level=args.log_level)
    
    log.info(f"启动物流 AI 代理系统 - 模式: {args.mode}")
    
    if args.mode == "cli":
        # 运行CLI
        run_cli()
    elif args.mode == "web":
        # 运行Streamlit Web界面
        import subprocess
        log.info("启动Streamlit Web界面...")
        subprocess.run([
            sys.executable, "-m", "streamlit", "run",
            "src/ui/streamlit_app.py",
            "--server.port", "8501"
        ])


if __name__ == "__main__":
    main()


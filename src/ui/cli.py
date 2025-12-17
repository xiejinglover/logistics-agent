"""命令行界面（CLI）"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.table import Table
from rich.prompt import Prompt
from rich import box
from ..agent.logistics_agent import create_logistics_agent, chat_with_agent
from ..utils.logger import log


console = Console()


def print_banner():
    """打印欢迎横幅"""
    banner_text = """
    # 🚚 物流 AI 代理系统
    
    ### 功能特性
    - 📦 查询运单状态和物流轨迹
    - 🆕 创建新的货运订单
    - 💰 运费试算和渠道查询
    - 📋 获取标签、面单等单据
    
    ### 使用提示
    - 输入 'quit' 或 'exit' 退出
    - 输入 'clear' 清除对话历史
    - 输入 'help' 查看帮助
    """
    console.print(Panel(Markdown(banner_text), box=box.DOUBLE, border_style="green"))


def print_help():
    """打印帮助信息"""
    help_table = Table(title="📖 帮助信息", box=box.ROUNDED)
    help_table.add_column("命令", style="cyan", width=20)
    help_table.add_column("说明", style="white")
    
    help_table.add_row("quit / exit", "退出程序")
    help_table.add_row("clear", "清除对话历史")
    help_table.add_row("help", "显示此帮助信息")
    help_table.add_row("", "")
    help_table.add_row("查询示例", "查询运单 EV2145664012CN 的状态")
    help_table.add_row("创建示例", "我要寄包裹到美国洛杉矶")
    help_table.add_row("运费示例", "5公斤货物寄到英国多少钱")
    
    console.print(help_table)


def display_tracking_result(data: dict):
    """显示物流轨迹"""
    if not data or data.get("code") != 0:
        console.print(f"[red]查询失败: {data.get('msg', '未知错误')}[/red]")
        return
    
    # 创建轨迹表格
    track_table = Table(
        title=f"📍 运单 {data.get('waybillnumber')} 的物流轨迹",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold magenta"
    )
    track_table.add_column("时间", style="cyan", width=20)
    track_table.add_column("地点", style="yellow", width=25)
    track_table.add_column("状态", style="green", width=15)
    
    for track in data.get("tracks", []):
        track_table.add_row(
            track.get("time", ""),
            track.get("location", ""),
            track.get("status", "")
        )
    
    console.print(track_table)


def run_cli():
    """运行CLI界面"""
    print_banner()
    
    try:
        # 初始化代理
        console.print("[yellow]正在初始化AI代理...[/yellow]")
        agent_config = create_logistics_agent()
        console.print("[green]✓ AI代理初始化成功！[/green]\n")
        
        # 对话历史
        chat_history = []
        
        while True:
            try:
                # 获取用户输入
                user_input = Prompt.ask("\n[bold cyan]您[/bold cyan]")
                
                if not user_input.strip():
                    continue
                
                # 处理特殊命令
                command = user_input.strip().lower()
                if command in ['quit', 'exit', 'q']:
                    console.print("[yellow]感谢使用！再见！👋[/yellow]")
                    break
                elif command == 'clear':
                    chat_history = []
                    console.print("[green]对话历史已清除[/green]")
                    continue
                elif command == 'help':
                    print_help()
                    continue
                
                # 发送给AI代理
                console.print("[yellow]正在处理...[/yellow]")
                result = chat_with_agent(agent_config, user_input, chat_history)
                
                # 更新历史
                chat_history = result["history"]
                
                # 显示响应
                console.print(f"\n[bold green]AI助手[/bold green]: {result['response']}")
                
            except KeyboardInterrupt:
                console.print("\n[yellow]操作已取消[/yellow]")
                continue
            except Exception as e:
                console.print(f"[red]错误: {str(e)}[/red]")
                log.error(f"CLI错误: {str(e)}")
                continue
    
    except Exception as e:
        console.print(f"[red]初始化失败: {str(e)}[/red]")
        console.print("[yellow]请确保已设置GOOGLE_API_KEY环境变量[/yellow]")
        sys.exit(1)


if __name__ == "__main__":
    run_cli()


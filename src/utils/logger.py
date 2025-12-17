"""日志系统配置"""

import sys
from pathlib import Path
from loguru import logger


def setup_logger(
    level: str = "INFO",
    log_file: str = "logs/logistics_agent.log",
    rotation: str = "10 MB",
    retention: str = "7 days",
    enable_file: bool = True,
):
    """
    配置 loguru 日志系统
    
    Args:
        level: 日志级别 (DEBUG, INFO, WARNING, ERROR)
        log_file: 日志文件路径
        rotation: 日志轮转大小
        retention: 日志保留时间
        enable_file: 是否启用文件日志
    """
    # 移除默认处理器
    logger.remove()
    
    # 添加控制台处理器（彩色输出）
    logger.add(
        sys.stdout,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>",
        level=level,
        colorize=True,
    )
    
    # 添加文件处理器
    if enable_file:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        
        logger.add(
            log_file,
            format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
            level=level,
            rotation=rotation,
            retention=retention,
            compression="zip",
            encoding="utf-8",
        )
    
    logger.info(f"日志系统初始化完成 - 级别: {level}")
    return logger


# 全局 logger 实例
log = setup_logger()


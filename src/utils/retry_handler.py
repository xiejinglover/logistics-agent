"""重试机制处理"""

import time
import functools
from typing import Callable, Type, Tuple
from .logger import log


def retry_with_backoff(
    max_retries: int = 3,
    initial_delay: float = 1.0,
    backoff_factor: float = 2.0,
    exceptions: Tuple[Type[Exception], ...] = (Exception,)
):
    """
    指数退避重试装饰器
    
    Args:
        max_retries: 最大重试次数
        initial_delay: 初始延迟时间（秒）
        backoff_factor: 退避因子
        exceptions: 需要重试的异常类型
    
    Example:
        @retry_with_backoff(max_retries=3, initial_delay=1.0)
        def api_call():
            # 可能失败的 API 调用
            pass
    """
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            delay = initial_delay
            last_exception = None
            
            for attempt in range(max_retries + 1):
                try:
                    result = func(*args, **kwargs)
                    if attempt > 0:
                        log.info(f"{func.__name__} 在第 {attempt + 1} 次尝试后成功")
                    return result
                    
                except exceptions as e:
                    last_exception = e
                    
                    if attempt < max_retries:
                        log.warning(
                            f"{func.__name__} 失败 (尝试 {attempt + 1}/{max_retries + 1}): {str(e)}"
                        )
                        log.info(f"等待 {delay:.1f} 秒后重试...")
                        time.sleep(delay)
                        delay *= backoff_factor
                    else:
                        log.error(
                            f"{func.__name__} 在 {max_retries + 1} 次尝试后仍然失败: {str(e)}"
                        )
            
            # 所有重试都失败，抛出最后一个异常
            raise last_exception
        
        return wrapper
    return decorator


class RetryHandler:
    """重试处理器类"""
    
    def __init__(self, max_retries: int = 3, initial_delay: float = 1.0):
        self.max_retries = max_retries
        self.initial_delay = initial_delay
        self.backoff_factor = 2.0
    
    def execute(self, func: Callable, *args, **kwargs):
        """
        执行带重试的函数调用
        
        Args:
            func: 要执行的函数
            *args, **kwargs: 函数参数
        
        Returns:
            函数执行结果
        """
        delay = self.initial_delay
        last_exception = None
        
        for attempt in range(self.max_retries + 1):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                last_exception = e
                
                if attempt < self.max_retries:
                    log.warning(f"执行失败 (尝试 {attempt + 1}/{self.max_retries + 1}): {str(e)}")
                    time.sleep(delay)
                    delay *= self.backoff_factor
                else:
                    log.error(f"所有重试均失败: {str(e)}")
        
        raise last_exception
    
    def is_retryable_error(self, error: Exception) -> bool:
        """判断错误是否可重试"""
        # 网络相关错误通常可重试
        retryable_keywords = ['timeout', 'connection', 'network', 'temporary']
        error_str = str(error).lower()
        return any(keyword in error_str for keyword in retryable_keywords)


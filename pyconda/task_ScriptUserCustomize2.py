import os
import time
import threading
import signal
from collections import defaultdict
from typing import Tuple, Dict, Any, Optional, Callable
from CPS import CPSClient, RbtFSM
import traceback
from task_logger import logger

# 全局常量
SUCCESS = 0


class ConnectionManager:
    """机器人连接管理器（单例模式，封装HRIF接口）"""
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._init_connection()
            return cls._instance

    def _init_connection(self):
        self.cps = CPSClient()  # cps即cc_client，封装HRIF接口
        self._connected = False
        self._connection_lock = threading.RLock()
        self.server_ip = None
        self.server_port = None

    def connect(self, server_ip: str, server_port: int, max_retries: int = 3) -> bool:
        with self._connection_lock:
            if self._connected:
                return True

            self.server_ip = server_ip
            self.server_port = server_port

            for retry in range(max_retries, 0, -1):
                ret = self.cps.HRIF_Connect(0, server_ip, server_port)  # HRIF连接接口
                if ret == SUCCESS:
                    self._connected = True
                    logger.info(f"HRIF连接成功 {server_ip}:{server_port}")
                    return True
                logger.warning(f"HRIF连接失败({ret})，剩余尝试: {retry - 1}")
                time.sleep(1)
            raise ConnectionError(f"HRIF连接失败，最后错误码: {ret}")

    def disconnect(self):
        with self._connection_lock:
            if self._connected:
                self.cps.HRIF_DisConnect(0)  # HRIF断开接口
                self._connected = False
                logger.info("HRIF连接已断开")

    def is_connected(self) -> bool:
        return self._connected


def main():
    """主函数"""
    conn_manager = None
    running = True
    
    # 信号处理函数
    def signal_handler(signum, frame):
        nonlocal running
        logger.info(f"收到信号 {signum}，准备退出")
        running = False
    
    # 注册信号处理
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    try:
        # 初始化连接管理器
        conn_manager = ConnectionManager()
        conn_manager.connect("127.0.0.1", 10003)  # 连接到机器人
        cps = conn_manager.cps

        logger.info("进入主循环")
        while running:
            try:
                # 读取CI状态
                ci_result = []  # 创建空列表存储结果
                ret_code = cps.HRIF_ReadBoxCI(0, 0, ci_result)  # 第三个参数传递列表
                if ret_code == 0 and ci_result:  # 检查返回码和结果列表
                    ci_status = int(ci_result[0])  # 从列表中获取实际状态值
                    logger.debug(f"CI状态: {ci_status}")
                    if ci_status == 1:
                        logger.info("CI状态为1")
                        cps.HRIF_XToStandby(0, 0)
                        logger.info("机器人进入就绪状态")
                else:
                    logger.error(f"读取CI状态失败，返回码: {ret_code}, 结果: {ci_result}")
                
                # 降低CPU占用率，使用更合理的睡眠时间
                time.sleep(1)
                
            except Exception as e:
                logger.error(f"主循环异常: {str(e)}", exc_info=True)
                time.sleep(1)  # 避免异常后快速重试消耗资源

    except KeyboardInterrupt:
        logger.info("收到中断信号，准备退出")
    except Exception as e:
        logger.error(f"主程序启动失败: {str(e)}", exc_info=True)
        traceback.print_exc()
        return 1
    finally:
        # 确保断开连接
        if conn_manager:
            try:
                conn_manager.disconnect()
            except Exception as e:
                logger.error(f"断开连接失败: {str(e)}")
    
    logger.info("程序正常退出")
    return 0


if __name__ == '__main__':
    time.sleep(1)  # 启动延迟，避免初始化冲突
    try:
        exit_code = main()
        os._exit(exit_code)
    except Exception as e:
        logger.error(f"启动失败: {str(e)}")
        traceback.print_exc()
        os._exit(1)
# coding=utf-8
import os
import time
import threading
from typing import Tuple, List, Optional
from CPS import CPSClient
import traceback
from task_logger import logger

# 全局常量
SUCCESS = 0
POSITION_CHANGE_THRESHOLD = 0.1
MAX_RETRY_COUNT = 50
SAFE_POINT_RETRY = 5  # 安全点单次读取最大重试次数
ERROR_CODE_WAIT_5S = 20018  # 需要等待5秒重试的错误码


class ConnectionManager:
    """连接管理器，单例模式确保HRIF连接唯一"""
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._init_connection()
            return cls._instance

    def _init_connection(self):
        self.cps = CPSClient()
        self._connected = False
        self._connection_lock = threading.RLock()
        self.server_ip = None
        self.server_port = None
        self.lock = threading.Lock()

    def connect(self, server_ip: str, server_port: int, max_retries: int = 3) -> bool:
        with self._connection_lock:
            if self._connected:
                return True

            self.server_ip = server_ip
            self.server_port = server_port

            for retry in range(max_retries, 0, -1):
                ret = self.cps.HRIF_Connect(0, server_ip, server_port)
                if ret == SUCCESS:
                    self._connected = True
                    logger.info(f"HRIF连接成功 {server_ip}:{server_port}")
                    return True
                if ret == ERROR_CODE_WAIT_5S:
                    logger.warning(f"HRIF连接失败(错误码: {ret})，需等待5秒，剩余尝试: {retry - 1}")
                    time.sleep(5)
                else:
                    logger.warning(f"HRIF连接失败(错误码: {ret})，剩余尝试: {retry - 1}")
                    time.sleep(1)
            raise ConnectionError(f"HRIF连接失败，最后错误码: {ret}")

    def disconnect(self):
        with self._connection_lock:
            if self._connected:
                self.cps.HRIF_DisConnect(0)
                self._connected = False
                logger.info("HRIF连接已断开")

    def is_connected(self) -> bool:
        return self._connected

    def get_hrif_client(self) -> CPSClient:
        return self.cps

    def CurFSM(self) -> int:
        for retry in range(MAX_RETRY_COUNT, 0, -1):
            curFSM = []
            try:
                ret = self.get_hrif_client().HRIF_ReadCurFSM(0, 0, curFSM)
                if ret == SUCCESS and len(curFSM) >= 1:
                    fsm_state = int(curFSM[0])
                    logger.debug(f"读取机器人状态: {fsm_state}")
                    return fsm_state
                if ret == ERROR_CODE_WAIT_5S:
                    logger.warning(f"读取机器人状态失败（错误码: {ret}），需等待5秒，重试剩余: {retry - 1}")
                    time.sleep(5)
                else:
                    logger.warning(f"读取机器人状态失败（错误码: {ret}），重试剩余: {retry - 1}")
                    time.sleep(0.5)
            except Exception as e:
                logger.error(f"读取机器人状态异常（重试剩余: {retry - 1}）: {str(e)}", exc_info=True)
                time.sleep(0.5)

        raise Exception("读取机器人状态失败（已达最大重试次数）")

    def read_base_pose(self) -> Optional[Tuple[float, float, float, float, float, float]]:
        if not self.is_connected():
            if not self.connect(self.server_ip, self.server_port):
                logger.error("HRIF连接失败，无法读取基坐标系位姿")
                return None

        for attempt in range(3):
            raw_data = []
            with self.lock:
                ret = self.get_hrif_client().HRIF_ReadActPos(0, 0, raw_data)

            if ret == SUCCESS and len(raw_data) >= 24:
                try:
                    pose_raw = raw_data[6:12]
                    tcp_params = raw_data[12:18]
                    ucs_params = raw_data[18:24]

                    result = []
                    ret_conv = self.get_hrif_client().HRIF_UcsTcp2Base(
                        boxID=0,
                        UcsTcp=pose_raw,
                        TCP=tcp_params,
                        UCS=ucs_params,
                        result=result
                    )

                    if ret_conv != SUCCESS:
                        if ret_conv == ERROR_CODE_WAIT_5S:
                            logger.error(f"UcsTcp2Base转换失败（错误码: {ret_conv}），需等待5秒，尝试次数: {attempt + 1}")
                            time.sleep(5)
                        else:
                            logger.error(f"UcsTcp2Base转换失败（错误码: {ret_conv}），尝试次数: {attempt + 1}")
                            time.sleep(0.01)
                        continue
                    if not result or len(result) < 6:
                        raise ValueError(f"转换结果不完整（长度: {len(result)}）")

                    base_pose = tuple(map(float, result))
                    logger.debug(f"读取基坐标系位姿成功: {base_pose}")
                    return base_pose
                except (ValueError, TypeError) as e:
                    logger.error(f"位姿转换异常（尝试次数: {attempt + 1}）: {str(e)}")
                    time.sleep(0.01)
            else:
                if ret == ERROR_CODE_WAIT_5S:
                    logger.error(f"读取原始位姿失败（错误码: {ret}），需等待5秒，尝试次数: {attempt + 1}")
                    time.sleep(5)
                else:
                    logger.error(f"读取原始位姿失败（错误码: {ret}），尝试次数: {attempt + 1}")
                    time.sleep(0.01)

        logger.error(f"基坐标系位姿读取失败（已达最大尝试次数）")
        return None


def main():
    """主程序入口"""
    logger.info("=== 机器人安全位置实时监控系统启动 ===")

    # 配置参数（新增安全点更新间隔）
    CONFIG = {
        "server_ip": "127.0.0.1",
        "server_port": 10003,
        "safe_config": {
            "point_name": "Point_safe",
            "modbus_device": "Modbus_1",
            "modbus_register": "M_1_1",
            "safe_value": 1,
            "unsafe_value": 0,
            "tolerance": 1.0,  # 位置允许误差范围
            "position_change_threshold": 0.1,
            "min_check_interval": 0.1,  # 主循环检测间隔（读取当前位置频率）
            "safe_point_update_interval": 3  # 安全点更新间隔（秒），默认3s
        }
    }

    # 获取连接管理器实例
    conn_manager = ConnectionManager()
    safe_pos = None  # 缓存安全点位置
    last_safe_update_time = 0  # 上次更新安全点的时间戳

    try:
        # 1. 建立HRIF连接
        conn_manager.connect(CONFIG["server_ip"], CONFIG["server_port"])

        # 2. 初始化读取安全点（首次启动必须成功）
        safe_config = CONFIG["safe_config"]
        logger.info(f"首次读取安全点: {safe_config['point_name']}")
        
        # 初始化安全点（带重试）
        for retry in range(SAFE_POINT_RETRY, 0, -1):
            safe_pos_data = []
            ret = conn_manager.get_hrif_client().HRIF_ReadPointByName(
                0, 0, safe_config["point_name"], safe_pos_data
            )
            if ret == SUCCESS and len(safe_pos_data) >= 6:
                safe_pos = [float(p) for p in safe_pos_data[:6]]
                last_safe_update_time = time.time()  # 记录首次更新时间
                logger.info(f"安全点初始化成功: {safe_pos}，更新间隔: {safe_config['safe_point_update_interval']}秒")
                break
            if ret == ERROR_CODE_WAIT_5S:
                logger.warning(
                    f"安全点初始化失败（错误码: {ret}），需等待5秒，剩余重试: {retry - 1}，点名称: {safe_config['point_name']}"
                )
                time.sleep(5)
            else:
                logger.warning(
                    f"安全点初始化失败（错误码: {ret}），剩余重试: {retry - 1}，点名称: {safe_config['point_name']}"
                )
                time.sleep(0.5)

        if safe_pos is None:
            raise RuntimeError(f"安全点 {safe_config['point_name']} 初始化失败，无法启动监控")

        # 3. 启动主监控循环（安全点定期更新 + 当前位置实时读取）
        logger.info("=== 实时监控已启动，安全点将定期更新 ===")
        check_interval = safe_config["min_check_interval"]
        update_interval = safe_config["safe_point_update_interval"]

        while True:
            # 3.1 检查是否需要更新安全点（达到更新间隔）
            current_time = time.time()
            if current_time - last_safe_update_time >= update_interval:
                logger.info(f"达到安全点更新间隔（{update_interval}秒），开始更新...")
                # 安全点更新（带重试）
                new_safe_pos = None
                for retry in range(SAFE_POINT_RETRY, 0, -1):
                    safe_pos_data = []
                    ret = conn_manager.get_hrif_client().HRIF_ReadPointByName(
                        0, 0, safe_config["point_name"], safe_pos_data
                    )
                    if ret == SUCCESS and len(safe_pos_data) >= 6:
                        new_safe_pos = [float(p) for p in safe_pos_data[:6]]
                        logger.info(f"安全点更新成功: 旧值={safe_pos} → 新值={new_safe_pos}")
                        break
                    if ret == ERROR_CODE_WAIT_5S:
                        logger.warning(
                            f"安全点更新失败（错误码: {ret}），需等待5秒，剩余重试: {retry - 1}"
                        )
                        time.sleep(5)
                    else:
                        logger.warning(
                            f"安全点更新失败（错误码: {ret}），剩余重试: {retry - 1}"
                        )
                        time.sleep(0.5)
                # 若更新成功则替换旧值，失败则沿用旧值
                if new_safe_pos is not None:
                    safe_pos = new_safe_pos
                    last_safe_update_time = current_time  # 更新时间戳
                else:
                    logger.warning(f"安全点更新失败，继续使用旧值: {safe_pos}")

            # 3.2 读取当前位置（每次循环都执行）
            act_pos_data = []
            ret = conn_manager.get_hrif_client().HRIF_ReadActPos(0, 0, act_pos_data)
            if ret != SUCCESS or len(act_pos_data) < 6:
                if ret == ERROR_CODE_WAIT_5S:
                    logger.error(f"读取当前位置失败（错误码: {ret}），需等待5秒后重试")
                    time.sleep(5)
                else:
                    logger.error(f"读取当前位置失败（错误码: {ret}），跳过本次检测")
                    time.sleep(check_interval)
                continue
            act_pos = [float(p) for p in act_pos_data[:6]]

            # 3.3 位置对比与Modbus控制
            position_diff = [abs(act - safe) for act, safe in zip(act_pos, safe_pos)]
            all_in_range = all(diff <= safe_config["tolerance"] for diff in position_diff)

            modbus_value = safe_config["safe_value"] if all_in_range else safe_config["unsafe_value"]
            ret_modbus = conn_manager.get_hrif_client().HRIF_setModbus(
                0, 0, safe_config["modbus_device"], safe_config["modbus_register"], modbus_value
            )
            if ret_modbus != SUCCESS:
                if ret_modbus == ERROR_CODE_WAIT_5S:
                    logger.error(f"设置Modbus寄存器失败（错误码: {ret_modbus}），需等待5秒")
                    time.sleep(5)
                else:
                    logger.error(f"设置Modbus寄存器失败（错误码: {ret_modbus}）")

            logger.debug(
                f"当前位置: {act_pos}, 安全位置: {safe_pos}, "
                f"位置差: {position_diff}, 状态: {'安全' if all_in_range else '不安全'}"
            )
            time.sleep(check_interval)

    except KeyboardInterrupt:
        logger.info("=== 收到终止信号，系统退出 ===")
    except ValueError as e:
        logger.critical(f"配置参数错误: {str(e)}")
    except ConnectionError as e:
        logger.critical(f"HRIF连接失败: {str(e)}")
    except RuntimeError as e:
        logger.critical(f"初始化失败: {str(e)}")
    except Exception as e:
        logger.critical(f"系统运行异常: {str(e)}", exc_info=True)
    finally:
        try:
            conn_manager.disconnect()
        except Exception as e:
            logger.error(f"断开连接失败: {str(e)}")
        logger.info("=== 实时监控系统已关闭 ===")


if __name__ == '__main__':
    time.sleep(1)
    try:
        main()
    except Exception as e:
        logger.error(f"主程序启动失败: {str(e)}", exc_info=True)
        traceback.print_exc()
        os._exit(1)

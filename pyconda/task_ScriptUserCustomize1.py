# coding=utf-8
"""
功能：整合立方体干涉区和单轴阈值区的监控，基于HRIF接口的Modbus信号输出
"""

import os
import time
import threading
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

    def get_hrif_client(self) -> CPSClient:
        """获取HRIF客户端（即cc_client）"""
        return self.cps


class ModbusController:
    """Modbus信号控制器（基于HRIF接口）"""

    def __init__(self, connection_manager: ConnectionManager):
        self.hrif = connection_manager.get_hrif_client()  # 使用HRIF接口
        self.devices = {}
        self.enabled = True
        self.lock = threading.Lock()
        self.heartbeat_value = 0  # 心跳信号值
        self.heartbeat_addr = 'M_1_1'  # 心跳信号地址
        self.heartbeat_interval = 1.0  # 心跳间隔(秒)

    def enable(self, config: Dict[str, Dict[str, Dict[str, Any]]]) -> None:
        with self.lock:
            self.devices = config
            self.enabled = True
            logger.info(f"Modbus已启用，设备: {list(config.keys())}")

    def write(self, device: str, var: str, value: int) -> bool:
        if not self.enabled:
            logger.warning("Modbus功能未启用!")
            return False

        try:
            with self.lock:
                if device not in self.devices:
                    raise KeyError(f"未知设备: {device}")

                val = int(value)
                if var in self.devices[device].get('coils', {}):
                    addr = self.devices[device]['coils'][var]
                    ret = self.hrif.HRIF_setModbus(0, 0, device, f"{addr}", val)  # HRIF写Modbus
                elif var in self.devices[device].get('registers', {}):
                    addr = self.devices[device]['registers'][var]
                    ret = self.hrif.HRIF_setModbus(0, 0, device, f"{addr}", val)  # HRIF写Modbus
                else:
                    raise KeyError(f"设备[{device}]中未找到变量: {var}")

                if ret != SUCCESS:
                    logger.error(f"Modbus写入失败 {device}.{addr}.{val} 错误码:{ret}")
                    return False

                logger.debug(f"Modbus写入成功 {device}.{addr}={val}")
                return True
        except Exception as e:
            logger.error(f"Modbus操作异常: {str(e)}")
            return False

    def send_heartbeat(self, device: str) -> bool:
        """发送心跳信号（基于HRIF）"""
        time.sleep(0.1)
        if not self.enabled:
            return False

        try:
            with self.lock:
                self.heartbeat_value = 1 - self.heartbeat_value  # 切换0/1状态
                ret = self.hrif.HRIF_setModbus(0, 0, device, self.heartbeat_addr, self.heartbeat_value)
                if ret != SUCCESS:
                    logger.error(f"心跳信号发送失败 {device}.{self.heartbeat_addr} 错误码:{ret}")
                    return False
                logger.debug(f"心跳信号发送成功 {device}.{self.heartbeat_addr}={self.heartbeat_value}")
                return True
        except Exception as e:
            logger.error(f"心跳信号发送异常: {str(e)}")
            return False


def CurFSM(connection_manager: ConnectionManager) -> int:
    """读取当前机器人状态（基于HRIF）"""
    curFSM = []
    ret = connection_manager.get_hrif_client().HRIF_ReadCurFSM(0, 0, curFSM)
    if ret != SUCCESS:
        logger.error(f"状态机读取异常 错误码:{ret}")
        raise Exception(f"状态读取失败，错误码: {ret}")
    return int(curFSM[0])


class InterferenceChecker(threading.Thread):
    """干涉区检测线程（支持立方体区域和单轴阈值区域）"""

    def __init__(self, server_ip: str, server_port: int,
                 zones_config: Dict[str, Dict], check_interval: float = 0.05):
        super().__init__()
        self.server_ip = server_ip
        self.server_port = server_port
        self.check_interval = check_interval
        self._stop_event = threading.Event()
        self.conn = ConnectionManager()
        self.modbus = ModbusController(self.conn)
        self.lock = threading.RLock()

        # 初始化区域配置（支持两种类型：cube/axis）
        self.zones = self._parse_zones_config(zones_config)
        self.zone_status = defaultdict(bool)
        self.last_base_pose = None  # 缓存基坐标系位姿，避免重复判断
        self.last_heartbeat_time = time.time()

    def _parse_zones_config(self, zones_config: Dict[str, Dict]) -> Dict[str, Dict]:
        """解析区域配置，支持立方体和单轴阈值两种类型"""
        parsed_zones = {}
        for name, config in zones_config.items():
            try:
                zone_type = config['type']
                if zone_type == 'cube':
                    # 立方体区域：基于min/max XYZ判断
                    corner1 = config['corner1']
                    corner2 = config['corner2']
                    parsed_zones[name] = {
                        'type': 'cube',
                        'modbus_dev': config['modbus_dev'],
                        'modbus_var': config['modbus_var'],
                        'modbus_val': config['modbus_val'],
                        'min_x': min(corner1[0], corner2[0]),
                        'max_x': max(corner1[0], corner2[0]),
                        'min_y': min(corner1[1], corner2[1]),
                        'max_y': max(corner1[1], corner2[1]),
                        'min_z': min(corner1[2], corner2[2]),
                        'max_z': max(corner1[2], corner2[2])
                    }
                    logger.info(f"加载立方体区域 '{name}': "
                                f"X[{parsed_zones[name]['min_x']}~{parsed_zones[name]['max_x']}] "
                                f"Y[{parsed_zones[name]['min_y']}~{parsed_zones[name]['max_y']}] "
                                f"Z[{parsed_zones[name]['min_z']}~{parsed_zones[name]['max_z']}]")
                elif zone_type == 'axis':
                    # 单轴阈值区域：基于单一轴（如Y）的条件判断
                    parsed_zones[name] = {
                        'type': 'axis',
                        'modbus_dev': config['modbus_dev'],
                        'modbus_var': config['modbus_var'],
                        'modbus_val': config['modbus_val'],
                        'axis': config['axis'],  # 轴名称：'X'/'Y'/'Z'
                        'condition': config['condition']  # 条件函数：如lambda y: y < 200
                    }
                    logger.info(f"加载单轴区域 '{name}': {config['axis']}满足{config['condition'].__doc__}")
                else:
                    logger.error(f"未知区域类型 '{zone_type}'，跳过区域 '{name}'")
            except Exception as e:
                logger.error(f"区域配置错误 '{name}': {str(e)}")
                continue
        return parsed_zones

    def _read_base_pose(self) -> Optional[Tuple[float, float, float, float, float, float]]:
        """读取并转换为基坐标系下位姿"""
        if not self.conn.is_connected():
            if not self.conn.connect(self.server_ip, self.server_port):
                return None

        for attempt in range(3):
            raw_data = []
            with self.lock:
                # 读取原始位姿数据
                ret = self.conn.get_hrif_client().HRIF_ReadActPos(0, 0, raw_data)

            if ret == SUCCESS and len(raw_data) >= 24:
                try:
                    # 提取原始位姿片段
                    pose_raw = raw_data[6:12]  # 用户坐标系下位姿
                    tcp_params = raw_data[12:18]  # 工具坐标参数
                    ucs_params = raw_data[18:24]  # 用户坐标参数

                    # -------- 关键修改：补充 boxID 和 result 参数 --------
                    result = []  # 用于接收转换结果的列表
                    ret_conv = self.conn.get_hrif_client().HRIF_UcsTcp2Base(
                        boxID=0,  # 坐标系编号（0通常为基坐标系，需确认）
                        UcsTcp=pose_raw,
                        TCP=tcp_params,
                        UCS=ucs_params,
                        result=result  # 传入空列表接收转换结果
                    )
                    # 校验转换结果
                    if ret_conv != SUCCESS:
                        logger.error(f"UcsTcp2Base转换失败，错误码: {ret_conv}")
                        return None
                    if not result or len(result) < 6:
                        raise ValueError("基坐标系位姿转换结果不完整")

                    # 转换为浮点数元组并返回
                    return tuple(map(float, result))
                except (ValueError, TypeError) as e:
                    logger.error(f"位姿转换失败: {str(e)} | 原始数据: {raw_data}")
                    return None

            time.sleep(0.01)

        logger.error(f"位姿读取失败，错误码: {ret}")
        return None

    def _check_zone(self, base_pose: Tuple[float, float, float, float, float, float],
                    zone: Dict[str, Any]) -> bool:
        """根据区域类型检测是否在干涉区内"""
        X, Y, Z, RX, RY, RZ = base_pose
        if zone['type'] == 'cube':
            # 立方体区域判断：XYZ均在范围内
            return (zone['min_x'] <= X <= zone['max_x']) and \
                (zone['min_y'] <= Y <= zone['max_y']) and \
                (zone['min_z'] <= Z <= zone['max_z'])
        elif zone['type'] == 'axis':
            # 单轴阈值判断：调用配置的条件函数
            axis_value = locals()[zone['axis']]  # 获取对应轴的值（如Y）
            return zone['condition'](axis_value)
        return False

    def run(self):
        """主检测逻辑"""
        logger.info("启动干涉区检测线程")
        try:
            last_report_time = time.time()

            while not self._stop_event.is_set():
                cycle_start = time.time()

                # 读取基坐标系位姿
                current_base_pose = self._read_base_pose()
                if not current_base_pose:
                    time.sleep(self.check_interval)
                    continue

                # 只在位姿变化时检测（减少冗余计算）
                if current_base_pose != self.last_base_pose:
                    self.last_base_pose = current_base_pose
                    X, Y, Z = current_base_pose[:3]  # 仅提取XYZ用于日志

                    for zone_name, zone in self.zones.items():
                        in_zone = self._check_zone(current_base_pose, zone)
                        if in_zone != self.zone_status[zone_name]:
                            self.zone_status[zone_name] = in_zone

                            # 触发Modbus信号（进入时输出设定值，离开时输出0）
                            output = zone['modbus_val'] if in_zone else 0
                            if self.modbus.write(zone['modbus_dev'], zone['modbus_var'], output):
                                status = "!!进入干涉区!!" if in_zone else "离开干涉区"
                                # 获取Modbus实际地址用于日志
                                if zone['modbus_var'] in self.modbus.devices[zone['modbus_dev']]['registers']:
                                    modbus_addr = self.modbus.devices[zone['modbus_dev']]['registers'][
                                        zone['modbus_var']]
                                else:
                                    modbus_addr = self.modbus.devices[zone['modbus_dev']]['coils'][zone['modbus_var']]
                                logger.warning(
                                    f"{status} {zone_name} [Modbus:{zone['modbus_dev']}.{modbus_addr}={output}]")

                # 定期状态报告（每5秒）
                if time.time() - last_report_time >= 5.0:
                    last_report_time = time.time()
                    status = " | ".join(f"{n}:{'触发' if s else '未触发'}" for n, s in self.zone_status.items())
                    logger.info(f"实时状态: {status}")

                # 发送心跳信号（每1秒）
                if time.time() - self.last_heartbeat_time >= self.modbus.heartbeat_interval:
                    self.last_heartbeat_time = time.time()
                    if len(self.zones) > 0:
                        first_zone = next(iter(self.zones.values()))
                        self.modbus.send_heartbeat(first_zone['modbus_dev'])

                # 控制检测频率（确保稳定的循环间隔）
                elapsed = time.time() - cycle_start
                if elapsed < self.check_interval:
                    time.sleep(self.check_interval - elapsed)

        except Exception as e:
            logger.critical(f"检测线程异常: {e}", exc_info=True)
        finally:
            logger.info("检测线程已停止")

    def stop(self):
        self._stop_event.set()


def main():
    """主程序入口"""
    logger.info("=== 机器人安全监控系统启动 ===")

    # 系统配置（整合立方体区域和单轴阈值区域）
    CONFIG = {
        'server_ip': '127.0.0.1',
        'server_port': 10003,
        'interference_zones': {
            # 1. 立方体区域（原有逻辑）
            '危险区1': {
                'type': 'cube',
                'modbus_dev': 'Modbus_1',
                'modbus_var': 'registers2',
                'modbus_val': 1,
                'corner1': (300, 500, 1500),
                'corner2': (-1000, -200, 50)
            },
            '防护区': {
                'type': 'cube',
                'modbus_dev': 'Modbus_1',
                'modbus_var': 'registers2',
                'modbus_val': 2,
                'corner1': (-50, -200, 0),
                'corner2': (50, -100, 400)
            },
            # 2. 单轴阈值区域（新增逻辑：基于Y坐标）
            'Y<200区': {
                'type': 'axis',
                'modbus_dev': 'Modbus_1',
                'modbus_var': 'reg111',  # 对应M_1_111
                'modbus_val': 1,
                'axis': 'Y',
                'condition': lambda y: y < 200,  # 条件：Y<200
            },
            'Y<200关联区': {
                'type': 'axis',
                'modbus_dev': 'Modbus_1',
                'modbus_var': 'reg108',  # 对应M_1_108
                'modbus_val': 1,
                'axis': 'Y',
                'condition': lambda y: y < 200,  # 与Y<200区同条件
            },
            'Y>100区': {
                'type': 'axis',
                'modbus_dev': 'Modbus_1',
                'modbus_var': 'reg107',  # 对应M_1_107
                'modbus_val': 1,
                'axis': 'Y',
                'condition': lambda y: y > 100,  # 条件：Y>100
            },
            'Y>100关联区': {
                'type': 'axis',
                'modbus_dev': 'Modbus_1',
                'modbus_var': 'reg112',  # 对应M_1_112
                'modbus_val': 1,
                'axis': 'Y',
                'condition': lambda y: y > 100,  # 与Y>100区同条件
            }
        },
        'modbus_config': {
            'Modbus_1': {
                'coils': {'coil1': 0x01},
                'registers': {
                    'registers2': 'M_1_2',
                    'reg111': 'M_1_111',  # 新增：Y<200对应信号
                    'reg108': 'M_1_108',  # 新增：Y<200关联信号
                    'reg107': 'M_1_107',  # 新增：Y>100对应信号
                    'reg112': 'M_1_112'  # 新增：Y>100关联信号
                }
            }
        }
    }

    # 初始化连接管理器（单例）
    connection = ConnectionManager()
    checker = None

    try:
        # 建立HRIF连接
        if not connection.connect(CONFIG['server_ip'], CONFIG['server_port']):
            raise ConnectionError("HRIF连接失败")

        # 等待机器人就绪（进入可操作状态）
        logger.info("等待机器人进入可操作状态...")
        while CurFSM(connection) != RbtFSM.enCPSState_Disable:
            time.sleep(1)
        logger.info("机器人已就绪")

        # 启动检测线程
        checker = InterferenceChecker(
            CONFIG['server_ip'],
            CONFIG['server_port'],
            CONFIG['interference_zones'],
            0.05  # 50ms检测间隔
        )

        # 启用Modbus控制器（加载配置）
        checker.modbus.enable(CONFIG['modbus_config'])
        checker.start()

        # 主循环（等待检测线程运行）
        while checker.is_alive():
            time.sleep(1)

    except KeyboardInterrupt:
        logger.info("收到终止信号，正在退出...")
    except Exception as e:
        logger.critical(f"系统错误: {e}", exc_info=True)
    finally:
        # 优雅关闭资源
        if checker:
            checker.stop()
            checker.join()
        connection.disconnect()
        logger.info("=== 系统已关闭 ===")


if __name__ == '__main__':
    time.sleep(1)  # 启动延迟，避免初始化冲突
    try:
        main()
    except Exception as e:
        logger.error(f"启动失败: {str(e)}")
        traceback.print_exc()
        os._exit(1)
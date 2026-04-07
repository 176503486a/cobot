import sys
import time
import socket
import logging
import os
import re
import io
import stat
import datetime
import paramiko
from typing import Optional, List, Dict
import openpyxl  # 用于Excel读写，需提前安装

from PySide6.QtCore import (
    QCoreApplication, Qt, QThread, Signal, QTimer, QMutex, QWaitCondition,QMetaObject,
    QObject, QTranslator,QThreadPool,QRunnable,Slot,Q_ARG, QEventLoop

)
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QComboBox, QTableWidget, QTabWidget,
    QTableWidgetItem, QMessageBox, QGroupBox, QCheckBox,
    QGridLayout, QRadioButton, QSplitter, QFileDialog,QDialog,QStyle,
    QButtonGroup, QProgressBar, QStatusBar, QFrame, QHeaderView,QTextEdit,
    QProgressDialog, QMenu, QAbstractItemView
)
from PySide6.QtGui import (
    QAction, QFont, QBrush, QColor, QTextCursor, QPainter, QLinearGradient,
    QDoubleValidator,QIcon
)

# 配置日志系统
log_dir = os.path.join(os.path.dirname(__file__), 'logs')
os.makedirs(log_dir, exist_ok=True)
log_file = os.path.join(log_dir, f'cobot_tool_{time.strftime("%Y%m%d_%H%M%S")}.log')

# 创建全局日志处理器列表
log_handlers = [
    logging.FileHandler(log_file, encoding='utf-8'),
    logging.StreamHandler()
]

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(module)s - %(funcName)s - %(message)s',
    handlers=log_handlers
)

logger = logging.getLogger(__name__)

# 自定义日志处理器，用于将日志转发到连接设置页面
class ConnectionSettingsLogHandler(logging.Handler):
    """将日志转发到连接设置页面"""
    def __init__(self):
        super().__init__()
        self.connection_settings_page = None
    
    def set_connection_settings_page(self, page):
        """设置连接设置页面"""
        self.connection_settings_page = page
    
    def emit(self, record):
        """处理日志记录"""
        if not self.connection_settings_page:
            return
        
        # 格式化日志消息
        log_message = self.format(record)
        
        # 根据日志级别设置日志类型
        log_type = "info"
        if record.levelno == logging.WARNING:
            log_type = "warning"
        elif record.levelno == logging.ERROR:
            log_type = "error"
        elif record.levelno == logging.CRITICAL:
            log_type = "error"
        elif record.levelno == logging.DEBUG:
            log_type = "info"
        
        # 调用连接设置页面的append_log方法
        self.connection_settings_page.append_log(log_message, log_type)

# 创建全局日志处理器实例
connection_log_handler = ConnectionSettingsLogHandler()
# 添加到根日志记录器
logging.getLogger().addHandler(connection_log_handler)


class RobotController:
    """机器人控制器类，实现与机器人的通信和点位控制功能"""

    def __init__(self, host: str, port: int, timeout: float = 10.0):
        """初始化机器人控制器，延长超时时间到10秒"""
        self.host = host
        self.port = port
        self.timeout = timeout  # 延长超时时间，解决读取大点位数据超时问题
        self.socket = None
        self.connected = False
        self.mutex = QMutex()  # 添加互斥锁确保线程安全
        self.receive_buffer = ""  # 接收缓冲区，解决数据分片问题

    def connect(self) -> bool:
        """连接到机器人控制器"""
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.settimeout(self.timeout)
            self.socket.connect((self.host, self.port))
            # 设置TCP_NODELAY选项，禁用Nagle算法，减少延迟
            self.socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            self.connected = True
            self.receive_buffer = ""  # 重置缓冲区
            logger.info(f"[CONNECT] 成功连接到机器人控制器: {self.host}:{self.port}")
            return True, "OK"
        except socket.timeout:
            logger.error(f"[CONNECT] 连接机器人控制器超时: {self.host}:{self.port}")
            self.connected = False
            self.socket = None
            return False
        except ConnectionRefusedError:
            logger.error(f"[CONNECT] 机器人控制器连接被拒绝: {self.host}:{self.port}，请检查机器人是否在线")
            self.connected = False
            self.socket = None
            return False
        except Exception:
            logger.exception(f"连接机器人控制器错误: {self.host}:{self.port}")
            self.connected = False
            self.socket = None
            return False

    def disconnect(self) -> None:
        """断开与机器人的连接"""
        if self.socket:
            try:
                self.socket.close()
                logger.info(f"[CONNECT] 成功断开与机器人控制器的连接: {self.host}:{self.port}")
            except Exception as e:
                logger.error(f"[CONNECT] 断开连接错误: {str(e)}")
            self.socket = None
        self.connected = False
        self.receive_buffer = ""  # 重置缓冲区

    def send_command(self, command: str) -> Optional[str]:
        """发送命令到机器人并接收响应，优化超时处理和数据完整性检查"""
        # 确保线程安全
        if not self.mutex.tryLock(500):  # 尝试获取锁，最多等待500ms
            logger.warning(f"[CONNECT] 获取命令锁超时: {command}")
            return None
        
        try:
            if not self.connected or not self.socket:
                logger.error(f"[CONNECT] 无法发送命令，机器人连接未建立: {command}")
                return None

            # 确保命令以分号结尾
            cmd = command if command.endswith(';') else command + ';'

            # 设置接收超时
            original_timeout = self.socket.gettimeout()
            self.socket.settimeout(min(self.timeout, 5.0))  # 设置为较短的超时时间，提高响应性
            
            try:
                # 发送命令
                self.socket.sendall(cmd.encode('ascii'))
                # 跳过ReadActPos命令的日志记录，减少频繁位置更新产生的日志污染
                if not cmd.strip().startswith('ReadActPos'):
                    logger.debug(f"[COMMAND] 已发送命令到机器人: {cmd.strip()}")
                # 清空接收缓冲区
                self.receive_buffer = ""

                # 循环接收，直到收到完整响应
                start_time = time.time()
                total_timeout = self.timeout
                
                while True:
                    # 检查总超时
                    if time.time() - start_time > total_timeout:
                        logger.error(f"[CONNECT] 接收命令响应超时: {cmd.strip()}")
                        self.connected = False
                        return None

                    try:
                        # 每次读取4096字节，提高读取效率
                        data = self.socket.recv(4096).decode('ascii')
                        if not data:
                            # 连接已关闭
                            self.connected = False
                            return None

                        self.receive_buffer += data

                        # 检查是否收到完整响应(假设响应以';'结尾)
                        if ';' in self.receive_buffer:
                            # 截取到第一个';'为止
                            response_end = self.receive_buffer.index(';') + 1
                            response = self.receive_buffer[:response_end]
                            # 剩余数据保留在缓冲区
                            self.receive_buffer = self.receive_buffer[response_end:]
                            return response.strip()

                    except socket.timeout:
                        # 超时继续等待，但会在总超时检查中退出
                        continue
            finally:
                # 恢复原始超时设置
                self.socket.settimeout(original_timeout)

        except Exception as e:
            print(f"发送命令错误: {str(e)}")
            self.connected = False
            return None
        finally:
            # 确保锁总是被释放
            self.mutex.unlock()

    def read_point_list(self, robot_id: int = 0) -> List[str]:
        """读取所有点位名称，优化重试机制和错误处理"""
        if not (0 <= robot_id <= 5):
            logger.warning(f"[CONNECT] 无效的机器人ID: {robot_id}")
            return []

        # 最多重试3次，指数退避策略
        retry_delays = [0.3, 0.5, 1.0]  # 重试间隔逐渐增加
        
        for attempt, delay in enumerate(retry_delays, 1):
            command = f"ReadPointList,{robot_id},"
            logger.debug(f"[POINT] 发送命令读取点位列表 (机器人ID: {robot_id}, 尝试: {attempt}): {command}")
            response = self.send_command(command)

            if not response:
                logger.warning(f"[POINT] 读取点位列表尝试 {attempt} 失败，{delay}秒后重试...")
                time.sleep(delay)
                continue

            parts = response.split(',')
            if len(parts) < 2 or parts[1] != 'OK':
                logger.warning(f"[POINT] 读取点位列表响应无效: {response}")
                time.sleep(delay)
                continue

            # 验证返回的数据是否有效
            point_list = parts[2:-1]
            if point_list and all(point.strip() for point in point_list):
                logger.info(f"[POINT] 成功读取到 {len(point_list)} 个点位名称")
                return point_list
            else:
                logger.warning(f"[POINT] 读取点位列表返回无效数据: {point_list}")
                time.sleep(delay)
                continue

        # 3次尝试都失败
        logger.error(f"[POINT] 所有尝试读取点位列表都失败 (机器人ID: {robot_id})")
        return []

    def read_point_by_name(self, point_name: str, robot_id: int = 0) -> Dict[str, float]:
        """读取指定点位数据，优化错误处理和重试机制"""
        if not (0 <= robot_id <= 5) or not point_name:
            logger.warning(f"[POINT] 无效的参数: robot_id={robot_id}, point_name={point_name}")
            return {}

        # 最多重试3次，指数退避策略
        retry_delays = [0.3, 0.5, 1.0]
        
        for attempt, delay in enumerate(retry_delays, 1):
            command = f"ReadPointByName,{robot_id},{point_name},"
            logger.debug(f"[POINT] 发送命令读取点位 {point_name} (尝试 {attempt}): {command}")
            response = self.send_command(command)

            if not response:
                logger.warning(f"[POINT] 读取点位 {point_name} 尝试 {attempt} 失败，{delay}秒后重试...")
                time.sleep(delay)
                continue

            parts = response.split(',')
            if len(parts) < 2:
                logger.warning(f"[POINT] 读取点位 {point_name} 响应无效: {response}")
                time.sleep(delay)
                continue
            
            # 如果明确返回点位不存在，直接返回，不重试
            if parts[1] == 'Fail' and len(parts) > 3 and parts[3] == 'Point does not exist':
                logger.warning(f"[POINT] 点位 {point_name} 不存在于控制器中: {response}")
                return {}
            
            if parts[1] != 'OK':
                logger.warning(f"读取点位 {point_name} 响应无效: {response}")
                time.sleep(delay)
                continue

            try:
                # 从响应中提取数据部分
                data_part = parts[2:-1]
                
                # 检查数据长度是否符合预期
                if len(data_part) < 12:  # 至少需要12个数据点(J1-J6, X,Y,Z,Rx,Ry,Rz)
                    logger.warning(f"[POINT] 点位 {point_name} 数据不完整，仅收到 {len(data_part)} 个数据点，预期12个")
                    time.sleep(delay)
                    continue
                    
                # 尝试转换所有数据为浮点数
                data = [float(p) for p in data_part]
                
                # 验证数据合理性（避免明显错误的数据）
                if all(isinstance(value, float) and -360 <= value <= 360 for value in data[:6]):
                    logger.info(f"[POINT] 成功读取点位 {point_name} 数据")
                    return {
                        # 关节坐标
                        'J1': data[0],
                        'J2': data[1],
                        'J3': data[2],
                        'J4': data[3],
                        'J5': data[4],
                        'J6': data[5],

                        # 笛卡尔坐标
                        'X': data[6],
                        'Y': data[7],
                        'Z': data[8],
                        'Rx': data[9],
                        'Ry': data[10],
                        'Rz': data[11],
                    }
                else:
                    logger.warning(f"[POINT] 点位 {point_name} 数据验证失败，关节坐标超出合理范围")
                    time.sleep(delay)
                    continue
            except ValueError as e:
                logger.exception(f"[POINT] 点位 {point_name} 数据转换失败: {str(e)}")
                time.sleep(delay)
                continue
            except IndexError as e:
                logger.exception(f"[POINT] 点位 {point_name} 数据索引错误: {str(e)}")
                time.sleep(delay)
            except Exception as e:
                logger.exception(f"[POINT] 读取点位 {point_name} 时发生意外错误: {str(e)}")
                time.sleep(delay)
                continue

        # 所有尝试都失败
        logger.error(f"[POINT] 所有尝试读取点位 {point_name} 都失败")
        return {}

    def read_actual_position(self, robot_id: int = 0) -> Dict[str, float]:
        """读取实际位置，确保参数正确"""
        if not self.connected or not self.socket:
            return {}

        if not (0 <= robot_id <= 5):
            return {}

        try:
            command = f"ReadActPos,{robot_id},"
            response = self.send_command(command)

            if not response:
                return {}

            parts = response.split(',')
            if len(parts) < 2 or parts[1] != 'OK':
                return {}

            # 解析返回数据
            data = [float(p) for p in parts[2:-1]]
            # 验证数据完整性
            if len(data) < 24:  # 确保有足够的数据点
                print(f"实际位置数据不完整，仅收到 {len(data)} 个数据点")
                return {}

            return {
                # 关节坐标
                'J1': data[0], 'J2': data[1], 'J3': data[2],
                'J4': data[3], 'J5': data[4], 'J6': data[5],

                # 空间位置
                'X': data[6], 'Y': data[7], 'Z': data[8],
                'Rx': data[9], 'Ry': data[10], 'Rz': data[11],

                # 工具坐标
                'Tcp_X': data[12], 'Tcp_Y': data[13], 'Tcp_Z': data[14],
                'Tcp_Rx': data[15], 'Tcp_Ry': data[16], 'Tcp_Rz': data[17],

                # 用户坐标
                'Ucs_X': data[18], 'Ucs_Y': data[19], 'Ucs_Z': data[20],
                'Ucs_Rx': data[21], 'Ucs_Ry': data[22], 'Ucs_Rz': data[23],
            }
        except (ValueError, IndexError) as e:
            print(f"解析实际位置数据错误: {str(e)}")
            return {}

    def way_point(self,
                  point_name: str = None,  # 允许为None
                  robot_id: int = 0,
                  x: float = 0.0, y: float = 0.0, z: float = 0.0,
                  rx: float = 0.0, ry: float = 0.0, rz: float = 0.0,
                  j1: float = 0.0, j2: float = 0.0, j3: float = 0.0,
                  j4: float = 0.0, j5: float = 0.0, j6: float = 0.0,
                  tcp_name: str = "TCP",
                  ucs_name: str = "Base",
                  velocity: float = 50.0,
                  acc: float = 360.0,
                  radius: float = 0.0,
                  move_type: int = 0,
                  use_joint: int = 0,
                  is_seek: int = 0,
                  io_bit: int = 0,
                  io_state: int = 0,
                  cmd_id: str = "ID1") -> tuple:
        """执行点位运动命令，允许不传递point_name（直接使用坐标）"""
        # 参数验证
        if not (0 <= robot_id <= 5):
            return False, "参数错误：机器人ID无效"
        if move_type not in (0, 1):
            return False, "参数错误：运动类型无效"

        # 如果提供了点位名称，仍然可以使用（保持兼容性）
        if point_name:
            # 这里不再从机器人读取数据，而是直接使用传入的坐标
            pass  # 取消原有的从机器人读取数据的逻辑

        # 构建命令（保持不变）
        command = (f"WayPoint,{robot_id},"
                   f"{x},{y},{z},{rx},{ry},{rz},"
                   f"{j1},{j2},{j3},{j4},{j5},{j6},"
                   f"{tcp_name},{ucs_name},"
                   f"{velocity},{acc},{radius},"
                   f"{move_type},{use_joint},{is_seek},"
                   f"{io_bit},{io_state},{cmd_id},;")
        print(command)
        response = self.send_command(command)
        if not response:
            return False, "通信错误：未收到服务器响应"

        parts = response.split(',')
        if len(parts) >= 2 and parts[1] == 'OK':
            return True, "OK"
        elif len(parts) >= 4 and parts[1] == 'Fail':
            # 获取错误代码和信息
            error_code = parts[2] if len(parts) > 2 else "未知错误"
            error_info = parts[3] if len(parts) > 3 else "无详细信息"
            return False, f"错误代码: {error_code}, 错误信息: {error_info}"
        else:
            return False, "未知响应格式"

    def is_simulation(self) -> Optional[int]:
        """检查机器人是否处于模拟模式"""
        if not self.connected or not self.socket:
            return None

        try:
            command = "IsSimulation,;"
            self.socket.sendall(command.encode('ascii'))

            response = self.socket.recv(4096).decode('ascii').strip()

            parts = response.split(',')
            if len(parts) >= 3 and parts[0] == 'IsSimulation':
                if parts[1] == 'OK':
                    return int(parts[2]) if parts[2].isdigit() else None
                elif parts[1] == 'Fail':
                    return None

            return None
        except Exception as e:
            print(f"检查模拟状态错误: {str(e)}")
            self.connected = False
            return None

    def read_current_fsm(self, robot_id: int = 0) -> Dict[str, any]:
        """读取当前状态机，明确只接受robot_id一个参数（self除外）"""
        if not self.connected or not self.socket:
            return {'success': False, 'error_code': -1, 'error_msg': '未连接到机器人'}

        if not (0 <= robot_id <= 5):
            return {'success': False, 'error_code': -2, 'error_msg': '无效的机器人ID'}

        try:
            command = f"ReadCurFSM,{robot_id},"
            response = self.send_command(command)

            if not response:
                return {'success': False, 'error_code': -3, 'error_msg': '未收到响应'}

            parts = response.split(',')
            if len(parts) >= 3 and parts[0] == 'ReadCurFSM':
                if parts[1] == 'OK' and len(parts) >= 3 and parts[2].isdigit():
                    return {'success': True, 'fsm': int(parts[2])}
                elif parts[1] == 'Fail' and len(parts) >= 4:
                    error_code = int(parts[2]) if parts[2].isdigit() else -4
                    error_msg = parts[3] if len(parts) > 3 else '未知错误'
                    return {'success': False, 'error_code': error_code, 'error_msg': error_msg}

            return {'success': False, 'error_code': -5, 'error_msg': '无效的响应格式'}
        except Exception as e:
            print(f"读取状态机错误: {str(e)}")
            self.connected = False
            return {'success': False, 'error_code': -6, 'error_msg': f'通信错误: {str(e)}'}


class WorkerThread(QThread):
    """通用工作线程类，用于在后台执行耗时任务
    
    信号:
        signal_result(object): 任务完成时发出，传递任务结果
        signal_progress(int): 进度更新信号，值为0-100
        signal_status(str): 状态更新信号
        signal_error(str): 错误信息信号
    """
    signal_result = Signal(object)
    signal_progress = Signal(int)  # 进度信号 (0-100)
    signal_status = Signal(str)    # 状态更新信号
    signal_error = Signal(str)     # 错误信息信号

    def __init__(self, target_func, *args, **kwargs):
        """初始化工作线程
        
        Args:
            target_func: 要执行的目标函数
            *args: 传递给目标函数的位置参数
            **kwargs: 传递给目标函数的关键字参数
        """
        super().__init__()
        self.target_func = target_func
        self.args = args
        self.kwargs = kwargs
        self.is_running = True  # 线程运行标志
        self.mutex = QMutex()
        self.condition = QWaitCondition()

    def run(self):
        """运行线程，执行目标函数"""
        try:
            self.signal_status.emit("任务开始")
            
            if self.is_running:  # 检查线程是否仍在运行
                result = self.target_func(*self.args, **self.kwargs)
                self.signal_result.emit(result)
                self.signal_status.emit("任务完成")
        except Exception as e:
            task_name = self.target_func.__name__ if hasattr(self.target_func, "__name__") else "未知任务"
            error_msg = f"工作线程执行错误: {str(e)}"
            logger.exception(f"线程任务执行失败: {task_name}")
            self.signal_error.emit(error_msg)
            self.signal_result.emit(None)
            self.signal_status.emit("任务失败")
        finally:
            self.mutex.lock()
            self.is_running = False
            self.mutex.unlock()

    def stop(self):
        """安全停止线程"""
        self.mutex.lock()
        if self.is_running:
            self.is_running = False
            self.condition.wakeOne()
        self.mutex.unlock()
        
        # 等待线程结束，最多等待2秒
        if not self.wait(2000):
            self.terminate()
            self.wait(1000)  # 等待终止完成


class NetworkWorker(QThread):
    """网络命令执行工作线程，用于在后台执行socket命令"""
    result_ready = Signal(str)
    error_occurred = Signal(str)
    
    def __init__(self, socket, command):
        super().__init__()
        self.socket = socket
        self.command = command
    
    def run(self):
        try:
            # 发送命令
            self.socket.sendall((self.command + ';').encode('utf-8'))
            # 接收响应
            response = self.socket.recv(4096).decode('utf-8')
            self.result_ready.emit(response)
        except Exception as e:
            self.error_occurred.emit(str(e))


class DataLoadingThread(WorkerThread):
    """专门用于加载机器人点位数据的线程类，支持进度报告和错误处理"""

    def __init__(self, point_list, robot_id, robot_controller):
        """初始化数据加载线程
        
        Args:
            point_list: 要加载的点位名称列表
            robot_id: 机器人ID
            robot_controller: 机器人控制器实例
        """
        super().__init__(self._load_data)
        self.point_list = point_list
        self.robot_id = robot_id
        self.robot = robot_controller  # 保存机器人控制器实例
        self.loaded_points = []  # 存储成功加载的点位
        self.failed_points = []  # 存储加载失败的点位

    def _load_data(self):
        """加载点位数据的实际实现"""
        total = len(self.point_list)
        if total == 0:
            logger.info("[POINT] 无点位需要加载")
            self.signal_status.emit("无点位需要加载")
            return None

        logger.info(f"[POINT] 开始加载点位数据，共 {total} 个点位")
        self.signal_status.emit(f"开始加载 {total} 个点位数据")
        
        for i, point_name in enumerate(self.point_list):
            # 检查线程是否已被停止
            if not self.is_running:
                logger.info("[POINT] 数据加载已取消")
                self.signal_status.emit("数据加载已取消")
                return self._get_result()

            # 发送进度更新
            progress = int((i + 1) / total * 100)
            self.signal_progress.emit(progress)
            status_msg = f"正在加载点位 {i + 1}/{total}: {point_name}"
            self.signal_status.emit(status_msg)

            # 读取点位数据
            try:
                data = self.robot.read_point_by_name(point_name, self.robot_id)

                if data:
                    self.loaded_points.append((point_name, data))
                    success_msg = f"成功加载点位: {point_name}"
                    logger.info(f"[POINT] {success_msg}")
                    self.signal_status.emit(success_msg)
                else:
                    self.failed_points.append(point_name)
                    warning_msg = f"警告: 无法加载点位 {point_name}"
                    logger.warning(f"[POINT] {warning_msg}")
                    self.signal_status.emit(warning_msg)
            except Exception as e:
                self.failed_points.append(point_name)
                error_msg = f"加载点位 {point_name} 时出错: {str(e)}"
                logger.exception(error_msg)
                self.signal_error.emit(error_msg)
                self.signal_status.emit(error_msg)

            # 短暂休眠，避免请求过于密集
            time.sleep(0.1)
        
        result_msg = f"数据加载完成: 成功 {len(self.loaded_points)} 个，失败 {len(self.failed_points)} 个"
        logger.info(f"[POINT] {result_msg}")
        self.signal_status.emit(result_msg)
        return self._get_result()
    
    def _get_result(self):
        """返回加载结果的字典形式"""
        return {
            'loaded': self.loaded_points,
            'failed': self.failed_points,
            'total': len(self.point_list)
        }

        return self.results


class CardWidget(QWidget):
    """自定义卡片组件，统一界面风格"""

    def __init__(self, title="", parent=None):
        super().__init__(parent)
        self.title = title
        self.setMinimumWidth(300)

        # 设置样式
        self.setStyleSheet("""
            CardWidget {
                background-color: #ffffff;
                border-radius: 8px;
                border: 1px solid #e0e0e0;
                padding: 15px;
            }
            QLabel[title="true"] {
                font-size: 16px;
                font-weight: bold;
                color: #333333;
                margin-bottom: 10px;
            }
        """)

        # 创建布局
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(12)

        # 添加标题
        if title:
            title_label = QLabel(title)
            title_label.setProperty("title", True)
            self.main_layout.addWidget(title_label)

            # 添加分隔线
            line = QFrame()
            line.setFrameShape(QFrame.HLine)
            line.setFrameShadow(QFrame.Sunken)
            line.setStyleSheet("color: #e0e0e0;")
            self.main_layout.addWidget(line)


class RobotControlApp(QMainWindow):
    """机器人控制应用主窗口"""

    def __init__(self):
        super().__init__()
        
        # 日志记录器
        self.logger = logger

        # 目标点位用于到达检测
        self.target_position = None
        self.position_tolerance = 0.02  # 位置 tolerance (mm/degrees)
        self.movement_in_progress = False

        # UI元素状态管理
        self.ui_elements_valid = True  # 标志UI元素是否有效

        # 定期任务运行标志，防止重复创建线程
        self.position_update_running = False
        self.fsm_update_running = False

        # 状态栏
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        # 初始化批量执行相关变量
        self._init_batch_execution_vars()

        # 设置应用样式
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
            QPushButton {
                background-color: #4a86e8;
                color: white;
                border-radius: 4px;
                padding: 6px 12px;
                border: none;
            }
            QPushButton:hover {
                background-color: #3a76d8;
            }
            QPushButton:pressed {
                background-color: #2a66c8;
            }
            QPushButton:disabled {
                background-color: #cccccc;
                color: #666666;
            }
            QTableWidget {
                gridline-color: #e0e0e0;
                alternate-background-color: #f9f9f9;
                selection-background-color: #d9e8fb;
                selection-color: #333333;
            }
            QHeaderView::section {
                background-color: #e6e6e6;
                color: #333333;
                padding: 4px;
                border: 1px solid #d0d0d0;
                font-weight: bold;
            }
            QTabBar::tab {
                background-color: #e0e0e0;
                color: #333333;
                padding: 6px 15px;
                border-top-left-radius: 4px;
                border-top-right-radius: 4px;
                margin-right: 2px;
            }
            QTabBar::tab:selected {
                background-color: #ffffff;
                font-weight: bold;
            }
            QProgressBar {
                border: 1px solid #cccccc;
                border-radius: 3px;
                text-align: center;
                height: 18px;
            }
            QProgressBar::chunk {
                background-color: #4a86e8;
                width: 1px;
            }
            QGroupBox {
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                margin-top: 10px;
                padding: 10px 15px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
                color: #555555;
                font-weight: bold;
            }
            .position-value {
                font-family: Consolas, monospace;
                color: #2c3e50;
            }
        """)

        # 进度条
        self.progress_bar = QProgressBar()
        self.progress_bar.setMaximumWidth(200)
        self.progress_bar.setVisible(False)

        # 正确初始化缓存状态标签，确保它属于主窗口
        self.cache_status_label = QLabel("Excel数据: 未加载")
        self.cache_status_label.setMinimumWidth(120)
        # 将标签添加到状态栏，确保父对象正确设置
        self.status_bar.addPermanentWidget(self.cache_status_label)
        # 确保标签的父对象正确设置
        self.cache_status_label.setParent(self.status_bar)

        # 添加状态机显示到状态栏
        self.fsm_label = QLabel("状态机: --")
        self.fsm_label.setMinimumWidth(120)
        self.status_bar.addPermanentWidget(self.fsm_label)

        # 添加当前位置状态到状态栏
        self.position_status_label = QLabel("位置状态: 静止")
        self.position_status_label.setMinimumWidth(120)
        self.status_bar.addPermanentWidget(self.position_status_label)

        self.status_bar.addPermanentWidget(self.progress_bar)

        # 机器人控制器实例
        self.robot = None
        self.connected = False
        self.current_point = None

        # 初始化定时器
        self._init_timers()

        # 创建主组件
        self._init_main_ui()

    def _init_batch_execution_vars(self):
        """初始化批量执行相关变量
        
        该方法初始化批量执行过程中需要的所有变量，包括缓存机制、
        进度跟踪和位置检查等功能所需的变量。
        
        主要变量说明：
        - batch_progress: 当前执行进度
        - total_batch_points: 总点位数量
        - batch_points: 点位名称列表
        - batch_params: 批量执行参数（速度、加速度、运动类型等）
        - batch_mutex: 批量执行互斥锁，确保线程安全
        - point_data_cache: Excel导入的点位数据缓存
        - target_data_cache: 控制器读取的点位数据缓存
        - batch_preloaded_data: 批量预加载的点位数据
        - position_check_interval: 位置检查动态间隔（毫秒）
        - position_check_max_interval: 位置检查最大间隔（毫秒）
        """
        self.batch_progress = 0
        self.total_batch_points = 0
        self.batch_points = []
        self.batch_params = None
        self.current_worker = None  # 当前工作线程
        self.data_loading_thread = None  # 数据加载线程
        self.batch_mutex = QMutex()  # 批量执行互斥锁
        self.point_data_cache = {}  # 存储从Excel导入的点位数据
        self.target_data_cache = {}  # 存储从控制器读取的点位数据，避免重复读取
        self.batch_preloaded_data = {}  # 批量预加载的点位数据
        self.position_check_interval = 100  # 位置检查初始间隔（毫秒）
        self.position_check_max_interval = 500  # 位置检查最大间隔（毫秒）

    def _init_timers(self):
        """初始化各种定时器"""
        # 状态机定时器 - 定期更新状态机信息
        self.fsm_timer = QTimer(self)
        self.fsm_timer.timeout.connect(self.update_fsm_status)
        self.fsm_timer.setInterval(2000)  # 每2秒更新一次

        # 位置读取定时器 - 用于实时监控机器人位置
        self.position_timer = QTimer(self)
        self.position_timer.timeout.connect(self.update_actual_position)
        self.position_timer.setInterval(500)  # 每500ms更新一次

        # 批量执行位置检查定时器
        self.position_check_timer = QTimer(self)
        self.position_check_timer.timeout.connect(self.check_batch_position_status)
        self.position_check_timer.setSingleShot(True)  # 单次触发

    def _init_main_ui(self):
        """初始化主界面"""
        # 创建中心部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # 主布局
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(15)

        # 顶部标题
        title_label = QLabel("点位数据管理工具")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet(f"QLabel {{ font-family: {StyleConfig.FONT_FAMILY}; font-size: {StyleConfig.FONT_SIZE_H2}pt; font-weight: bold; color: {StyleConfig.TEXT_PRIMARY}; margin-bottom: 5px; }}")
        main_layout.addWidget(title_label)

        # 连接设置已移至主页面的连接设置标签页
        # 此处不再显示连接设置卡片和相关UI组件

        # 创建实际位置显示卡片
        position_card = CardWidget("实际位置信息")
        position_layout = QHBoxLayout()
        position_layout.setContentsMargins(5, 5, 5, 5)
        position_layout.setSpacing(15)

        # 关节坐标组
        joint_group = QGroupBox("关节坐标 (°)")
        joint_grid = QGridLayout(joint_group)
        joint_grid.setSpacing(8)

        self.joint_labels = {}
        for i, joint in enumerate(['J1', 'J2', 'J3', 'J4', 'J5', 'J6']):
            joint_grid.addWidget(QLabel(f"{joint}:"), i // 3, (i % 3) * 2)
            label = QLabel("--")
            label.setObjectName("jointValue")
            label.setStyleSheet(f"font-family: {StyleConfig.FONT_FAMILY}; color: {StyleConfig.TEXT_PRIMARY};")
            joint_grid.addWidget(label, i // 3, (i % 3) * 2 + 1)
            self.joint_labels[joint] = label

        position_layout.addWidget(joint_group)

        # 空间位置组
        space_group = QGroupBox("空间位置 (mm/°)")
        space_grid = QGridLayout(space_group)
        space_grid.setSpacing(8)

        self.space_labels = {}
        for i, coord in enumerate(['X', 'Y', 'Z', 'Rx', 'Ry', 'Rz']):
            space_grid.addWidget(QLabel(f"{coord}:"), i // 3, (i % 3) * 2)
            label = QLabel("--")
            label.setStyleSheet(f"font-family: {StyleConfig.FONT_FAMILY}; color: {StyleConfig.TEXT_PRIMARY};")
            space_grid.addWidget(label, i // 3, (i % 3) * 2 + 1)
            self.space_labels[coord] = label

        position_layout.addWidget(space_group)

        # 工具坐标组
        tcp_group = QGroupBox("工具坐标 (mm/°)")
        tcp_grid = QGridLayout(tcp_group)
        tcp_grid.setSpacing(8)

        self.tcp_labels = {}
        for i, coord in enumerate(['Tcp_X', 'Tcp_Y', 'Tcp_Z', 'Tcp_Rx', 'Tcp_Ry', 'Tcp_Rz']):
            tcp_grid.addWidget(QLabel(f"{coord}:"), i // 3, (i % 3) * 2)
            label = QLabel("--")
            label.setStyleSheet(f"font-family: {StyleConfig.FONT_FAMILY}; color: {StyleConfig.TEXT_PRIMARY};")
            tcp_grid.addWidget(label, i // 3, (i % 3) * 2 + 1)
            self.tcp_labels[coord] = label

        position_layout.addWidget(tcp_group)

        # 用户坐标组
        ucs_group = QGroupBox("用户坐标 (mm/°)")
        ucs_grid = QGridLayout(ucs_group)
        ucs_grid.setSpacing(8)

        self.ucs_labels = {}
        for i, coord in enumerate(['Ucs_X', 'Ucs_Y', 'Ucs_Z', 'Ucs_Rx', 'Ucs_Ry', 'Ucs_Rz']):
            ucs_grid.addWidget(QLabel(f"{coord}:"), i // 3, (i % 3) * 2)
            label = QLabel("--")
            label.setStyleSheet(f"font-family: {StyleConfig.FONT_FAMILY}; color: {StyleConfig.TEXT_PRIMARY};")
            ucs_grid.addWidget(label, i // 3, (i % 3) * 2 + 1)
            self.ucs_labels[coord] = label

        position_layout.addWidget(ucs_group)

        position_card.main_layout.addLayout(position_layout)
        main_layout.addWidget(position_card)

        # 创建控制标签页内容
        self._create_control_tab()
        main_layout.addWidget(self.control_tab, 1)  # 占主要空间

    def _create_control_tab(self):
        """创建点位数据与运动控制界面"""
        self.control_tab = QWidget()
        control_layout = QHBoxLayout(self.control_tab)
        control_layout.setContentsMargins(0, 0, 0, 0)
        control_layout.setSpacing(15)

        # 使用分割器划分左右区域
        splitter = QSplitter(Qt.Horizontal)
        splitter.setSizes([800, 500])

        # 创建左侧点位数据管理区域
        left_widget = self._create_point_data_management_area()
        splitter.addWidget(left_widget)

        # 创建右侧运动控制区域
        right_widget = self._create_movement_control_area()
        splitter.addWidget(right_widget)

        control_layout.addWidget(splitter)

    def _create_point_data_management_area(self):
        """创建左侧点位数据管理区域"""
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(15)

        # 点位数据管理卡片
        point_data_card = CardWidget("点位数据管理")

        # 添加数据管理按钮
        self._add_point_data_buttons(point_data_card.main_layout)

        # 创建点位数据表格
        self._create_point_data_table(point_data_card.main_layout)

        left_layout.addWidget(point_data_card)
        return left_widget

    def _add_point_data_buttons(self, parent_layout):
        """添加点位数据管理按钮"""
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(10)

        self.read_from_controller_btn = QPushButton("从控制器读取")
        self.read_from_controller_btn.setMinimumHeight(30)
        self.read_from_controller_btn.clicked.connect(self.read_points_from_controller)
        btn_layout.addWidget(self.read_from_controller_btn)

        self.cancel_load_btn = QPushButton("取消读取")
        self.cancel_load_btn.setMinimumHeight(30)
        self.cancel_load_btn.setEnabled(False)
        self.cancel_load_btn.clicked.connect(self.cancel_data_loading)
        btn_layout.addWidget(self.cancel_load_btn)

        self.import_excel_btn = QPushButton("导入Excel")
        self.import_excel_btn.setMinimumHeight(30)
        self.import_excel_btn.clicked.connect(self.import_from_excel)
        btn_layout.addWidget(self.import_excel_btn)

        self.export_excel_btn = QPushButton("导出Excel")
        self.export_excel_btn.setMinimumHeight(30)
        self.export_excel_btn.clicked.connect(self.export_to_excel)
        btn_layout.addWidget(self.export_excel_btn)

        btn_layout.addSpacing(20)

        # 表格数据操作按钮
        delete_selected_btn = QPushButton("删除选中行")
        delete_selected_btn.setMinimumHeight(30)
        delete_selected_btn.clicked.connect(self.delete_selected_rows)
        btn_layout.addWidget(delete_selected_btn)

        clear_table_btn = QPushButton("清空表格")
        clear_table_btn.setMinimumHeight(30)
        clear_table_btn.clicked.connect(self.clear_table)
        btn_layout.addWidget(clear_table_btn)

        # 全选/取消全选按钮
        self.select_all_btn = QPushButton("全选")
        self.select_all_btn.setMinimumHeight(30)
        self.select_all_btn.clicked.connect(self.toggle_select_all)
        btn_layout.addWidget(self.select_all_btn)

        # 搜索框
        btn_layout.addStretch()
        search_layout = QHBoxLayout()
        search_layout.setSpacing(5)
        search_layout.addWidget(QLabel("搜索点位:"))
        self.table_search = QLineEdit()
        self.table_search.setMinimumWidth(180)
        self.table_search.setPlaceholderText("输入点位名称搜索...")
        self.table_search.textChanged.connect(self.filter_table_points)
        search_layout.addWidget(self.table_search)
        btn_layout.addLayout(search_layout)

        parent_layout.addLayout(btn_layout)

    def _create_point_data_table(self, parent_layout):
        """创建点位数据表格"""
        self.point_data_table = QTableWidget()
        self.point_data_table.setColumnCount(14)
        self.point_data_table.setHorizontalHeaderLabels([
            "选择", "点位名称", "J1(°)", "J2(°)", "J3(°)", "J4(°)", "J5(°)", "J6(°)",
            "X(mm)", "Y(mm)", "Z(mm)", "Rx(°)", "Ry(°)", "Rz(°)"
        ])

        # 设置勾选列宽度
        self.point_data_table.setColumnWidth(0, 50)
        self.point_data_table.horizontalHeader().setStretchLastSection(True)
        self.point_data_table.setAlternatingRowColors(True)
        self.point_data_table.setStyleSheet("QTableWidget {gridline-color: #e0e0e0;}")
        self.point_data_table.cellClicked.connect(self.on_table_cell_clicked)
        self.point_data_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.point_data_table.setSelectionBehavior(QTableWidget.SelectRows)

        # 设置表头自适应
        header = self.point_data_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.Fixed)
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.Interactive)
        self.point_data_table.setColumnWidth(1, 120)

        # 其他列自适应
        for i in range(2, 14):
            header.setSectionResizeMode(i, QHeaderView.ResizeToContents)
            header.setSectionResizeMode(i, QHeaderView.Interactive)
            self.point_data_table.setColumnWidth(i, 80)

        parent_layout.addWidget(self.point_data_table)

    def _create_movement_control_area(self):
        """创建右侧运动控制区域"""
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(15)

        # 运动控制卡片
        movement_card = CardWidget("运动控制")
        movement_layout = QVBoxLayout()
        movement_layout.setContentsMargins(0, 0, 0, 0)
        movement_layout.setSpacing(15)

        # 添加目标点位选择
        self._add_target_point_selection(movement_layout)

        # 添加运动参数设置
        self._add_movement_parameters(movement_layout)

        # 添加批量执行选项
        self._add_batch_execution_options(movement_layout)

        # 添加运动控制按钮
        self._add_movement_control_buttons(movement_layout)

        movement_card.main_layout.addLayout(movement_layout)
        right_layout.addWidget(movement_card)
        return right_widget

    def _add_target_point_selection(self, parent_layout):
        """添加目标点位选择控件"""
        target_group = QGroupBox("目标点位选择")
        target_layout = QHBoxLayout(target_group)
        target_layout.setContentsMargins(10, 10, 10, 10)
        target_layout.setSpacing(10)

        self.target_point_entry = QLineEdit()
        self.target_point_entry.setMinimumWidth(200)
        target_layout.addWidget(self.target_point_entry)

        select_from_table_btn = QPushButton("从表格选择")
        select_from_table_btn.setMinimumHeight(30)
        select_from_table_btn.clicked.connect(self.select_target_from_table)
        target_layout.addWidget(select_from_table_btn)

        parent_layout.addWidget(target_group)

    def _add_movement_parameters(self, parent_layout):
        """添加运动参数设置控件"""
        param_group = QGroupBox("运动参数设置")
        param_layout = QGridLayout(param_group)
        param_layout.setContentsMargins(10, 10, 10, 10)
        param_layout.setSpacing(12)
        param_layout.setColumnStretch(3, 1)

        # 机器人ID选择
        param_layout.addWidget(QLabel("机器人ID:"), 0, 0)
        robot_id_layout = QHBoxLayout()
        self.robot_id_combo = QComboBox()
        self.robot_id_combo.addItems([str(i) for i in range(6)])  # 添加0-5的机器人ID选项
        self.robot_id_combo.setMaximumWidth(120)
        robot_id_layout.addWidget(self.robot_id_combo)
        param_layout.addLayout(robot_id_layout, 0, 1)

        # 速度
        param_layout.addWidget(QLabel("速度:"), 0, 2)
        speed_layout = QHBoxLayout()
        self.speed_entry = QLineEdit("50")
        self.speed_entry.setMaximumWidth(80)
        speed_layout.addWidget(self.speed_entry)
        speed_layout.addWidget(QLabel("°/s"))
        param_layout.addLayout(speed_layout, 0, 3)

        # 是否使用关节角度
        param_layout.addWidget(QLabel("使用关节角度:"), 1, 0)
        self.use_joint_group = QButtonGroup()
        use_joint_layout = QHBoxLayout()
        use_joint_layout.setSpacing(10)

        use_joint_yes = QRadioButton("是 (使用关节坐标)")
        use_joint_yes.setChecked(True)
        use_joint_layout.addWidget(use_joint_yes)
        self.use_joint_group.addButton(use_joint_yes, 1)

        use_joint_no = QRadioButton("否 (使用笛卡尔坐标)")
        use_joint_layout.addWidget(use_joint_no)
        self.use_joint_group.addButton(use_joint_no, 0)

        param_layout.addLayout(use_joint_layout, 1, 1, 1, 3)

        # 加速度
        param_layout.addWidget(QLabel("加速度:"), 2, 0)
        acc_layout = QHBoxLayout()
        self.acc_entry = QLineEdit("360")
        self.acc_entry.setMaximumWidth(80)
        acc_layout.addWidget(self.acc_entry)
        acc_layout.addWidget(QLabel("°/s²"))
        param_layout.addLayout(acc_layout, 2, 1)

        # 运动类型
        param_layout.addWidget(QLabel("运动类型:"), 2, 2)
        self.move_type = QButtonGroup()
        move_type_layout = QHBoxLayout()
        move_type_layout.setSpacing(10)

        joint_move_radio = QRadioButton("关节运动")
        joint_move_radio.setChecked(True)
        move_type_layout.addWidget(joint_move_radio)
        self.move_type.addButton(joint_move_radio, 0)

        line_move_radio = QRadioButton("直线运动")
        move_type_layout.addWidget(line_move_radio)
        self.move_type.addButton(line_move_radio, 1)

        param_layout.addLayout(move_type_layout, 2, 3)

        # 位置到达容差
        param_layout.addWidget(QLabel("到达容差:"), 3, 0)
        tolerance_layout = QHBoxLayout()
        self.tolerance_entry = QLineEdit(str(self.position_tolerance))
        self.tolerance_entry.setMaximumWidth(80)
        tolerance_layout.addWidget(self.tolerance_entry)
        tolerance_layout.addWidget(QLabel("mm/°"))
        param_layout.addLayout(tolerance_layout, 3, 1)

        parent_layout.addWidget(param_group)

    def _add_batch_execution_options(self, parent_layout):
        """添加批量执行选项"""
        batch_options_group = QGroupBox("批量执行选项")
        batch_options_layout = QHBoxLayout(batch_options_group)
        batch_options_layout.setContentsMargins(10, 10, 10, 10)

        self.confirm_next_point_check = QRadioButton("每个点运动前确认")
        self.confirm_next_point_check.setChecked(True)  # 默认勾选
        batch_options_layout.addWidget(self.confirm_next_point_check)

        parent_layout.addWidget(batch_options_group)

    def _add_movement_control_buttons(self, parent_layout):
        """添加运动控制按钮"""
        move_btn_layout = QHBoxLayout()
        move_btn_layout.setSpacing(15)
        move_btn_layout.setContentsMargins(0, 5, 0, 5)

        self.execute_btn = QPushButton("执行运动")
        self.execute_btn.setMinimumHeight(35)
        self.execute_btn.setMinimumWidth(120)
        self.execute_btn.setStyleSheet("background-color: #4CAF50; color: white; font-weight: bold;")
        self.execute_btn.clicked.connect(self.execute_movement)

        self.execute_batch_btn = QPushButton("批量执行")
        self.execute_batch_btn.setMinimumHeight(35)
        self.execute_batch_btn.setMinimumWidth(120)
        self.execute_batch_btn.setStyleSheet("background-color: #2196F3; color: white; font-weight: bold;")
        self.execute_batch_btn.clicked.connect(self.execute_batch_movement)

        self.stop_btn = QPushButton("停止运动")
        self.stop_btn.setMinimumHeight(35)
        self.stop_btn.setMinimumWidth(120)
        self.stop_btn.setStyleSheet("background-color: #f44336; color: white; font-weight: bold;")
        self.stop_btn.clicked.connect(self.stop_movement)

        move_btn_layout.addWidget(self.execute_btn)
        move_btn_layout.addWidget(self.execute_batch_btn)
        move_btn_layout.addWidget(self.stop_btn)
        move_btn_layout.addStretch()

        parent_layout.addLayout(move_btn_layout)

        # 操作提示
        hint_group = QGroupBox("操作提示")
        hint_layout = QVBoxLayout(hint_group)
        hint_label = QLabel(
            "• 执行运动前请确认机器人处于模拟状态\n"
            "• 确保已正确连接机器人控制器\n"
            "• 勾选多个点位后可使用批量执行功能\n"
            "• 机器人到达目标点位后会自动提示"
        )
        hint_label.setStyleSheet("color: #666666;")
        hint_label.setWordWrap(True)
        hint_layout.addWidget(hint_label)
        parent_layout.addWidget(hint_group)

        parent_layout.addStretch()


    def _get_target_data_from_excel(self, point_name):
        """从Excel缓存数据中获取目标点位数据
        
        从Excel导入的点位数据缓存中查找指定名称的点位数据。
        如果找到数据，会调用`_is_data_valid`方法验证数据的有效性。
        
        Args:
            point_name: 要获取的点位名称
            
        Returns:
            Dict[str, float]: 包含点位坐标数据的字典，如果未找到或数据无效则返回None
        
        数据结构：
        {"X": float, "Y": float, "Z": float, "Rx": float, "Ry": float, "Rz": float, 
         "J1": float, "J2": float, "J3": float, "J4": float, "J5": float, "J6": float}
        """
        if point_name in self.point_data_cache:
            # 验证缓存数据有效性
            data = self.point_data_cache[point_name]
            if self._is_data_valid(data):  # 使用更严格的验证方法
                return data
            self.status_bar.showMessage(f"Excel中点位 {point_name} 数据无效")
        return None

    def _is_data_valid(self, data):
        """验证数据有效性的方法"""
        if not data:
            return False
            
        # 检查是否全为0
        if all(v == 0 for v in data.values()):
            return False
        
        # 检查关键坐标是否存在且在合理范围内
        required_keys = ['J1', 'J2', 'J3', 'J4', 'J5', 'J6', 'X', 'Y', 'Z', 'Rx', 'Ry', 'Rz']
        for key in required_keys:
            if key not in data:
                return False
                
            value = data[key]
            
            # 检查坐标值是否在合理范围内
            if key.startswith('J'):  # 关节坐标，通常在-360到360度之间
                if not (-360 <= value <= 360):
                    return False
            elif key in ['X', 'Y', 'Z']:  # 笛卡尔坐标，通常在-2000到2000mm之间
                if not (-2000 <= value <= 2000):
                    return False
            elif key in ['Rx', 'Ry', 'Rz']:  # 旋转坐标，通常在-360到360度之间
                if not (-360 <= value <= 360):
                    return False
        
        return True
    def manual_read_position(self):
        """手动读取当前位置，修复参数传递错误"""
        if not self.connected:
            QMessageBox.warning(self, "未连接", "请先连接机器人")
            return

        robot_id = int(self.robot_id_combo.currentText())
        # 直接传递方法和参数，避免lambda函数的命名问题
        self._start_worker(
            self.robot.read_actual_position,
            robot_id,
            callback=self.update_position_display
        )

    def update_actual_position(self):
        """定时更新实际位置，修复参数传递错误"""
        if not self.connected:
            return

        # 检查是否已有位置更新任务在运行
        if self.position_update_running:
            return

        robot_id = int(self.robot_id_combo.currentText())
        # 标记位置更新任务开始
        self.position_update_running = True
        # 直接传递方法和参数，避免lambda函数的命名问题
        self._start_worker(
            self.robot.read_actual_position,
            robot_id,
            callback=self.update_position_display
        )

    def update_position_display(self, position_data):
        """更新位置显示并检查是否到达目标位置"""
        # 无论是否成功获取数据，都标记位置更新任务完成
        self.position_update_running = False
        
        if not position_data:
            return

        # 更新界面显示
        for joint, label in self.joint_labels.items():
            label.setText(f"{position_data[joint]:.3f}")

        for coord, label in self.space_labels.items():
            label.setText(f"{position_data[coord]:.3f}")

        for tcp, label in self.tcp_labels.items():
            label.setText(f"{position_data[tcp]:.3f}")

        for ucs, label in self.ucs_labels.items():
            label.setText(f"{position_data[ucs]:.3f}")

        # 检查是否到达目标位置
        self.check_position_reached(position_data)

    def check_position_reached(self, current_pos):
        """检查是否到达目标位置"""
        if not self.movement_in_progress or not self.target_position:
            return

        # 获取当前容差值
        try:
            tolerance = float(self.tolerance_entry.text())
        except ValueError:
            tolerance = self.position_tolerance
            self.tolerance_entry.setText(str(tolerance))

        # 检查是否使用关节坐标
        use_joint = self.use_joint_group.checkedId() == 1

        # 判断是否在容差范围内
        within_tolerance = True

        if use_joint:
            # 检查关节坐标
            for joint in ['J1', 'J2', 'J3', 'J4', 'J5', 'J6']:
                if abs(current_pos[joint] - self.target_position[joint]) > tolerance:
                    within_tolerance = False
                    break
        else:
            # 检查笛卡尔坐标
            for coord in ['X', 'Y', 'Z', 'Rx', 'Ry', 'Rz']:
                if abs(current_pos[coord] - self.target_position[coord]) > tolerance:
                    within_tolerance = False
                    break
        # 更新位置状态
        if within_tolerance:
            self.position_status_label.setText("位置状态: 到达")
            self.position_status_label.setStyleSheet("color: green; font-weight: bold;")

            # 如果运动中且到达目标位置，更新运动状态
            if self.movement_in_progress:
                self.movement_in_progress = False
                # 在状态栏显示到达信息（修正后的代码）
                self.status_bar.showMessage(f"机器人已到达目标点位: {self.target_point_entry.text()}")
                # QMessageBox.information(self, "运动完成", f"机器人已成功到达目标点位: {self.target_point_entry.text()}")


    def toggle_select_all(self):
        """全选/取消全选功能"""
        # 检查当前是否有已勾选的项目
        has_checked = False
        for row in range(self.point_data_table.rowCount()):
            item = self.point_data_table.item(row, 0)
            if item and item.checkState() == Qt.Checked:
                has_checked = True
                break

        # 设置所有行的勾选状态
        new_state = Qt.Unchecked if has_checked else Qt.Checked
        for row in range(self.point_data_table.rowCount()):
            item = self.point_data_table.item(row, 0)
            if item:
                item.setCheckState(new_state)
            else:
                # 如果项目不存在则创建
                check_item = QTableWidgetItem()
                check_item.setFlags(Qt.ItemIsUserCheckable | Qt.ItemIsEnabled)
                check_item.setCheckState(new_state)
                self.point_data_table.setItem(row, 0, check_item)

        # 更新按钮文本
        self.select_all_btn.setText("取消全选" if new_state == Qt.Checked else "全选")

    def execute_batch_movement(self):
        """批量执行勾选的点位运动
        
        功能说明：
        - 执行用户在表格中勾选的所有点位的连续运动
        - 包含完整的安全检查和确认流程
        - 支持真实机器人和模拟环境
        
        执行流程：
        1. 检查机器人连接状态
        2. 检查是否已有批量任务在执行
        3. 获取勾选的点位列表
        4. 获取运动参数（速度、加速度、运动类型等）
        5. 用户确认批量执行
        6. 检查机器人模拟状态
        7. 根据模拟状态进入不同执行流程
        """
        if not self.connected:
            QMessageBox.warning(self, "未连接", "请先连接机器人")
            return

        # 检查是否已有批量任务在执行
        if self.batch_progress > 0 and self.batch_progress < self.total_batch_points:
            QMessageBox.information(self, "批量执行中", "已有批量任务在执行中，请等待完成")
            return

        # 获取所有勾选的点位
        checked_points = []
        for row in range(self.point_data_table.rowCount()):
            item = self.point_data_table.item(row, 0)
            if item and item.checkState() == Qt.Checked:
                point_name_item = self.point_data_table.item(row, 1)
                if point_name_item:
                    checked_points.append(point_name_item.text())

        if not checked_points:
            QMessageBox.warning(self, "未选择点位", "请先勾选要执行的点位")
            return

        # 获取运动参数
        try:
            speed = float(self.speed_entry.text())
            acc = float(self.acc_entry.text())
            move_type = self.move_type.checkedId()
            robot_id = int(self.robot_id_combo.currentText())
            use_joint = self.use_joint_group.checkedId()
        except ValueError:
            QMessageBox.critical(self, "输入错误", "速度和加速度必须是数字")
            return

        # 确认批量执行
        reply = QMessageBox.question(
            self, "确认批量执行",
            f"即将按顺序执行 {len(checked_points)} 个勾选的点位运动，是否继续？\n"
            f"速度: {speed}%, 加速度: {acc}°/s²",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply != QMessageBox.Yes:
            return

        # 检查机器人模拟状态
        self._start_worker(
            self.robot.is_simulation,
            callback=lambda result: self._on_batch_simulation_check_result(
                result, checked_points, speed, acc, move_type, robot_id, use_joint
            )
        )

    def _preload_batch_data(self, points, robot_id):
        """预加载批量执行需要的所有点位数据
        
        该方法在批量执行开始前，预先从控制器读取所有点位数据并缓存，
        以减少批量执行过程中的网络延迟和控制器负载。
        
        Args:
            points: 要预加载的点位名称列表
            robot_id: 机器人ID
            
        优化说明：
        - 仅预加载尚未缓存的点位数据，避免重复加载
        - 使用WorkerThread在后台线程中执行，不阻塞UI
        - 预加载完成后通过状态栏显示加载结果
        """
        self.status_bar.showMessage("正在预加载批量执行数据...")
        preloaded_count = 0
        
        for point_name in points:
            # 仅预加载尚未缓存的点位数据，且Excel中没有有效数据
            if (point_name not in self.batch_preloaded_data and 
                point_name not in self.target_data_cache and
                point_name not in self.point_data_cache):
                data = self._get_target_data_from_controller(point_name, robot_id)
                if data:
                    self.batch_preloaded_data[point_name] = data
                    preloaded_count += 1
            
        # 如果有预加载的数据，更新状态提示
        if preloaded_count > 0:
            self.status_bar.showMessage(f"已预加载 {preloaded_count}/{len(points)} 个点位数据")
        else:
            self.status_bar.showMessage("无新点位数据需要预加载")

    def _on_batch_simulation_check_result(self, simulation_state, points, speed, acc, move_type, robot_id, use_joint):
        """处理批量执行的模拟状态检查结果
        
        参数说明：
        - simulation_state: 模拟状态 (0=真实机器人, 1=模拟器)
        - points: 要执行的点位列表
        - speed: 运动速度百分比
        - acc: 加速度值
        - move_type: 运动类型
        - robot_id: 机器人ID
        - use_joint: 是否使用关节运动
        
        功能说明：
        - 根据模拟状态进行不同的安全确认
        - 预加载批量执行数据
        - 初始化批量执行参数和进度
        - 开始执行第一个点位
        """
        if simulation_state is None:
            QMessageBox.warning(
                self, "检查失败", "无法获取机器人模拟状态，请检查连接后重试")
            return

        if simulation_state == 0:
            # 真实机器人，需要更严格的确认
            reply = QMessageBox.warning(
                self, "真实机器人警告",
                f"当前连接的是真实机器人！即将执行 {len(points)} 个点位运动，可能存在安全风险。\n"
                "请确保机器人工作区域安全，无人员和障碍物。\n是否继续执行？",
                QMessageBox.Yes | QMessageBox.No, QMessageBox.No
            )

            if reply != QMessageBox.Yes:
                return

        # 预加载批量执行数据
        self._preload_batch_data(points, robot_id)
        
        # 开始批量执行
        self.batch_mutex.lock()
        self.batch_progress = 0
        self.total_batch_points = len(points)
        self.batch_points = points.copy()  # 创建副本避免外部修改影响
        self.batch_params = (speed, acc, move_type, robot_id, use_joint)
        self.batch_mutex.unlock()

        # 显示批量执行进度
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.status_bar.showMessage(f"开始批量执行，共 {self.total_batch_points} 个点位")

        # 执行第一个点位 - 检查是否需要确认
        self.check_next_point_confirmation()

    def check_next_point_confirmation(self):
        """检查是否需要确认才能执行下一个点位
        
        功能说明：
        - 根据用户设置决定是否需要确认每个点位
        - 如果需要确认，则显示确认对话框
        - 如果不需要确认或用户确认后，执行下一个点位
        - 所有点位执行完成后调用完成清理方法
        """
        # 锁定互斥锁确保线程安全
        self.batch_mutex.lock()

        # 检查是否已完成所有点位
        if self.batch_progress >= self.total_batch_points:
            self.batch_mutex.unlock()
            self._finish_batch_execution()
            return

        # 获取当前要执行的点位
        current_point = self.batch_points[self.batch_progress]

        self.batch_mutex.unlock()

        # 检查是否需要确认
        if self.confirm_next_point_check.isChecked():
            # 显示确认对话框
            reply = QMessageBox.question(
                self, "确认执行下一个点位",
                f"已到达目标点位，即将执行点位 {self.batch_progress + 1}/{self.total_batch_points}: {current_point}\n"
                "是否继续？",
                QMessageBox.Yes | QMessageBox.No | QMessageBox.Cancel,
                QMessageBox.Yes
            )

            if reply == QMessageBox.Yes:
                # 继续执行下一个点位
                self.execute_next_batch_point()
            elif reply == QMessageBox.No:
                # 跳过当前点位
                self.batch_mutex.lock()
                self.batch_progress += 1
                progress = int(self.batch_progress / self.total_batch_points * 100)
                self.progress_bar.setValue(progress)
                self.batch_mutex.unlock()

                self.status_bar.showMessage(f"已跳过点位 {current_point}")
                QTimer.singleShot(100, self.check_next_point_confirmation)  # 立即检查下一个
            else:  # Cancel
                # 取消整个批量执行
                self._finish_batch_execution()
                self.status_bar.showMessage("批量执行已取消")
        else:
            # 不需要确认，直接执行下一个点位
            self.execute_next_batch_point()

    def execute_next_batch_point(self):
        """执行批量执行中的下一个点位
        
        实现了三级数据获取逻辑，提高执行效率：
        1. 优先使用批量预加载的数据 (_preload_batch_data 方法预加载)
        2. 其次使用控制器缓存的数据 (避免重复读取控制器)
        3. 再次从控制器直接读取 (实时数据)
        4. 最后从Excel缓存读取 (作为后备)
        
        数据获取后，启动工作线程执行点位运动，并更新UI状态。
        """
        self.batch_mutex.lock()
        if self.batch_progress >= self.total_batch_points:
            self.batch_mutex.unlock()
            self._finish_batch_execution()
            return

        current_point = self.batch_points[self.batch_progress]
        speed, acc, move_type, robot_id, use_joint = self.batch_params
        self.batch_mutex.unlock()

        # 三级数据获取逻辑：预加载数据 → 控制器缓存 → 控制器读取 → Excel数据
        target_data = None
        
        # 1. 优先使用批量预加载的数据
        if current_point in self.batch_preloaded_data:
            target_data = self.batch_preloaded_data[current_point]
            data_source = "预加载数据"
        # 2. 其次使用控制器缓存的数据
        elif current_point in self.target_data_cache:
            target_data = self.target_data_cache[current_point]
            data_source = "控制器缓存"
        # 3. 再次从控制器直接读取
        else:
            target_data = self._get_target_data_from_controller(current_point, robot_id)
            if target_data:
                # 将从控制器读取的数据缓存起来
                self.target_data_cache[current_point] = target_data
                data_source = "控制器数据"
        # 4. 最后使用Excel缓存数据
        if not target_data:
            target_data = self._get_target_data_from_excel(current_point)
            if target_data:
                data_source = "Excel数据"

        if target_data:
            self.status_bar.showMessage(
                f"执行点位 {self.batch_progress + 1}/{self.total_batch_points}: {current_point} ({data_source})"
            )
            self.target_position = target_data
            self.target_point_entry.setText(current_point)
            self.movement_in_progress = True

            self._start_worker(
                lambda: self.robot.way_point(
                    point_name=current_point,
                    robot_id=robot_id,
                    x=target_data['X'],
                    y=target_data['Y'],
                    z=target_data['Z'],
                    rx=target_data['Rx'],
                    ry=target_data['Ry'],
                    rz=target_data['Rz'],
                    j1=target_data['J1'],
                    j2=target_data['J2'],
                    j3=target_data['J3'],
                    j4=target_data['J4'],
                    j5=target_data['J5'],
                    j6=target_data['J6'],
                    velocity=speed,
                    acc=acc,
                    move_type=move_type,
                    use_joint=use_joint
                ),
                callback=self._on_waypoint_executed
            )
        else:
            # 控制器无数据，查Excel缓存
            excel_data = self._get_target_data_from_excel(current_point)
            if excel_data:
                self.status_bar.showMessage(
                    f"执行点位 {self.batch_progress + 1}/{self.total_batch_points}: {current_point} (Excel数据)"
                )
                self.target_position = excel_data
                self.target_point_entry.setText(current_point)
                self.movement_in_progress = True

                self._start_worker(
                    lambda: self.robot.way_point(
                        point_name=current_point,
                        robot_id=robot_id,
                        x=excel_data['X'],
                        y=excel_data['Y'],
                        z=excel_data['Z'],
                        rx=excel_data['Rx'],
                        ry=excel_data['Ry'],
                        rz=excel_data['Rz'],
                        j1=excel_data['J1'],
                        j2=excel_data['J2'],
                        j3=excel_data['J3'],
                        j4=excel_data['J4'],
                        j5=excel_data['J5'],
                        j6=excel_data['J6'],
                        velocity=speed,
                        acc=acc,
                        move_type=move_type,
                        use_joint=use_joint
                    ),
                    callback=self._on_waypoint_executed
                )
            else:
                QMessageBox.warning(
                    self, "批量执行错误",
                    f"点位 '{current_point}' 不存在于控制器和Excel缓存中\n已跳过该点位"
                )
                self.batch_mutex.lock()
                self.batch_progress += 1
                progress = int(self.batch_progress / self.total_batch_points * 100)
                self.progress_bar.setValue(progress)
                self.batch_mutex.unlock()
                self.check_next_point_confirmation()

    def _on_waypoint_executed(self, result):
        """处理单个点位运动完成后的回调"""
        success = result[0] if isinstance(result, tuple) else result
        error_info = result[1] if isinstance(result, tuple) and len(result) > 1 else "无详细信息"
        
        if success:
            # 运动命令已发送成功，等待机器人到达目标位置
            self.wait_for_position_reached()
        else:
            # 运动命令发送失败
            current_point = self.batch_points[self.batch_progress] if self.batch_progress < len(self.batch_points) else "未知"
            reply = QMessageBox.warning(
                self, "运动失败",
                f"点位 {current_point} 运动失败{error_info}是否继续执行剩余点位？",
                QMessageBox.Yes | QMessageBox.No, QMessageBox.No
            )

            if reply == QMessageBox.Yes:
                self.batch_mutex.lock()
                self.batch_progress += 1
                progress = int(self.batch_progress / self.total_batch_points * 100)
                self.progress_bar.setValue(progress)
                self.batch_mutex.unlock()

                self.check_next_point_confirmation()
            else:
                self._finish_batch_execution()
                self.status_bar.showMessage(
                    f"批量执行已取消，已完成 {self.batch_progress}/{self.total_batch_points} 个点位")

    def export_to_excel(self):
        """将表格数据导出到Excel，并设置默认文件名"""
        if self.point_data_table.rowCount() == 0:
            QMessageBox.information(self, "提示", "表格中没有数据可导出")
            return

        # 生成默认文件名
        current_date = time.strftime("%Y%m%d")
        default_filename = f"机器人点位数据_{current_date}.xlsx"

        filename, _ = QFileDialog.getSaveFileName(
            self, "导出Excel文件", default_filename, "Excel文件 (*.xlsx)"
        )
        if not filename:
            return

        try:
            workbook = openpyxl.Workbook()
            sheet = workbook.active
            # 写入标题行
            headers = [
                "点位名称", "J1(°)", "J2(°)", "J3(°)", "J4(°)", "J5(°)", "J6(°)",
                "X(mm)", "Y(mm)", "Z(mm)", "Rx(°)", "Ry(°)", "Rz(°)"
            ]
            sheet.append(headers)

            # 写入表格数据
            row_count = self.point_data_table.rowCount()
            self.progress_bar.setVisible(True)

            for row_idx in range(row_count):
                row_data = []
                for col_idx in range(1, 14):  # 从第2列开始（索引1）到第14列
                    item = self.point_data_table.item(row_idx, col_idx)
                    row_data.append(item.text() if item else "")
                sheet.append(row_data)

                # 更新进度
                progress = int((row_idx + 1) / row_count * 100)
                self.progress_bar.setValue(progress)

            workbook.save(filename)
            self.status_bar.showMessage(f"成功导出 {row_count} 个点位数据到 {filename}")
            QMessageBox.information(self, "导出成功", f"已成功导出 {row_count} 个点位数据到:\n{filename}")
        except Exception as e:
            import traceback
            traceback.print_exc()
            QMessageBox.warning(self, "导出失败", f"保存Excel时出错: {str(e)}")
        finally:
            self.progress_bar.setVisible(False)
    def _on_target_data_loaded(self, target_data, point_name, speed, acc, move_type, robot_id, use_joint):
        """目标点位数据加载完成后的回调"""
        if not target_data:
            QMessageBox.warning(self, "数据错误", f"无法获取点位 {point_name} 的数据 (Excel和控制器中都未找到)")

            # 询问是否跳过此点位
            reply = QMessageBox.question(
                self, "数据错误",
                f"无法获取点位 {point_name} 的数据，是否跳过此点位？",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.Yes
            )

            if reply == QMessageBox.Yes:
                self.batch_mutex.lock()
                self.batch_progress += 1
                progress = int(self.batch_progress / self.total_batch_points * 100)
                self.progress_bar.setValue(progress)
                self.batch_mutex.unlock()

                self.check_next_point_confirmation()
            else:
                self._finish_batch_execution()

            return

        # 保存目标位置用于到达检测
        self.target_position = target_data
        self.target_point_entry.setText(point_name)
        self.movement_in_progress = True

        # 执行运动
        self._start_worker(
            lambda: self.robot.way_point(
                point_name=point_name,
                robot_id=robot_id,
                velocity=speed,
                acc=acc,
                radius=0.0,
                move_type=move_type,
                use_joint=use_joint
            ),
            callback=self.on_batch_movement_result
        )
    def on_batch_movement_result(self, success):
        """处理批量执行中的单个点位运动结果
        
        参数说明：
        - success: 运动是否成功
        
        功能说明：
        - 处理单个点位的运动结果
        - 运动成功时等待机器人到达目标位置
        - 运动失败时提供继续或停止选项
        - 更新批量执行进度
        """
        # 锁定互斥锁获取当前进度信息
        self.batch_mutex.lock()
        current_progress = self.batch_progress
        current_point = self.batch_points[current_progress] if current_progress < len(self.batch_points) else "未知"
        self.batch_mutex.unlock()

        if success:
            # 等待机器人到达目标位置
            self.wait_for_position_reached()
        else:
            # 运动失败
            reply = QMessageBox.warning(
                self, "运动失败",
                f"点位 {current_point} 运动失败，是否继续执行剩余点位？",
                QMessageBox.Yes | QMessageBox.No, QMessageBox.No
            )

            if reply == QMessageBox.Yes:
                self.batch_mutex.lock()
                self.batch_progress += 1
                progress = int(self.batch_progress / self.total_batch_points * 100)
                self.progress_bar.setValue(progress)
                self.batch_mutex.unlock()

                self.check_next_point_confirmation()
            else:
                self._finish_batch_execution()
                self.status_bar.showMessage(
                    f"批量执行已取消，已完成 {current_progress}/{self.total_batch_points} 个点位")

    def wait_for_position_reached(self):
        """等待机器人到达目标位置"""
        # 启用位置监控 - 移除对auto_refresh_check的依赖
        # 因为我们现在总是后台自动刷新，所以不需要这个条件判断
        self.position_timer.start()

        # 启动位置检查定时器
        self.position_check_timer.start(100)  # 每100ms检查一次

    def check_batch_position_status(self):
        """检查批量执行中是否到达当前点位
        
        实现了动态位置检查间隔算法，提高系统性能：
        - 初始检查间隔为100毫秒
        - 每未到达目标位置一次，检查间隔增加50毫秒
        - 最大检查间隔为500毫秒
        - 到达目标位置后，重置检查间隔为100毫秒
        
        这种实现方式可以平衡实时性和系统资源消耗，避免不必要的高频检查。
        """
        if not self.movement_in_progress:
            # 已到达目标位置，更新进度并检查是否需要确认执行下一个
            self.batch_mutex.lock()
            self.batch_progress += 1
            progress = int(self.batch_progress / self.total_batch_points * 100)
            self.progress_bar.setValue(progress)
            self.batch_mutex.unlock()

            # 检查下一个点位是否需要确认
            self.check_next_point_confirmation()
            # 重置位置检查间隔
            self.position_check_interval = 100
        else:
            # 未到达，继续检查，但动态调整检查间隔
            self.position_check_interval = min(self.position_check_interval + 50, self.position_check_max_interval)
            self.position_check_timer.start(self.position_check_interval)

    def _finish_batch_execution(self):
        """完成批量执行清理工作
        
        功能说明：
        - 清理批量执行相关的所有变量和状态
        - 停止所有相关的定时器
        - 重置进度条和状态信息
        - 清空批量预加载数据
        - 重置位置检查间隔为默认值
        - 显示执行结果信息
        """
        self.batch_mutex.lock()
        total = self.total_batch_points
        completed = self.batch_progress
        self.batch_progress = 0
        self.total_batch_points = 0
        self.batch_points = []
        self.batch_params = None
        self.batch_mutex.unlock()

        self.position_check_timer.stop()
        self.progress_bar.setVisible(False)
        self.movement_in_progress = False
        # 清空批量预加载数据
        self.batch_preloaded_data.clear()
        # 重置位置检查间隔
        self.position_check_interval = 100

        QMessageBox.information(
            self, "批量执行完成",
            f"已完成 {completed}/{total} 个点位的运动",
            QMessageBox.Ok
        )
        self.status_bar.showMessage(f"批量执行完成，共 {total} 个点位，已完成 {completed} 个")

    def update_fsm_status(self):
        """更新状态机状态显示，修复参数传递错误"""
        if not self.connected or not self.robot:
            self.fsm_label.setText("状态机: --")
            return

        # 检查是否已有状态机更新任务在运行
        if self.fsm_update_running:
            return

        robot_id = int(self.robot_id_combo.currentText())
        # 标记状态机更新任务开始
        self.fsm_update_running = True
        # 直接传递方法和参数，避免lambda函数的命名问题
        self._start_worker(
            self.robot.read_current_fsm,
            robot_id,
            callback=self.on_fsm_update_result
        )

    def _get_target_data_from_controller(self, point_name, robot_id):
        """从机器人控制器读取点位数据
        
        直接从机器人控制器读取指定名称的点位数据。
        该方法会调用RobotController的read_point_by_name方法获取实时点位数据。
        
        Args:
            point_name: 要获取的点位名称
            robot_id: 机器人ID
            
        Returns:
            Dict[str, float]: 包含点位坐标数据的字典，如果读取失败或未连接控制器则返回None
        
        数据结构：
        {"X": float, "Y": float, "Z": float, "Rx": float, "Ry": float, "Rz": float, 
         "J1": float, "J2": float, "J3": float, "J4": float, "J5": float, "J6": float}
        
        依赖条件：
        - 机器人控制器必须处于已连接状态(self.connected = True)
        - 机器人实例必须存在(self.robot)
        """
        if not self.connected or not self.robot:
            return None
        return self.robot.read_point_by_name(point_name, robot_id)

    def on_fsm_update_result(self, result):
        """处理状态机更新结果"""
        # 无论结果如何，都标记状态机更新任务完成
        self.fsm_update_running = False
        
        if not result:
            self.fsm_label.setText("状态机: 错误")
            return

        if result['success']:
            # 显示状态机值，并根据不同状态设置不同颜色
            fsm_value = result['fsm']
            self.fsm_label.setText(f"状态机: {fsm_value}")

            # 根据常见状态机值设置颜色
            if fsm_value == 34:  # 假设34是运行状态
                self.fsm_label.setStyleSheet("color: green; font-weight: bold;")
            elif fsm_value in [0, 1]:  # 假设0和1是待机状态
                self.fsm_label.setStyleSheet("color: blue;")
            else:  # 其他状态
                self.fsm_label.setStyleSheet("color: #333333;")
        else:
            # 显示错误信息
            error_code = result.get('error_code', '未知')
            self.fsm_label.setText(f"状态机: 错误({error_code})")
            self.fsm_label.setStyleSheet("color: red;")

    # 表格操作功能
    def filter_table_points(self, text):
        """根据输入文本过滤表格中的点位"""
        text = text.lower()
        for row in range(self.point_data_table.rowCount()):
            item = self.point_data_table.item(row, 1)
            if item:
                visible = text in item.text().lower()
                self.point_data_table.setRowHidden(row, not visible)

    def on_table_cell_clicked(self, row, column):
        """表格单元格点击事件，自动选中整行并填充点位名称"""
        # 如果点击的是勾选列，则切换勾选状态
        if column == 0:
            item = self.point_data_table.item(row, 0)
            if item:
                current_state = item.checkState()
                new_state = Qt.Checked if current_state == Qt.Unchecked else Qt.Unchecked
                item.setCheckState(new_state)

            # 检查是否所有行都被勾选，更新全选按钮状态
            all_checked = True
            for r in range(self.point_data_table.rowCount()):
                item = self.point_data_table.item(r, 0)
                if not (item and item.checkState() == Qt.Checked):
                    all_checked = False

            self.select_all_btn.setText("取消全选" if all_checked else "全选")
            return

        # 否则执行原有逻辑
        self.point_data_table.selectRow(row)
        point_name_item = self.point_data_table.item(row, 1)
        if point_name_item:
            point_name = point_name_item.text()
            self.target_point_entry.setText(point_name)

            # 添加选中行的动画效果
            for col in range(self.point_data_table.columnCount()):
                item = self.point_data_table.item(row, col)
                if item:
                    item.setBackground(QColor(217, 232, 251))

            # 1秒后恢复背景色
            QTimer.singleShot(1000, lambda: self.reset_table_row_colors(row))

    def reset_table_row_colors(self, row):
        """恢复表格行的背景色"""
        for col in range(self.point_data_table.columnCount()):
            item = self.point_data_table.item(row, col)
            if item:
                if row % 2 == 0:
                    item.setBackground(QColor(255, 255, 255))
                else:
                    item.setBackground(QColor(249, 249, 249))

    def select_target_from_table(self):
        """从表格中选择目标点位"""
        # 优先选择勾选的行
        checked_rows = []
        for row in range(self.point_data_table.rowCount()):
            item = self.point_data_table.item(row, 0)
            if item and item.checkState() == Qt.Checked:
                checked_rows.append(row)

        if checked_rows:
            # 如果有勾选的行，选择第一行
            row = checked_rows[0]
            point_name_item = self.point_data_table.item(row, 1)
            if point_name_item:
                self.target_point_entry.setText(point_name_item.text())
            return

        # 如果没有勾选的行，使用原来的选中行逻辑
        selected_rows = self.point_data_table.selectionModel().selectedRows()
        if not selected_rows:
            QMessageBox.warning(self, "未选择", "请先在表格中选择一个点位或勾选一个点位")
            return

        row = selected_rows[0].row()
        point_name_item = self.point_data_table.item(row, 1)
        if point_name_item:
            self.target_point_entry.setText(point_name_item.text())

    def delete_selected_rows(self):
        """删除表格中选中的行或勾选的行"""
        # 先检查是否有勾选的行
        checked_rows = []
        for row in range(self.point_data_table.rowCount()):
            item = self.point_data_table.item(row, 0)
            if item and item.checkState() == Qt.Checked:
                checked_rows.append(row)

        # 如果有勾选的行，删除勾选的行
        if checked_rows:
            # 确认删除
            reply = QMessageBox.question(
                self, "确认删除",
                f"确定要删除选中的 {len(checked_rows)} 行数据吗？",
                QMessageBox.Yes | QMessageBox.No, QMessageBox.No
            )

            if reply == QMessageBox.Yes:
                # 从后往前删除，避免索引问题
                for row in sorted(checked_rows, reverse=True):
                    self.point_data_table.removeRow(row)
            return

        # 否则使用原来的选中行逻辑
        selected_rows = set()
        for item in self.point_data_table.selectedItems():
            selected_rows.add(item.row())

        if not selected_rows:
            QMessageBox.information(self, "提示", "请先选择要删除的行或勾选要删除的行")
            return

        # 确认删除
        reply = QMessageBox.question(
            self, "确认删除",
            f"确定要删除选中的 {len(selected_rows)} 行数据吗？",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            # 从后往前删除，避免索引问题
            for row in sorted(selected_rows, reverse=True):
                self.point_data_table.removeRow(row)

    def clear_table(self):
        """清空表格数据"""
        if self.point_data_table.rowCount() == 0:
            return

        reply = QMessageBox.question(
            self, "确认清空", "确定要清空所有表格数据吗？",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.point_data_table.setRowCount(0)

    # 连接控制
    # toggle_connection方法已移除，连接功能已移至主页面的连接设置标签页

    # on_connection_result方法已移除，连接功能已移至主页面的连接设置标签页

    # 运动控制
    def execute_movement(self):
        """执行运动命令，与批量执行保持相同的数据获取流程"""
        if not self.connected:
            QMessageBox.warning(self, "未连接", "请先连接机器人")
            return

        point_name = self.target_point_entry.text()
        if not point_name:
            QMessageBox.warning(self, "输入错误", "请输入或选择目标点位")
            return

        # 获取运动参数（与批量执行参数处理一致）
        try:
            speed = float(self.speed_entry.text())
            acc = float(self.acc_entry.text())
            move_type = self.move_type.checkedId()
            robot_id = int(self.robot_id_combo.currentText())
            use_joint = self.use_joint_group.checkedId()
            # 更新容差值
            self.position_tolerance = float(self.tolerance_entry.text())
        except ValueError:
            QMessageBox.critical(self, "输入错误", "速度、加速度和容差必须是数字")
            return

        # 直接使用Excel缓存数据（与批量执行逻辑一致）
        excel_data = self._get_target_data_from_excel(point_name)
        self._on_single_move_target_data_loaded(excel_data, point_name, speed, acc, move_type, robot_id, use_joint)

    def _on_single_move_target_data_loaded(self, target_data, point_name, speed, acc, move_type, robot_id, use_joint):
        # 只有当没有提供数据时，才尝试从控制器读取
        if not target_data:
            target_data = self._get_target_data_from_controller(point_name, robot_id)
        if target_data:
            self.target_position = target_data
            self.status_bar.showMessage(f"已使用控制器中的点位数据: {point_name}")
            self._check_simulation_and_execute(point_name, speed, acc, move_type, robot_id, use_joint)
        else:
            # 控制器无数据，再查Excel缓存
            excel_data = self._get_target_data_from_excel(point_name)
            if excel_data:
                self.target_position = excel_data
                self.status_bar.showMessage(f"已使用Excel中的点位数据: {point_name}")
                self._check_simulation_and_execute(point_name, speed, acc, move_type, robot_id, use_joint)
            else:
                QMessageBox.warning(
                    self, "数据缺失",
                    f"点位 '{point_name}' 不存在于控制器和Excel缓存中，或数据无效！\n"
                    "请先从控制器读取该点位或导入包含该点位的Excel文件。"
                )
                self.movement_in_progress = False  # 确保状态正确

    # 检查模拟状态并执行
    def _check_simulation_and_execute(self, point_name, speed, acc, move_type, robot_id, use_joint):
        """检查模拟状态并执行运动（提取公共逻辑）"""
        self._start_worker(
            self.robot.is_simulation,
            callback=lambda result: self._on_simulation_check_result(
                result, point_name, speed, acc, move_type, robot_id, use_joint
            )
        )

    def _on_simulation_check_result(self, simulation_state, point_name, speed, acc, move_type, robot_id, use_joint):
        """处理模拟状态检查结果并决定是否继续运动"""
        if simulation_state is None:
            # 检查失败
            QMessageBox.warning(
                self,
                "检查失败",
                "无法获取机器人模拟状态，请检查连接后重试",
                QMessageBox.Ok
            )
            return

        if simulation_state == 0:
            # 真实机器人，需要更严格的确认
            reply = QMessageBox.warning(
                self,
                "真实机器人警告",
                "当前连接的是真实机器人！执行运动可能存在安全风险。\n"
                "请确保机器人工作区域安全，无人员和障碍物。\n"
                "是否继续执行运动？",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )

            if reply != QMessageBox.Yes:
                return
        else:
            # 模拟机器人，常规确认
            reply = QMessageBox.question(
                self, "确认运动",
                f"确认执行{'关节' if move_type == 0 else '直线'}运动到点位 {point_name}?\n"
                f"速度: {speed}%, 加速度: {acc}°/s², 容差: {self.position_tolerance}",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )

            if reply != QMessageBox.Yes:
                return

        # 确认通过，执行运动 - 修复：使用lambda传递所有参数
        self.movement_in_progress = True
        # 确保位置监控已启动

        self.position_timer.start()

        # 使用lambda函数包装所有参数
        self._start_worker(
            lambda: self.robot.way_point(
                point_name=point_name,
                robot_id=robot_id,
                x=self.target_position['X'],
                y=self.target_position['Y'],
                z=self.target_position['Z'],
                rx=self.target_position['Rx'],
                ry=self.target_position['Ry'],
                rz=self.target_position['Rz'],
                j1=self.target_position['J1'],
                j2=self.target_position['J2'],
                j3=self.target_position['J3'],
                j4=self.target_position['J4'],
                j5=self.target_position['J5'],
                j6=self.target_position['J6'],
                velocity=speed,
                acc=acc,
                move_type=move_type,
                use_joint=use_joint
            ),
            callback=self.on_movement_result
        )

    def on_movement_result(self, success):
        """处理运动结果并显示反馈弹窗"""
        if success:
            message = "运动命令已发送，机器人正在执行运动"
            # 显示成功弹窗
            QMessageBox.information(
                self,
                "运动命令已发送",
                message,
                QMessageBox.Ok
            )
        else:
            message = "发送运动命令失败，请检查点位数据和机器人状态"
            # 显示失败弹窗
            QMessageBox.warning(
                self,
                "运动命令发送失败",
                message,
                QMessageBox.Ok
            )
            self.movement_in_progress = False

            self.position_timer.stop()

    def stop_movement(self):
        """停止运动"""
        if not self.connected:
            QMessageBox.warning(self, "未连接", "请先连接机器人")
            return

        # 停止位置监控
        self.movement_in_progress = False
        self.position_check_timer.stop()
        # 移除对auto_refresh_check的依赖
        # 改为始终停止位置定时器，因为我们会在需要时自动启动它
        self.position_timer.stop()

        self.position_status_label.setText("位置状态: 已停止")
        self.position_status_label.setStyleSheet("color: red; font-weight: bold;")

        # 停止当前工作线程
        self._stop_current_worker()

        # 重置批量执行状态
        self._finish_batch_execution()

        # 发送停止命令
        self._start_worker(self._send_stop_command, callback=self.on_stop_result)

    def _send_stop_command(self):
        """发送停止命令"""
        response = self.robot.send_command("GrpStop,0,")  # 假设的停止命令
        return response and "OK" in response

    def on_stop_result(self, success):
        """处理停止结果"""
        if success:
            self.status_bar.showMessage("已发送停止命令")
        else:
            self.status_bar.showMessage("发送停止命令失败")

    # 数据导入导出
    def read_points_from_controller(self):
        """从机器人控制器读取点位数据并展示到表格"""
        if not self.connected:
            QMessageBox.warning(self, "未连接", "请先连接机器人")
            return

        # 如果已有加载线程在运行，则先停止
        self._stop_data_loading()

        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.read_from_controller_btn.setEnabled(False)
        self.cancel_load_btn.setEnabled(True)
        self.status_bar.showMessage("正在获取点位列表...")

        # 添加加载中对话框
        self.loading_dialog = QProgressDialog("正在加载点位数据...", "取消", 0, 100, self)
        self.loading_dialog.setWindowModality(Qt.WindowModal)  # 设置为模态窗口
        self.loading_dialog.setMinimumDuration(0)  # 立即显示对话框
        self.loading_dialog.setValue(0)
        self.loading_dialog.canceled.connect(self._stop_data_loading)  # 连接取消信号
        self.loading_dialog.show()

        robot_id = int(self.robot_id_combo.currentText())
        self._start_worker(
            self.robot.read_point_list,
            robot_id,
            callback=lambda point_list: self._on_point_list_loaded(point_list, robot_id)
        )


    def _on_point_list_loaded(self, point_list, robot_id):
        """点位列表加载完成后的回调"""
        if not point_list:
            self.progress_bar.setVisible(False)
            self.read_from_controller_btn.setEnabled(True)
            self.cancel_load_btn.setEnabled(False)
            # 关闭加载对话框
            if hasattr(self, 'loading_dialog'):
                try:
                    self.loading_dialog.close()
                    del self.loading_dialog
                except AttributeError:
                    pass
            QMessageBox.information(self, "提示", "未获取到点位列表数据")
            return

        # 更新加载对话框
        if hasattr(self, 'loading_dialog'):
            self.loading_dialog.setRange(0, len(point_list))
            self.loading_dialog.setValue(0)
            self.loading_dialog.setLabelText("正在加载点位详细数据...")

        # 显示获取到的点位数量
        self.status_bar.showMessage(f"共发现 {len(point_list)} 个点位，正在加载详细数据...")

        # 创建专用的数据加载线程
        self.data_loading_thread = DataLoadingThread(point_list, robot_id, self.robot)
        
        # 连接信号
        self.data_loading_thread.signal_result.connect(lambda results: self._on_all_points_loaded(results, point_list))
        self.data_loading_thread.signal_progress.connect(self.progress_bar.setValue)
        
        # 连接进度信号到加载对话框
        def update_loading_dialog_progress(progress):
            if hasattr(self, 'loading_dialog'):
                self.loading_dialog.setValue(progress)
                # 更新标签显示
                percentage = min(int((progress / len(point_list)) * 100), 100)  # 确保百分比不超过100%
                if percentage < 50:
                    self.loading_dialog.setLabelText(f"正在加载点位数据... {percentage}%")
                elif percentage < 80:
                    self.loading_dialog.setLabelText(f"正在处理点位数据... {percentage}%")
                else:
                    self.loading_dialog.setLabelText(f"加载完成，正在关闭对话框... {percentage}%")
        
        self.data_loading_thread.signal_progress.connect(update_loading_dialog_progress)
        self.data_loading_thread.signal_status.connect(self.status_bar.showMessage)
        
        # 启动线程
        self.data_loading_thread.start()

    def _on_all_points_loaded(self, results, original_point_list):
        """所有点位数据加载完成后的回调"""
        # 关闭加载对话框
        if hasattr(self, 'loading_dialog'):
            try:
                self.loading_dialog.close()
                del self.loading_dialog
            except AttributeError:
                pass
        
        # 清空表格原有数据
        self.point_data_table.setRowCount(0)

        if not results or not results.get('loaded'):
            self.progress_bar.setVisible(False)
            self.read_from_controller_btn.setEnabled(True)
            self.cancel_load_btn.setEnabled(False)
            
            message = "未能加载任何点位数据"
            if results and results.get('failed'):
                message += f" 失败点位: {', '.join(results['failed'])}"
            
                QMessageBox.warning(self, "加载失败", message)
            return


        # 获取成功加载的点位数据
        loaded_points = results['loaded']

        # 优化表格填充：禁用UI更新，批量插入行，然后再启用UI更新
        self.point_data_table.setUpdatesEnabled(False)
        self.point_data_table.setRowCount(len(loaded_points))
        
        for row_idx, (point_name, point_data) in enumerate(loaded_points):
            # 添加勾选框（第一列）
            check_item = QTableWidgetItem()
            check_item.setFlags(Qt.ItemIsUserCheckable | Qt.ItemIsEnabled)
            check_item.setCheckState(Qt.Unchecked)
            self.point_data_table.setItem(row_idx, 0, check_item)

            # 填充点位名称（第二列）
            self.point_data_table.setItem(row_idx, 1, QTableWidgetItem(point_name))

            # 填充关节坐标等数据
            self.point_data_table.setItem(row_idx, 2, QTableWidgetItem(f"{point_data['J1']:.2f}"))
            self.point_data_table.setItem(row_idx, 3, QTableWidgetItem(f"{point_data['J2']:.2f}"))
            self.point_data_table.setItem(row_idx, 4, QTableWidgetItem(f"{point_data['J3']:.2f}"))
            self.point_data_table.setItem(row_idx, 5, QTableWidgetItem(f"{point_data['J4']:.2f}"))
            self.point_data_table.setItem(row_idx, 6, QTableWidgetItem(f"{point_data['J5']:.2f}"))
            self.point_data_table.setItem(row_idx, 7, QTableWidgetItem(f"{point_data['J6']:.2f}"))

            # 填充笛卡尔坐标
            self.point_data_table.setItem(row_idx, 8, QTableWidgetItem(f"{point_data['X']:.2f}"))
            self.point_data_table.setItem(row_idx, 9, QTableWidgetItem(f"{point_data['Y']:.2f}"))
            self.point_data_table.setItem(row_idx, 10, QTableWidgetItem(f"{point_data['Z']:.2f}"))
            self.point_data_table.setItem(row_idx, 11, QTableWidgetItem(f"{point_data['Rx']:.2f}"))
            self.point_data_table.setItem(row_idx, 12, QTableWidgetItem(f"{point_data['Ry']:.2f}"))
            self.point_data_table.setItem(row_idx, 13, QTableWidgetItem(f"{point_data['Rz']:.2f}"))
        
        self.point_data_table.setUpdatesEnabled(True)

        # 完成加载
        self.progress_bar.setVisible(False)
        self.read_from_controller_btn.setEnabled(True)
        self.cancel_load_btn.setEnabled(False)

        # 显示加载结果统计
        success_count = len(results['loaded'])
        total_count = len(original_point_list)
        failed_count = total_count - success_count

        message = f"点位数据加载完成: 共 {total_count} 个点位，成功 {success_count} 个"
        if failed_count > 0:
            message += f"，失败 {failed_count} 个"

        self.status_bar.showMessage(message)

        if failed_count > 0:
            QMessageBox.warning(
                self, "部分点位加载失败",
                f"共 {total_count} 个点位，成功加载 {success_count} 个，失败 {failed_count} 个。\n"
                "请检查网络连接或尝试重新加载。",
                QMessageBox.Ok
            )
        if failed_count == 0 and success_count > 0:
            QMessageBox.information(
                self, "加载完成",
                f"共成功加载 {success_count} 个点位数据！",
                QMessageBox.Ok
            )

    def cancel_data_loading(self):
        """取消正在进行的数据加载"""
        if self.data_loading_thread and self.data_loading_thread.isRunning():
            self.data_loading_thread.stop()
            self.status_bar.showMessage("正在取消数据加载...")

            # 等待线程结束
            if not self.data_loading_thread.wait(2000):
                self.data_loading_thread.terminate()

            self.data_loading_thread = None

        self.progress_bar.setVisible(False)
        self.read_from_controller_btn.setEnabled(True)
        self.cancel_load_btn.setEnabled(False)
        self.status_bar.showMessage("数据加载已取消")

    def _stop_data_loading(self):
        """停止数据加载线程"""
        if hasattr(self, 'data_loading_thread') and self.data_loading_thread:
            self.data_loading_thread.stop()
            self.data_loading_thread = None
        
        # 关闭加载对话框
        if hasattr(self, 'loading_dialog'):
            self.loading_dialog.close()
            del self.loading_dialog

    def validate_and_extract_excel_data(self, point_name):
        """验证并提取Excel中的点位数据，确保数据有效"""
        if point_name not in self.point_data_cache:
            return None, f"点位 '{point_name}' 未在Excel中找到"

        point_data = self.point_data_cache[point_name]

        # 检查数据是否全为0
        if all(v == 0 for v in point_data.values()):
            return None, f"点位 '{point_name}' 数据全为0，无效"

        # 检查关键坐标是否存在
        required_keys = ['X', 'Y', 'Z', 'Rx', 'Ry', 'Rz', 'J1', 'J2', 'J3', 'J4', 'J5', 'J6']
        for key in required_keys:
            if key not in point_data:
                return None, f"点位 '{point_name}' 缺少必要坐标: {key}"

        return point_data, "数据有效"
    def import_from_excel(self):
        """从Excel导入点位数据并存储到缓存"""
        self.logger.info("[POINT] Excel导入按钮被点击")
        filename, _ = QFileDialog.getOpenFileName(
            self, "导入Excel文件", "", "Excel文件 (*.xlsx; *.xls)"
        )

        if not filename:
            self.logger.info("[POINT] 用户取消了文件选择")
            return

        self.logger.info(f"[POINT] 用户选择了文件: {filename}")
        # 显示进度条
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.statusBar().showMessage("正在导入Excel数据...")

        # 将Excel导入操作移到WorkerThread中执行
        self.logger.info("[POINT] 开始WorkerThread执行Excel导入")
        self._start_worker(
            lambda: self._import_excel_data(filename),
            callback=self._on_excel_imported
        )

    def _import_excel_data(self, filename):
        """在WorkerThread中执行Excel导入操作"""
        from openpyxl import load_workbook
        
        valid_points = []
        valid_count = 0
        invalid_count = 0

        try:
            self.logger.info(f"[POINT] 开始读取Excel文件: {filename}")
            # 使用只读模式提高大文件读取性能
            workbook = load_workbook(filename, read_only=True, data_only=True)
            sheet = workbook.active
            
            # 获取总行数
            row_count = sheet.max_row
            self.logger.info(f"[POINT] Excel文件总行数: {row_count}")
            
            # 读取Excel行数据，跳过标题行
            for idx, row in enumerate(sheet.iter_rows(min_row=2, values_only=True)):
                self.logger.info(f"[POINT] 处理第{idx+2}行数据: {row}")
                # 确保行数据足够
                if len(row) < 13:  # 点位名称 + 12个坐标值
                    self.logger.warning(f"[POINT] 第{idx+2}行数据不足13列，跳过")
                    invalid_count += 1
                    continue

                # 提取点位名称和坐标值
                point_name = str(row[0]) if row[0] else f"未知点位_{idx + 1}"

                # 尝试转换坐标值为浮点数
                try:
                    coords = {
                        'J1': float(row[1]) if row[1] is not None else 0.0,
                        'J2': float(row[2]) if row[2] is not None else 0.0,
                        'J3': float(row[3]) if row[3] is not None else 0.0,
                        'J4': float(row[4]) if row[4] is not None else 0.0,
                        'J5': float(row[5]) if row[5] is not None else 0.0,
                        'J6': float(row[6]) if row[6] is not None else 0.0,
                        'X': float(row[7]) if row[7] is not None else 0.0,
                        'Y': float(row[8]) if row[8] is not None else 0.0,
                        'Z': float(row[9]) if row[9] is not None else 0.0,
                        'Rx': float(row[10]) if row[10] is not None else 0.0,
                        'Ry': float(row[11]) if row[11] is not None else 0.0,
                        'Rz': float(row[12]) if row[12] is not None else 0.0,
                    }
                    self.logger.info(f"[POINT] 第{idx+2}行坐标转换成功: {coords}")
                except ValueError as e:
                    self.logger.error(f"[POINT] 第{idx+2}行坐标转换失败: {str(e)}")
                    invalid_count += 1
                    continue
                
                # 增强数据验证：检查是否全为0或异常值
                if all(v == 0 for v in coords.values()):
                    self.logger.warning(f"[POINT] 第{idx+2}行所有坐标值为0，跳过")
                    invalid_count += 1
                    continue
                
                # 检查坐标值是否在合理范围内（根据工业机器人的常见范围）
                joint_valid = all(-360 <= coords[f'J{i}'] <= 360 for i in range(1, 7))
                cartesian_valid = all(-2000 <= coords[axis] <= 2000 for axis in ['X', 'Y', 'Z'])
                rotation_valid = all(-360 <= coords[axis] <= 360 for axis in ['Rx', 'Ry', 'Rz'])
                
                if not joint_valid:
                    self.logger.warning(f"[POINT] 第{idx+2}行关节坐标超出范围: {[coords[f'J{i}'] for i in range(1, 7)]}")
                if not cartesian_valid:
                    self.logger.warning(f"[POINT] 第{idx+2}行笛卡尔坐标超出范围: {[coords[axis] for axis in ['X', 'Y', 'Z']]}")
                if not rotation_valid:
                    self.logger.warning(f"[POINT] 第{idx+2}行旋转坐标超出范围: {[coords[axis] for axis in ['Rx', 'Ry', 'Rz']]}")
                
                if not (joint_valid and cartesian_valid and rotation_valid):
                    invalid_count += 1
                    continue
                
                valid_points.append((point_name, coords))
                valid_count += 1
                self.logger.info(f"[POINT] 第{idx+2}行数据有效，添加点位: {point_name}")
        
        except Exception as e:
            self.logger.error(f"[POINT] 导入Excel时出错: {str(e)}", exc_info=True)
            return None, f"导入Excel时出错: {str(e)}"
        
        self.logger.info(f"[POINT] Excel导入完成: 成功导入 {valid_count} 个点位，跳过 {invalid_count} 个无效点位")
        return valid_points, f"成功导入 {valid_count} 个点位，跳过 {invalid_count} 个无效点位"

    def _on_excel_imported(self, result):
        """Excel导入完成后的回调处理"""
        self.logger.info(f"[POINT] Excel导入回调收到结果: {result}")
        if result is None:
            self.logger.warning("[POINT] Excel导入结果为空")
            return
            
        valid_points, message = result
        
        if not valid_points:
            self.logger.warning(f"[POINT] Excel导入失败: {message}")
            QMessageBox.warning(self, "导入失败", message)
            self.progress_bar.setVisible(False)
            return
        
        self.logger.info("[POINT] Excel导入成功，开始更新表格和缓存")
        # 清空表格和缓存
        self.point_data_table.setRowCount(0)
        self.point_data_cache.clear()
        
        # 更新缓存和表格
        point_names = []
        for point_name, coords in valid_points:
            self.point_data_cache[point_name] = coords
            point_names.append(point_name)
            
            # 添加到表格
            row_idx = self.point_data_table.rowCount()
            self.point_data_table.insertRow(row_idx)
            
            # 添加勾选框（第一列）
            check_item = QTableWidgetItem()
            check_item.setFlags(Qt.ItemIsUserCheckable | Qt.ItemIsEnabled)
            check_item.setCheckState(Qt.Unchecked)
            self.point_data_table.setItem(row_idx, 0, check_item)
            
            # 填充表格数据
            self.point_data_table.setItem(row_idx, 1, QTableWidgetItem(point_name))
            for i, coord in enumerate(['J1', 'J2', 'J3', 'J4', 'J5', 'J6', 'X', 'Y', 'Z', 'Rx', 'Ry', 'Rz']):
                self.point_data_table.setItem(row_idx, i + 2, QTableWidgetItem(f"{coords[coord]:.2f}"))
        
        # 显示成功信息
        preview = ", ".join(point_names[:5]) + ("..." if len(point_names) > 5 else "")
        self.statusBar().showMessage(f"成功导入 {len(valid_points)} 个点位，执行将优先使用这些数据")
        self.logger.info(f"[POINT] Excel导入完成，显示成功消息: {message}")
        QMessageBox.information(
            self, "导入成功",
            f"已从Excel导入 {len(valid_points)} 个有效点位:\n{preview}\n\n{message}"
        )
        
        # 更新缓存状态
        self._update_cache_status(len(self.point_data_cache))
        
        # 隐藏进度条
        self.progress_bar.setVisible(False)

    def _update_cache_status(self, count):
        """安全更新缓存状态标签，增加多重检查"""
        # 第一层检查：UI元素是否整体有效
        if not self.ui_elements_valid:
            return

        # 第二层检查：标签对象是否存在且有效
        if not hasattr(self, 'cache_status_label') or self.cache_status_label is None:
            return

        # 第三层检查：C++对象是否仍然存在
        try:
            # 尝试访问一个安全的属性来检查对象是否有效
            self.cache_status_label.objectName()
        except RuntimeError:
            # 对象已被销毁
            return

        # 使用QTimer确保在主线程更新
        QTimer.singleShot(0, lambda c=count: self._actually_update_label(c))

    def _actually_update_label(self, count):
        """实际执行标签更新，最后一次检查"""
        # 再次检查对象有效性
        if not self.ui_elements_valid or not hasattr(self, 'cache_status_label') or self.cache_status_label is None:
            return

        try:
            # 尝试执行更新操作
            if count > 0:
                self.cache_status_label.setText(f"Excel数据: {count}个")
                self.cache_status_label.setStyleSheet("color: green;")
                self.statusBar().showMessage(f"成功导入 {count} 个点位数据")
            else:
                self.cache_status_label.setText("Excel数据: 无有效数据")
                self.cache_status_label.setStyleSheet("color: orange;")
                self.statusBar().showMessage("未导入任何有效点位数据")
        except RuntimeError:
            # 如果此时对象已被销毁，捕获异常并忽略
            pass

    def _start_worker(self, target, *args, callback=None, **kwargs):
        """启动工作线程的通用方法，支持直接传递参数"""
        # 检查当前是否已有相同类型的任务在运行
        if self.current_worker and self.current_worker.isRunning():
            # 获取当前任务和新任务的名称
            current_task = self.current_worker.target_func.__name__ if hasattr(self.current_worker.target_func, "__name__") else "未知任务"
            new_task = target.__name__ if hasattr(target, "__name__") else "未知任务"
            
            # 如果是相同类型的任务（主要是位置更新和状态机更新），则跳过创建新线程
            if current_task == new_task:
                return
            # 否则停止当前线程
            self._stop_current_worker()

        # 创建并启动新线程 - 支持传递参数
        self.current_worker = WorkerThread(target, *args, **kwargs)
        if callback:
            self.current_worker.signal_result.connect(callback)
        self.current_worker.start()

    def _stop_current_worker(self):
        """停止当前工作线程"""
        if self.current_worker and self.current_worker.isRunning():
            self.current_worker.stop()
            # 等待线程结束，但设置超时
            if not self.current_worker.wait(1000):
                print("强制终止线程")
                self.current_worker.terminate()
        self.current_worker = None

    def closeEvent(self, event):
        """窗口关闭事件处理，更安全地清理UI元素"""
        # 标记UI元素为无效
        self.ui_elements_valid = False

        # 安全清理缓存状态标签 - 增加多层保护
        if hasattr(self, 'cache_status_label'):
            # 先保存引用并立即清除类属性，防止其他地方再次访问
            label = self.cache_status_label
            self.cache_status_label = None

            if label is not None:
                try:
                    # 尝试检查对象是否仍然有效
                    # 通过访问一个简单属性来验证对象状态
                    label.text()  # 这是一个安全的检查操作

                    # 如果对象有效，执行正常清理
                    parent = label.parent()
                    if parent:
                        parent.removeWidget(label)

                    # 安全删除对象
                    label.deleteLater()
                except RuntimeError:
                    # 对象已被销毁，无需进一步操作
                    pass

        # 停止所有线程和定时器
        for timer_name in ['fsm_timer', 'position_timer', 'position_check_timer']:
            if hasattr(self, timer_name):
                timer = getattr(self, timer_name)
                if timer and hasattr(timer, 'stop'):
                    timer.stop()

        # 停止工作线程
        for worker_method in ['_stop_current_worker', '_stop_data_loading']:
            if hasattr(self, worker_method):
                method = getattr(self, worker_method)
                if callable(method):
                    method()

        # 断开机器人连接
        if hasattr(self, 'robot') and self.robot:
            try:
                self.robot.disconnect()
            except Exception:
                pass  # 忽略断开连接时的可能错误

        event.accept()



# ======================== 基础配置 ========================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("sftp_tool.log", encoding='utf-8')
    ]
)
logger = logging.getLogger("SFTPTool")

# 修复控制台编码 - 添加None检查，避免在PyInstaller窗口应用中崩溃
if sys.stdout is not None and hasattr(sys.stdout, 'encoding') and sys.stdout.encoding != 'utf-8':
    if hasattr(sys.stdout, 'buffer'):
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
if sys.stderr is not None and hasattr(sys.stderr, 'encoding') and sys.stderr.encoding != 'utf-8':
    if hasattr(sys.stderr, 'buffer'):
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')


# 全局样式配置
class StyleConfig:
    """界面样式配置类"""
    # 颜色配置
    PRIMARY_COLOR = "#2D7DFF"  # 主色调：专业蓝
    PRIMARY_DARK = "#1A5DC9"  # 主色调加深版（用于进度条渐变）
    SECONDARY_COLOR = "#34C759"  # 成功绿
    WARNING_COLOR = "#FF9500"  # 警告橙
    DANGER_COLOR = "#FF3B30"  # 危险红
    INFO_COLOR = "#5AC8FA"  # 信息浅蓝
    BACKGROUND_COLOR = "#F5F7FA"  # 背景浅灰蓝
    CARD_BACKGROUND = "#FFFFFF"  # 卡片白
    TEXT_PRIMARY = "#1D1D1F"  # 主要文本深灰
    TEXT_SECONDARY = "#6E6E73"  # 次要文本中灰
    BORDER_COLOR = "#E5E7EB"  # 边框颜色
    HOVER_COLOR = "#E8F0FE"  # 悬停颜色

    # 字体配置
    FONT_FAMILY = "Microsoft YaHei, Segoe UI, Arial, sans-serif"
    FONT_SIZE_SMALL = 9  # 小字体大小
    FONT_SIZE_NORMAL = 10  # 正常字体大小
    FONT_SIZE_LARGE = 12  # 大字体大小
    FONT_SIZE_TITLE = 16  # 标题字体大小
    FONT_SIZE_H2 = 18  # 二级标题字体大小

    # 布局配置
    BORDER_RADIUS = 6
    PADDING_NORMAL = 8  # 正常内边距
    PADDING_LARGE = 12  # 大内边距


# ======================== 自定义控件 ========================




class CustomProgressBar(QProgressBar):
    """自定义渐变进度条"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumHeight(8)
        self.setMaximumHeight(8)
        self.setTextVisible(False)

    def paintEvent(self, event):
        with QPainter(self) as painter:
            painter.setRenderHint(QPainter.Antialiasing)

            # 绘制背景
            rect = self.rect()
            painter.setBrush(QBrush(QColor(StyleConfig.BORDER_COLOR)))
            painter.setPen(Qt.NoPen)
            painter.drawRoundedRect(rect, 4, 4)

            # 绘制进度
            if self.value() > 0:
                progress_rect = rect.adjusted(0, 0, (self.value() - self.maximum()) * rect.width() / self.maximum(), 0)
                gradient = QLinearGradient(0, 0, rect.width(), 0)
                gradient.setColorAt(0, QColor(StyleConfig.PRIMARY_COLOR))
                gradient.setColorAt(1, QColor(StyleConfig.PRIMARY_DARK))
                painter.setBrush(QBrush(gradient))
                painter.drawRoundedRect(progress_rect, 4, 4)


# ======================== 工具类 ========================
# 直接使用全局线程池实例，替代ThreadPoolManager单例
thread_pool = QThreadPool()
thread_pool.setMaxThreadCount(10)


class ConnectionHealthCheck:
    """连接心跳检测（优化日志输出）"""

    def __init__(self, sftp_client, parent=None):
        self.sftp = sftp_client
        self.parent = parent
        self.last_activity = time.time()
        self.timer = QTimer()
        self.timer.timeout.connect(self.check_connection)
        self.timer.start(30000)  # 改为30秒检测一次，减少刷屏
        self.log_callback = None
        self.quiet_mode = False  # 静默模式：操作时不输出心跳


    def set_log_callback(self, callback):
        """设置日志回调函数"""
        self.log_callback = callback

    def set_quiet_mode(self, quiet):
        """设置静默模式（执行CDS操作时启用）"""
        self.quiet_mode = quiet

    def check_connection(self):
        """检查SFTP连接的健康状态
        
        该方法通过执行SFTP的stat操作来验证连接是否仍然有效。
        在静默模式下不会输出心跳日志，只有当60秒内没有活动时才会进行检测。
        如果检测失败，会尝试断开连接以确保资源释放。
        
        工作原理：
        1. 检查是否处于静默模式，如果是则直接返回
        2. 判断距离上次活动时间是否超过60秒，避免频繁检测
        3. 尝试执行SFTP的stat(".")操作验证连接
        4. 如果成功，更新活动时间并记录正常日志
        5. 如果失败，记录警告日志并尝试断开连接
        
        回调：
            log_callback: 用于记录心跳检测的日志信息
        """
        if self.quiet_mode:
            return  # 静默模式，跳过日志输出

        if time.time() - self.last_activity > 60:  # 60秒无活动才检测
            try:
                self.sftp.stat(".")
                self.last_activity = time.time()
                if self.log_callback:
                    self.log_callback("[INFO] 连接心跳正常", "info")
            except Exception as e:
                if self.log_callback:
                    self.log_callback(f"[WARNING] 连接心跳异常: {str(e)}", "warning")
                if self.parent and hasattr(self.parent, 'disconnect'):
                    self.parent.disconnect()

    def stop(self):
        """停止心跳检测"""
        self.timer.stop()

# 路径处理辅助函数
def normalize_path(path):
    """规范化Linux路径，将Windows风格路径转换为Linux风格并去除重复分隔符
    
    Args:
        path (str): 要规范化的路径字符串
        
    Returns:
        str: 规范化后的Linux风格路径，如果输入为空则返回空字符串
    """
    if not path:
        return ""
    path = path.strip().replace("\\", "/")
    return re.sub(r"//+", "/", path)

def join_paths(*paths):
    """安全拼接路径组件，并确保使用统一的Linux风格路径分隔符
    
    Args:
        *paths: 要拼接的路径组件列表
        
    Returns:
        str: 拼接并规范化后的Linux风格路径
    """
    if not paths:
        return ""
    valid_paths = [str(p) for p in paths if p and str(p).strip()]
    if not valid_paths:
        return ""
    
    # 处理第一个路径
    first = valid_paths[0].strip()
    if first.startswith("/"):
        joined = "/" + first.strip("/")
    else:
        joined = first.strip("/")
    
    # 处理剩余路径
    for p in valid_paths[1:]:
        p = p.strip().strip("/")
        if p:
            joined = f"{joined}/{p}"
    
    return re.sub(r"//+", "/", joined)


# ======================== SFTP任务类 ========================
class SFTPTask(QObject, QRunnable):
    """SFTP传输任务（文件/目录上传下载）"""
    progress_signal = Signal(int)
    log_signal = Signal(str, str)  # (message, log_type)
    total_size_signal = Signal(int)
    file_exists_signal = Signal(str, str)  # (local_path, remote_path)
    file_override_response = Signal(bool)
    finished = Signal()


    def __init__(self, operation, sftp_client, transport,
                 local_path=None, remote_path=None, parent=None):
        QObject.__init__(self, parent)  # 显式调用QObject构造函数（关键）
        QRunnable.__init__(self)
        self.operation = operation
        self.sftp = sftp_client
        self.transport = transport
        self.local_path = local_path
        self.remote_path = remote_path
        self.total_size = 0
        self.transferred_size = 0
        self.override_all = False
        self.skip_all = False
        self.override_choice = None
        self.file_exists_loop = None

    def normalize_remote_path(self, path):
        return normalize_path(path)

    def _remote_file_exists(self, remote_path):
        """检查远程文件是否存在"""
        try:
            self.sftp.stat(remote_path)
            return True, "OK"
        except FileNotFoundError:
            return False
        except Exception as e:
            logger.error(f"[SSH] 检查远程文件存在性出错: {str(e)}")
            return False

    def _local_file_exists(self, local_path):
        """检查本地文件是否存在"""
        return os.path.exists(local_path)

    def _handle_file_exists(self, local_path, remote_path):
        """处理文件覆盖确认"""
        if self.override_all:
            return True, "OK"
        if self.skip_all:
            return False

        self.file_exists_signal.emit(local_path, remote_path)
        self.file_exists_loop = QEventLoop()
        self.file_override_response.connect(self._on_override_response)
        self.file_exists_loop.exec()
        return self.override_choice

    def _on_override_response(self, choice):
        """接收覆盖选择"""
        self.override_choice = choice
        if self.file_exists_loop and self.file_exists_loop.isRunning():
            self.file_exists_loop.quit()
            self.file_exists_loop.deleteLater()  # 新增：释放事件循环资源
            self.file_exists_loop = None  # 重置引用

    def _calculate_local_dir_size(self, local_dir):
        """计算本地目录大小"""
        total_size = 0
        for root, dirs, files in os.walk(local_dir):
            for file in files:
                file_path = os.path.join(root, file)
                try:
                    total_size += os.path.getsize(file_path)
                except Exception as e:
                    logger.warning(f"[SSH] 获取文件大小失败 {file_path}: {e}")
        return total_size

    def _calculate_remote_dir_size(self, remote_dir):
        """计算远程目录大小"""
        if not remote_dir.endswith('/'):
            remote_dir += '/'
        total_size = 0
        try:
            for item in self.sftp.listdir_attr(remote_dir):
                remote_item_path = f"{remote_dir}{item.filename}"
                if stat.S_ISDIR(item.st_mode):
                    total_size += self._calculate_remote_dir_size(remote_item_path)
                else:
                    total_size += item.st_size
            if total_size == 0 and len(self.sftp.listdir(remote_dir)) > 0:
                raise Exception("计算目录大小返回0，但目录非空（可能权限不足）")
        except Exception as e:
            self.log_signal.emit(f"[WARNING] 计算远程目录大小失败: {str(e)}", "warning")
            raise
        return total_size

    def _recursive_upload(self, local_path, remote_path):
        """递归上传目录"""
        remote_path = self.normalize_remote_path(remote_path)
        try:
            self.sftp.stat(remote_path)
        except FileNotFoundError:
            self.sftp.mkdir(remote_path)
            self.log_signal.emit(f"[DIR] 创建远程子目录: {remote_path}", "info")

        for item in os.listdir(local_path):
            local_item_path = os.path.join(local_path, item)
            remote_item_path = join_paths(remote_path, item)

            if os.path.isdir(local_item_path):
                self._recursive_upload(local_item_path, remote_item_path)
            else:
                if self._remote_file_exists(remote_item_path):
                    if not self._handle_file_exists(local_item_path, remote_item_path):
                        self.log_signal.emit(f"[INFO] 跳过已存在文件: {remote_item_path}", "info")
                        continue

                try:
                    file_size = os.path.getsize(local_item_path)
                    with open(local_item_path, "rb") as local_file:
                        def upload_callback(bytes_transferred, total_bytes):
                            if total_bytes <= 0:
                                progress = 100
                            else:
                                progress = min(int((bytes_transferred / total_bytes) * 100), 100)
                            self.progress_signal.emit(progress)

                        self.sftp.putfo(local_file, remote_item_path, callback=upload_callback, file_size=file_size)
                    self.log_signal.emit(f"[SUCCESS] 上传完成: {remote_item_path}", "success")
                except Exception as e:
                    self.log_signal.emit(f"[ERROR] 上传文件失败: {str(e)}", "error")
                    return

    def _transfer_with_retry(self, operation_name, transfer_func):
        """通用的带重试的传输方法"""
        max_retries = 2
        for retry in range(max_retries + 1):
            try:
                transfer_func()
                return
            except Exception as e:
                self.log_signal.emit(f"[WARNING] {operation_name}失败，正在重试（{retry + 1}/{max_retries}）: {str(e)}", "warning")
                if retry == max_retries:
                    self.log_signal.emit(f"[ERROR] {operation_name}失败（已达最大重试次数）: {str(e)}", "error")
                else:
                    time.sleep(3)

    def _create_download_callback(self):
        """创建下载进度回调函数"""
        def callback(bytes_transferred, total_bytes):
            progress = 100 if total_bytes <= 0 else min(int((bytes_transferred / total_bytes) * 100), 100)
            self.progress_signal.emit(progress)
        return callback

    def upload_file(self):
        """优化文件上传（支持大文件分块）"""
        def transfer():
            # 修复：提前定义remote_file_path（避免未定义）
            self.remote_file_path = join_paths(self.remote_path, os.path.basename(self.local_path))
            self.log_signal.emit("[INFO] 开始上传文件...", "info")

            # 获取文件大小
            file_size = os.path.getsize(self.local_path)
            self.total_size_signal.emit(file_size)

            # 优化：分块上传（避免大文件内存溢出）
            block_size = 1024 * 1024  # 1MB块
            total_blocks = (file_size + block_size - 1) // block_size

            # 先创建远程目录（如果不存在）
            remote_dir = os.path.dirname(self.remote_file_path)
            try:
                self.sftp.stat(remote_dir)
            except FileNotFoundError:
                self.sftp.mkdir(remote_dir)
                self.log_signal.emit(f"[DIR] 创建远程目录: {remote_dir}", "info")

            # 分块上传
            with open(self.local_path, "rb") as local_file, \
                 self.sftp.open(self.remote_file_path, 'wb') as remote_file:
                transferred = 0
                for block_num in range(total_blocks):
                    if not self.transport.is_active():
                        raise Exception("SSH连接已断开")
                    start = block_num * block_size
                    end = min((block_num + 1) * block_size, file_size)
                    data = local_file.read(end - start)
                    if not data:
                        break
                    remote_file.write(data)
                    transferred += len(data)
                    progress = min(int((transferred / file_size) * 100), 100)
                    self.progress_signal.emit(progress)

            self.log_signal.emit(f"[SUCCESS] 上传完成: {self.remote_file_path}", "success")

        self._transfer_with_retry("上传文件", transfer)

    def upload_directory(self):
        """上传目录（带重试）"""
        def transfer():
            self.log_signal.emit("[INFO] 开始上传目录...", "info")
            remote_parent_dir = self.normalize_remote_path(self.remote_path)
            dir_name = os.path.basename(self.local_path)
            remote_dir = join_paths(remote_parent_dir, dir_name)

            self.total_size = self._calculate_local_dir_size(self.local_path)
            self.progress_signal.emit(0)

            # 创建父目录
            if not self._remote_file_exists(remote_parent_dir):
                try:
                    self.sftp.mkdir(remote_parent_dir)
                    self.log_signal.emit(f"[DIR] 创建远程父目录: {remote_parent_dir}", "info")
                except Exception as e:
                    raise Exception(f"创建远程父目录失败: {str(e)}")

            self._recursive_upload(self.local_path, remote_dir)
            self.log_signal.emit(f"[SUCCESS] 目录上传完成: {remote_dir}", "success")

        self._transfer_with_retry("上传目录", transfer)

    def _recursive_download(self, remote_path, local_path):
        """递归下载目录"""
        if not os.path.exists(local_path):
            os.makedirs(local_path)

        download_callback = self._create_download_callback()

        for item in self.sftp.listdir_attr(remote_path):
            remote_item_path = join_paths(remote_path, item.filename)
            local_item_path = os.path.join(local_path, item.filename)

            if stat.S_ISDIR(item.st_mode):
                self._recursive_download(remote_item_path, local_item_path)
            else:
                if os.path.exists(local_item_path):
                    if not self._handle_file_exists(local_item_path, remote_item_path):
                        self.log_signal.emit(f"[INFO] 跳过已存在文件: {local_item_path}", "info")
                        continue

                try:
                    with open(local_item_path, "wb") as local_file:
                        self.sftp.getfo(remote_item_path, local_file, callback=download_callback)
                    self.log_signal.emit(f"[SUCCESS] 下载完成: {local_item_path}", "success")
                except Exception as e:
                    self.log_signal.emit(f"[ERROR] 下载失败: {str(e)}", "error")
                    return

    def download_file(self):
        """下载单个文件（带重试）"""
        def transfer():
            self.log_signal.emit("[INFO] 开始下载文件...", "info")
            local_dir = os.path.dirname(self.local_path)

            # 创建本地目录
            if not os.path.exists(local_dir):
                os.makedirs(local_dir, exist_ok=True)
                self.log_signal.emit(f"[DIR] 创建本地目录: {local_dir}", "info")

            if os.path.exists(self.local_path):
                if not self._handle_file_exists(self.local_path, self.remote_path):
                    self.log_signal.emit(f"[INFO] 跳过已存在文件: {self.local_path}", "info")
                    return

            # 检查SSH连接状态
            if not self.transport or not self.transport.is_active():
                raise Exception("SSH连接已断开")
            with open(self.local_path, "wb") as local_file:
                self.sftp.getfo(self.remote_path, local_file, callback=self._create_download_callback())

            self.log_signal.emit(f"[SUCCESS] 下载完成: {self.local_path}", "success")

        self._transfer_with_retry("下载文件", transfer)

    def download_directory(self):
        """下载目录（带重试）"""
        max_retries = 2
        for retry in range(max_retries + 1):
            try:
                self.log_signal.emit("[INFO] 开始下载目录...", "info")
                self.total_size = self._calculate_remote_dir_size(self.remote_path)
                self.progress_signal.emit(0)

                self._recursive_download(self.remote_path, self.local_path)
                self.log_signal.emit(f"[SUCCESS] 目录下载完成: {self.local_path}", "success")
                break
            except Exception as e:
                if retry < max_retries:
                    self.log_signal.emit(f"[WARNING] 目录下载失败，正在重试（{retry + 1}/{max_retries}）: {str(e)}",
                                         "warning")
                    time.sleep(3)
                else:
                    self.log_signal.emit(f"[ERROR] 目录下载失败（已达最大重试次数）: {str(e)}", "error")


    def run(self):
        """执行任务"""
        try:
            if not self.transport or not self.transport.is_active():
                raise Exception("SSH 连接已断开")

            if self.operation == "upload_file":
                self.upload_file()
            elif self.operation == "upload_dir":
                self.upload_directory()
            elif self.operation == "download_file":
                self.download_file()
            elif self.operation == "download_dir":
                self.download_directory()
            else:
                raise Exception(f"未知操作类型: {self.operation}")
        except Exception as e:
            error_msg = f"[WARNING] 任务执行异常: {str(e)}"
            self.log_signal.emit(error_msg, "error")
        finally:
            self.progress_signal.emit(0)
            self.finished.emit()


# ======================== CDS日志线程 ========================
class CDSLogSSHThread(QThread):
    """CDS日志获取线程"""
    log_signal = Signal(str, str)
    realtime_log_signal = Signal(str)
    export_success_signal = Signal(str)  # 导出成功信号，传递导出路径
    start_capture_signal = Signal()  # 开始捕获实时CDS输出的信号
    finished = Signal()

    def __init__(self, host, port, username, password, root_password, parent=None):
        super().__init__(parent)
        self.host = host
        self.port = port
        self.username = username
        self.password = password
        self.root_password = root_password
        self.ssh = None
        self.running = True
        self.cds_pid = None
        self.log_recording = False
        self.root_shell = None
        self.channel = None

    def _read_channel_output(self, timeout=5):
        """读取Shell通道输出"""
        if not self.channel:
            return ""
        output = []
        start_time = time.time()
        while time.time() - start_time < timeout and self.running:
            if self.channel.recv_ready():
                data = self.channel.recv(4096).decode('utf-8', errors='ignore')
                if data:
                    output.append(data)
                else:
                    break
            else:
                time.sleep(0.05)
        return ''.join(output)

    def _execute_command(self, command, timeout=5):
        """执行Shell命令"""
        if not self.channel or not self.running:
            return ""
        self.channel.send(command + '\n')
        time.sleep(0.1)
        return self._read_channel_output(timeout=timeout)

    def get_cds_pid(self):
        if not hasattr(self, 'root_shell') or not self.root_shell:
            self.log_signal.emit("[ERROR] Root Shell未建立，无法获取PID", "error")
            return None

        try:
            # 修复1：先获取所有codesyscontrol进程的完整信息（用于排查）
            self.root_shell.send("ps -ef | grep codesyscontrol | grep -v grep\n")
            time.sleep(1)
            all_processes = self._read_channel_output(timeout=2)
            self.log_signal.emit(f"[DEBUG] 所有codesyscontrol进程: {all_processes.strip()}", "info")

            # 修复2：PID筛选命令（修正路径，简化匹配，优先按PID号筛选）
            pid_cmd = """
            # 简化筛选：只匹配进程名+排除grep，不依赖路径（避免路径错误）
            ps -ef | grep 'codesyscontrol' | grep -v grep | awk '{print $2}' | sort -n | tail -n 1
            """
            self.log_signal.emit(f"[INFO] 执行PID获取命令: {pid_cmd.strip()}", "info")

            self.root_shell.send(f"{pid_cmd}\n")
            time.sleep(2)  # 延长等待，确保命令执行完成
            pid_output = self._read_channel_output(timeout=3)

            # 修复3：解析PID（过滤非数字，取最后一个数字行）
            clean_pid = ""
            for line in pid_output.splitlines():
                line = line.strip()
                if line.isdigit():
                    clean_pid = line  # 取最后一个数字行（最新启动的PID）

            # 修复4：兜底方案（从启动命令的输出中提取PID）
            if not clean_pid and "& [1] " in pid_output:
                # 从启动输出（& [1] 13760）中提取PID
                import re
                pid_match = re.search(r"\& \[1\] (\d+)", pid_output)
                if pid_match:
                    clean_pid = pid_match.group(1)

            if clean_pid:
                self.cds_pid = clean_pid
                self.log_signal.emit(f"[SUCCESS] 获取CDS PID成功: {self.cds_pid}", "success")
                return self.cds_pid
            else:
                self.log_signal.emit(f"[WARNING] 未获取到CDS PID，输出: {pid_output.strip()}", "warning")
                return None
        except Exception as e:
            self.log_signal.emit(f"[ERROR] 获取CDS PID异常: {str(e)}", "error")
            return None

    def stop_and_export(self, local_path):
        """停止CDS并导出日志（修复SSH连接关闭问题）"""
        
        if not self.log_recording:
            self.log_signal.emit("[WARNING] 没有正在运行的CDS日志获取任务", "warning")
            return

        self.log_signal.emit("[INFO] 正在停止CDS日志记录...", "info")
        self.log_recording = False
        self.running = False

        # 关键修复1：先不关闭SSH连接，确保导出日志时连接有效
        export_success = False  # 提前定义变量，避免UnboundLocalError
        try:
            # 1. 终止CDS进程（兼容PID已知/未知场景）
            if self.cds_pid:
                self.channel.send(f"kill -9 {self.cds_pid}\n")
                time.sleep(1)
                self.log_signal.emit(f"[SUCCESS] CDS进程 (PID: {self.cds_pid}) 已终止", "success")
            else:
                self.log_signal.emit("[WARNING] 无法终止CDS进程，PID未知，尝试批量终止", "warning")
                self.channel.send("pkill -9 -f 'codesyscontrol' || true\n")
                time.sleep(1)
            
            # 3. 导出日志文件（增加重试机制）
            # 优先使用run方法中构建的路径，确保一致性
            if hasattr(self, 'remote_log_path'):
                remote_log_path = self.remote_log_path
                self.log_signal.emit(f"[INFO] 使用日志路径: {remote_log_path}", "info")
            else:
                # 兜底路径（兼容旧版本）
                cds_path = "/usr/local/bin/Robot/CodeSys/CSbin/Platforms/Linux/Bin/"
                remote_log_path = f"{cds_path}cdslog.txt"
                self.log_signal.emit(f"[INFO] 使用兜底日志路径: {remote_log_path}", "info")
            local_log_path = os.path.join(
                local_path,
                f"cdslog_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            )
            
            # 关键修复2：SFTP下载增加重试（最多2次）
            max_retries = 2
            download_success = False
            for retry in range(max_retries + 1):
                try:
                    self.log_signal.emit(
                        f"[INFO] 正在导出日志（重试 {retry}/{max_retries}）: {remote_log_path} -> {local_log_path}",
                        "info")
                    
                    # 检查SSH连接是否有效
                    if not self.ssh:
                        self.log_signal.emit("[ERROR] SSH连接为None，无法创建SFTP客户端", "error")
                        raise Exception("SSH连接为None，无法创建SFTP客户端")
                    
                    # 使用有效SSH连接创建SFTP客户端
                    sftp = self.ssh.open_sftp()

                    # 检查远程日志文件是否存在
                    try:
                        file_stat = sftp.stat(remote_log_path)
                        self.log_signal.emit(f"[FILE] 远程日志文件存在，大小: {file_stat.st_size} bytes", "info")
                    except FileNotFoundError:
                        # 尝试查看目录内容，提供更多诊断信息
                        try:
                            dir_path = os.path.dirname(remote_log_path)
                            files = sftp.listdir(dir_path)
                            self.log_signal.emit(f"[INFO] 目录 {dir_path} 中的文件: {', '.join(files)}", "info")
                        except Exception as list_e:
                            self.log_signal.emit(f"[WARNING] 无法列出目录内容: {list_e}", "warning")
                        raise Exception(f"远程日志文件不存在: {remote_log_path}")

                    # 下载日志文件
                    sftp.get(remote_log_path, local_log_path)
                    sftp.close()

                    # 删除远程日志文件
                    self.channel.send(f"rm -f {remote_log_path}\n")
                    self.log_signal.emit(f"[SUCCESS] 日志导出成功！保存路径: {local_log_path}", "success")
                    # 发送导出成功信号，传递导出路径
                    self.export_success_signal.emit(local_log_path)
                    download_success = True
                    export_success = True  # 标记导出成功
                    break
                except Exception as e:
                    self.log_signal.emit(f"[WARNING] 日志导出失败（重试 {retry}/{max_retries}）: {str(e)}", "warning")
                    if retry < max_retries:
                        time.sleep(2)  # 重试间隔2秒
                    else:
                        raise  # 达到最大重试次数，抛出异常

            if not download_success:
                self.log_signal.emit("[ERROR] 日志导出失败（已达最大重试次数）", "error")
            
            # 如果导出失败，发送导出失败的提示
            if not export_success:
                self.export_success_signal.emit("")

        except Exception as e:
            self.log_signal.emit(f"[ERROR] 日志导出失败: {str(e)}", "error")
            # 如果导出失败，发送导出失败的提示
            if not export_success:
                self.export_success_signal.emit("")
        finally:
            # 不关闭SSH连接，保持连接状态
            self.running = False
            self.finished.emit()

    def run(self):
        """执行CDS日志获取流程"""
        try:
            # 建立SSH连接
            self.ssh = paramiko.SSHClient()
            self.ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            self.ssh.connect(
                hostname=self.host,
                port=self.port,
                username=self.username,
                password=self.password,
                timeout=15
            )
            self.log_signal.emit("[SUCCESS] SSH连接建立成功，开始执行CDS日志流程", "success")

            # 切换到Root
            self.log_signal.emit("[INFO] 尝试切换到root权限...", "info")
            self.root_shell = self.ssh.invoke_shell()
            self.channel = self.root_shell
            self.channel.settimeout(5)

            self.channel.send("sudo -i\n")
            time.sleep(0.5)
            output = self._read_channel_output(timeout=5)
            self.log_signal.emit(f"[INFO] 切换root时服务器提示: {output.strip()}", "info")

            # 检查密码提示符
            prompt_patterns = ["password:", "[sudo] password for", "密码："]
            if not any(pattern.lower() in output.lower() for pattern in prompt_patterns):
                self.log_signal.emit("[ERROR] 未检测到密码提示符，可能服务器配置不同或需要免密sudo", "error")
                return

            # 输入Root密码
            self.log_signal.emit("[INFO] 检测到密码提示符，发送密码...", "info")
            self.channel.send(f"{self.root_password}\n")
            time.sleep(1)

            # 验证Root权限
            self.channel.send("whoami\n")
            time.sleep(0.5)
            whoami_output = self._read_channel_output(timeout=3)
            self.log_signal.emit(f"[INFO] whoami输出: '{whoami_output.strip()}'", "info")

            if 'root' not in whoami_output.lower():
                self.log_signal.emit("[ERROR] 切换root失败！whoami结果非root，请检查密码或权限", "error")
                return
            self.log_signal.emit("[SUCCESS] 已成功切换到root权限（whoami验证通过）", "success")

            # 停止HR_CDS服务 + 强制清理残留进程（新增）
            self.log_signal.emit("[INFO] 停止hr_cds服务并清理残留进程...", "info")
            clean_cmd = """
                        systemctl stop hr_cds;
                        # 强制终止所有codesyscontrol进程（修正路径）
                        pkill -9 -f '/usr/local/bin/Robot/CodeSys/CSbin/Platforms/Linux/Bin/codesyscontrol' || true;
                        # 等待进程终止
                        sleep 2;
                        # 验证是否清理干净
                        ps -ef | grep '[c]odesyscontrol' | grep -v grep;
                        echo "清理完成";
                        """
            self.channel.send(clean_cmd + "\n")
            time.sleep(4)  # 延长等待，确保命令执行完成
            stop_output = self._read_channel_output(timeout=5)
            # 解析清理结果（过滤命令回显，只保留进程列表）
            clean_output = []
            for line in stop_output.splitlines():
                line = line.strip()
                # 排除命令回显/提示符
                if not any(x in line for x in ['root@hans:', 'ps -ef', 'pkill', 'sleep']):
                    clean_output.append(line)
            clean_output_str = "\n".join(clean_output)

            if clean_output_str:
                self.log_signal.emit(f"[WARNING] 仍有残留CDS进程: {clean_output_str}", "warning")
            else:
                self.log_signal.emit("[SUCCESS] 所有CDS进程已清理完成", "success")

            # 切换到CDS目录
            cds_path = "/usr/local/bin/Robot/CodeSys/CSbin/Platforms/Linux/Bin/"
            self.log_signal.emit(f"[DIR] 切换到CDS目录: {cds_path}", "info")
            self.channel.send(f"cd '{cds_path}'\n")  # 用单引号包裹路径，避免空格解析错误
            time.sleep(0.5)
            self.channel.send("pwd\n")
            time.sleep(0.5)
            pwd_output = self._read_channel_output(timeout=3)
            self.log_signal.emit(f"[INFO] pwd输出: '{pwd_output.strip()}'", "info")

            if cds_path.rstrip('/') not in pwd_output:
                self.log_signal.emit("[ERROR] 路径切换失败！当前路径可能不正确", "error")
                return
            self.log_signal.emit("[SUCCESS] 已切换到CDS程序目录", "success")

            # 启动CDS并记录日志
            self.log_signal.emit("[INFO] 启动CDS并开始记录实时日志...", "info")
            self.log_signal.emit("[WARNING] 提示：请在此刻复现问题，操作完成后点击「停止并导出日志」", "warning")
            self.log_recording = True

            # 修复：指定tee输出的绝对路径，避免路径问题
            self.remote_log_path = f"{cds_path}cdslog.txt"
            # 确保日志文件存在并具有正确权限
            self.channel.send(f"touch {self.remote_log_path} && chmod 644 {self.remote_log_path}\n")
            time.sleep(1)
            # 启动CDS并将输出重定向到tee，同时确保输出能够被捕获
            cds_command = f"cd '{cds_path}' && ./codesyscontrol 2>&1 | tee '{self.remote_log_path}' &"
            self.channel.send(cds_command + "\n")
            time.sleep(3)  # 延长等待时间，确保进程完全启动
            self.cds_pid = self.get_cds_pid()  # 调用修复后的PID获取方法
            
            time.sleep(3)  # 再等待3秒，确保进程完全启动
            
            # 重新获取PID，确保获取的是正确的PID
            self.cds_pid = self.get_cds_pid()
            
            # 测试：发送一条测试日志，确认信号连接正常
            test_line = "[TEST] CDS进程已启动，正在等待输出..."
            self.realtime_log_signal.emit(test_line)
            
            if self.cds_pid:
                self.log_signal.emit(f"[NOTE] 成功获取CDS进程PID: {self.cds_pid}", "success")
            else:
                self.log_signal.emit("[WARNING] 获取CDS进程PID失败，可能影响后续进程监控", "warning")

            # 实时捕获日志
            # 发送开始提示到CDS实时日志框
            start_line = "[INFO] 开始实时捕获CDS输出..."
            self.realtime_log_signal.emit(start_line)
            # 发送开始捕获信号，触发弹窗提示
            self.start_capture_signal.emit()
            
            while self.log_recording and self.running:
                if self.channel.recv_ready():
                    data = self.channel.recv(4096).decode('utf-8', errors='ignore')
                    if data:
                        for line in data.splitlines():
                            stripped_line = line.strip()
                            if stripped_line and not any(
                                    stripped_line.startswith(s) for s in ['[sudo]', 'Password:', 'password:']):
                                # 添加时间戳
                                timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]
                                formatted_line = f"[{timestamp}] {stripped_line}"
                                # 只发送到realtime_log_signal，确保实时日志只显示在CDS实时日志框中
                                self.realtime_log_signal.emit(formatted_line)
                time.sleep(0.05)

            # 检查进程状态
            if self.cds_pid and self.running:
                try:
                    self.channel.send(f"kill -0 {self.cds_pid} > /dev/null 2>&1; echo $?")
                    time.sleep(0.1)
                    exit_code_output = self._read_channel_output(timeout=1).strip()
                    if exit_code_output and exit_code_output != '0':
                        self.log_signal.emit("[WARNING] CDS进程已意外退出", "warning")
                except Exception as e:
                    self.log_signal.emit(f"[WARNING] 检查CDS进程状态时出错: {e}", "warning")

        except socket.timeout:
            self.log_signal.emit("[ERROR] 连接超时（15秒），请检查网络或服务器状态", "error")
        except Exception as e:
            self.log_signal.emit(f"[ERROR] CDS日志操作发生严重错误: {str(e)}", "error")
        finally:
            self.log_recording = False
            self.running = False
            # 不关闭SSH连接，保持连接状态
            self.finished.emit()




class SSHCommandRunnable(QObject, QRunnable):  # 新增QObject继承
    """SSH命令执行任务"""
    result_signal = Signal(str, str)  # (output, error)

    def __init__(self, host, port, username, password, command, log_callback):
        QObject.__init__(self)  # 显式调用QObject构造函数
        QRunnable.__init__(self)
        self.host = host
        self.port = port
        self.username = username
        self.password = password
        self.command = command
        self.log_callback = log_callback
        self._result = ""
        self._error = ""

    def run(self):
        """执行命令"""
        try:
            self.log_callback(f"[INFO] 执行命令: {self.command}", "info")
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            ssh.connect(
                self.host, self.port,
                username=self.username, password=self.password,
                timeout=10
            )
            stdin, stdout, stderr = ssh.exec_command(self.command)
            # 读取结果（合并stdout/stderr）
            self._result = stdout.read().decode('utf-8', errors='ignore')
            self._error = stderr.read().decode('utf-8', errors='ignore')
            ssh.close()

            if self._error:
                self.log_callback(f"[ERROR] 命令执行错误: {self._error}", "error")
            else:
                self.log_callback(f"[SUCCESS] 命令执行完成: {self._result.strip()}", "success")

            self.result_signal.emit(self._result, self._error)
        except Exception as e:
            self._error = str(e)
            self.log_callback(f"[ERROR] 命令执行失败: {str(e)}", "error")
            self.result_signal.emit("", self._error)


class ListDirRunnable(QObject, QRunnable):
    """列出远程目录的线程任务"""
    result_signal = Signal(list)

    def __init__(self, sftp, remote_path, log_callback):
        QObject.__init__(self)  # 显式调用QObject构造函数（关键）
        QRunnable.__init__(self)
        self.sftp = sftp
        self.remote_path = remote_path
        self.log_callback = log_callback

    def run(self):
        try:
            dir_attrs = self.sftp.listdir_attr(self.remote_path)
            file_list = []
            for attr in dir_attrs:
                is_dir = stat.S_ISDIR(attr.st_mode)
                file_list.append({
                    'name': attr.filename,
                    'is_dir': is_dir,
                    'size': attr.st_size if not is_dir else 0,
                    'mtime': attr.st_mtime
                })
            self.result_signal.emit(file_list)  # 发射信号
            self.log_callback(f"[DIR] 列出目录内容: {self.remote_path} (共 {len(dir_attrs)} 项)", "info")
        except Exception as e:
            self.log_callback(f"[ERROR] 列出目录失败: {str(e)}", "error")
            self.result_signal.emit([])


class ReadFileRunnable(QObject, QRunnable):
    """读取远程文件内容的线程任务"""
    result_signal = Signal(str, str)  # (file_path, content)

    def __init__(self, sftp, remote_path, log_callback):
        QObject.__init__(self)
        QRunnable.__init__(self)
        self.sftp = sftp
        self.remote_path = remote_path
        self.log_callback = log_callback

    def run(self):
        try:
            with self.sftp.open(self.remote_path, 'r') as f:
                content = f.read().decode('utf-8')
            self.result_signal.emit(self.remote_path, content)
            self.log_callback(f"[FILE] 读取文件成功: {self.remote_path}", "info")
        except UnicodeDecodeError:
            # 尝试使用其他编码
            try:
                with self.sftp.open(self.remote_path, 'r') as f:
                    content = f.read().decode('gbk')
                self.result_signal.emit(self.remote_path, content)
                self.log_callback(f"[FILE] 读取文件成功 (GBK编码): {self.remote_path}", "info")
            except Exception as e:
                self.log_callback(f"[ERROR] 读取文件失败 (编码错误): {str(e)}", "error")
                self.result_signal.emit(self.remote_path, "")
        except Exception as e:
            self.log_callback(f"[ERROR] 读取文件失败: {str(e)}", "error")
            self.result_signal.emit(self.remote_path, "")


class WriteFileRunnable(QObject, QRunnable):
    """写入远程文件内容的线程任务"""
    result_signal = Signal(bool, str)  # (success, file_path)

    def __init__(self, sftp, remote_path, content, log_callback):
        QObject.__init__(self)
        QRunnable.__init__(self)
        self.sftp = sftp
        self.remote_path = remote_path
        self.content = content
        self.log_callback = log_callback

    def run(self):
        try:
            with self.sftp.open(self.remote_path, 'w') as f:
                f.write(self.content.encode('utf-8'))
            self.result_signal.emit(True, self.remote_path)
            self.log_callback(f"[FILE] 写入文件成功: {self.remote_path}", "info")
        except Exception as e:
            self.log_callback(f"[ERROR] 写入文件失败: {str(e)}", "error")
            self.result_signal.emit(False, self.remote_path)


class TaskRunnable(QRunnable):
    """通用任务执行器"""

    def __init__(self, task_func, *args, **kwargs):
        super().__init__()
        self.task_func = task_func
        self.args = args
        self.kwargs = kwargs

    def run(self):
        self.task_func(*self.args, **self.kwargs)


# ======================== SFTP工作线程 ========================
class SFTPWorker(QObject):
    log_signal = Signal(str, str)  # (message, log_type)
    connection_established = Signal()
    connection_failed = Signal(str)
    progress_signal = Signal(int)
    operation_finished = Signal(str)
    connection_lost = Signal()
    disconnected_signal = Signal()
    error_signal = Signal(str)
    dir_list_signal = Signal(list)
    file_content_signal = Signal(str, str)  # (file_path, content)
    file_write_signal = Signal(bool, str)  # (success, file_path)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ssh_client = None
        self.sftp_client = None
        self.transport = None
        self.heartbeat_checker = None
        self.is_connected = False
        # 补充缺失的属性初始化
        self.is_connecting = False
        self.is_operating = False
        # 存储连接信息
        self.host = ""
        self.port = 22
        self.username = ""
        self.password = ""

    @Slot(str, int, str, str)
    def connect(self, host, port, username, password):
        """建立SSH/SFTP连接
        
        该方法负责建立到远程服务器的SSH连接，并创建SFTP客户端用于文件传输操作。
        连接成功后会初始化心跳检测，用于监控连接状态。
        
        Args:
            host (str): 远程服务器主机名或IP地址
            port (int): SSH服务端口号
            username (str): 登录用户名
            password (str): 登录密码
            
        信号：
            connection_established: 连接成功时发出
            connection_failed: 连接失败时发出，包含错误信息
            error_signal: 连接失败时发出，包含错误信息
            log_signal: 记录连接过程的日志信息
        """
        try:
            self.cleanup()  # 先清理旧连接
            self.ssh_client = paramiko.SSHClient()
            self.ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            self.ssh_client.connect(
                hostname=host,
                port=port,
                username=username,
                password=password,
                timeout=15,
                allow_agent=False,
                look_for_keys=False
            )
            self.sftp_client = self.ssh_client.open_sftp()
            self.transport = self.ssh_client.get_transport()
            self.is_connected = True
            self.host = host
            self.port = port
            self.username = username
            self.password = password

            # 初始化心跳检测并设置回调函数
            self.heartbeat_checker = ConnectionHealthCheck(self.sftp_client, self)
            self.heartbeat_checker.set_log_callback(self.log_signal.emit)  # 绑定到log_signal的emit方法

            self.connection_established.emit()
            self.log_signal.emit(f"[CONNECT] 成功连接到 {host}:{port}", "success")
        except Exception as e:
            self.cleanup()
            error_msg = f"连接失败: {str(e)}"
            self.connection_failed.emit(error_msg)
            self.error_signal.emit(error_msg)
            self.log_signal.emit(error_msg, "error")



    def check_connection(self):
        """心跳检查"""
        if not self.is_connected or not self.sftp_client:
            return
        try:
            self.sftp_client.listdir('.')
            self.log_signal.emit("[INFO] 连接心跳正常", "info")
        except Exception as e:
            self.log_signal.emit(f"[WARNING] 连接心跳异常: {str(e)}", "warning")
            self.connection_lost.emit()
            self.disconnect()

    def cleanup(self):
        """清理连接资源"""
        if self.heartbeat_checker:
            self.heartbeat_checker.stop()
            self.heartbeat_checker = None

        if self.sftp_client:
            try:
                self.sftp_client.close()
            except:
                pass
        if self.ssh_client:
            try:
                self.ssh_client.close()
            except:
                pass
        self.is_connected = False
        self.sftp_client = None
        self.ssh_client = None
        self.transport = None

    def __del__(self):
        """析构函数：确保资源释放"""
        self.cleanup()

    @Slot(str)
    def list_directory(self, remote_path):
        """列出远程目录内容
        
        该方法在后台线程中执行远程目录列表操作，避免阻塞主线程UI。
        如果未连接到服务器，会发出错误信号并返回。
        使用ListDirRunnable来执行实际的SFTP目录列表操作。
        
        Args:
            remote_path (str): 要列出内容的远程目录路径
            
        信号：
            error_signal: 当未连接到服务器时发出错误信息
            dir_list_signal: 成功获取目录列表后，通过_on_dir_list_result转发文件列表
            log_signal: 记录操作日志信息
        """
        if not self.is_connected:
            self.error_signal.emit("未连接到服务器")
            return

        runnable = ListDirRunnable(self.sftp_client, remote_path, self.log_signal.emit)
        runnable.result_signal.connect(self._on_dir_list_result)
        thread_pool.start(runnable)

    @Slot(list)
    def _on_dir_list_result(self, file_list):
        """接收目录列表结果并转发到UI层
        
        这是一个内部槽函数，用于处理ListDirRunnable的结果信号。
        它将获取到的文件列表转发给UI层进行显示。
        
        Args:
            file_list (list): 包含文件信息字典的列表
            
        信号：
            dir_list_signal: 发出文件列表数据供UI层使用
        """
        self.dir_list_signal.emit(file_list)

    @Slot(str)
    def read_file(self, remote_path):
        """读取远程文件内容
        
        Args:
            remote_path (str): 远程文件路径
        
        信号：
            error_signal: 当未连接到服务器时发出错误信息
            log_signal: 记录操作日志信息
        """
        if not self.is_connected:
            self.error_signal.emit("未连接到服务器")
            return

        runnable = ReadFileRunnable(self.sftp_client, remote_path, self.log_signal.emit)
        runnable.result_signal.connect(self._on_read_file_result)
        thread_pool.start(runnable)

    @Slot(str, str)
    def _on_read_file_result(self, file_path, content):
        """接收文件内容结果并转发到UI层
        
        Args:
            file_path (str): 文件路径
            content (str): 文件内容
        
        信号：
            file_content_signal: 发出文件内容数据供UI层使用
        """
        self.log_signal.emit(f"[DEBUG] 读取文件结果: {file_path}, 内容长度: {len(content)}字符", "info")
        self.file_content_signal.emit(file_path, content)

    def write_file(self, remote_path, content):
        """写入远程文件内容
        
        Args:
            remote_path (str): 远程文件路径
            content (str): 要写入的内容
        
        信号：
            error_signal: 当未连接到服务器时发出错误信息
            log_signal: 记录操作日志信息
        """
        if not self.is_connected:
            self.error_signal.emit("未连接到服务器")
            return

        runnable = WriteFileRunnable(self.sftp_client, remote_path, content, self.log_signal.emit)
        runnable.result_signal.connect(self._on_write_file_result)
        thread_pool.start(runnable)

    @Slot(bool, str)
    def _on_write_file_result(self, success, file_path):
        """接收文件写入结果并转发到UI层
        
        Args:
            success (bool): 写入是否成功
            file_path (str): 文件路径
        
        信号：
            file_write_signal: 发出写入结果供UI层使用
        """
        self.file_write_signal.emit(success, file_path)

    @Slot()
    def disconnect(self):
        """断开连接"""
        if self.is_connected:
            try:
                self.cleanup()
                self.log_signal.emit("[DISCONNECT] 已断开连接", "info")
            except Exception as e:
                self.log_signal.emit(f"[ERROR] 断开连接时出错: {str(e)}", "error")


class RootShellManager(QObject):
    """交互式Root Shell管理类（适配paramiko所有版本）"""
    result_signal = Signal(bool, str)
    log_signal = Signal(str, str)

    def __init__(self, ssh_client, root_password, parent=None):
        super().__init__(parent)
        self.ssh_client = ssh_client
        self.root_password = root_password
        self.shell = None
        self.channel = None

    def switch_to_root(self):
        """切换到Root权限（正确的PTY分配方式）"""
        try:
            # 关闭旧连接
            if self.shell:
                self.close()

            # 正确的PTY分配流程（paramiko标准API）
            transport = self.ssh_client.get_transport()
            if not transport or not transport.is_active():
                self.result_signal.emit(False, "SSH传输通道未激活，请重新连接服务器")
                return

            # 步骤1：申请PTY伪终端
            self.channel = transport.open_session()
            self.channel.get_pty(term='vt100', width=100, height=30)  # 正确分配PTY
            self.channel.invoke_shell()  # 启动交互式Shell

            # 配置通道
            self.channel.settimeout(15)
            self.channel.set_combine_stderr(True)
            self.shell = self.channel  # 兼容旧代码命名

            # 初始化终端 - 优化：合并命令减少通信往返
            init_cmds = [
                "export LANG=C",
                "stty sane"
            ]
            # 合并发送命令，减少通信开销
            for cmd in init_cmds:
                self.channel.send(f"{cmd}\n")
            # 只等待一次并读取所有输出
            time.sleep(0.2)
            self._read_channel_output()

            # 多次尝试sudo -i
            sudo_attempts = 3
            prompt_found = False
            output = ""
            for attempt in range(sudo_attempts):
                self.log_signal.emit(f"[INFO] 第{attempt + 1}次尝试发送sudo -i...", "info")
                self.channel.send("sudo -i\n")
                time.sleep(0.5)  # 减少等待时间
                output = self._read_channel_output()

                # 检测密码提示符
                prompt_patterns = [
                    "password:", "[sudo] password for",
                    "密码：", "口令：", "Password:",
                    "Sudo password:", "Enter password:"
                ]
                if any(pattern.lower() in output.lower() for pattern in prompt_patterns):
                    prompt_found = True
                    break
                time.sleep(0.5)  # 减少等待时间

            if not prompt_found:
                self.result_signal.emit(False,
                                        f"尝试{sudo_attempts}次仍未检测到密码提示符\n"
                                        f"服务器输出：{output.strip()}\n\n"
                                        "解决方案：\n"
                                        "1. 检查服务器sudo配置（注释Defaults requiretty）\n"
                                        "2. 确认用户有sudo权限（visudo查看）\n"
                                        "3. 尝试使用sudo su - 替代sudo -i"
                                        )
                return

            # 发送密码
            self.log_signal.emit("[INFO] 检测到密码提示符，发送Root密码...", "info")
            self.channel.send(f"{self.root_password}\n")
            time.sleep(1)  # 减少等待时间
            auth_output = self._read_channel_output()

            # 验证Root权限
            self.channel.send("whoami && id\n")
            time.sleep(1)  # 减少等待时间
            verify_output = self._read_channel_output()
            self.log_signal.emit(f"[DEBUG] 权限验证输出：{verify_output.strip()}", "info")

            # 多条件验证
            is_root = all([
                "root" in verify_output.lower(),
                "uid=0" in verify_output.lower(),
                "gid=0" in verify_output.lower()
            ])

            if is_root:
                self.result_signal.emit(True, "Root权限切换成功（PTY模式）")
            else:
                self.result_signal.emit(False,
                                        f"权限验证失败\n"
                                        f"whoami/id输出：{verify_output.strip()}\n"
                                        f"认证输出：{auth_output.strip()}"
                                        )

        except Exception as e:
            import traceback
            self.result_signal.emit(False, f"切换Root异常：{str(e)}\n{traceback.format_exc()}")
            self.log_signal.emit(f"[ERROR] 切换Root失败：{str(e)}", "error")

    def _read_channel_output(self):
        """增强版输出读取 - 优化性能"""
        output = ""
        start_time = time.time()
        has_data = False
        
        # 先快速检查是否有立即可用的输出
        for _ in range(5):
            if self.channel.recv_ready():
                has_data = True
                break
            time.sleep(0.1)
        
        # 如果没有立即输出，再等待更长时间
        timeout = 2 if has_data else 4
        while time.time() - start_time < timeout:
            try:
                if self.channel.recv_ready():
                    data = self.channel.recv(8192)
                    try:
                        output += data.decode('utf-8')
                    except UnicodeDecodeError:
                        output += data.decode('gbk', errors='ignore')
                    # 如果已经有输出且没有更多数据可读，则提前返回
                    if not self.channel.recv_ready():
                        break
                else:
                    time.sleep(0.1)  # 减少等待间隔
            except Exception as e:
                self.log_signal.emit(f"[DEBUG] 读取输出异常：{str(e)}", "info")
                break
        return output

    def close(self):
        """安全关闭Shell（完善实现）"""
        if self.channel:
            try:
                self.channel.send("exit\nexit\n")
                time.sleep(1)
                self.channel.close()
            except Exception as e:
                self.log_signal.emit(f"[WARNING] 关闭Root Shell时出错: {str(e)}", "warning")
            finally:
                self.channel = None
                self.shell = None
class FileEditorWindow(QDialog):
    """文件编辑窗口"""
    
    def __init__(self, file_path, content, sftp_worker, parent=None):
        super().__init__(parent)
        self.file_path = file_path
        self.original_content = content
        self.sftp_worker = sftp_worker
        self.setWindowTitle(f"文件编辑 - {os.path.basename(file_path)}")
        self.setGeometry(100, 100, 800, 600)
        
        # 确保对话框有标准的关闭按钮
        self.setWindowFlags(Qt.Dialog | Qt.WindowCloseButtonHint | Qt.WindowMinMaxButtonsHint | Qt.WindowStaysOnTopHint)
        
        # 创建UI组件
        self.layout = QVBoxLayout(self)
        
        # 状态栏
        self.status_bar = QStatusBar()
        self.status_bar.showMessage(f"文件: {file_path}")
        self.layout.addWidget(self.status_bar)
        
        # 文件内容编辑区
        self.text_edit = QTextEdit()
        self.text_edit.setFont(QFont("Consolas", 10))
        self.text_edit.setReadOnly(False)  # 允许编辑
        self.text_edit.setLineWrapMode(QTextEdit.NoWrap)
        self.text_edit.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.text_edit.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        
        # 设置文本内容
        if content:
            self.text_edit.setPlainText(content)
            # 滚动到顶部
            self.text_edit.moveCursor(QTextCursor.Start)
        
        self.layout.addWidget(self.text_edit, 1)  # 添加伸展因子
        # 更新状态栏信息
        self.status_bar.showMessage(f"文件: {file_path} (内容长度: {len(content)}字符)")
        
        # 用于跟踪是否有实际修改
        self.has_modified = False
        self.text_edit.textChanged.connect(self.on_text_changed)
        
        # 应用布局
        self.setLayout(self.layout)
        
        # 确保窗口显示在最前面
        self.show()
        self.raise_()
        self.activateWindow()
        
        # 强制处理所有UI事件
        QCoreApplication.processEvents()
        
        # 按钮区
        self.button_layout = QHBoxLayout()
        
        self.save_button = QPushButton("保存")
        self.save_button.clicked.connect(self.save_file)
        self.button_layout.addWidget(self.save_button)
        
        self.cancel_button = QPushButton("取消")
        self.cancel_button.clicked.connect(self.cancel_edit)
        self.button_layout.addWidget(self.cancel_button)
        
        self.layout.addLayout(self.button_layout)
        
        # 连接信号
        self.sftp_worker.file_write_signal.connect(self.on_file_write_result)
    
    def save_file(self):
        """保存文件"""
        content = self.text_edit.toPlainText()
        if content == self.original_content:
            QMessageBox.information(self, "提示", "文件内容未修改")
            return
        
        reply = QMessageBox.question(self, "确认保存", "确定要保存对文件的修改吗？",
                                     QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            self.save_button.setEnabled(False)
            self.status_bar.showMessage(f"正在保存文件: {self.file_path}...")
            self.sftp_worker.write_file(self.file_path, content)
    
    def on_file_write_result(self, success, file_path):
        """处理文件写入结果"""
        self.save_button.setEnabled(True)
        
        if success and file_path == self.file_path:
            self.status_bar.showMessage(f"文件保存成功: {self.file_path}")
            self.original_content = self.text_edit.toPlainText()
            QMessageBox.information(self, "成功", "文件保存成功")
        elif file_path == self.file_path:
            self.status_bar.showMessage(f"文件保存失败: {self.file_path}")
            QMessageBox.critical(self, "错误", "文件保存失败")
    
    def on_text_changed(self):
        """文本内容变化时的处理"""
        self.has_modified = True
        
    def cancel_edit(self):
        """取消编辑"""
        if self.has_modified:
            reply = QMessageBox.question(self, "确认关闭", "文件内容已修改但未保存，确定要关闭吗？",
                                         QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
            
            if reply == QMessageBox.No:
                return
        self.close()
        
    def closeEvent(self, event):
        """关闭窗口事件处理"""
        if self.has_modified:
            reply = QMessageBox.question(self, "确认关闭", "文件内容已修改但未保存，确定要关闭吗？",
                                         QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
            
            if reply == QMessageBox.No:
                event.ignore()
                return
        
        event.accept()


# ======================== 主窗口类 ========================
class BackupToolWindow(QMainWindow):
    """主窗口"""
    log_update_signal = Signal(str, str)
    file_override_signal = Signal(bool)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("SSH远程工具 v2.0")
        self.resize(1200, 800)


        # ========== 核心状态变量初始化（关键修复：确保初始状态正确） ==========
        self.is_connected = False  # 初始未连接
        self.is_operating = False  # 初始无操作
        self.is_root_mode = False  # 初始非Root
        self.current_remote_path = "/"  # 默认远程根路径
        self.transfer_speed = 0.0  # 传输速度初始值
        self.cds_thread = None  # CDS日志线程初始值
        self.current_sftp_task = None  # 当前传输任务初始值
        self.export_success_processed = False  # 添加标志，防止重复处理导出成功
        # 初始化进度计算变量
        self._last_progress_time = time.time()
        self._last_progress_value = 0
        
        # 初始化Root密码控件
        self.root_password_edit = QLineEdit()
        self.root_password_edit.setEchoMode(QLineEdit.Password)

        # ========== 线程池/Worker初始化（关键修复：确保Worker正确创建） ==========
        self.thread_pool = thread_pool  # 使用全局定义的线程池实例
        self.worker_thread = QThread()  # SFTP Worker线程
        self.sftp_worker = SFTPWorker()  # SFTP操作Worker
        self.sftp_worker.moveToThread(self.worker_thread)

        # ========== 移除重复的按钮定义 ==========
        # 原代码中此处的connect_button/disconnect_button定义被移除，统一在create_connection_group中定义

        # ========== 信号绑定（关键修复：确保点击信号绑定到方法） ==========
        # Worker信号绑定
        self.sftp_worker.connection_established.connect(self.on_connection_established)
        self.sftp_worker.connection_failed.connect(self.on_connection_failed)
        self.sftp_worker.connection_lost.connect(self.on_connection_lost)
        self.sftp_worker.disconnected_signal.connect(self.on_disconnected)
        self.sftp_worker.error_signal.connect(self.on_error)
        self.sftp_worker.dir_list_signal.connect(self.update_file_table)
        self.sftp_worker.file_content_signal.connect(self.on_file_content_received)
        # 移除对append_log方法的绑定，日志将通过其他方式处理
        # self.sftp_worker.log_signal.connect(self.append_log)
        self._last_progress_time = time.time()
        self._last_progress_value = 0
        # 启动Worker线程
        self.worker_thread.start()

        # 初始化UI
        self.init_ui()
        # 移除对append_log方法的调用
        # self.append_log("[INIT] 程序初始化完成，等待连接...", "info")
    
    def append_log(self, message, log_type="info"):
        """转发日志到连接设置页面"""
        # 如果连接设置页面存在，将日志转发到该页面
        if hasattr(self, 'connection_settings_page') and self.connection_settings_page:
            self.connection_settings_page.append_log(message, log_type)
        

    def on_connected(self):
        """连接成功回调"""
        self.is_connected = True
        self.connect_button.setEnabled(False)
        self.disconnect_button.setEnabled(True)
        self.path_combo.setEditText("/")
        self.goto_path()  # 加载根目录
        self.root_status_label.setText("当前权限：普通用户")
        self.root_status_label.setStyleSheet("color: #FF9500; font-weight: bold;")
        self.append_log("[CONNECT] SSH/SFTP连接成功！", "success")
        # 启用所有依赖连接的按钮
        self.set_operation_state(False)
    def on_disconnected(self):
        """断开连接回调"""
        self.is_connected = False
        self.append_log("[DISCONNECT] 连接已断开", "info")
        self.set_operation_state(False)

    def on_error(self, error_msg):
        """错误回调"""
        self.append_log(error_msg, "error")
        self.set_operation_state(False)

    def setup_logging(self):
        """初始化日志"""
        logger.info("[SSH] [APP] 应用启动 - SSH远程工具 v2.0")

    def init_ui(self):
        """初始化界面"""
        self.setWindowIcon(self.style().standardIcon(QStyle.SP_FileIcon))
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(10)

        # 标题栏
        title_layout = QHBoxLayout()
        title_layout.addStretch()  # 在标题左侧添加伸缩空间
        title_label = QLabel("SSH远程工具")
        title_label.setStyleSheet(f"QLabel {{ font-family: {StyleConfig.FONT_FAMILY}; font-size: {StyleConfig.FONT_SIZE_H2}pt; font-weight: bold; color: {StyleConfig.TEXT_PRIMARY}; margin: 0; }}")
        title_layout.addWidget(title_label)
        title_layout.addStretch()  # 在标题右侧添加伸缩空间

        main_layout.addLayout(title_layout)


        # 主分割器
        splitter = self.create_main_splitter()
        main_layout.addWidget(splitter)

        # 状态栏
        self.statusBar().showMessage(
            f"状态: {self.get_connection_status_emoji()} {self.get_connection_status_text()} | "
            f"速度: {self.transfer_speed:.1f} KB/s | 路径: {self.current_remote_path}"
        )

        # 日志与进度区域
        log_progress_layout = self.create_log_and_progress_area()
        main_layout.addLayout(log_progress_layout)

        # 设置全局样式
        self.set_style_sheet()
        
        # 初始化翻译器
        self.translator = QTranslator()
        self.app = QApplication.instance()

        # 补充：加载预设路径（双重保障）
        if hasattr(self, 'path_combo'):
            self.load_presets()

    def get_connection_status_emoji(self):
        if not self.is_connected:
            return "🔌"
        return "✅" if not self.is_operating else "🔄"

    # 新增：补充缺失的get_connection_status_text方法
    def get_connection_status_text(self):
        """返回连接状态文本"""
        if not self.is_connected:
            return "未连接"
        if self.is_operating:
            return "传输中"
        return "已连接"


    
    def set_style_sheet(self):
        """设置全局样式"""
        self.setStyleSheet(f"""
            QWidget {{
                font-family: {StyleConfig.FONT_FAMILY};
                font-size: {StyleConfig.FONT_SIZE_NORMAL}pt;
                background-color: {StyleConfig.BACKGROUND_COLOR};
            }}
            QGroupBox {{
                background-color: {StyleConfig.CARD_BACKGROUND};
                border: 1px solid {StyleConfig.BORDER_COLOR};
                border-radius: {StyleConfig.BORDER_RADIUS}px;
                margin-top: 10px;
                padding: 12px;
                font-weight: bold;
                color: {StyleConfig.TEXT_PRIMARY};
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                subcontrol-position: top left;
                left: 10px;
                top: -5px;
                background-color: {StyleConfig.CARD_BACKGROUND};
                padding: 2px 12px;
            }}
            QPushButton {{
                border: none;
                border-radius: {StyleConfig.BORDER_RADIUS}px;
                padding: {StyleConfig.PADDING_NORMAL}px {StyleConfig.PADDING_LARGE}px;
                font-weight: bold;
            }}
            QPushButton#SuccessButton {{
                background-color: {StyleConfig.SECONDARY_COLOR};
                color: white;
            }}
            QPushButton#SuccessButton:hover {{
                background-color: {StyleConfig.SECONDARY_COLOR};
                opacity: 0.9;
            }}
            QPushButton#DangerButton {{
                background-color: {StyleConfig.DANGER_COLOR};
                color: white;
            }}
            QPushButton#DangerButton:hover {{
                background-color: {StyleConfig.DANGER_COLOR};
                opacity: 0.9;
            }}
            QPushButton#WarningButton {{
                background-color: {StyleConfig.WARNING_COLOR};
                color: white;
            }}
            QPushButton#WarningButton:hover {{
                background-color: {StyleConfig.WARNING_COLOR};
                opacity: 0.9;
            }}
            QPushButton#InfoButton {{
                background-color: {StyleConfig.INFO_COLOR};
                color: white;
            }}
            QPushButton#InfoButton:hover {{
                background-color: {StyleConfig.INFO_COLOR};
                opacity: 0.9;
            }}
            QLineEdit, QComboBox {{
                border: 1px solid {StyleConfig.BORDER_COLOR};
                border-radius: {StyleConfig.BORDER_RADIUS}px;
                padding: {StyleConfig.PADDING_NORMAL}px;
                background-color: white;
            }}
            QComboBox::drop-down {{
                border: none;
                background-color: transparent;
            }}
            QComboBox::down-arrow {{
                image: none;
            }}
            QComboBox QAbstractItemView {{
                background-color: white;
                border: 1px solid {StyleConfig.BORDER_COLOR};
                selection-background-color: {StyleConfig.HOVER_COLOR};
                selection-color: {StyleConfig.TEXT_PRIMARY};
            }}
            QComboBox QAbstractItemView::item:hover {{
                background-color: {StyleConfig.HOVER_COLOR};
                color: {StyleConfig.TEXT_PRIMARY};
            }}
            QComboBox QAbstractItemView::item:selected {{
                background-color: {StyleConfig.HOVER_COLOR};
                color: {StyleConfig.TEXT_PRIMARY};
            }}
            QTableWidget {{
                border: 1px solid {StyleConfig.BORDER_COLOR};
                border-radius: {StyleConfig.BORDER_RADIUS}px;
                background-color: white;
                gridline-color: {StyleConfig.BORDER_COLOR};
            }}
            QTableWidget::item:selected {{
                background-color: {StyleConfig.HOVER_COLOR};
                color: {StyleConfig.TEXT_PRIMARY};
            }}
            QHeaderView::section {{
                background-color: {StyleConfig.BACKGROUND_COLOR};
                border: none;
                padding: 8px;
                border-bottom: 1px solid {StyleConfig.BORDER_COLOR};
            }}
            QTextEdit {{
                border: 1px solid {StyleConfig.BORDER_RADIUS}px;
                border-radius: {StyleConfig.BORDER_RADIUS}px;
                background-color: white;
                padding: {StyleConfig.PADDING_NORMAL}px;
            }}
        """)


    def create_main_splitter(self):
        """创建主分割器"""
        splitter = QSplitter(Qt.Horizontal)

        # 左侧文件浏览器
        file_browser_group = self.create_file_browser_group()
        splitter.addWidget(file_browser_group)

        # 右侧功能面板
        right_widget = self.create_right_panel()
        splitter.addWidget(right_widget)

        # 调整分割器比例，给右侧面板更多空间
        splitter.setSizes([800, 600])
        splitter.setStretchFactor(0, 3)
        splitter.setStretchFactor(1, 2)
        return splitter

    def create_file_browser_group(self):
        """创建文件浏览器组"""
        self.file_browser_group = QGroupBox("远程文件浏览器")
        layout = QVBoxLayout()
        layout.setSpacing(8)

        # 路径导航
        path_nav = QHBoxLayout()
        self.path_combo = QComboBox()
        self.path_combo.setEditable(True)
        self.path_combo.setPlaceholderText("请输入远程路径，或选择预设...")
        self.load_presets()
        
        # 返回上一级按钮
        self.back_btn = QPushButton("返回上一级")
        self.back_btn.clicked.connect(self.go_back)
        
        self.goto_btn = QPushButton("转到")
        self.goto_btn.clicked.connect(self.goto_path)
        
        path_nav.addWidget(self.back_btn)
        path_nav.addWidget(self.path_combo, 1)
        path_nav.addWidget(self.goto_btn)
        layout.addLayout(path_nav)

        # 文件表格
        self.file_table = QTableWidget(0, 4)
        self.file_table.setHorizontalHeaderLabels(["名称", "类型", "大小", "修改时间"])
        self.file_table.horizontalHeader().setStretchLastSection(True)
        self.file_table.setContextMenuPolicy(Qt.CustomContextMenu)
        self.file_table.customContextMenuRequested.connect(self.show_file_context_menu)
        self.file_table.setAlternatingRowColors(True)
        self.file_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.file_table.setShowGrid(False)
        self.file_table.setColumnWidth(0, 250)
        self.file_table.setColumnWidth(1, 80)
        self.file_table.setColumnWidth(2, 100)
        # 绑定双击事件
        self.file_table.itemDoubleClicked.connect(self.on_file_table_double_clicked)
        layout.addWidget(self.file_table)

        # 上传和下载按钮
        btn_layout = QHBoxLayout()
        self.upload_file_btn = self._create_button("上传文件", "InfoButton", lambda: self.upload_to_current_dir(is_dir=False), enabled=False)
        self.upload_dir_btn = self._create_button("上传目录", "InfoButton", lambda: self.upload_to_current_dir(is_dir=True), enabled=False)
        self.download_file_btn = self._create_button("下载文件", "InfoButton", self.download_selected_file, enabled=False)
        self.download_dir_btn = self._create_button("下载目录", "InfoButton", self.download_selected_dir, enabled=False)
        btn_layout.addWidget(self.upload_file_btn)
        btn_layout.addWidget(self.upload_dir_btn)
        btn_layout.addWidget(self.download_file_btn)
        btn_layout.addWidget(self.download_dir_btn)
        btn_layout.addStretch()
        layout.addLayout(btn_layout)

        self.file_browser_group.setLayout(layout)
        return self.file_browser_group

    def create_right_panel(self):
        """创建右侧功能面板"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        # 增加内边距，使面板内容不那么拥挤
        layout.setContentsMargins(15, 15, 15, 15)
        # 增加组件间距，提升可读性
        layout.setSpacing(20)

        # 服务管理
        service_group = self.create_service_group()
        layout.addWidget(service_group)

        # CDS日志
        cds_group = self.create_cds_group()
        layout.addWidget(cds_group)

        layout.addStretch()
        return widget

    def create_service_group(self):
        """创建服务管理组"""
        self.service_group = QGroupBox("服务管理")
        layout = QVBoxLayout()

        # Root切换
        root_layout = QHBoxLayout()
        self.switch_root_btn = self._create_button("切换到Root权限", "DangerButton", self.switch_to_root, enabled=False)
        self.root_status_label = QLabel("当前权限：普通用户")
        root_layout.addWidget(self.switch_root_btn)
        root_layout.addWidget(self.root_status_label)
        root_layout.addStretch()
        layout.addLayout(root_layout)

        # 服务重启按钮
        self.restart_cps_btn = self._create_button("重启 HR_CPS 服务", "WarningButton", self.restart_hr_cps_service, enabled=False)
        self.restart_cds_btn = self._create_button("重启 HR_CDS 服务", "WarningButton", self.restart_hr_cds_service, enabled=False)
        layout.addWidget(self.restart_cps_btn)
        layout.addWidget(self.restart_cds_btn)

        # 操作提示
        self.service_hint = QLabel(
            "<b>操作提示：</b><br>"
            "• 重启服务需要 Root 权限<br>"
            "• 切换 Root 权限后按钮会变色提示<br>"
            "• 操作结果会显示在下方日志区域"
        )
        self.service_hint.setWordWrap(True)
        self.service_hint.setStyleSheet("color: #6E6E73; font-size: 12px;")
        layout.addWidget(self.service_hint)

        self.service_group.setLayout(layout)
        return self.service_group

    def create_cds_group(self):
        """创建CDS日志组"""
        self.cds_group = QGroupBox("CDS日志功能")
        layout = QVBoxLayout()

        # 操作步骤提示
        self.cds_hint = QLabel(
            "<b>操作步骤：</b><br>"
            "1. 点击「切换到Root权限」按钮（若未切换）<br>"
            "2. 点击「开始获取CDS日志」<br>"
            "3. <font color='#FF3B30'>在此期间复现问题</font><br>"
            "4. 问题复现后点击「停止并导出日志」"
        )
        self.cds_hint.setWordWrap(True)
        self.cds_hint.setStyleSheet("color: #6E6E73; font-size: 12px;")
        layout.addWidget(self.cds_hint)

        # 控制按钮
        btn_layout = QHBoxLayout()
        self.get_cds_log_btn = self._create_button("开始获取CDS日志", "SuccessButton", self.start_get_cds_log, enabled=False)
        self.stop_cds_log_btn = self._create_button("停止并导出日志", "DangerButton", self.stop_and_export_cds_log, enabled=False)
        btn_layout.addWidget(self.get_cds_log_btn)
        btn_layout.addWidget(self.stop_cds_log_btn)
        layout.addLayout(btn_layout)

        # 日志过滤功能
        filter_layout = QHBoxLayout()
        self.cds_filter_label = QLabel("日志过滤:")
        filter_layout.addWidget(self.cds_filter_label)
        self.cds_filter_edit = QLineEdit()
        self.cds_filter_edit.setPlaceholderText("输入关键字过滤日志...")
        self.cds_filter_edit.textChanged.connect(self.apply_cds_filter)
        filter_layout.addWidget(self.cds_filter_edit)
        
        self.clear_filter_btn = self._create_button("清除过滤", "InfoButton", self.clear_cds_filter)
        self.clear_filter_btn.setMaximumWidth(80)
        filter_layout.addWidget(self.clear_filter_btn)
        layout.addLayout(filter_layout)

        # 实时日志显示
        self.cds_realtime_text = QTextEdit()
        self.cds_realtime_text.setReadOnly(True)
        self.cds_realtime_text.setPlaceholderText("CDS实时日志将显示在这里...（带时间戳）")
        # 增加日志显示区域的最大高度，方便查看更多日志内容
        self.cds_realtime_text.setMaximumHeight(250)
        layout.addWidget(self.cds_realtime_text)
        
        # 存储所有日志行，用于过滤功能
        self.cds_log_lines = []

        # 清空按钮
        self.clear_cds_log_btn = self._create_button("清空CDS日志", "InfoButton", self.clear_cds_log)
        self.clear_cds_log_btn.setMaximumWidth(120)
        layout.addWidget(self.clear_cds_log_btn, alignment=Qt.AlignRight)

        self.cds_group.setLayout(layout)
        return self.cds_group

    def _create_button(self, text, object_name=None, clicked_slot=None, enabled=True):
        """创建按钮的辅助方法"""
        button = QPushButton(text)
        if object_name:
            button.setObjectName(object_name)
        if clicked_slot:
            button.clicked.connect(clicked_slot)
        button.setEnabled(enabled)
        return button

    def create_log_and_progress_area(self):
        """创建日志和进度区域"""
        layout = QVBoxLayout()

        # 进度条
        prog_layout = QHBoxLayout()
        self.progress_label = QLabel("传输进度:")
        self.progress_bar = CustomProgressBar()
        self.progress_bar.setValue(0)
        self.transfer_status_label = QLabel("就绪")
        self.transfer_status_label.setStyleSheet("color: #6E6E73;")
        self.transfer_status_label.setMinimumWidth(200)
        prog_layout.addWidget(self.progress_label)
        prog_layout.addWidget(self.progress_bar, 1)
        prog_layout.addWidget(self.transfer_status_label)
        layout.addLayout(prog_layout)

        return layout

    def load_presets(self):
        """加载路径预设"""
        self.path_combo.clear()
        presets = [
            {"name": "hard目录", "path": "/usr/local/bin/Robot/HRCPS/hard"},
            {"name": "hrcps配置", "path": "/usr/local/etc/HRCPS"},
            {"name": "数据库文件", "path": "/home/ftp/log"},
            {"name": "程序文件", "path": "/home/ftp/RobotApp"},
            {"name": "cds程序目录", "path": "/usr/local/bin/Robot/CodeSys/CSbin/Platforms/Linux/Bin/"}
        ]
        # 修复：正确添加预设项（名称+路径关联）
        for preset in presets:
            display_text = preset["path"]
            self.path_combo.addItem(display_text, preset["path"])
        # 确保默认显示占位符（清空当前文本）
        self.path_combo.setCurrentIndex(-1)
        # 修复：设置行编辑的占位符（兼容PySide6）
        line_edit = self.path_combo.lineEdit()
        if line_edit:
            line_edit.setPlaceholderText("请输入远程路径，或选择预设...")

    # ======================== 核心功能实现 ========================
    def connect_to_server(self, host=None, port=None, username=None, password=None):
        """连接服务器"""
        if self.is_connected:
            QMessageBox.warning(self, "已连接", "请先断开当前连接")
            return

        # 获取连接参数
        # 如果参数从外部传入，直接使用；否则初始化为空字符串
        if host is None:
            host = ""
        if port is None:
            port = ""
        if username is None:
            username = ""
        if password is None:
            password = ""
        
        # 如果参数仍然是空字符串（即没有从外部传入），尝试从UI控件获取
        if not (host and port and username and password):
            # 检查是否存在连接参数输入控件
            if hasattr(self, 'host_edit') and hasattr(self, 'port_edit') and hasattr(self, 'username_edit') and hasattr(self, 'password_edit'):
                host = self.host_edit.text().strip()
                port = self.port_edit.text().strip()
                username = self.username_edit.text().strip()
                password = self.password_edit.text().strip()
            else:
                # 如果没有这些控件，尝试从连接设置页面获取参数
                QMessageBox.warning(self, "参数错误", "无法获取连接参数，请先在连接设置页面填写连接信息")
                return
        else:
            # 参数已经从外部传入，直接使用
            host = host.strip()
            port = str(port).strip()
            username = username.strip()
            password = password.strip()

        # 参数验证
        if not all([host, port, username, password]):
            QMessageBox.warning(self, "参数错误", "请填写所有连接信息")
            return

        try:
            port = int(port)
        except ValueError:
            QMessageBox.warning(self, "端口错误", "端口号必须是数字")
            return

        # 调用工作线程连接
        QMetaObject.invokeMethod(
            self.sftp_worker, "connect",
            Qt.QueuedConnection,
            Q_ARG(str, host),
            Q_ARG(int, port),
            Q_ARG(str, username),
            Q_ARG(str, password)
        )

    def on_connection_established(self):
        """连接成功回调"""
        self.is_connected = True
        self.current_remote_path = "/"
        # 安全更新路径组合框
        if hasattr(self, 'path_combo'):
            try:
                self.path_combo.setEditText("/")
            except RuntimeError:
                print("路径组合框已被删除，无法更新状态")

        # 更新UI状态
        # 更新UI状态 - 添加属性存在性检查，避免AttributeError
        if hasattr(self, 'connect_button'):
            try:
                self.connect_button.setEnabled(False)
            except RuntimeError:
                print("连接按钮已被删除，无法更新状态")
        if hasattr(self, 'disconnect_button'):
            try:
                self.disconnect_button.setEnabled(True)
            except RuntimeError:
                print("断开按钮已被删除，无法更新状态")
        # 安全更新文件操作按钮状态
        if hasattr(self, 'upload_file_btn'):
            try:
                self.upload_file_btn.setEnabled(True)
            except RuntimeError:
                print("上传文件按钮已被删除，无法更新状态")
        if hasattr(self, 'upload_dir_btn'):
            try:
                self.upload_dir_btn.setEnabled(True)
            except RuntimeError:
                print("上传目录按钮已被删除，无法更新状态")
        if hasattr(self, 'download_file_btn'):
            try:
                self.download_file_btn.setEnabled(True)
            except RuntimeError:
                print("下载文件按钮已被删除，无法更新状态")
        if hasattr(self, 'download_dir_btn'):
            try:
                self.download_dir_btn.setEnabled(True)
            except RuntimeError:
                print("下载目录按钮已被删除，无法更新状态")
        if hasattr(self, 'switch_root_btn'):
            try:
                self.switch_root_btn.setEnabled(True)
            except RuntimeError:
                print("切换Root按钮已被删除，无法更新状态")

        # 刷新远程目录
        self.refresh_remote_view()

        # 更新状态栏
        if hasattr(self, 'statusBar') and callable(self.statusBar):
            try:
                self.statusBar().showMessage(f"连接状态: 已连接 | 传输速度: 0 KB/s | 当前路径: {self.current_remote_path}")
            except RuntimeError:
                print("状态栏已被删除，无法更新状态")
        # 安全记录日志
        if hasattr(self, 'append_log'):
            try:
                self.append_log("[SUCCESS] 已成功连接到服务器", "success")
            except RuntimeError as e:
                print(f"记录日志失败: {str(e)}")
        if hasattr(self, 'on_connect_success') and callable(self.on_connect_success):
            self.on_connect_success()

    def on_connection_failed(self, error_msg):
        """连接失败回调"""
        self.is_connected = False
        if hasattr(self, 'connect_button'):
            try:
                self.connect_button.setEnabled(True)
            except RuntimeError:
                print("连接按钮已被删除，无法更新状态")
        if hasattr(self, 'disconnect_button'):
            try:
                self.disconnect_button.setEnabled(False)
            except RuntimeError:
                print("断开按钮已被删除，无法更新状态")
        # 安全更新UI状态
        if hasattr(self, 'file_table'):
            try:
                self.file_table.setEnabled(False)
                self.file_table.setRowCount(0)
            except RuntimeError:
                print("文件表格已被删除，无法更新状态")
        if hasattr(self, 'transfer_status_label'):
            try:
                self.transfer_status_label.setText("连接失败")
            except RuntimeError:
                print("传输状态标签已被删除，无法更新状态")
        if hasattr(self, 'statusBar') and callable(self.statusBar):
            try:
                self.statusBar().showMessage("连接状态: 未连接 | 传输速度: 0 KB/s | 当前路径: /")
            except RuntimeError:
                print("状态栏已被删除，无法更新状态")
        QMessageBox.critical(self, "连接失败", error_msg)
        if hasattr(self, 'on_connect_failed') and callable(self.on_connect_failed):
            self.on_connect_failed(error_msg)

    def on_connection_lost(self):
        """连接丢失回调"""
        self.is_connected = False
        # 安全记录日志
        if hasattr(self, 'append_log'):
            try:
                self.append_log("[ERROR] 连接已丢失", "error")
            except RuntimeError as e:
                print(f"记录日志失败: {str(e)}")
        self.disconnect()

    def disconnect(self):
        """断开连接"""
        if self.is_operating:
            QMessageBox.warning(self, "操作中", "请先完成当前传输任务")
            return

        # 停止CDS日志线程（如果运行中）
        if self.cds_thread and self.cds_thread.isRunning():
            self.cds_thread.running = False
            self.cds_thread.wait()

        # 调用工作线程断开连接
        QMetaObject.invokeMethod(self.sftp_worker, "disconnect", Qt.QueuedConnection)

        # 重置状态
        self.is_connected = False
        self.is_root_mode = False
        self.root_shell = None
        self.root_channel = None
        self.current_remote_path = "/"

        # 更新UI - 只更新存在的控件，并处理已删除的C++对象
        if hasattr(self, 'upload_file_btn'):
            try:
                self.upload_file_btn.setEnabled(False)
            except RuntimeError:
                print(f"上传文件按钮已被删除，无法更新状态")
        if hasattr(self, 'upload_dir_btn'):
            try:
                self.upload_dir_btn.setEnabled(False)
            except RuntimeError:
                print(f"上传目录按钮已被删除，无法更新状态")
        if hasattr(self, 'switch_root_btn'):
            try:
                self.switch_root_btn.setEnabled(False)
            except RuntimeError:
                print(f"切换Root按钮已被删除，无法更新状态")
        if hasattr(self, 'restart_cps_btn'):
            try:
                self.restart_cps_btn.setEnabled(False)
            except RuntimeError:
                print(f"重启CPS按钮已被删除，无法更新状态")
        if hasattr(self, 'restart_cds_btn'):
            try:
                self.restart_cds_btn.setEnabled(False)
            except RuntimeError:
                print(f"重启CDS按钮已被删除，无法更新状态")
        if hasattr(self, 'get_cds_log_btn'):
            try:
                self.get_cds_log_btn.setEnabled(False)
            except RuntimeError:
                print(f"获取CDS日志按钮已被删除，无法更新状态")
        if hasattr(self, 'stop_cds_log_btn'):
            try:
                self.stop_cds_log_btn.setEnabled(False)
            except RuntimeError:
                print(f"停止CDS日志按钮已被删除，无法更新状态")
        if hasattr(self, 'root_status_label'):
            try:
                self.root_status_label.setText("当前权限：普通用户")
                self.root_status_label.setStyleSheet("")
            except RuntimeError:
                print(f"Root状态标签已被删除，无法更新状态")
        if hasattr(self, 'file_table'):
            try:
                self.file_table.setRowCount(0)
            except RuntimeError:
                print(f"文件表格已被删除，无法更新状态")
        if hasattr(self, 'transfer_status_label'):
            try:
                self.transfer_status_label.setText("已断开连接")
            except RuntimeError:
                print(f"传输状态标签已被删除，无法更新状态")
        if hasattr(self, 'statusBar'):
            try:
                self.statusBar().showMessage("连接状态: 未连接 | 传输速度: 0 KB/s | 当前路径: /")
            except RuntimeError:
                print(f"状态栏已被删除，无法更新状态")
        if hasattr(self, 'append_log'):
            try:
                self.append_log("[DISCONNECT] 已成功断开连接", "info")
            except RuntimeError as e:
                print(f"记录日志失败: {str(e)}")

    def refresh_remote_view(self):
        """刷新远程目录视图"""
        if not self.is_connected:
            return
        QMetaObject.invokeMethod(
            self.sftp_worker, "list_directory",
            Qt.QueuedConnection,
            Q_ARG(str, self.current_remote_path)
        )

    def goto_path(self):
        """跳转到指定路径"""
        if not self.is_connected:
            QMessageBox.warning(self, "未连接", "请先建立SSH连接")
            return

        # 获取目标路径
        current_index = self.path_combo.currentIndex()
        if current_index >= 0:
            path = self.path_combo.itemData(current_index)
            if not path:
                path = self.path_combo.currentText().strip()
        else:
            path = self.path_combo.currentText().strip()

        if not path:
            QMessageBox.warning(self, "路径为空", "请输入或选择有效的远程路径")
            return

        # 规范化路径
        path = normalize_path(path)
        self.current_remote_path = path
        self.append_log(f"[NAV] 正在访问路径: {path}", "info")

        # 更新路径栏显示
        self.path_combo.setCurrentText(path)

        # 刷新目录
        QMetaObject.invokeMethod(
            self.sftp_worker, "list_directory",
            Qt.QueuedConnection,
            Q_ARG(str, path)
        )

        # 更新状态栏
        self.statusBar().showMessage(f"连接状态: 已连接 | 传输速度: {self.transfer_speed:.1f} KB/s | 当前路径: {path}")

    def go_back(self):
        """返回上一级目录"""
        if not self.is_connected:
            return
        
        # 如果当前已经是根目录，则无法返回
        if self.current_remote_path == "/":
            QMessageBox.information(self, "提示", "当前已是根目录，无法返回上一级")
            return
        
        # 获取上一级目录路径
        path_parts = self.current_remote_path.split("/")
        # 如果路径以/开头，保持开头的/，例如：/a/b/c -> /a/b
        if path_parts[0] == "":
            parent_path = "/" + "/".join(path_parts[1:-1]) if len(path_parts) > 2 else "/"
        else:
            parent_path = "/".join(path_parts[:-1])
        
        # 规范化路径
        parent_path = normalize_path(parent_path)
        self.current_remote_path = parent_path
        self.append_log(f"[NAV] 返回上一级，当前路径: {parent_path}", "info")
        
        # 更新路径栏显示
        self.path_combo.setCurrentText(parent_path)
        
        # 刷新目录
        QMetaObject.invokeMethod(
            self.sftp_worker, "list_directory",
            Qt.QueuedConnection,
            Q_ARG(str, parent_path)
        )
        
        # 更新状态栏
        self.statusBar().showMessage(f"连接状态: 已连接 | 传输速度: {self.transfer_speed:.1f} KB/s | 当前路径: {parent_path}")
    
    def on_file_table_double_clicked(self, item):
        """文件表格双击事件处理"""
        if not self.is_connected:
            return
        
        row = item.row()
        filename_item = self.file_table.item(row, 0)
        if not filename_item:
            return
        
        # 获取文件名（去掉图标前缀）
        filename_text = filename_item.text()
        if filename_text.startswith("📂 "):
            # 是目录
            filename = filename_text[2:]
            
            # 构建新路径
            if self.current_remote_path == "/":
                new_path = f"/{filename}"
            else:
                new_path = f"{self.current_remote_path}/{filename}"
            
            # 规范化路径
            new_path = normalize_path(new_path)
            self.current_remote_path = new_path
            self.append_log(f"[NAV] 正在访问路径: {new_path}", "info")
            
            # 更新路径栏显示
            self.path_combo.setCurrentText(new_path)
            
            # 刷新目录
            QMetaObject.invokeMethod(
                self.sftp_worker, "list_directory",
                Qt.QueuedConnection,
                Q_ARG(str, new_path)
            )
            
            # 更新状态栏
            self.statusBar().showMessage(f"连接状态: 已连接 | 传输速度: {self.transfer_speed:.1f} KB/s | 当前路径: {new_path}")
        elif filename_text.startswith("📄 "):
            # 是文件
            filename = filename_text[2:]
            
            # 构建完整路径
            if self.current_remote_path == "/":
                file_path = f"/{filename}"
            else:
                file_path = f"{self.current_remote_path}/{filename}"
            
            # 规范化路径
            file_path = normalize_path(file_path)
            
            # 读取文件内容
            self.append_log(f"[EDIT] 正在读取文件: {file_path}", "info")
            QMetaObject.invokeMethod(
                self.sftp_worker, "read_file",
                Qt.QueuedConnection,
                Q_ARG(str, file_path)
            )
    
    @Slot(str, str)
    def on_file_content_received(self, file_path, content):
        """处理接收到的文件内容，打开编辑器窗口"""
        self.append_log(f"[DEBUG] 收到文件内容: {file_path}, 内容长度: {len(content)}字符", "info")
        self.append_log(f"[EDIT] 文件内容读取完成: {file_path}", "info")
        
        # 打开文件编辑器窗口，将其保存为实例变量以防止被垃圾回收
        self.editor_window = FileEditorWindow(file_path, content, self.sftp_worker)
        self.editor_window.setModal(True)  # 设置为模态窗口
        self.editor_window.exec()  # 使用 exec() 而不是 show() 显示窗口
    
    def update_file_table(self, files):
        """更新文件表格"""
        # 排序文件列表：目录在前，文件在后，然后按名称字母顺序排序
        files_sorted = sorted(files, key=lambda x: (not x['is_dir'], x['name'].lower()))
        
        self.file_table.setRowCount(len(files_sorted))
        for row, file in enumerate(files_sorted):
            filename = file['name']
            is_dir = file['is_dir']
            file_type = "目录" if is_dir else "文件"
            size_str = "-" if is_dir else self.format_file_size(file['size'])
            mtime_str = datetime.datetime.fromtimestamp(file['mtime']).strftime("%Y-%m-%d %H:%M:%S")

            # 创建表格项
            name_item = QTableWidgetItem(f"{'📂' if is_dir else '📄'} {filename}")
            type_item = QTableWidgetItem(file_type)
            size_item = QTableWidgetItem(size_str)
            mtime_item = QTableWidgetItem(mtime_str)

            # 设置不可编辑
            for item in [name_item, type_item, size_item, mtime_item]:
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)

            # 添加到表格
            self.file_table.setItem(row, 0, name_item)
            self.file_table.setItem(row, 1, type_item)
            self.file_table.setItem(row, 2, size_item)
            self.file_table.setItem(row, 3, mtime_item)

    @staticmethod
    def format_file_size(size):
        """格式化文件大小"""
        if size < 0:
            return "未知"
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024.0:
                return f"{size:.1f} {unit}"
            size /= 1024.0
        return f"{size:.1f} TB"

    def show_file_context_menu(self, pos):
        """显示文件上下文菜单"""
        if not self.is_connected:
            return

        selected = self.file_table.selectedItems()
        if not selected:
            return

        # 获取选中项信息
        row = selected[0].row()
        name_item = self.file_table.item(row, 0)
        type_item = self.file_table.item(row, 1)
        if not name_item or not type_item:
            return

        filename = name_item.text().replace("📂 ", "").replace("📄 ", "")
        is_dir = type_item.text() == "目录"
        full_path = join_paths(self.current_remote_path, filename)

        # 创建菜单
        menu = QMenu()
        if is_dir:
            open_action = QAction("📂 打开目录", self)
            open_action.triggered.connect(lambda: self.goto_path_by_name(filename))
            menu.addAction(open_action)

            download_action = QAction("📥 下载目录", self)
            download_action.triggered.connect(lambda: self.download_item(full_path, True))
            menu.addAction(download_action)
        else:
            download_action = QAction("📥 下载文件", self)
            download_action.triggered.connect(lambda: self.download_item(full_path, False))
            menu.addAction(download_action)

        # 上传选项
        upload_file = QAction("📤 上传文件到当前目录", self)
        upload_file.triggered.connect(lambda: self.upload_to_current_dir(False))
        menu.addAction(upload_file)

        upload_dir = QAction("📤 上传目录到当前目录", self)
        upload_dir.triggered.connect(lambda: self.upload_to_current_dir(True))
        menu.addAction(upload_dir)

        # 显示菜单
        menu.exec(self.file_table.mapToGlobal(pos))

    def goto_path_by_name(self, dirname):
        """通过目录名跳转"""
        new_path = join_paths(self.current_remote_path, dirname)
        self.path_combo.setEditText(new_path)
        self.goto_path()

    def upload_to_current_dir(self, is_dir=False):
        """上传文件/目录到当前目录"""
        if self.is_operating:
            QMessageBox.warning(self, "操作中", "已有传输任务正在进行，请等待完成后再试")
            return

        # 选择本地文件/目录
        if is_dir:
            local_path = QFileDialog.getExistingDirectory(self, "选择要上传的目录")
        else:
            local_path, _ = QFileDialog.getOpenFileName(self, "选择要上传的文件")

        if not local_path:
            self.append_log("[UPLOAD] 用户取消了上传操作。", "info")
            return

        # 启动上传任务
        operation = "upload_dir" if is_dir else "upload_file"
        self.start_transfer_task(operation, local_path, self.current_remote_path)

    def download_selected_file(self):
        """下载选中的文件"""
        if not self.is_connected:
            QMessageBox.warning(self, "连接异常", "请先建立SFTP连接")
            return

        selected = self.file_table.selectedItems()
        if not selected:
            QMessageBox.warning(self, "选择错误", "请先选择一个文件")
            return

        # 获取选中项信息
        row = selected[0].row()
        name_item = self.file_table.item(row, 0)
        type_item = self.file_table.item(row, 1)
        if not name_item or not type_item:
            return

        filename = name_item.text().replace("📂 ", "").replace("📄 ", "")
        is_dir = type_item.text() == "目录"
        if is_dir:
            QMessageBox.warning(self, "选择错误", "请选择一个文件，而不是目录")
            return

        full_path = join_paths(self.current_remote_path, filename)
        self.download_item(full_path, False)

    def download_selected_dir(self):
        """下载选中的目录"""
        if not self.is_connected:
            QMessageBox.warning(self, "连接异常", "请先建立SFTP连接")
            return

        selected = self.file_table.selectedItems()
        if not selected:
            QMessageBox.warning(self, "选择错误", "请先选择一个目录")
            return

        # 获取选中项信息
        row = selected[0].row()
        name_item = self.file_table.item(row, 0)
        type_item = self.file_table.item(row, 1)
        if not name_item or not type_item:
            return

        filename = name_item.text().replace("📂 ", "").replace("📄 ", "")
        is_dir = type_item.text() == "目录"
        if not is_dir:
            QMessageBox.warning(self, "选择错误", "请选择一个目录，而不是文件")
            return

        full_path = join_paths(self.current_remote_path, filename)
        self.download_item(full_path, True)

    def download_item(self, remote_path, is_dir):
        """下载选中项"""
        if self.is_operating:
            QMessageBox.warning(self, "操作中", "已有传输任务正在进行，请等待完成后再试")
            return

        # 选择保存目录
        local_dir = QFileDialog.getExistingDirectory(self, "选择保存目录")
        if not local_dir:
            self.append_log("[DOWNLOAD] 用户取消了下载操作。", "info")
            return

        # 构建本地路径
        task_name = os.path.basename(remote_path)
        local_path = os.path.join(local_dir, task_name)

        # 启动下载任务
        operation = "download_dir" if is_dir else "download_file"
        self.start_transfer_task(operation, local_path, remote_path)

    def start_transfer_task(self, operation, local_path, remote_path):
        """启动传输任务"""
        if not self.sftp_worker or not self.sftp_worker.is_connected:
            QMessageBox.warning(self, "连接异常", "SFTP连接已断开，请重新连接")
            return

        self.is_operating = True
        self.set_operation_state(True)

        # 设置状态提示
        action = "上传" if operation.startswith("upload") else "下载"
        task_name = os.path.basename(local_path if operation.startswith("upload") else remote_path)
        self.transfer_status_label.setText(f"正在{action}: {task_name}")

        # 获取transport对象
        transport = self.sftp_worker.transport

        # 创建传输任务
        self.current_sftp_task = SFTPTask(
            operation=operation,
            sftp_client=self.sftp_worker.sftp_client,
            transport=transport,
            local_path=local_path,
            remote_path=remote_path,
            parent=self
        )

        # 连接信号
        self.current_sftp_task.progress_signal.connect(self.update_progress, Qt.QueuedConnection)
        self.current_sftp_task.log_signal.connect(self.append_log, Qt.QueuedConnection)
        # 连接文件覆盖信号
        self.current_sftp_task.file_exists_signal.connect(self.handle_file_exists, Qt.QueuedConnection)
        self.current_sftp_task.finished.connect(self.on_transfer_finished, Qt.QueuedConnection)
        self.file_override_signal.connect(self.current_sftp_task.file_override_response, Qt.QueuedConnection)

        # 启动任务
        self.thread_pool.start(self.current_sftp_task)
        self.append_log(f"[TASK] 开始{action}: {task_name}", "info")

    def handle_file_exists(self, local_path, remote_path):
        """处理文件覆盖确认"""
        filename = os.path.basename(remote_path if "upload" in self.current_sftp_task.operation else local_path)

        # 弹出覆盖确认对话框
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("文件已存在")
        msg_box.setText(f"文件 '{filename}' 已存在，是否覆盖？")
        msg_box.setIcon(QMessageBox.Question)

        # 添加按钮
        yes_btn = msg_box.addButton("覆盖", QMessageBox.YesRole)
        no_btn = msg_box.addButton("跳过", QMessageBox.NoRole)
        yes_all_btn = msg_box.addButton("全部覆盖", QMessageBox.AcceptRole)
        no_all_btn = msg_box.addButton("全部跳过", QMessageBox.RejectRole)

        msg_box.exec()
        clicked_btn = msg_box.clickedButton()

        # 处理选择结果
        override = False
        if clicked_btn == yes_btn:
            override = True
        elif clicked_btn == yes_all_btn:
            override = True
            self.current_sftp_task.override_all = True
            self.append_log("[NOTE] 已选择「全部覆盖」后续文件", "info")
        elif clicked_btn == no_all_btn:
            self.current_sftp_task.skip_all = True
            self.append_log("[NOTE] 已选择「全部跳过」后续文件", "info")

        # 发送选择结果
        self.file_override_signal.emit(override)

    def on_transfer_finished(self):
        """传输任务完成回调"""
        self.current_sftp_task = None
        self.is_operating = False
        self.progress_bar.setValue(0)
        self.transfer_status_label.setText("传输完成")
        self.set_operation_state(False)
        self.append_log("[TASK] 传输任务已完成", "success")

    def update_progress(self, value):
        self.progress_bar.setValue(int(value))

        # 修复：正确计算传输速度（基于文件大小和时间差）
        current_time = time.time()
        if (hasattr(self, '_last_progress_time') and
                hasattr(self, '_last_progress_value') and
                hasattr(self, 'current_sftp_task') and
                self.current_sftp_task and
                self.current_sftp_task.total_size > 0):

            time_diff = current_time - self._last_progress_time
            if time_diff > 0.1:  # 避免过快更新
                # 计算实际传输字节数
                byte_diff = (value - self._last_progress_value) / 100 * self.current_sftp_task.total_size
                # 转换为KB/s
                self.transfer_speed = max(0, byte_diff / (1024 * time_diff))
                self.statusBar().showMessage(
                    f"连接状态: {self.get_connection_status_text()} | 传输速度: {self.transfer_speed:.1f} KB/s | 当前路径: {self.current_remote_path}"
                )
        self._last_progress_time = current_time
        self._last_progress_value = value

    def set_operation_state(self, is_running):
        """设置操作状态（禁用/启用按钮）"""
        # 基础连接按钮（核心修复：明确状态判断）
        # self.connect_button.setEnabled(not self.is_connected and not is_running)
        # self.disconnect_button.setEnabled(self.is_connected and not is_running)

        # 传输按钮
        self.upload_file_btn.setEnabled(not is_running and self.is_connected)
        self.upload_dir_btn.setEnabled(not is_running and self.is_connected)
        self.download_file_btn.setEnabled(not is_running and self.is_connected)
        self.download_dir_btn.setEnabled(not is_running and self.is_connected)

        # Root相关按钮
        self.switch_root_btn.setEnabled(not is_running and self.is_connected and not self.is_root_mode)
        self.restart_cps_btn.setEnabled(not is_running and self.is_root_mode)
        self.restart_cds_btn.setEnabled(not is_running and self.is_root_mode)
        self.get_cds_log_btn.setEnabled(not is_running and self.is_root_mode)
        # 修复：stop_cds_log_btn 启用逻辑（CDS线程运行时启用）
        self.stop_cds_log_btn.setEnabled(
            self.is_root_mode and
            self.cds_thread is not None and
            self.cds_thread.isRunning()
        )

        # 禁用文件表格操作（如果有任务运行）
        self.file_table.setDisabled(is_running)
        self.path_combo.setDisabled(is_running)
        self.goto_btn.setDisabled(is_running)

    def switch_to_root(self):
        """切换到Root权限（彻底消除信号断开警告）"""
        if not self.is_connected:
            QMessageBox.warning(self, "未连接", "请先建立SSH连接")
            return

        if self.is_root_mode:
            self.append_log("[INFO] 已处于Root权限模式", "info")
            return

        # 获取Root密码
        root_pwd = self.root_password_edit.text().strip()
        if not root_pwd:
            QMessageBox.warning(self, "密码为空", "请输入Root密码")
            return

        self.append_log("[AUTH] 尝试切换到Root权限（PTY交互式模式）...", "info")

        # 检查SSH客户端有效性
        if not hasattr(self.sftp_worker, 'ssh_client') or not self.sftp_worker.ssh_client:
            self.append_log("[ERROR] SSH客户端未初始化，无法切换Root", "error")
            QMessageBox.critical(self, "错误", "SSH连接未建立，请重新连接服务器")
            return

        # ========== 核心修复：移除不必要的disconnect ==========
        # 每次新建RootShellManager实例，信号默认未绑定，无需disconnect
        self.root_shell_manager = RootShellManager(
            ssh_client=self.sftp_worker.ssh_client,
            root_password=root_pwd,
            parent=self
        )

        # 直接绑定信号（新实例无旧绑定，不会重复）
        self.root_shell_manager.result_signal.connect(self.on_root_switch_result)
        self.root_shell_manager.log_signal.connect(self.append_log)

        # 在线程中执行
        import threading
        switch_thread = threading.Thread(target=self.root_shell_manager.switch_to_root)
        switch_thread.daemon = True
        switch_thread.start()

    def on_root_switch_result(self, success, message):
        """Root切换结果回调（确保在主线程执行UI操作）"""
        # 强制切换到主线程更新UI（防止线程安全问题）
        from PySide6.QtCore import QMetaObject, Qt, Q_ARG
        QMetaObject.invokeMethod(self, "_update_root_status",
            Qt.QueuedConnection,
            Q_ARG(bool, success),
            Q_ARG(str, message)
        )

    @Slot(bool, str)
    def _update_root_status(self, success, message):
        """主线程更新Root状态"""
        if success:
            self.is_root_mode = True
            self.root_status_label.setText("当前权限：Root")
            self.root_status_label.setStyleSheet("color: #34C759; font-weight: bold;")
            self.restart_cps_btn.setEnabled(True)
            self.restart_cds_btn.setEnabled(True)
            self.get_cds_log_btn.setEnabled(True)
            self.append_log(f"[SUCCESS] {message}", "success")
            QMessageBox.information(self, "成功", "Root权限切换成功！")
        else:
            self.is_root_mode = False
            self.root_status_label.setText("当前权限：普通用户")
            self.root_status_label.setStyleSheet("color: #FF6B6B; font-weight: bold;")
            self.append_log(f"[ERROR] {message}", "error")
            QMessageBox.warning(self, "切换失败", message)

    def restart_hr_cps_service(self):
        """重启HR_CPS服务"""
        self.execute_remote_command("sudo systemctl restart hr_cps", "HR_CPS 服务")

    def restart_hr_cds_service(self):
        """重启HR_CDS服务"""
        self.execute_remote_command("sudo systemctl restart hr_cds", "HR_CDS 服务")

    def execute_remote_command(self, cmd, service_name):
        """执行远程命令（使用Root Shell）"""
        if not self.is_root_mode or not hasattr(self, 'root_shell_manager'):
            QMessageBox.warning(self, "权限不足", "需要先切换到Root权限")
            return

        self.append_log(f"[RESTART] 正在重启{service_name}...", "info")

        # 定义在后台执行的命令函数
        def run_remote_command():
            try:
                # 使用已建立的Root Shell执行命令
                channel = self.root_shell_manager.channel
                if not channel or not channel.active:
                    raise Exception("Root Shell已断开")

                # 发送重启命令
                channel.send(f"{cmd}\n")
                time.sleep(3)
                output = self.root_shell_manager._read_channel_output()

                if "failed" in output.lower() or "error" in output.lower():
                    self.append_log(f"[ERROR] 重启{service_name}失败: {output.strip()}", "error")
                else:
                    self.append_log(f"[SUCCESS] {service_name}重启成功: {output.strip()}", "success")

            except Exception as e:
                self.append_log(f"[ERROR] 执行命令失败: {str(e)}", "error")

        # 使用线程池执行命令，避免阻塞UI
        command_task = TaskRunnable(run_remote_command)
        self.thread_pool.start(command_task)

    def start_get_cds_log(self):
        """开始获取CDS日志"""
        if not self.is_root_mode:
            QMessageBox.warning(self, "权限不足", "获取CDS日志需要Root权限")
            return

        if self.cds_thread and self.cds_thread.isRunning():
            self.append_log("[WARNING] CDS日志抓取已在运行", "warning")
            return

        # 获取参数
        host = ""
        port = ""
        username = ""
        password = ""
        
        # 尝试从UI控件获取参数
        if hasattr(self, 'host_edit') and hasattr(self, 'port_edit') and hasattr(self, 'username_edit') and hasattr(self, 'password_edit'):
            host = self.host_edit.text().strip()
            port = self.port_edit.text().strip()
            username = self.username_edit.text().strip()
            password = self.password_edit.text().strip()
        else:
            # 如果没有这些控件，尝试使用默认值
            host = "192.168.56.105"
            port = "22"
            username = "hans"
            password = "hans"
        
        root_pwd = self.root_password_edit.text().strip()

        if not root_pwd:
            QMessageBox.warning(self, "密码为空", "请输入Root密码")
            return

        # 验证并转换端口号
        try:
            port = int(port)
        except ValueError:
            QMessageBox.warning(self, "端口错误", "端口号必须是数字")
            return

        # 创建CDS日志线程
        self.cds_thread = CDSLogSSHThread(
            host=host,
            port=port,
            username=username,
            password=password,
            root_password=root_pwd,
            parent=self
        )

        # 连接信号（使用QueuedConnection确保跨线程信号正确传递）
        # 只将realtime_log_signal连接到on_cds_log_received，确保实时日志只显示在CDS实时日志框中
        self.cds_thread.realtime_log_signal.connect(self.on_cds_log_received, Qt.QueuedConnection)
        self.cds_thread.start_capture_signal.connect(self.on_start_capture, Qt.QueuedConnection)
        self.cds_thread.finished.connect(self.on_cds_thread_finished, Qt.QueuedConnection)

        # 启动线程
        self.cds_thread.start()
        
        # 清空之前的日志
        self.clear_cds_log()
        
        # 显示开始提示
        start_message = "[INFO] 已开始手动重启CDS请稍等30s..."
        self.cds_realtime_text.append(start_message)
        
        # 禁止其他操作
        self.set_operation_state(True)
        self.stop_cds_log_btn.setEnabled(True)
        self.get_cds_log_btn.setEnabled(False)
        # 禁用其他可能的操作按钮
        if hasattr(self, 'switch_root_btn'):
            self.switch_root_btn.setEnabled(False)
        if hasattr(self, 'restart_cps_btn'):
            self.restart_cps_btn.setEnabled(False)
        if hasattr(self, 'restart_cds_btn'):
            self.restart_cds_btn.setEnabled(False)
        
        # 只在连接设置页面显示启动信息，不在CDS实时日志框中显示
        self.append_log("[START] 开始实时获取CDS日志...", "info")
        
        # 显示正在手动重启CDS的提示
        QMessageBox.information(self, "正在重启CDS", "正在手动重启CDS服务，请稍候...\n\n重启完成后会提示您开始复现问题。")

    def stop_and_export_cds_log(self):
        """停止并导出CDS日志"""
        print(f"[DEBUG] stop_and_export_cds_log 被调用")
        
        if not self.cds_thread or not self.cds_thread.isRunning():
            print(f"[DEBUG] 没有正在运行的CDS日志任务")
            self.append_log("[WARNING] 没有正在运行的CDS日志任务", "warning")
            return

        # 检查是否有日志输出
        print(f"[DEBUG] cds_log_lines 数量: {len(self.cds_log_lines)}")
        if not self.cds_log_lines or len(self.cds_log_lines) <= 3:  # 只包含开始提示的情况
            print(f"[DEBUG] 日志为空或太少，不允许导出")
            QMessageBox.warning(self, "日志为空", "没有捕获到CDS日志，请先复现问题后再导出。")
            return

        # 选择保存目录
        save_dir = QFileDialog.getExistingDirectory(self, "选择日志保存目录")
        print(f"[DEBUG] 选择的保存目录: {save_dir}")
        if not save_dir:
            print(f"[DEBUG] 用户取消了日志导出")
            self.append_log("[INFO] 用户取消了日志导出", "info")
            return

        # 连接导出成功信号（只连接一次）
        if not hasattr(self, '_export_success_signal_connected'):
            self.cds_thread.export_success_signal.connect(self.on_cds_export_success, Qt.QueuedConnection)
            self._export_success_signal_connected = True
        
        # 停止日志线程并导出（不阻塞UI线程）
        # 注意：stop_and_export方法会在完成后自动发送finished信号
        self.cds_thread.stop_and_export(save_dir)
        
        # 禁用按钮，防止重复操作
        self.stop_cds_log_btn.setEnabled(False)
        self.get_cds_log_btn.setEnabled(False)
        self.set_operation_state(True)
        
        # 在CDS实时日志框中显示导出开始提示
        export_start_message = "[INFO] 正在导出CDS日志，请稍候..."
        self.cds_realtime_text.append(export_start_message)
        
        # 在连接设置页面显示启动信息
        self.append_log("[INFO] 正在导出CDS日志，请稍候...", "info")
    
    def on_cds_thread_finished(self):
        """CDS日志线程结束回调"""
        # 恢复UI状态
        self.stop_cds_log_btn.setEnabled(False)
        self.get_cds_log_btn.setEnabled(True)
        self.set_operation_state(False)
        # 启用其他操作按钮
        if hasattr(self, 'switch_root_btn'):
            self.switch_root_btn.setEnabled(True)
        if hasattr(self, 'restart_cps_btn'):
            self.restart_cps_btn.setEnabled(True)
        if hasattr(self, 'restart_cds_btn'):
            self.restart_cds_btn.setEnabled(True)
        
        # 清理线程
        if self.cds_thread:
            self.cds_thread = None
    
    def on_start_capture(self):
        """开始捕获实时CDS输出的回调"""
        # 弹窗提示用户可以开始复现问题
        QMessageBox.information(self, "开始获取CDS日志", "CDS日志获取已开始，请在此期间复现问题。\n\n问题复现后，请点击「停止并导出日志」按钮。")
    
    def on_cds_export_success(self, export_path):
        """CDS日志导出成功回调"""
        print(f"[DEBUG] on_cds_export_success 被调用，export_path = {export_path}")
        
        # 检查是否已经处理过导出成功
        if self.export_success_processed:
            print(f"[DEBUG] 导出成功已经处理过，跳过")
            return
        
        # 标记为已处理
        self.export_success_processed = True
        
        if export_path:
            # 导出成功
            # 在CDS实时日志框中显示导出成功提示
            export_success_message = f"[SUCCESS] CDS日志导出成功！保存路径: {export_path}"
            self.cds_realtime_text.append(export_success_message)
            
            # 在连接设置页面显示完成信息
            self.append_log(f"[STOP] CDS日志抓取已停止并导出到: {export_path}", "success")
            
            # 弹窗提示用户导出成功，并显示具体的导出路径
            QMessageBox.information(self, "导出成功", f"CDS日志已成功导出到:\n\n{export_path}")
        else:
            # 导出失败
            print(f"[DEBUG] 导出失败，export_path 为空")
            # 在CDS实时日志框中显示导出失败提示
            export_failure_message = "[ERROR] CDS日志导出失败！"
            self.cds_realtime_text.append(export_failure_message)
            
            # 在连接设置页面显示失败信息
            self.append_log("[ERROR] CDS日志导出失败！", "error")
            
            # 弹窗提示用户导出失败
            QMessageBox.warning(self, "导出失败", "CDS日志导出失败，请检查网络连接或服务器状态。")
    
    def on_cds_export_finished(self):
        """CDS日志导出完成回调"""
        # 清理线程
        if self.cds_thread:
            # 断开信号连接
            try:
                self.cds_thread.export_success_signal.disconnect(self.on_cds_export_success)
            except:
                pass
            self.cds_thread = None
        
        # 恢复UI状态
        self.stop_cds_log_btn.setEnabled(False)
        self.get_cds_log_btn.setEnabled(True)
        self.set_operation_state(False)
        # 启用其他操作按钮
        if hasattr(self, 'switch_root_btn'):
            self.switch_root_btn.setEnabled(True)
        if hasattr(self, 'restart_cps_btn'):
            self.restart_cps_btn.setEnabled(True)
        if hasattr(self, 'restart_cds_btn'):
            self.restart_cds_btn.setEnabled(True)

    def on_cds_log_received(self, line):
        """接收CDS实时日志"""
        # 存储日志行到列表
        self.cds_log_lines.append(line)
        
        # 根据过滤条件显示日志
        filter_text = self.cds_filter_edit.text().lower()
        if not filter_text or filter_text in line.lower():
            # 添加到日志框
            try:
                self.cds_realtime_text.moveCursor(QTextCursor.End)
                self.cds_realtime_text.insertPlainText(line + "\n")  # 添加换行符，使日志更清晰
                self.cds_realtime_text.moveCursor(QTextCursor.End)
            except Exception as e:
                pass  # 静默处理错误，避免影响主程序

    def clear_cds_log(self):
        """清空CDS日志显示"""
        self.cds_realtime_text.clear()
        self.cds_log_lines.clear()
        self.append_log("[CLEAR] CDS日志显示区域已清空", "info")
        
    def apply_cds_filter(self):
        """应用日志过滤"""
        filter_text = self.cds_filter_edit.text().lower()
        
        # 清空当前显示的日志
        self.cds_realtime_text.clear()
        
        # 根据过滤条件重新显示日志
        for line in self.cds_log_lines:
            if not filter_text or filter_text in line.lower():
                self.cds_realtime_text.insertPlainText(line)
        
        # 移动到日志末尾
        self.cds_realtime_text.moveCursor(QTextCursor.End)
        
    def clear_cds_filter(self):
        """清除日志过滤"""
        self.cds_filter_edit.clear()
        self.apply_cds_filter()


# 独立的线程类定义
class SocketCommandThread(QThread):
    """执行socket命令的线程类"""
    result_ready = Signal(str)
    error_occurred = Signal(str)
    
    def __init__(self, socket, command):
        super().__init__()
        self.socket = socket
        self.command = command
    
    def run(self):
        try:
            # 发送命令前清空socket接收缓冲区
            try:
                # 设置非阻塞模式，尝试读取所有剩余数据
                self.socket.setblocking(False)
                while True:
                    remaining_data = self.socket.recv(4096)
                    if not remaining_data:
                        break
            except BlockingIOError:
                # 没有更多数据可读取，这是正常情况
                pass
            finally:
                # 恢复阻塞模式
                self.socket.setblocking(True)
            
            # 发送命令
            self.socket.sendall(self.command.encode())
            
            # 接收响应（确保接收完整的响应）
            data = ""
            while True:
                chunk = self.socket.recv(4096).decode()
                data += chunk
                # 检查响应是否完整（以分号结尾）
                if data.strip().endswith(';'):
                    break
            
            # 发送结果信号
            self.result_ready.emit(data)
        except Exception as e:
            # 发送错误信号
            self.error_occurred.emit(str(e))

class EncoderTool(QWidget):
    """基于PySide6的原点设置工具"""
    def __init__(self, robot_control_app, ssh_tool_app=None):
        super().__init__()
        self.socket = None
        self.robot_control_app = robot_control_app  # 存储robot_control_app引用
        self.ssh_tool_app = ssh_tool_app  # 存储ssh_tool_app引用
        self.motor_entries = []  # 存储电机侧输入框
        self.joint_entries = []  # 存储关节侧输入框
        self.setup_ui()
        # 保存当前工作线程，避免重复创建
        self.current_worker = None

    def setup_ui(self):
        """设置界面布局"""
        # 创建主布局
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(20)  # 设置布局间距
        main_layout.setContentsMargins(20, 20, 20, 20)  # 设置外边距

        # 顶部标题
        title_label = QLabel("原点设置工具")
        title_label.setStyleSheet(f"QLabel {{ font-family: {StyleConfig.FONT_FAMILY}; font-size: {StyleConfig.FONT_SIZE_H2}pt; font-weight: bold; color: {StyleConfig.TEXT_PRIMARY}; padding-bottom: 10px; }}")
        main_layout.addWidget(title_label, alignment=Qt.AlignCenter)

        # 设备配置区
        config_frame = QGroupBox("设备配置")
        config_frame.setStyleSheet("QGroupBox { font-weight: bold; border: 1px solid #ccc; border-radius: 6px; padding: 10px; margin-top: 10px; }")
        config_layout = QGridLayout(config_frame)
        config_layout.setSpacing(15)  # 设置内部间距
        

        # 编码器值输入区
        encoder_frame = QGroupBox("编码器值输入")
        encoder_frame.setStyleSheet("QGroupBox { font-weight: bold; border: 1px solid #ccc; border-radius: 6px; padding: 10px; margin-top: 10px; }")
        encoder_layout = QGridLayout(encoder_frame)
        encoder_layout.setSpacing(12)
        

        
        # 电机侧编码器值
        motor_title = QLabel("电机侧编码器值:")
        motor_title.setStyleSheet("QLabel { font-weight: bold; color: #333; margin-top: 5px; }")
        encoder_layout.addWidget(motor_title, 1, 0, 1, 7)
        
        # 电机侧通道标签
        channel_label = QLabel("通道")
        channel_label.setAlignment(Qt.AlignCenter)
        channel_label.setStyleSheet("QLabel { font-weight: bold; background-color: #f0f0f0; padding: 6px; border-radius: 4px; }")
        encoder_layout.addWidget(channel_label, 2, 0)
        
        for i in range(6):
            ch_label = QLabel(f"CH{i+1}")
            ch_label.setAlignment(Qt.AlignCenter)
            ch_label.setStyleSheet("QLabel { background-color: #f0f0f0; padding: 6px; border-radius: 4px; }")
            encoder_layout.addWidget(ch_label, 2, i+1)
        
        # 电机侧输入框
        self.motor_entries = []  # 存储电机侧输入框
        for i in range(6):
            # 创建输入框
            entry = QLineEdit()
            entry.setPlaceholderText(f"通道 {i+1}")
            entry.setStyleSheet("QLineEdit { padding: 8px; border: 1px solid #ccc; border-radius: 4px; }")
            entry.setValidator(QDoubleValidator())  # 允许输入数字和小数点
            entry.setAlignment(Qt.AlignCenter)
            encoder_layout.addWidget(entry, 3, i+1)
            self.motor_entries.append(entry)
        
        # 关节侧编码器值
        joint_title = QLabel("关节侧编码器值:")
        joint_title.setStyleSheet("QLabel { font-weight: bold; color: #333; margin-top: 10px; }")
        encoder_layout.addWidget(joint_title, 4, 0, 1, 7)
        
        # 关节侧通道标签
        channel_label = QLabel("通道")
        channel_label.setAlignment(Qt.AlignCenter)
        channel_label.setStyleSheet("QLabel { font-weight: bold; background-color: #f0f0f0; padding: 6px; border-radius: 4px; }")
        encoder_layout.addWidget(channel_label, 5, 0)
        
        for i in range(6):
            ch_label = QLabel(f"CH{i+1}")
            ch_label.setAlignment(Qt.AlignCenter)
            ch_label.setStyleSheet("QLabel { background-color: #f0f0f0; padding: 6px; border-radius: 4px; }")
            encoder_layout.addWidget(ch_label, 5, i+1)
        
        # 关节侧输入框
        self.joint_entries = []  # 存储关节侧输入框
        for i in range(6):
            # 创建输入框
            entry = QLineEdit()
            entry.setPlaceholderText(f"通道 {i+1}")
            entry.setStyleSheet("QLineEdit { padding: 8px; border: 1px solid #ccc; border-radius: 4px; }")
            entry.setValidator(QDoubleValidator())  # 允许输入数字和小数点
            entry.setAlignment(Qt.AlignCenter)
            encoder_layout.addWidget(entry, 6, i+1)
            self.joint_entries.append(entry)
        
        # 单通道设置复选框
        select_label = QLabel("选择设置通道:")
        select_label.setStyleSheet("QLabel { font-size: 16px; padding: 10px; }")
        encoder_layout.addWidget(select_label, 7, 0, 1, 1)
        self.channel_checkboxes = []  # 存储通道选择复选框
        
        for i in range(6):
            # 创建复选框
            checkbox = QCheckBox(f"通道 {i+1}")
            checkbox.setStyleSheet("QCheckBox { font-size: 16px; padding: 10px; } QCheckBox::indicator { width: 20px; height: 20px; margin-right: 5px; }")
            checkbox.setToolTip("选中则使用界面设置的原点值，未选中则使用控制器原点值")
            encoder_layout.addWidget(checkbox, 7, i+1, alignment=Qt.AlignCenter)  # 每个复选框对应一列，与编码器输入框对齐，通过布局设置居中
            self.channel_checkboxes.append(checkbox)  # 将复选框添加到列表中，以便后续访问
        

        
        main_layout.addWidget(encoder_frame)
        
        # 原始原点数据区
        origin_frame = QGroupBox("控制器原点数据")
        origin_frame.setStyleSheet("QGroupBox { font-weight: bold; border: 1px solid #ccc; border-radius: 6px; padding: 10px; margin-top: 10px; }")
        origin_layout = QGridLayout(origin_frame)
        origin_layout.setSpacing(12)
        
        # 电机侧原始原点值
        origin_motor_title = QLabel("电机侧控制器原点值:")
        origin_motor_title.setStyleSheet("QLabel { font-weight: bold; color: #333; }")
        origin_layout.addWidget(origin_motor_title, 0, 0, 1, 7)
        
        # 电机侧通道标签
        origin_channel_label = QLabel("通道")
        origin_channel_label.setAlignment(Qt.AlignCenter)
        origin_channel_label.setStyleSheet("QLabel { font-weight: bold; background-color: #f0f0f0; padding: 6px; border-radius: 4px; }")
        origin_layout.addWidget(origin_channel_label, 1, 0)
        
        for i in range(6):
            ch_label = QLabel(f"CH{i+1}")
            ch_label.setAlignment(Qt.AlignCenter)
            ch_label.setStyleSheet("QLabel { background-color: #f0f0f0; padding: 6px; border-radius: 4px; }")
            origin_layout.addWidget(ch_label, 1, i+1)
        
        # 电机侧原始原点输入框
        self.origin_motor_entries = []
        for i in range(6):
            entry = QLineEdit()
            entry.setReadOnly(True)  # 只读
            entry.setStyleSheet("QLineEdit { padding: 8px; border: 1px solid #ccc; border-radius: 4px; background-color: #f8f9fa; color: #666; }")
            entry.setAlignment(Qt.AlignCenter)
            origin_layout.addWidget(entry, 2, i+1)
            self.origin_motor_entries.append(entry)
        
        # 关节侧原始原点值
        origin_joint_title = QLabel("关节侧控制器原点值:")
        origin_joint_title.setStyleSheet("QLabel { font-weight: bold; color: #333; margin-top: 10px; }")
        origin_layout.addWidget(origin_joint_title, 3, 0, 1, 7)
        
        # 关节侧通道标签
        origin_channel_label = QLabel("通道")
        origin_channel_label.setAlignment(Qt.AlignCenter)
        origin_channel_label.setStyleSheet("QLabel { font-weight: bold; background-color: #f0f0f0; padding: 6px; border-radius: 4px; }")
        origin_layout.addWidget(origin_channel_label, 4, 0)
        
        for i in range(6):
            ch_label = QLabel(f"CH{i+1}")
            ch_label.setAlignment(Qt.AlignCenter)
            ch_label.setStyleSheet("QLabel { background-color: #f0f0f0; padding: 6px; border-radius: 4px; }")
            origin_layout.addWidget(ch_label, 4, i+1)
        
        # 关节侧原始原点输入框
        self.origin_joint_entries = []
        for i in range(6):
            entry = QLineEdit()
            entry.setReadOnly(True)  # 只读
            entry.setStyleSheet("QLineEdit { padding: 8px; border: 1px solid #ccc; border-radius: 4px; background-color: #f8f9fa; color: #666; }")
            entry.setAlignment(Qt.AlignCenter)
            origin_layout.addWidget(entry, 5, i+1)
            self.origin_joint_entries.append(entry)
        
        main_layout.addWidget(origin_frame)

        # 操作按钮区
        button_layout = QHBoxLayout()
        button_layout.setSpacing(15)
        button_layout.setAlignment(Qt.AlignCenter)
        
        # 读取编码器值按钮
        self.read_btn = QPushButton("读取当前编码器值")
        self.read_btn.setStyleSheet("""
            QPushButton { padding: 10px 20px; background-color: #2196F3; color: white; border: none; border-radius: 4px; font-size: 14px; }
            QPushButton:pressed { background-color: #1976D2; border: 1px solid #1565C0; }
        """)
        self.read_btn.setToolTip("从设备读取当前编码器值")
        self.read_btn.clicked.connect(self.read_encoder_values)
        button_layout.addWidget(self.read_btn)
        
        # 设置电机侧原点按钮
        self.set_motor_btn = QPushButton("设置电机侧原点")
        self.set_motor_btn.setStyleSheet("""
            QPushButton { padding: 10px 20px; background-color: #4CAF50; color: white; border: none; border-radius: 4px; font-size: 14px; }
            QPushButton:pressed { background-color: #388E3C; border: 1px solid #2E7D32; }
        """)
        self.set_motor_btn.setToolTip("设置电机侧原点")
        self.set_motor_btn.clicked.connect(lambda: self.set_origin("motor"))
        button_layout.addWidget(self.set_motor_btn)
        
        # 设置关节侧原点按钮
        self.set_joint_btn = QPushButton("设置关节侧原点")
        self.set_joint_btn.setStyleSheet("""
            QPushButton { padding: 10px 20px; background-color: #FF9800; color: white; border: none; border-radius: 4px; font-size: 14px; }
            QPushButton:pressed { background-color: #F57C00; border: 1px solid #E65100; }
        """)
        self.set_joint_btn.setToolTip("设置关节侧原点")
        self.set_joint_btn.clicked.connect(lambda: self.set_origin("joint"))
        button_layout.addWidget(self.set_joint_btn)
        
        # 读取原始原点文件按钮
        self.read_origin_file_btn = QPushButton("读取控制器原点数据")
        self.read_origin_file_btn.setStyleSheet("""
            QPushButton { padding: 10px 20px; background-color: #9C27B0; color: white; border: none; border-radius: 4px; font-size: 14px; }
            QPushButton:pressed { background-color: #7B1FA2; border: 1px solid #6A1B9A; }
        """)
        self.read_origin_file_btn.setToolTip("从/usr/local/etc/HRCPS/HRIdentify_MachineOrigin.idt文件读取控制器原点数据")
        self.read_origin_file_btn.clicked.connect(self.read_origin_file)
        button_layout.addWidget(self.read_origin_file_btn)
        
        # 应用按钮
        self.apply_btn = QPushButton("原点应用")
        self.apply_btn.setStyleSheet("""
            QPushButton { padding: 10px 20px; background-color: #FF5722; color: white; border: none; border-radius: 4px; font-size: 14px; }
            QPushButton:pressed { background-color: #E64A19; border: 1px solid #D84315; }
        """)
        self.apply_btn.setToolTip("执行断电、上电、连接控制器操作序列")
        self.apply_btn.clicked.connect(self.apply_origin_settings)
        button_layout.addWidget(self.apply_btn)


        main_layout.addLayout(button_layout)
        


    def connect_device(self):
        """连接设备（使用后台线程避免界面卡顿）"""
        try:
            ip = self.ip_entry.text()
            port = int(self.port_entry.text())
            
            # 禁用连接按钮，避免重复点击
            self.connect_btn.setEnabled(False)
            
            # 创建连接工作线程
            class ConnectWorker(QThread):
                # 信号定义
                connected = Signal(str, int, object)  # IP, 端口, socket对象
                error = Signal(str)  # 错误信息
                
                def __init__(self, ip, port, parent=None):
                    super().__init__(parent)
                    self.ip = ip
                    self.port = port
                
                def run(self):
                    try:
                        # 创建socket连接
                        socket_obj = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                        # 设置连接超时，避免长时间阻塞
                        socket_obj.settimeout(5)
                        socket_obj.connect((self.ip, self.port))
                        # 连接成功，发送信号
                        self.connected.emit(self.ip, self.port, socket_obj)
                    except Exception as e:
                        # 连接失败，发送错误信号
                        self.error.emit(str(e))
            
            # 创建并启动连接线程
            self.connect_worker = ConnectWorker(ip, port)
            
            # 连接信号槽
            self.connect_worker.connected.connect(self.on_connect_success)
            self.connect_worker.error.connect(self.on_connect_error)
            
            # 启动线程
            self.connect_worker.start()
            
            # 更新状态指示器和标签，显示连接中状态
            self.status_indicator.setStyleSheet("QLabel { background-color: yellow; border-radius: 6px; }")
            self.status_label.setText("正在连接设备...")
            self.status_label.setStyleSheet("QLabel { font-size: 12px; color: orange; margin-top: 10px; }")
            
        except Exception as e:
            # 显示连接失败消息
            QMessageBox.critical(self, "连接失败", f"无法连接到设备: {str(e)}")
            # 恢复连接按钮状态
            self.connect_btn.setEnabled(True)
    
    def on_connect_success(self, ip, port, socket_obj):
        """处理连接成功的回调"""
        # 保存socket对象
        self.socket = socket_obj
        
        # 更新按钮状态
        self.connect_btn.setEnabled(False)
        self.disconnect_btn.setEnabled(True)
        
        # 更新状态指示器和标签
        self.status_indicator.setStyleSheet("QLabel { background-color: green; border-radius: 6px; }")
        self.status_label.setText(f"已连接到 {ip}:{port}")
        self.status_label.setStyleSheet("QLabel { font-size: 12px; color: green; margin-top: 10px; }")
        
        # 显示连接成功消息
        QMessageBox.information(self, "连接成功", f"已成功连接到设备 {ip}:{port}")
    
    def on_connect_error(self, error_msg):
        """处理连接失败的回调"""
        # 恢复连接按钮状态
        self.connect_btn.setEnabled(True)
        
        # 更新状态指示器和标签
        self.status_indicator.setStyleSheet("QLabel { background-color: red; border-radius: 6px; }")
        self.status_label.setText("连接失败")
        self.status_label.setStyleSheet("QLabel { font-size: 12px; color: red; margin-top: 10px; }")
        
        # 显示连接失败消息
        QMessageBox.critical(self, "连接失败", f"无法连接到设备: {error_msg}")

            
    def disconnect_device(self):
        """断开设备连接"""
        try:
            if self.socket:
                self.socket.close()
                self.socket = None
            
            # 更新按钮状态
            self.connect_btn.setEnabled(True)
            self.disconnect_btn.setEnabled(False)
            
            # 更新状态指示器和标签
            self.status_indicator.setStyleSheet("QLabel { background-color: red; border-radius: 6px; }")
            self.status_label.setText("设备未连接")
            self.status_label.setStyleSheet("QLabel { font-size: 12px; color: #888; margin-top: 10px; }")
            
            # 显示断开成功消息
            QMessageBox.information(self, "断开成功", "已成功断开与设备的连接")
        except Exception as e:
            # 显示断开失败消息
            QMessageBox.critical(self, "断开失败", f"无法断开与设备的连接: {str(e)}")
    def read_origin_file(self):
        """从指定文件读取原始原点数据"""
        file_path = "/usr/local/etc/HRCPS/HRIdentify_MachineOrigin.idt"
        logger.info(f"[ORIGIN] 开始读取原点文件: {file_path}")
        
        try:
            # 使用SSH连接读取Linux系统上的文件
            ssh_tool = self.ssh_tool_app
            if not ssh_tool or not ssh_tool.is_connected:
                logger.warning("[SSH] SSH未连接，无法读取原点文件")
                QMessageBox.warning(self, "警告", "请先连接SSH")
                return
            
            # 使用SFTP读取文件内容
            with ssh_tool.sftp_worker.sftp_client.open(file_path, 'r') as file:
                content = file.read().decode('utf-8')
            logger.debug(f"[ORIGIN] 成功读取原点文件内容: {content[:100]}...")
            
            # 解析文件内容
            motor_values, joint_values = self.parse_origin_file(content)
            logger.info(f"[ORIGIN] 成功解析原点文件，电机侧值: {motor_values}，关节侧值: {joint_values}")
            
            # 填充电机侧原始原点值
            for i in range(6):
                self.origin_motor_entries[i].setText(str(motor_values[i]))
            
            # 填充关节侧原始原点值
            for i in range(6):
                self.origin_joint_entries[i].setText(str(joint_values[i]))
            
            # 更新编码器输入框，使用控制器原点数据作为默认值
            for i in range(6):
                # 如果编码器输入框为空，则使用控制器原点数据
                if not self.motor_entries[i].text().strip():
                    self.motor_entries[i].setText(str(motor_values[i]))
                if not self.joint_entries[i].text().strip():
                    self.joint_entries[i].setText(str(joint_values[i]))
            
            QMessageBox.information(self, "读取成功", "已成功从文件中读取原始原点数据")
            logger.info("[ORIGIN] 原点文件读取成功，已更新UI显示")
        except FileNotFoundError:
            logger.error(f"[ORIGIN] 原点文件不存在: {file_path}")
            QMessageBox.critical(self, "文件不存在", f"文件 {file_path} 不存在")
        except Exception as e:
            logger.exception(f"[ORIGIN] 读取原点文件失败: {str(e)}")
            QMessageBox.critical(self, "读取失败", f"无法读取文件: {str(e)}")
            print(f"读取原始原点文件错误: {str(e)}")
    def parse_origin_file(self, content):
        """解析原始原点文件内容
        
        Args:
            content: 文件内容字符串
            
        Returns:
            tuple: (motor_values, joint_values)，分别包含6个电机侧和6个关节侧的编码器值
        """
        import json
        logger.info("[ORIGIN] 开始解析原点文件内容")
        motor_values = [0] * 6
        joint_values = [0] * 6
        
        try:
            # 解析JSON格式的文件内容
            data = json.loads(content)
            logger.debug(f"[ORIGIN] 成功解析JSON数据: {data}")
            
            # 获取电机侧原点值 (MachineOrigin)
            if 'HRC' in data and 'Robot0' in data['HRC'] and 'MachineOrigin' in data['HRC']['Robot0']:
                machine_origin = data['HRC']['Robot0']['MachineOrigin']
                logger.debug(f"[ORIGIN] 获取到MachineOrigin: {machine_origin}")
                
                # 提取J1-J6的值（对应数组索引0-5）
                for i in range(6):
                    joint_name = f"J{i+1}"
                    if joint_name in machine_origin:
                        value_str = machine_origin[joint_name]
                        try:
                            # 尝试转换为整数，避免浮点数显示
                            motor_values[i] = int(value_str)
                        except ValueError:
                            # 转换失败则使用浮点数
                            motor_values[i] = float(value_str)
                        logger.debug(f"[ORIGIN] 电机侧J{i+1}: {motor_values[i]}")
            
            # 获取关节侧原点值 (JointMachineOrigin)
            if 'HRC' in data and 'Robot0' in data['HRC'] and 'JointMachineOrigin' in data['HRC']['Robot0']:
                joint_machine_origin = data['HRC']['Robot0']['JointMachineOrigin']
                logger.debug(f"[ORIGIN] 获取到JointMachineOrigin: {joint_machine_origin}")
                
                # 提取J1-J6的值（对应数组索引0-5）
                for i in range(6):
                    joint_name = f"J{i+1}"
                    if joint_name in joint_machine_origin:
                        value_str = joint_machine_origin[joint_name]
                        try:
                            # 尝试转换为整数，避免浮点数显示
                            joint_values[i] = int(value_str)
                        except ValueError:
                            # 转换失败则使用浮点数
                            joint_values[i] = float(value_str)
                        logger.debug(f"[ORIGIN] 关节侧J{i+1}: {joint_values[i]}")
            
        except json.JSONDecodeError as e:
            logger.error(f"[ORIGIN] JSON解析错误: {str(e)}")
        except Exception as e:
            logger.exception(f"[ORIGIN] 解析原点文件时发生错误: {str(e)}")
        
        return motor_values, joint_values

    def read_encoder_values(self):
        """读取编码器值"""
        robot = self.robot_control_app.robot
    # 检查robot实例和socket连接
        if not robot or not robot.connected or not robot.socket:
            QMessageBox.warning(self, "警告", "请先连接设备")
            return
        
        # 检查是否有正在运行的线程
        if self.current_worker and self.current_worker.isRunning():
            QMessageBox.warning(self, "警告", "正在读取编码器值，请稍候...")
            return
        
        # 使用robot的socket发送命令
        self.current_worker = SocketCommandThread(robot.socket, "ReadMotorAndJointEncode, 0,;")
        
        # 连接信号槽
        self.current_worker.result_ready.connect(self.on_read_encoder_result)
        self.current_worker.error_occurred.connect(self.on_read_encoder_error)
        
        # 启动线程
        self.current_worker.start()
    
    def on_read_encoder_result(self, data):
        """处理读取编码器值的结果"""
        try:
            # 使用与原始版本相同的响应解析方式
            clean_response = data.strip().rstrip(';').rstrip(',')
            parts = [p for p in clean_response.split(',') if p]
            
            # 验证响应格式
            if len(parts) < 14 or parts[0] != "ReadMotorAndJointEncode" or parts[1] != "OK":
                raise ValueError("无效的响应格式")
            
            # 提取编码器值
            values = parts[2:14]
            if len(values) != 12:
                raise ValueError("编码器值数量错误")
            
            # 提取电机侧和关节侧编码器值
            motor_values = values[:6]
            joint_values = values[6:]
            logger.info(f"[ORIGIN] 成功读取编码器值，电机侧: {motor_values}，关节侧: {joint_values}")
            
            # 填充电机侧编码器值
            for i in range(6):
                self.motor_entries[i].setText(values[i])
            
            # 填充关节侧编码器值
            for i in range(6, 12):
                self.joint_entries[i-6].setText(values[i])
            
            # 显示读取成功消息
            QMessageBox.information(self, "读取成功", "已成功读取当前编码器值")
        except Exception as e:
            # 显示读取失败消息
            QMessageBox.critical(self, "读取失败", f"无法读取编码器值: {str(e)}")
            # 打印原始响应用于调试
            print(f"原始响应数据: {repr(data)}")
    
    def on_read_encoder_error(self, error):
        """处理读取编码器值的错误"""
        QMessageBox.critical(self, "读取失败", f"无法读取编码器值: {error}")

    def validate_encoder_values(self, values):
        """验证编码器值是否有效"""
        if len(values) != 6:
            return False
            
        for value in values:
            # 移除首尾空白字符
            value = value.strip()
            # 检查是否为有效的数字（包括整数和浮点数，正数和负数）
            try:
                float(value)  # 尝试转换为浮点数，如果成功则是有效的数字
            except ValueError:
                return False
        
        return True

    def set_origin(self, origin_type):
        """设置原点"""
        logger.info(f"[ORIGIN] 开始设置{origin_type}侧原点")
        robot = self.robot_control_app.robot
        
        # 检查robot实例和socket连接
        if not robot or not robot.connected or not robot.socket:
            logger.warning("[ORIGIN] 设备未连接，无法设置原点")
            QMessageBox.warning(self, "警告", "请先连接设备")
            return
        
        # 检查是否有正在运行的线程
        if self.current_worker and self.current_worker.isRunning():
            logger.warning("[ORIGIN] 有操作正在执行，无法设置原点")
            QMessageBox.warning(self, "警告", "正在执行操作，请稍候...")
            return
        
        # 检查控制器原点数据是否已被读取
        origin_entries = self.origin_motor_entries if origin_type == "motor" else self.origin_joint_entries
        if not all(entry.text().strip() for entry in origin_entries):
            logger.warning(f"[ORIGIN] {origin_type}侧控制器原点数据未完全读取")
            reply = QMessageBox.question(self, "提示", f"{origin_type}侧控制器原点数据未完全读取，是否先读取控制器原点数据？",
                                       QMessageBox.Yes | QMessageBox.No, QMessageBox.Yes)
            if reply == QMessageBox.Yes:
                # 读取控制器原点数据
                self.read_origin_file()
                # 再次检查是否成功读取
                if not all(entry.text().strip() for entry in origin_entries):
                    QMessageBox.warning(self, "警告", f"无法读取完整的{origin_type}侧控制器原点数据，请手动填写所有通道的值")
                    return
            else:
                return
        
        try:
            # 准备默认数据（使用控制器原点数据）
            default_entries = self.origin_motor_entries if origin_type == "motor" else self.origin_joint_entries
            user_entries = self.motor_entries if origin_type == "motor" else self.joint_entries
            
            # 检查是否有任何复选框被选中
            any_selected = any(checkbox.isChecked() for checkbox in self.channel_checkboxes)
            logger.info(f"[ORIGIN] 是否有任何复选框被选中: {any_selected}")
            
            # 根据复选框状态构建最终值列表
            values = []
            for i in range(6):
                # 如果没有选中任何复选框，将所有通道视为选中状态
                if not any_selected:
                    is_selected = True
                else:
                    # 检查当前通道的复选框是否被选中
                    is_selected = self.channel_checkboxes[i].isChecked()
                
                logger.info(f"[ORIGIN] 通道 {i+1} 是否被选中: {is_selected}")
                
                if is_selected:
                    # 如果通道被选中，使用用户输入的值
                    user_value = user_entries[i].text().strip()
                    if not user_value:
                        # 如果用户输入为空，使用控制器原点数据作为备用
                        values.append(default_entries[i].text().strip())
                        logger.warning(f"[ORIGIN] 通道 {i+1} 用户输入为空，使用控制器原点数据")
                    else:
                        values.append(user_value)
                else:
                    # 如果通道未被选中，使用控制器原点数据
                    values.append(default_entries[i].text().strip())
            
            logger.info(f"[ORIGIN] 获取{origin_type}侧最终编码器值: {values}")
            
            # 验证编码器值
            if not self.validate_encoder_values(values):
                logger.warning(f"[ORIGIN] {origin_type}侧编码器值无效: {values}")
                QMessageBox.warning(self, "警告", "编码器值无效，请输入有效的数字")
                return
            
            # 构建设置原点命令 - 使用与原始版本相同的格式
            if origin_type == "motor":
                command = f"SetHomeEncode,0,{','.join(values)},;"
                logger.info(f"[ORIGIN] 构建设置电机侧原点命令: {command}")
            else:
                command = f"SetJointHomeEncode,0,{','.join(values)},;"
                logger.info(f"[ORIGIN] 构建设置关节侧原点命令: {command}")
            
            # 创建工作线程
            self.current_worker = SocketCommandThread(robot.socket, command)
            
            # 连接信号槽
            self.current_worker.result_ready.connect(lambda response, type=origin_type: self.on_set_origin_result(response, type))
            self.current_worker.error_occurred.connect(self.on_set_origin_error)
            
            # 启动线程
            self.current_worker.start()
            logger.info(f"[ORIGIN] {origin_type}侧原点设置线程已启动")
        except Exception as e:
            logger.exception(f"[ORIGIN] 设置{origin_type}侧原点失败: {str(e)}")
            # 显示设置失败消息
            QMessageBox.critical(self, "设置失败", f"无法设置原点: {str(e)}")
    
    def apply_origin_settings(self):
        """执行应用操作：断电 -> 上电 -> 连接控制器"""
        logger.info("[APPLY] 开始执行应用操作序列")
        robot = self.robot_control_app.robot
        
        # 检查robot实例和socket连接
        if not robot or not robot.connected or not robot.socket:
            logger.warning("[APPLY] 设备未连接，无法执行应用操作")
            QMessageBox.warning(self, "警告", "请先连接设备")
            return
        
        # 检查是否有正在运行的线程
        if self.current_worker and self.current_worker.isRunning():
            logger.warning("[APPLY] 有操作正在执行，无法执行应用操作")
            QMessageBox.warning(self, "警告", "正在执行操作，请稍候...")
            return
        
        try:
            # 构建操作序列
            self.pending_commands = [
                ("BlackOut,;", "power_off"),  # 断电操作
                ("Electrify,;", "power_on"),  # 上电操作
                ("StartMaster,;", "init_controller")  # 初始化控制器操作
            ]
            logger.info("[APPLY] 操作序列已准备，开始执行")
            
            # 执行第一个命令
            self.execute_next_apply_command()
        except Exception as e:
            logger.exception(f"执行应用操作失败: {str(e)}")
            QMessageBox.critical(self, "应用失败", f"无法执行应用操作: {str(e)}")
    
    def execute_next_apply_command(self):
        """执行应用操作序列中的下一个命令"""
        if not hasattr(self, 'pending_commands') or not self.pending_commands:
            logger.info("[APPLY] 应用操作序列执行完成")
            QMessageBox.information(self, "应用成功", "应用操作序列执行完成")
            return
            
        robot = self.robot_control_app.robot
        if not robot or not robot.connected or not robot.socket:
            logger.warning("[APPLY] 设备未连接，无法继续执行应用操作")
            self.pending_commands.clear()
            return
            
        # 获取下一个命令
        command, command_type = self.pending_commands.pop(0)
        logger.info(f"[APPLY] 执行{command_type}命令: {command}")
        
        # 创建工作线程
        self.current_worker = SocketCommandThread(robot.socket, command)
        
        # 连接信号槽
        self.current_worker.result_ready.connect(lambda response, cmd_type=command_type: self.on_apply_command_result(response, cmd_type))
        self.current_worker.error_occurred.connect(self.on_set_origin_error)
        
        # 启动线程
        self.current_worker.start()
        logger.info(f"[APPLY] {command_type}操作线程已启动")
    
    def on_apply_command_result(self, response, command_type):
        """处理应用命令的执行结果"""
        logger.info(f"[APPLY] 收到{command_type}命令结果: {response}")
        # 清理响应数据
        clean_response = response.strip().rstrip(';').rstrip(',')
        
        # 检查是否成功
        if "OK" in clean_response:
            logger.info(f"[APPLY] {command_type}命令执行成功")
            
            # 根据命令类型，添加适当的延迟，等待状态机状态变化
            delay_time = 1  # 默认延迟1秒
            if command_type == "power_off":
                delay_time = 5  # 断电后等待5秒
            elif command_type == "power_on":
                delay_time = 5  # 上电后等待5秒
            elif command_type == "init_controller":
                delay_time = 5 # 初始化控制器后等待5秒
            
            # 使用QTimer设置延迟，执行下一个命令
            QTimer.singleShot(delay_time * 1000, self.execute_next_apply_command)
        else:
            logger.error(f"[APPLY] {command_type}命令执行失败: {clean_response}")
            QMessageBox.critical(self, "应用失败", f"{command_type}操作失败: {clean_response}")
            self.pending_commands.clear()
    
    def on_set_origin_result(self, response, origin_type):
        """处理设置原点的结果"""
        logger.info(f"[ORIGIN] 收到{origin_type}侧原点设置结果")
        # 清理响应数据
        clean_response = response.strip().rstrip(';').rstrip(',')
        logger.debug(f"原始响应: {repr(response)}，清理后: {clean_response}")
        
        # 检查是否成功 - 使用与原始版本相同的响应格式
        if origin_type == "motor" and clean_response == "SetHomeEncode,OK":
            # 显示设置成功消息
            logger.info("[ORIGIN] 电机侧原点设置成功")
            QMessageBox.information(self, "设置成功", "电机侧原点设置成功")
        elif origin_type == "joint" and clean_response == "SetJointHomeEncode,OK":
            # 显示设置成功消息
            logger.info("[ORIGIN] 关节侧原点设置成功")
            QMessageBox.information(self, "设置成功", "关节侧原点设置成功")
        else:
            # 显示设置失败消息
            logger.error(f"[ORIGIN] {origin_type}侧原点设置失败，响应: {clean_response}")
            QMessageBox.critical(self, "设置失败", f"无法设置原点: {clean_response}")
            # 打印原始响应用于调试
            print(f"原始响应数据: {repr(response)}")
    
    def on_set_origin_error(self, error):
        """处理设置原点的错误"""
        logger.error(f"[ORIGIN] 设置原点时发生错误: {error}")
        QMessageBox.critical(self, "设置失败", f"无法设置原点: {error}")



    def set_single_channel_origin(self, channel_index):
        """单独设置每个通道的原点，同时同步设置电机侧和关节侧
        
        Args:
            channel_index: 通道索引（0-5）
        """
        logger.info(f"[ORIGIN] 开始单独设置通道 {channel_index+1} 的原点，并同步设置电机侧和关节侧")
        robot = self.robot_control_app.robot
        
        # 检查robot实例和socket连接
        if not robot or not robot.connected or not robot.socket:
            logger.warning("[ORIGIN] 设备未连接，无法设置原点")
            QMessageBox.warning(self, "警告", "请先连接设备")
            return
        
        # 检查是否有正在运行的线程
        if self.current_worker and self.current_worker.isRunning():
            logger.warning("[ORIGIN] 有操作正在执行，无法设置原点")
            QMessageBox.warning(self, "警告", "正在执行操作，请稍候...")
            return
        
        # 检查机器人当前状态是否允许设置原点
        try:
            fsm_result = robot.read_current_fsm()
            if not fsm_result['success']:
                logger.warning(f"无法获取机器人状态: {fsm_result['error_msg']}")
                # 不强制要求状态检查成功，继续执行命令
            else:
                # 记录当前机器人状态
                logger.info(f"当前机器人状态FSM: {fsm_result['fsm']}")
        except Exception as e:
            logger.exception(f"获取机器人状态失败: {str(e)}")
            # 不强制要求状态检查成功，继续执行命令
        
        try:
            # 检查控制器原点数据是否已被读取
            if not all(entry.text().strip() for entry in self.origin_motor_entries) or not all(entry.text().strip() for entry in self.origin_joint_entries):
                logger.warning("[ORIGIN] 电机侧或关节侧控制器原点数据未完全读取")
                reply = QMessageBox.question(self, "提示", "控制器原点数据未完全读取，是否先读取控制器原点数据？",
                                           QMessageBox.Yes | QMessageBox.No, QMessageBox.Yes)
                if reply == QMessageBox.Yes:
                    # 读取控制器原点数据
                    self.read_origin_file()
                    # 再次检查是否成功读取
                    if not all(entry.text().strip() for entry in self.origin_motor_entries) or not all(entry.text().strip() for entry in self.origin_joint_entries):
                        QMessageBox.warning(self, "警告", "无法读取完整的控制器原点数据，请手动填写所有通道的值")
                        return
                else:
                    return
            
            # 初始化两个命令列表
            commands = []
            
            # 获取用户输入值
            user_motor_value = self.motor_entries[channel_index].text().strip()
            user_joint_value = self.joint_entries[channel_index].text().strip()
            
            # 检查当前通道是否被选中
            is_channel_selected = self.channel_checkboxes[channel_index].isChecked()
            logger.info(f"通道 {channel_index+1} 是否被选中: {is_channel_selected}")
            
            # 准备电机侧数据（使用控制器原点数据作为默认值）
            motor_values = [entry.text().strip() for entry in self.origin_motor_entries]
            # 准备关节侧数据（使用控制器原点数据作为默认值）
            joint_values = [entry.text().strip() for entry in self.origin_joint_entries]
            
            # 如果通道被选中，使用用户输入的值；否则使用控制器原点值
            if is_channel_selected:
                # 验证用户输入值
                if not user_motor_value:
                    logger.warning(f"电机侧通道 {channel_index+1} 的值为空")
                    QMessageBox.warning(self, "警告", f"电机侧通道 {channel_index+1} 的值为空，请输入有效的数字")
                    return
                
                if not user_joint_value:
                    logger.warning(f"关节侧通道 {channel_index+1} 的值为空")
                    QMessageBox.warning(self, "警告", f"关节侧通道 {channel_index+1} 的值为空，请输入有效的数字")
                    return
                
                # 设置当前通道的值为用户输入值
                motor_values[channel_index] = user_motor_value
                joint_values[channel_index] = user_joint_value
            else:
                logger.info(f"[ORIGIN] 通道 {channel_index+1} 未被选中，使用控制器原点值")
            
            # 验证电机侧编码器值
            if not self.validate_encoder_values(motor_values):
                logger.warning(f"电机侧编码器值无效: {motor_values}")
                QMessageBox.warning(self, "警告", "电机侧编码器值无效，请输入有效的数字")
                return
            
            # 验证关节侧编码器值
            if not self.validate_encoder_values(joint_values):
                logger.warning(f"关节侧编码器值无效: {joint_values}")
                QMessageBox.warning(self, "警告", "关节侧编码器值无效，请输入有效的数字")
                return
            
            # 构建电机侧设置命令
            motor_command = f"SetHomeEncode,0,{','.join(motor_values)},;"
            commands.append((motor_command, "motor", channel_index+1))
            
            # 构建关节侧设置命令
            joint_command = f"SetJointHomeEncode,0,{','.join(joint_values)},;"
            commands.append((joint_command, "joint", channel_index+1))
            
            # 保存需要执行的命令列表
            self.pending_commands = commands
            # 执行第一个命令
            self.execute_next_command()
            
        except Exception as e:
            logger.exception(f"[ORIGIN] 单独设置通道 {channel_index+1} 的原点失败: {str(e)}")
            QMessageBox.critical(self, "设置失败", f"无法设置原点: {str(e)}")

    def execute_next_command(self):
        """执行下一个等待的命令"""
        if not hasattr(self, 'pending_commands') or not self.pending_commands:
            return
            
        robot = self.robot_control_app.robot
        if not robot or not robot.connected or not robot.socket:
            logger.warning("设备未连接，无法继续执行命令")
            self.pending_commands.clear()
            return
            
        # 获取下一个命令
        command, origin_type, channel = self.pending_commands.pop(0)
        logger.info(f"[ORIGIN] 执行{origin_type}侧原点设置命令: {command}")
        
        # 创建工作线程
        self.current_worker = NetworkWorker(robot.socket, command)
        
        # 连接信号槽
        self.current_worker.result_ready.connect(lambda response, type=origin_type, ch=channel: self.on_set_single_channel_result(response, type, ch))
        self.current_worker.error_occurred.connect(self.on_set_origin_error)
        
        # 启动线程
        self.current_worker.start()
        logger.info(f"[ORIGIN] 通道 {channel} 的{origin_type}侧原点设置线程已启动")
    
    def on_set_single_channel_result(self, response, origin_type, channel):
        """处理单独设置通道原点的结果
        
        Args:
            response: 控制器返回的响应
            origin_type: 原点类型（"motor"或"joint"）
            channel: 通道号（1-6）或"all"
        """
        logger.info(f"[ORIGIN] 收到{origin_type}侧原点设置结果，通道: {channel}")
        # 清理响应数据
        clean_response = response.strip().rstrip(';').rstrip(',')
        logger.debug(f"原始响应: {repr(response)}，清理后: {clean_response}")
        
        # 检查是否成功
        success = False
        # 增强响应检查逻辑，只需要响应中包含预期的成功标志即可
        if origin_type == "motor" and "SetHomeEncode,OK" in clean_response:
            # 显示设置成功消息
            logger.info(f"[ORIGIN] {origin_type}侧原点设置成功，通道: {channel}")
            success = True
        elif origin_type == "joint" and "SetJointHomeEncode,OK" in clean_response:
            # 显示设置成功消息
            logger.info(f"{origin_type}侧原点设置成功，通道: {channel}")
            success = True
        else:
            # 分析错误信息，给出更友好的提示
            error_msg = clean_response
            if channel == "all":
                user_friendly_msg = f"单通道原点设置失败（{origin_type}侧）"
            else:
                user_friendly_msg = f"通道 {channel} {origin_type}侧原点设置失败"
            
            # 处理特定的错误代码
            if "20018" in clean_response:
                user_friendly_msg += "：当前机器人状态不允许执行此命令"
                logger.error(f"{user_friendly_msg}，响应: {clean_response}")
                QMessageBox.critical(self, "设置失败", f"{user_friendly_msg}\n\n可能的原因：\n1. 机器人正在运行中\n2. 机器人处于错误状态\n3. 请确保机器人已停机且处于初始状态")
            else:
                # 显示通用错误消息
                logger.error(f"{user_friendly_msg}，响应: {clean_response}")
                QMessageBox.critical(self, "设置失败", f"{user_friendly_msg}: {clean_response}")
            
            # 取消剩余命令
            if hasattr(self, 'pending_commands'):
                self.pending_commands.clear()
            return
        
        # 检查是否还有未执行的命令
        if hasattr(self, 'pending_commands') and self.pending_commands:
            # 执行下一个命令
            self.execute_next_command()
        else:
            # 所有命令执行完成
            if success:
                QMessageBox.information(self, "设置成功", f"通道 {channel} 的电机侧和关节侧原点设置成功")
    def update_connection_status(self):
        """更新连接状态显示"""
        try:
            # 获取robot实例
            robot = self.robot_control_app.robot
            
            # 仅检查连接状态，不进行UI更新（界面元素已删除）
            pass
        except Exception as e:
            # 发生异常时，不进行UI更新（界面元素已删除）
            pass

if __name__ == "__main__":
    from PySide6.QtCore import Qt

    # 直接设置Qt6的高DPI策略（无需判断）
# 连接设置页面类 - 合并SSH和Socket连接到一个页面
class ConnectionSettingsPage(QWidget):
    """连接设置页面，包含socket连接和SSH连接"""

    def __init__(self, robot_control_app, ssh_tool_app):
        super().__init__()
        self.robot_control_app = robot_control_app
        self.ssh_tool_app = ssh_tool_app
        self.setup_ui()

    def setup_ui(self):
        """设置连接设置页面的UI"""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(25)

        # 标题
        title_label = QLabel("连接设置")
        title_label.setStyleSheet(f"QLabel {{ font-family: {StyleConfig.FONT_FAMILY}; font-size: {StyleConfig.FONT_SIZE_H2}pt; font-weight: bold; color: {StyleConfig.TEXT_PRIMARY}; padding-bottom: 10px; }}")
        main_layout.addWidget(title_label, alignment=Qt.AlignCenter)

        # 共享IP地址设置区域
        ip_group = QGroupBox("共享IP地址")
        ip_group.setStyleSheet(
            "QGroupBox { font-size: 14px; font-weight: bold; color: #34495e; border: 1px solid #bdc3c7; border-radius: 8px; padding-top: 15px; margin-top: 5px; }"
            "QGroupBox::title { subcontrol-origin: margin; left: 15px; padding: 0 5px 0 5px; }")
        ip_layout = QHBoxLayout(ip_group)
        ip_layout.setContentsMargins(15, 10, 15, 15)
        ip_layout.setSpacing(15)

        ip_layout.addWidget(QLabel("IP地址:"), alignment=Qt.AlignVCenter)
        self.socket_ip_edit = QLineEdit()
        self.socket_ip_edit.setText("192.168.56.105")  # 默认值
        self.socket_ip_edit.setStyleSheet(
            "QLineEdit { font-size: 14px; padding: 8px; border: 1px solid #bdc3c7; border-radius: 4px; background-color: #f8f9fa; }")
        ip_layout.addWidget(self.socket_ip_edit)
        main_layout.addWidget(ip_group)

        # 连接控制区域 - 包含Socket和SSH连接控制
        connection_control_group = QGroupBox("连接控制")
        connection_control_group.setStyleSheet(
            "QGroupBox { font-size: 14px; font-weight: bold; color: #34495e; border: 1px solid #bdc3c7; border-radius: 8px; padding-top: 15px; margin-top: 5px; }"
            "QGroupBox::title { subcontrol-origin: margin; left: 15px; padding: 0 5px 0 5px; }")
        connection_control_layout = QGridLayout(connection_control_group)
        connection_control_layout.setContentsMargins(20, 10, 20, 20)
        connection_control_layout.setSpacing(20)

        # 全局连接状态显示
        global_status_layout = QHBoxLayout()
        global_status_layout.setSpacing(20)
        
        # Socket连接状态
        socket_status_container = QHBoxLayout()
        socket_status_container.setSpacing(10)
        socket_status_container.addWidget(QLabel("Socket:"))
        self.socket_status_label = QLabel("未连接")
        self.socket_status_label.setStyleSheet(
            "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #e74c3c; color: white; font-weight: bold;")
        socket_status_container.addWidget(self.socket_status_label)
        global_status_layout.addLayout(socket_status_container)
        
        # SSH连接状态（连接控制区域）
        ssh_status_container = QHBoxLayout()
        ssh_status_container.setSpacing(10)
        ssh_status_container.addWidget(QLabel("SSH:"))
        self.ssh_status_label_control = QLabel("未连接")
        self.ssh_status_label_control.setStyleSheet(
            "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #e74c3c; color: white; font-weight: bold;")
        ssh_status_container.addWidget(self.ssh_status_label_control)
        global_status_layout.addLayout(ssh_status_container)
        
        global_status_layout.addStretch()
        connection_control_layout.addLayout(global_status_layout, 0, 0, 1, 2)

        # Socket连接按钮区域
        socket_button_layout = QHBoxLayout()
        socket_button_layout.setSpacing(10)
        
        # Socket连接按钮定义
        self.socket_connect_btn = QPushButton("连接")
        self.socket_connect_btn.clicked.connect(self.connect_socket)
        self.socket_connect_btn.setStyleSheet(
            "QPushButton { background-color: #27ae60; color: white; border: none; padding: 8px 15px; border-radius: 4px; font-weight: bold; font-size: 13px; }"
            "QPushButton:hover { background-color: #229954; }"
            "QPushButton:disabled { background-color: #bdc3c7; color: #7f8c8d; }")
        self.socket_connect_btn.hide()  # 隐藏单个Socket连接按钮
        socket_button_layout.addWidget(self.socket_connect_btn)

        self.socket_disconnect_btn = QPushButton("断开")
        self.socket_disconnect_btn.clicked.connect(self.disconnect_socket)
        self.socket_disconnect_btn.setEnabled(False)
        self.socket_disconnect_btn.setStyleSheet(
            "QPushButton { background-color: #e74c3c; color: white; border: none; padding: 8px 15px; border-radius: 4px; font-weight: bold; font-size: 13px; }"
            "QPushButton:hover { background-color: #c0392b; }"
            "QPushButton:disabled { background-color: #bdc3c7; color: #7f8c8d; }")
        self.socket_disconnect_btn.hide()  # 隐藏单个Socket断开按钮
        socket_button_layout.addWidget(self.socket_disconnect_btn)

        connection_control_layout.addLayout(socket_button_layout, 1, 0, 1, 2)

        # 分隔线
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        line.setStyleSheet("background-color: #bdc3c7; margin: 10px 0;")
        connection_control_layout.addWidget(line, 2, 0, 1, 2)

        # SSH连接区域
        ssh_label = QLabel("SSH连接")
        ssh_label.setStyleSheet("font-size: 13px; font-weight: bold; color: #8e44ad;")
        connection_control_layout.addWidget(ssh_label, 3, 0, alignment=Qt.AlignLeft)

        # 注意：SSH状态已在全局状态中显示，此处不再重复创建

        ssh_button_layout = QHBoxLayout()
        ssh_button_layout.setSpacing(10)

        self.ssh_connect_btn = QPushButton("连接")
        self.ssh_connect_btn.clicked.connect(self.connect_ssh)
        self.ssh_connect_btn.setStyleSheet(
            "QPushButton { background-color: #8e44ad; color: white; border: none; padding: 8px 15px; border-radius: 4px; font-weight: bold; font-size: 13px; }"
            "QPushButton:hover { background-color: #7d3c98; }"
            "QPushButton:disabled { background-color: #bdc3c7; color: #7f8c8d; }")
        self.ssh_connect_btn.hide()  # 隐藏单个SSH连接按钮
        ssh_button_layout.addWidget(self.ssh_connect_btn)

        self.ssh_disconnect_btn = QPushButton("断开")
        self.ssh_disconnect_btn.clicked.connect(self.disconnect_ssh)
        self.ssh_disconnect_btn.setEnabled(False)
        self.ssh_disconnect_btn.setStyleSheet(
            "QPushButton { background-color: #e74c3c; color: white; border: none; padding: 8px 15px; border-radius: 4px; font-weight: bold; font-size: 13px; }"
            "QPushButton:hover { background-color: #c0392b; }"
            "QPushButton:disabled { background-color: #bdc3c7; color: #7f8c8d; }")
        self.ssh_disconnect_btn.hide()  # 隐藏单个SSH断开按钮
        ssh_button_layout.addWidget(self.ssh_disconnect_btn)

        connection_control_layout.addLayout(ssh_button_layout, 4, 0, 1, 2)

        # 添加一键连接按钮到连接控制区域
        one_click_layout = QHBoxLayout()
        one_click_layout.setSpacing(15)
        one_click_layout.setContentsMargins(0, 20, 0, 0)
        
        self.one_click_connect_btn = QPushButton("一键连接Socket和SSH")
        self.one_click_connect_btn.clicked.connect(self.one_click_connect)
        self.one_click_connect_btn.setStyleSheet(
            "QPushButton { background-color: #3498db; color: white; border: none; padding: 12px 25px; border-radius: 4px; font-weight: bold; font-size: 14px; }"
            "QPushButton:hover { background-color: #2980b9; }"
            "QPushButton:disabled { background-color: #bdc3c7; color: #7f8c8d; }")
        one_click_layout.addWidget(self.one_click_connect_btn)
        
        self.one_click_disconnect_btn = QPushButton("一键断开所有连接")
        self.one_click_disconnect_btn.clicked.connect(self.one_click_disconnect)
        self.one_click_disconnect_btn.setEnabled(False)
        self.one_click_disconnect_btn.setStyleSheet(
            "QPushButton { background-color: #e74c3c; color: white; border: none; padding: 12px 25px; border-radius: 4px; font-weight: bold; font-size: 14px; }"
            "QPushButton:hover { background-color: #c0392b; }"
            "QPushButton:disabled { background-color: #bdc3c7; color: #7f8c8d; }")
        one_click_layout.addWidget(self.one_click_disconnect_btn)
        
        main_layout.addLayout(one_click_layout)
        
        # Robot Info Section
        robot_info_group = QGroupBox("机器人信息")
        robot_info_group.setStyleSheet(
            "QGroupBox { font-size: 16px; font-weight: bold; color: #2c3e50; border: 2px solid #e0e0e0; border-radius: 10px; padding-top: 20px; margin-top: 20px; background-color: #fafafa; }"
            "QGroupBox::title { subcontrol-origin: margin; left: 20px; padding: 0 8px 0 8px; background-color: #fafafa; }"
        )
        robot_info_layout = QGridLayout(robot_info_group)
        robot_info_layout.setContentsMargins(25, 15, 25, 25)
        robot_info_layout.setSpacing(20)
        robot_info_layout.setColumnStretch(0, 1)
        robot_info_layout.setColumnStretch(1, 3)
        
        # Robot Model
        model_label = QLabel("机器人型号:")
        model_label.setStyleSheet(
            "font-size: 14px; font-weight: bold; color: #34495e; padding: 8px 0;"
        )
        robot_info_layout.addWidget(model_label, 0, 0, alignment=Qt.AlignRight | Qt.AlignVCenter)
        
        self.robot_model_label = QLabel("未连接")
        self.robot_model_label.setStyleSheet(
            "font-size: 14px; color: #2c3e50; border: 1px solid #d0d0d0; padding: 12px 15px; border-radius: 6px; background-color: #ffffff;"
        )
        self.robot_model_label.setMinimumWidth(200)
        self.robot_model_label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        robot_info_layout.addWidget(self.robot_model_label, 0, 1, alignment=Qt.AlignLeft | Qt.AlignVCenter)
        
        # Software Version
        version_label = QLabel("软件版本:")
        version_label.setStyleSheet(
            "font-size: 14px; font-weight: bold; color: #34495e; padding: 8px 0;"
        )
        robot_info_layout.addWidget(version_label, 1, 0, alignment=Qt.AlignRight | Qt.AlignVCenter)
        
        self.software_version_label = QLabel("未连接")
        self.software_version_label.setStyleSheet(
            "font-size: 14px; color: #2c3e50; border: 1px solid #d0d0d0; padding: 12px 15px; border-radius: 6px; background-color: #ffffff;"
        )
        self.software_version_label.setMinimumWidth(200)
        self.software_version_label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        robot_info_layout.addWidget(self.software_version_label, 1, 1, alignment=Qt.AlignLeft | Qt.AlignVCenter)
        
        main_layout.addWidget(robot_info_group)
        
        # 日志显示区域
        log_group = QGroupBox("操作日志")
        log_group.setStyleSheet(
            "QGroupBox { font-size: 16px; font-weight: bold; color: #2c3e50; border: 2px solid #e0e0e0; border-radius: 10px; padding-top: 20px; margin-top: 20px; background-color: #fafafa; }"
            "QGroupBox::title { subcontrol-origin: margin; left: 20px; padding: 0 8px 0 8px; background-color: #fafafa; }"
        )
        log_layout = QVBoxLayout(log_group)
        log_layout.setContentsMargins(25, 15, 25, 25)
        log_layout.setSpacing(15)
        
        # 日志控制按钮
        log_ctrl_layout = QHBoxLayout()
        
        self.clear_log_btn = QPushButton("清空日志")
        self.clear_log_btn.setStyleSheet(
            "QPushButton { background-color: #95a5a6; color: white; border: none; padding: 8px 15px; border-radius: 4px; font-weight: bold; font-size: 13px; }"
            "QPushButton:hover { background-color: #7f8c8d; }"
        )
        self.clear_log_btn.clicked.connect(self.clear_log)
        log_ctrl_layout.addWidget(self.clear_log_btn)
        
        self.export_log_btn = QPushButton("导出日志")
        self.export_log_btn.setStyleSheet(
            "QPushButton { background-color: #3498db; color: white; border: none; padding: 8px 15px; border-radius: 4px; font-weight: bold; font-size: 13px; }"
            "QPushButton:hover { background-color: #2980b9; }"
        )
        self.export_log_btn.clicked.connect(self.export_log)
        log_ctrl_layout.addWidget(self.export_log_btn)
        
        log_ctrl_layout.addStretch()
        log_layout.addLayout(log_ctrl_layout)
        
        # 日志显示框
        self.log_text_edit = QTextEdit()
        self.log_text_edit.setReadOnly(True)
        self.log_text_edit.setMaximumHeight(250)
        self.log_text_edit.setStyleSheet(
            "QTextEdit { font-size: 14px; color: #2c3e50; border: 1px solid #d0d0d0; border-radius: 6px; background-color: #ffffff; padding: 10px; font-family: Consolas, monospace; }"
        )
        log_layout.addWidget(self.log_text_edit)
        main_layout.addWidget(log_group)
        
        main_layout.addStretch()

    class SocketConnectionThread(QThread):
        """Socket连接线程，避免阻塞UI线程"""
        success = Signal(str)
        failed = Signal(str)
        
        def __init__(self, host, port):
            super().__init__()
            self.host = host
            self.port = port
            self.robot = None
        
        def run(self):
            try:
                self.robot = RobotController(self.host, self.port)
                if self.robot.connect():
                    self.success.emit(self.host)
                else:
                    self.failed.emit("连接失败")
            except Exception as e:
                self.failed.emit(f"连接错误: {str(e)}")
    
    def connect_socket(self):
        """连接Socket"""
        host = self.socket_ip_edit.text().strip()
        if not host:
            QMessageBox.warning(self, "参数错误", "请填写IP地址")
            return

        # 使用固定端口10003
        port = 10003

        # 禁用连接按钮，避免重复连接
        self.socket_connect_btn.setEnabled(False)
        self.socket_disconnect_btn.setEnabled(False)
        self.one_click_connect_btn.setEnabled(False)
        
        # 断开现有连接（如果有）
        if hasattr(self.robot_control_app, 'robot') and self.robot_control_app.robot:
            self.robot_control_app.robot.disconnect()
        
        # 创建并启动连接线程
        self.socket_thread = self.SocketConnectionThread(host, port)
        self.socket_thread.success.connect(self.on_socket_connect_success)
        self.socket_thread.failed.connect(self.on_socket_connect_failed)
        self.socket_thread.finished.connect(self.on_socket_thread_finished)
        self.socket_thread.start()
        
        # 更新状态为连接中
        self.socket_status_label.setText("连接中...")
        self.socket_status_label.setStyleSheet(
            "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #f39c12; color: white; font-weight: bold;")
    
    def on_socket_connect_success(self, host):
        """Socket连接成功回调"""
        if hasattr(self.socket_thread, 'robot') and self.socket_thread.robot:
            self.robot_control_app.robot = self.socket_thread.robot
            self.robot_control_app.connected = True
            
            self.socket_connect_btn.setEnabled(False)
            self.socket_disconnect_btn.setEnabled(True)
            self.socket_status_label.setText("已连接")
            self.socket_status_label.setStyleSheet(
                "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #27ae60; color: white; font-weight: bold;")
            
            # 启动相关定时器
            if hasattr(self.robot_control_app, 'fsm_timer'):
                self.robot_control_app.fsm_timer.start()
            if hasattr(self.robot_control_app, 'position_timer'):
                self.robot_control_app.position_timer.start()
            if hasattr(self.robot_control_app, '_heartbeat_timer'):
                self.robot_control_app._heartbeat_timer.start()
            if hasattr(self.robot_control_app, '_status_timer'):
                self.robot_control_app._status_timer.start()
            
            QMessageBox.information(self, "连接成功", f"已成功连接到 {host}:10003")
    
    def on_socket_connect_failed(self, error_msg):
        """Socket连接失败回调"""
        QMessageBox.critical(self, "连接失败", f"无法连接到 {self.socket_ip_edit.text().strip()}:10003\n{error_msg}")
    
    def on_socket_thread_finished(self):
        """Socket连接线程结束回调"""
        # 启用连接按钮
        if not (hasattr(self.robot_control_app, 'connected') and self.robot_control_app.connected):
            self.socket_connect_btn.setEnabled(True)
            self.socket_disconnect_btn.setEnabled(False)
        self.one_click_connect_btn.setEnabled(True)
        
        # 清理线程对象
        self.socket_thread = None

    def disconnect_socket(self):
        """断开Socket连接"""
        if hasattr(self.robot_control_app, 'robot') and self.robot_control_app.robot:
            self.robot_control_app.robot.disconnect()
            self.socket_connect_btn.setEnabled(True)
            self.socket_disconnect_btn.setEnabled(False)
            self.robot_control_app.connected = False
            self.socket_status_label.setText("未连接")
            self.socket_status_label.setStyleSheet(
                "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #e74c3c; color: white; font-weight: bold;")
            
            # 停止相关定时器
            if hasattr(self.robot_control_app, 'fsm_timer'):
                self.robot_control_app.fsm_timer.stop()
            if hasattr(self.robot_control_app, 'position_timer'):
                self.robot_control_app.position_timer.stop()
            # 添加断开连接弹窗提示
            QMessageBox.information(self, "Socket连接", "Socket连接已成功断开")

    class SSHConnectionThread(QThread):
        """SSH连接线程，避免阻塞UI线程"""
        success = Signal(str)
        failed = Signal(str)
        
        def __init__(self, ssh_app, host, port, username, password):
            super().__init__()
            self.ssh_app = ssh_app
            self.host = host
            self.port = port
            self.username = username
            self.password = password
        
        def run(self):
            try:
                # 保存原始回调
                original_on_connect_success = getattr(self.ssh_app, "on_connect_success", None)
                original_on_connect_failed = getattr(self.ssh_app, "on_connect_failed", None)
                
                # 使用标志来判断连接结果
                self.connected = False
                self.error_msg = ""
                
                def on_connect_success():
                    self.connected = True
                
                def on_connect_failed(message):
                    self.connected = False
                    self.error_msg = message
                
                # 设置临时回调
                self.ssh_app.on_connect_success = on_connect_success
                self.ssh_app.on_connect_failed = on_connect_failed
                
                # 执行连接
                self.ssh_app.connect_to_server(self.host, self.port, self.username, self.password)
                
                # 等待连接结果（最多10秒）
                for _ in range(100):
                    if self.connected or self.error_msg:
                        break
                    QThread.msleep(100)
                
                # 恢复原始回调
                if original_on_connect_success:
                    self.ssh_app.on_connect_success = original_on_connect_success
                if original_on_connect_failed:
                    self.ssh_app.on_connect_failed = original_on_connect_failed
                
                # 发送信号
                if self.connected:
                    self.success.emit(self.host)
                else:
                    self.failed.emit(self.error_msg or "连接超时")
            except Exception as e:
                self.failed.emit(f"连接错误: {str(e)}")
    
    def connect_ssh(self):
        """连接SSH"""
        # 从Socket连接区域获取IP地址，与Socket共享
        host = self.socket_ip_edit.text().strip()
        if not host:
            QMessageBox.warning(self, "参数错误", "请填写IP地址")
            return

        # 使用固定参数连接SSH
        port = 22
        username = "hans"
        password = "hans"
        root_password = "hans"

        # 禁用连接按钮，避免重复连接
        self.ssh_connect_btn.setEnabled(False)
        self.ssh_disconnect_btn.setEnabled(False)
        self.one_click_connect_btn.setEnabled(False)
        
        # 更新状态为连接中
        if hasattr(self, 'ssh_status_label_control'):
            try:
                self.ssh_status_label_control.setText("连接中...")
                self.ssh_status_label_control.setStyleSheet(
                    "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #f39c12; color: white; font-weight: bold;")
            except RuntimeError:
                pass

        # 设置SSH工具的输入参数 - 使用安全的属性访问方式
        if hasattr(self.ssh_tool_app, 'host_edit'):
            self.ssh_tool_app.host_edit.setText(host)
        if hasattr(self.ssh_tool_app, 'port_edit'):
            self.ssh_tool_app.port_edit.setText(str(port))
        if hasattr(self.ssh_tool_app, 'username_edit'):
            self.ssh_tool_app.username_edit.setText(username)
        if hasattr(self.ssh_tool_app, 'password_edit'):
            self.ssh_tool_app.password_edit.setText(password)
        if hasattr(self.ssh_tool_app, 'root_password_edit'):
            self.ssh_tool_app.root_password_edit.setText(root_password)

        # 创建并启动SSH连接线程
        self.ssh_thread = self.SSHConnectionThread(self.ssh_tool_app, host, port, username, password)
        self.ssh_thread.success.connect(self.on_ssh_connect_success)
        self.ssh_thread.failed.connect(self.on_ssh_connect_failed)
        self.ssh_thread.finished.connect(self.on_ssh_thread_finished)
        self.ssh_thread.start()
    
    def on_ssh_connect_success(self, host):
        """SSH连接成功回调"""
        self.ssh_connect_btn.setEnabled(False)
        self.ssh_disconnect_btn.setEnabled(True)
        # 更新连接控制区域的SSH状态标签
        if hasattr(self, 'ssh_status_label_control'):
            try:
                self.ssh_status_label_control.setText("已连接")
                self.ssh_status_label_control.setStyleSheet(
                    "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #27ae60; color: white; font-weight: bold;")
            except RuntimeError:
                pass
        # 更新状态栏的SSH状态标签
        if hasattr(self, 'ssh_status_label_status'):
            try:
                self.ssh_status_label_status.setText("已连接")
                self.ssh_status_label_status.setStyleSheet("color: green; font-weight: bold;")
            except RuntimeError:
                pass
        
        QMessageBox.information(self, "SSH连接成功", f"已成功连接到SSH服务器 {host}:22")
    
    def on_ssh_connect_failed(self, error_msg):
        """SSH连接失败回调"""
        # 更新连接控制区域的SSH状态标签
        if hasattr(self, 'ssh_status_label_control'):
            try:
                self.ssh_status_label_control.setText("连接失败")
                self.ssh_status_label_control.setStyleSheet(
                    "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #f39c12; color: white; font-weight: bold;")
            except RuntimeError:
                pass
        # 更新状态栏的SSH状态标签
        if hasattr(self, 'ssh_status_label_status'):
            try:
                self.ssh_status_label_status.setText("未连接")
                self.ssh_status_label_status.setStyleSheet("color: red; font-weight: bold;")
            except RuntimeError:
                pass
        
        QMessageBox.critical(self, "SSH连接失败", error_msg)
    
    def on_ssh_thread_finished(self):
        """SSH连接线程结束回调"""
        # 启用连接按钮
        if not getattr(self.ssh_tool_app, "is_connected", False):
            self.ssh_connect_btn.setEnabled(True)
            self.ssh_disconnect_btn.setEnabled(False)
        self.one_click_connect_btn.setEnabled(True)
        
        # 清理线程对象
        self.ssh_thread = None

    def disconnect_ssh(self):
        """断开SSH连接"""
        try:
            self.ssh_tool_app.disconnect()
            
            # 安全更新SSH状态
            if hasattr(self, 'ssh_connect_btn'):
                self.ssh_connect_btn.setEnabled(True)
            if hasattr(self, 'ssh_disconnect_btn'):
                self.ssh_disconnect_btn.setEnabled(False)
            # 更新连接控制区域的SSH状态标签
            if hasattr(self, 'ssh_status_label_control'):
                try:
                    self.ssh_status_label_control.setText("未连接")
                    self.ssh_status_label_control.setStyleSheet(
                        "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #e74c3c; color: white; font-weight: bold;")
                except RuntimeError:
                        # 静默处理已删除的控件，不打印消息
                        pass
            # 更新状态栏的SSH状态标签
            if hasattr(self, 'ssh_status_label_status'):
                try:
                    self.ssh_status_label_status.setText("未连接")
                    self.ssh_status_label_status.setStyleSheet("color: red; font-weight: bold;")
                except RuntimeError:
                        # 静默处理已删除的控件，不打印消息
                        pass
            # 添加断开连接弹窗
            QMessageBox.information(self, "断开成功", "已成功断开SSH连接")
        except Exception as e:
            QMessageBox.critical(self, "断开失败", f"SSH断开异常: {str(e)}")
    
    def one_click_connect(self):
        """一键连接Socket和SSH"""
        host = self.socket_ip_edit.text().strip()
        if not host:
            QMessageBox.warning(self, "参数错误", "请填写IP地址")
            return
        
        # 先连接Socket
        success = True
        message = ""
        
        # Socket连接
        try:
            # 使用固定端口10003
            port = 10003
            
            # 断开现有连接（如果有）
            if hasattr(self.robot_control_app, 'robot') and self.robot_control_app.robot:
                self.robot_control_app.robot.disconnect()
            
            self.robot_control_app.robot = RobotController(host, port)
            if self.robot_control_app.robot.connect():
                self.robot_control_app.connected = True
                # 安全更新Socket状态标签
                if hasattr(self, 'socket_status_label'):
                    try:
                        self.socket_status_label.setText("已连接")
                        self.socket_status_label.setStyleSheet(
                            "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #27ae60; color: white; font-weight: bold;")
                    except RuntimeError:
                        pass
                        # 静默处理已删除的控件，不打印消息
                
                # 启动相关定时器
                if hasattr(self.robot_control_app, 'fsm_timer'):
                    self.robot_control_app.fsm_timer.start()
                if hasattr(self.robot_control_app, 'position_timer'):
                    self.robot_control_app.position_timer.start()
                if hasattr(self.robot_control_app, '_heartbeat_timer'):
                    self.robot_control_app._heartbeat_timer.start()
                if hasattr(self.robot_control_app, '_status_timer'):
                    self.robot_control_app._status_timer.start()
                
                # Read Robot Model and Software Version
                self.read_robot_info()
                
                message += f"Socket连接成功: {host}:{port}\n"
            else:
                success = False
                message += f"Socket连接失败: {host}:{port}\n"
        except Exception as e:
            success = False
            message += f"Socket连接异常: {str(e)}\n"
        
        # SSH连接
        if success:
            try:
                # 使用固定参数连接SSH
                port = 22
                username = "hans"
                password = "hans"
                root_password = "hans"
                
                # 设置SSH工具的输入参数 - 使用安全的属性访问方式
                if hasattr(self.ssh_tool_app, 'host_edit'):
                    self.ssh_tool_app.host_edit.setText(host)
                if hasattr(self.ssh_tool_app, 'port_edit'):
                    self.ssh_tool_app.port_edit.setText(str(port))
                if hasattr(self.ssh_tool_app, 'username_edit'):
                    self.ssh_tool_app.username_edit.setText(username)
                if hasattr(self.ssh_tool_app, 'password_edit'):
                    self.ssh_tool_app.password_edit.setText(password)
                if hasattr(self.ssh_tool_app, 'root_password_edit'):
                    self.ssh_tool_app.root_password_edit.setText(root_password)
                
                # 执行连接
                self.ssh_tool_app.connect_to_server(host, port, username, password)
                
                # 安全更新SSH状态
                # 更新连接控制区域的SSH状态标签
                if hasattr(self, 'ssh_status_label_control'):
                    try:
                        self.ssh_status_label_control.setText("已连接")
                        self.ssh_status_label_control.setStyleSheet(
                            "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #27ae60; color: white; font-weight: bold;")
                    except RuntimeError:
                        # 静默处理已删除的控件，不打印消息
                        pass
                # 更新状态栏的SSH状态标签
                if hasattr(self, 'ssh_status_label_status'):
                    try:
                        self.ssh_status_label_status.setText("已连接")
                        self.ssh_status_label_status.setStyleSheet("color: green; font-weight: bold;")
                    except RuntimeError:
                        # 静默处理已删除的控件，不打印消息
                        pass
                
                # 更新SSH按钮状态
                if hasattr(self, 'ssh_connect_btn'):
                    try:
                        self.ssh_connect_btn.setEnabled(False)
                    except RuntimeError:
                        # 静默处理已删除的控件，不打印消息
                        pass
                if hasattr(self, 'ssh_disconnect_btn'):
                    try:
                        self.ssh_disconnect_btn.setEnabled(True)
                    except RuntimeError:
                        # 静默处理已删除的控件，不打印消息
                        pass
                
                message += f"SSH连接成功: {host}:{port}\n"
            except Exception as e:
                
                message += f"SSH连接异常: {str(e)}\n"
                print(f'{message}')
        
        # 显示连接结果
        if success:
            QMessageBox.information(self, "连接结果", message.strip())
        else:
            QMessageBox.critical(self, "连接结果", message.strip())
    
    def read_robot_info(self):
        """读取机器人信息：型号和软件版本"""
        try:
            robot = getattr(self.robot_control_app, 'robot', None)
            if robot and hasattr(robot, 'send_command'):
                # 读取机器人型号
                robot_model = robot.send_command('ReadRobotModel')
                if robot_model and 'OK' in robot_model:
                    # 解析返回结果：ReadRobotModel,OK,stModel;
                    parts = robot_model.split(',')
                    if len(parts) >= 3:
                        model = parts[2].strip(';')
                        if hasattr(self, 'robot_model_label'):
                            self.robot_model_label.setText(model)
                
                # 读取软件版本
                software_version = robot.send_command('PackageVersion')
                if software_version and 'OK' in software_version:
                    # 解析返回结果：PackageVersion,OK,strPackageVer;
                    parts = software_version.split(',')
                    if len(parts) >= 3:
                        version = parts[2].strip(';')
                        if hasattr(self, 'software_version_label'):
                            self.software_version_label.setText(version)
        except Exception as e:
            logger.error(f"读取机器人信息失败: {str(e)}")
    
    def one_click_disconnect(self):
        """一键断开所有连接"""
        message = ""
        
        # 断开Socket连接
        try:
            if hasattr(self.robot_control_app, 'robot') and self.robot_control_app.robot:
                self.robot_control_app.robot.disconnect()
                self.robot_control_app.connected = False
                # 安全更新Socket状态标签
                if hasattr(self, 'socket_status_label'):
                    try:
                        self.socket_status_label.setText("未连接")
                        self.socket_status_label.setStyleSheet(
                            "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #e74c3c; color: white; font-weight: bold;")
                    except RuntimeError:
                        # 静默处理已删除的控件，不打印消息
                        pass
                
                # 重置机器人信息
                if hasattr(self, 'robot_model_label'):
                    self.robot_model_label.setText("未连接")
                if hasattr(self, 'software_version_label'):
                    self.software_version_label.setText("未连接")
                
                # 停止相关定时器
                if hasattr(self.robot_control_app, 'fsm_timer'):
                    self.robot_control_app.fsm_timer.stop()
                if hasattr(self.robot_control_app, 'position_timer'):
                    self.robot_control_app.position_timer.stop()
                
                message += "Socket连接已断开\n"
        except Exception as e:
            message += f"Socket断开异常: {str(e)}\n"
        
        # 断开SSH连接
        try:
            self.ssh_tool_app.disconnect()
            # 安全更新SSH状态标签
            # 更新连接控制区域的SSH状态标签
            if hasattr(self, 'ssh_status_label_control'):
                try:
                    self.ssh_status_label_control.setText("未连接")
                    self.ssh_status_label_control.setStyleSheet(
                        "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #e74c3c; color: white; font-weight: bold;")
                except RuntimeError:
                    pass
            # 更新状态栏的SSH状态标签
            if hasattr(self, 'ssh_status_label_status'):
                try:
                    self.ssh_status_label_status.setText("未连接")
                    self.ssh_status_label_status.setStyleSheet("color: red; font-weight: bold;")
                except RuntimeError:
                    pass
            message += "SSH连接已断开\n"
        except Exception as e:
            message += f"SSH断开异常: {str(e)}\n"
        
        # 显示断开结果
        QMessageBox.information(self, "断开结果", message.strip())
    def update_connection_status(self):
        """更新连接状态"""
        # 更新Socket连接状态
        try:
            # 检查robot_control_app是否有robot属性且robot是否有is_connected方法或属性
            robot = getattr(self.robot_control_app, 'robot', None)
            if robot:
                is_connected = None
                if hasattr(robot, 'is_connected'):
                    # 如果是方法，则调用；如果是属性，则直接获取
                    is_connected = robot.is_connected() if callable(robot.is_connected) else robot.is_connected
                elif hasattr(robot, 'connected'):
                    is_connected = robot.connected
                elif hasattr(self.robot_control_app, 'connected'):
                    is_connected = self.robot_control_app.connected
                else:
                    is_connected = False

                if hasattr(self, 'socket_status_label'):
                    try:
                        if is_connected:
                            self.socket_status_label.setText("已连接")
                            self.socket_status_label.setStyleSheet(
                                "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #27ae60; color: white; font-weight: bold;")
                        else:
                            self.socket_status_label.setText("未连接")
                            self.socket_status_label.setStyleSheet(
                                "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #e74c3c; color: white; font-weight: bold;")
                    except RuntimeError:
                        pass
                    # 静默处理已删除的控件，不打印消息
        except Exception as e:
            # 静默处理异常，不打印消息

            # 避免在异常处理中再次访问可能已被删除的对象
            if hasattr(self, 'socket_status_label'):
                try:
                    self.socket_status_label.setText("未连接")
                    self.socket_status_label.setStyleSheet(
                        "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #e74c3c; color: white; font-weight: bold;")
                except RuntimeError:
                    # 静默处理已删除的控件，不打印消息
                    pass

        # 更新SSH连接状态
        try:
            if hasattr(self.ssh_tool_app, 'is_connected'):
                is_connected = self.ssh_tool_app.is_connected
                # 更新连接控制区域的SSH状态标签
                if hasattr(self, 'ssh_status_label_control'):
                    try:
                        if is_connected:
                            self.ssh_status_label_control.setText("已连接")
                            self.ssh_status_label_control.setStyleSheet(
                                "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #27ae60; color: white; font-weight: bold;")
                        else:
                            self.ssh_status_label_control.setText("未连接")
                            self.ssh_status_label_control.setStyleSheet(
                                "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #e74c3c; color: white; font-weight: bold;")
                    except RuntimeError:
                        pass
                
                # 更新状态栏的SSH状态标签
                if hasattr(self, 'ssh_status_label_status'):
                    try:
                        if is_connected:
                            self.ssh_status_label_status.setText("已连接")
                            self.ssh_status_label_status.setStyleSheet("color: green; font-weight: bold;")
                        else:
                            self.ssh_status_label_status.setText("未连接")
                            self.ssh_status_label_status.setStyleSheet("color: red; font-weight: bold;")
                    except RuntimeError:
                        pass
        except Exception as e:
            print(f"更新SSH连接状态时发生错误: {e}")
            # 避免在异常处理中再次访问可能已被删除的对象
            if hasattr(self, 'ssh_status_label_control'):
                try:
                    self.ssh_status_label_control.setText("未连接")
                    self.ssh_status_label_control.setStyleSheet(
                        "font-size: 12px; padding: 4px 8px; border-radius: 10px; background-color: #e74c3c; color: white; font-weight: bold;")
                except RuntimeError:
                    pass
            if hasattr(self, 'ssh_status_label_status'):
                try:
                    self.ssh_status_label_status.setText("未连接")
                    self.ssh_status_label_status.setStyleSheet("color: red; font-weight: bold;")
                except RuntimeError:
                    pass
        
        # 更新一键连接按钮状态
        try:
            # 检查是否所有连接都已断开
            robot = getattr(self.robot_control_app, 'robot', None)
            socket_connected = False
            if robot:
                if hasattr(robot, 'is_connected'):
                    socket_connected = robot.is_connected() if callable(robot.is_connected) else robot.is_connected
                elif hasattr(robot, 'connected'):
                    socket_connected = robot.connected
                elif hasattr(self.robot_control_app, 'connected'):
                    socket_connected = self.robot_control_app.connected
            
            ssh_connected = getattr(self.ssh_tool_app, 'is_connected', False)
            
            # 检查一键连接按钮是否存在
            if hasattr(self, 'one_click_connect_btn') and hasattr(self, 'one_click_disconnect_btn'):
                if socket_connected or ssh_connected:
                    self.one_click_connect_btn.setEnabled(False)
                    self.one_click_disconnect_btn.setEnabled(True)
                else:
                    self.one_click_connect_btn.setEnabled(True)
                    self.one_click_disconnect_btn.setEnabled(False)
        except Exception as e:
            print(f"更新一键连接按钮状态时发生错误: {e}")
    
    def clear_log(self):
        """清空操作日志"""
        if hasattr(self, 'log_text_edit'):
            self.log_text_edit.clear()
            self.append_log("[CLEAR] 操作日志已清空", "info")
    
    def export_log(self):
        """导出操作日志"""
        if not hasattr(self, 'log_text_edit'):
            return
        
        log_content = self.log_text_edit.toPlainText()
        if not log_content.strip():
            QMessageBox.information(self, "无日志", "操作日志为空，无需导出")
            return

        # 选择保存路径
        save_path, _ = QFileDialog.getSaveFileName(
            self, "导出操作日志",
            f"cobot_tool_log_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            "文本文件 (*.txt)"
        )

        if save_path:
            try:
                with open(save_path, "w", encoding="utf-8") as f:
                    f.write(log_content)
                self.append_log(f"[EXPORT] 操作日志已保存至: {save_path}", "success")
            except Exception as e:
                self.append_log(f"[ERROR] 导出日志失败: {str(e)}", "error")
    
    def append_log(self, message, log_type="info"):
        """添加日志信息"""
        if not hasattr(self, 'log_text_edit'):
            return
            
        # 时间戳
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # 颜色映射
        color_map = {
            "info": "#6E6E73",
            "success": "#34C759",
            "warning": "#FF9500",
            "error": "#FF3B30"
        }
        color = color_map.get(log_type, "#6E6E73")

        # 统一日志格式，确保所有日志都有操作类型前缀
        # 检查消息是否已经有前缀
        if not (message.startswith('[') and ']' in message):
            # 没有前缀的消息，添加默认前缀
            message = f"[INFO] {message}"

        # HTML转义特殊字符，避免日志显示错乱
        import html
        escaped_msg = html.escape(message)
        # 构建日志条目
        log_entry = f'<span style="color:{color}">[{timestamp}] {escaped_msg}</span><br>'

        # 添加到日志框
        try:
            self.log_text_edit.moveCursor(QTextCursor.End)
            self.log_text_edit.insertHtml(log_entry)
            self.log_text_edit.ensureCursorVisible()
        except RuntimeError:
            # 窗口已关闭，跳过日志更新
            pass
class MainWindow(QMainWindow):

    """主窗口类，使用标签页整合机器人控制和SSH远程工具"""
    def __init__(self):
        super().__init__()
        
        # 设置窗口标题和大小
        self.setWindowTitle("机器人辅助工具")
        self.resize(1600, 1000)
        # 图标设置
        self.setWindowIcon(QIcon("robot_icon.ico"))
        # 创建主布局
        main_widget = QWidget()
        main_layout = QVBoxLayout(main_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # 创建全局连接状态显示栏
        self.global_status_bar = self.create_global_connection_status_bar()
        main_layout.addWidget(self.global_status_bar)
        
        # 创建标签页控件
        self.tab_widget = QTabWidget()
        main_layout.addWidget(self.tab_widget, stretch=1)
        
        self.setCentralWidget(main_widget)
        
        # 创建机器人控制工具页面
        self.robot_control_app = RobotControlApp()
        # 创建一个容器窗口来容纳机器人控制工具
        robot_container = QWidget()
        robot_layout = QVBoxLayout(robot_container)
        robot_layout.setContentsMargins(0, 0, 0, 0)
        
        # 不再在每个标签页中添加连接状态显示，使用全局状态栏
        # 重新设置RobotControlApp的centralWidget作为容器的子部件
        robot_layout.addWidget(self.robot_control_app.centralWidget(), stretch=1)
        # 添加RobotControlApp的状态栏到容器中，使点位数据管理页面的状态栏可见
        robot_layout.addWidget(self.robot_control_app.status_bar)
        
        # 创建SSH远程工具页面
        self.ssh_tool_app = BackupToolWindow()
        # 创建一个容器窗口来容纳SSH远程工具
        ssh_container = QWidget()
        ssh_layout = QVBoxLayout(ssh_container)
        ssh_layout.setContentsMargins(0, 0, 0, 0)
        
        # 不再在每个标签页中添加连接状态显示，使用全局状态栏
        # 重新设置BackupToolWindow的centralWidget作为容器的子部件
        ssh_layout.addWidget(self.ssh_tool_app.centralWidget(), stretch=1)
        # 创建原点设置工具页面，并传递robot_control_app中的robot实例
        self.origin_tool_app = EncoderTool(self.robot_control_app, self.ssh_tool_app)
        # 创建一个容器窗口来容纳原点设置工具
        origin_container = QWidget()
        origin_layout = QVBoxLayout(origin_container)
        origin_layout.setContentsMargins(0, 0, 0, 0)
        
        # 不再在每个标签页中添加连接状态显示，使用全局状态栏
        # 将原点设置工具添加到容器中
        origin_layout.addWidget(self.origin_tool_app, stretch=1)
        
        # 创建连接设置页面
        self.connection_settings_page = ConnectionSettingsPage(self.robot_control_app, self.ssh_tool_app)
        # 为SSH工具添加连接设置页面的引用，以便日志输出到连接设置页面
        self.ssh_tool_app.connection_settings_page = self.connection_settings_page
        # 设置连接设置页面到全局日志处理器，以便所有日志显示在该页面
        connection_log_handler.set_connection_settings_page(self.connection_settings_page)
        self.tab_widget.addTab(self.connection_settings_page, "连接设置")
        
        # 添加其他标签页
        self.tab_widget.addTab(robot_container, "点位数据管理工具")
        self.tab_widget.addTab(ssh_container, "SSH远程工具")
        self.tab_widget.addTab(origin_container, "原点设置工具")
        
        # 设置定时器，定期更新全局连接状态
        self.status_update_timer = QTimer(self)
        self.status_update_timer.timeout.connect(self.update_global_connection_status)
        self.status_update_timer.start(1000)  # 每秒更新一次
    
    def create_global_connection_status_bar(self):

        """创建全局连接状态显示栏"""
        status_bar = QFrame()
        status_bar.setStyleSheet("""
            QFrame {
                background-color: #f5f5f5;
                border-bottom: 1px solid #cccccc;
                padding: 8px 20px;
            }
            QLabel {
                font-size: 14px;
                color: #333333;
            }
        """)
        status_layout = QHBoxLayout(status_bar)
        status_layout.setContentsMargins(0, 0, 0, 0)
        status_layout.setSpacing(30)
        
        # 连接状态标题
        status_title = QLabel("连接状态总览:")
        status_title.setStyleSheet("font-weight: bold;")
        status_layout.addWidget(status_title)
        
        # Socket连接状态
        socket_status_wrapper = QHBoxLayout()
        socket_status_wrapper.setSpacing(8)
        socket_status_wrapper.addWidget(QLabel("Socket:"))
        self.socket_status_label = QLabel("未连接")
        self.socket_status_label.setStyleSheet("color: red; font-weight: bold;")
        socket_status_wrapper.addWidget(self.socket_status_label)
        status_layout.addLayout(socket_status_wrapper)
        
        # SSH连接状态（状态栏）
        ssh_status_wrapper = QHBoxLayout()
        ssh_status_wrapper.setSpacing(8)
        ssh_status_wrapper.addWidget(QLabel("SSH:"))
        self.ssh_status_label_status = QLabel("未连接")
        self.ssh_status_label_status.setStyleSheet("color: red; font-weight: bold;")
        ssh_status_wrapper.addWidget(self.ssh_status_label_status)
        status_layout.addLayout(ssh_status_wrapper)
        
        # 伸缩项，使状态显示居左
        status_layout.addStretch()
        
        return status_bar
    
    def update_global_connection_status(self):
        """更新全局连接状态显示"""
        # 更新连接设置页面的状态 - 只更新存在的对象
        if hasattr(self, 'connection_settings_page'):
            conn_page = self.connection_settings_page
            conn_page.update_connection_status()  # 信任update_connection_status()有自己的安全检查
        
        # 更新原点设置页面的连接状态
        if hasattr(self, 'origin_tool_app'):
            self.origin_tool_app.update_connection_status()
        
        # 检查Socket连接状态
        socket_connected = False
        if hasattr(self, 'robot_control_app') and hasattr(self.robot_control_app, 'robot'):
            if hasattr(self.robot_control_app.robot, 'is_connected'):
                socket_connected = self.robot_control_app.robot.is_connected()
            else:
                socket_connected = self.robot_control_app.connected if hasattr(self.robot_control_app, 'connected') else False
        
        # 检查SSH连接状态
        ssh_connected = False
        if hasattr(self, 'ssh_tool_app') and hasattr(self.ssh_tool_app, 'is_connected'):
            ssh_connected = self.ssh_tool_app.is_connected
        
        # 更新全局状态栏的Socket连接状态
        if socket_connected:
            self.socket_status_label.setText("已连接")
            self.socket_status_label.setStyleSheet("color: green; font-weight: bold;")
        else:
            self.socket_status_label.setText("未连接")
            self.socket_status_label.setStyleSheet("color: red; font-weight: bold;")
        
        # 更新全局状态栏的SSH连接状态
        if hasattr(self, 'ssh_status_label_status'):
            try:
                if ssh_connected:
                    self.ssh_status_label_status.setText("已连接")
                    self.ssh_status_label_status.setStyleSheet("color: green; font-weight: bold;")
                else:
                    self.ssh_status_label_status.setText("未连接")
                    self.ssh_status_label_status.setStyleSheet("color: red; font-weight: bold;")
            except RuntimeError:
                pass
    def closeEvent(self, event):
        """主窗口关闭事件，清理所有线程资源"""
        # 停止状态更新定时器
        if hasattr(self, 'status_update_timer'):
            self.status_update_timer.stop()
            self.status_update_timer.deleteLater()
        
        # 清理机器人控制应用资源
        if hasattr(self, 'robot_control_app'):
            # 如果RobotControlApp有closeEvent方法，调用它
            if hasattr(self.robot_control_app, 'closeEvent'):
                # 创建一个虚拟事件来触发closeEvent
                from PySide6.QtGui import QCloseEvent
                close_event = QCloseEvent()
                self.robot_control_app.closeEvent(close_event)
            # 清理定时器等资源
            if hasattr(self.robot_control_app, '_heartbeat_timer'):
                self.robot_control_app._heartbeat_timer.stop()
            if hasattr(self.robot_control_app, '_status_timer'):
                self.robot_control_app._status_timer.stop()
            if hasattr(self.robot_control_app, '_batch_timer'):
                self.robot_control_app._batch_timer.stop()
        
        # 清理SSH远程工具资源
        if hasattr(self, 'ssh_tool_app'):
            # 调用BackupToolWindow的closeEvent方法
            if hasattr(self.ssh_tool_app, 'closeEvent'):
                from PySide6.QtGui import QCloseEvent
                close_event = QCloseEvent()
                self.ssh_tool_app.closeEvent(close_event)
            # 直接清理线程资源作为额外保障
            if hasattr(self.ssh_tool_app, 'worker_thread') and self.ssh_tool_app.worker_thread.isRunning():
                self.ssh_tool_app.worker_thread.quit()
                self.ssh_tool_app.worker_thread.wait()
            if hasattr(self.ssh_tool_app, 'cds_thread') and self.ssh_tool_app.cds_thread and self.ssh_tool_app.cds_thread.isRunning():
                self.ssh_tool_app.cds_thread.running = False
                self.ssh_tool_app.cds_thread.wait()
        
        event.accept()
        
# 直接设置Qt6的高DPI策略（无需判断）
QApplication.setHighDpiScaleFactorRoundingPolicy(
    Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
)

# 创建应用
app = QApplication(sys.argv)
app.setApplicationName("机器人辅助工具")
app.setApplicationVersion("2.0")
app.setStyle("Fusion")  # 使用Fusion风格确保跨平台一致性
# 应用统一的标签页样式表
app.setStyleSheet("""
    /* QTabWidget整体样式 */
    QTabWidget {
        font-family: Microsoft YaHei, Segoe UI, Arial, sans-serif;
    }
    
    /* 标签页容器 */
    QTabWidget::pane {
        border: 1px solid #e0e0e0;
        background-color: #ffffff;
        border-radius: 4px;
        padding: 10px;
    }
    
    /* 标签栏 */
    QTabBar {
        background-color: #f8f9fa;
        border-bottom: 1px solid #e0e0e0;
        padding: 5px 10px 0px 10px;
    }
    
    /* 单个标签 */
    QTabBar::tab {
        background-color: #f0f0f0;
        color: #495057;
        padding: 10px 20px;
        border: 1px solid #e0e0e0;
        border-bottom: none;
        border-top-left-radius: 4px;
        border-top-right-radius: 4px;
        margin-right: 3px;
        min-width: 120px;
        text-align: center;
        font-weight: bold;
        font-size: 14px;
    }
    
    /* 标签悬停效果 */
    QTabBar::tab:hover {
        background-color: #e9ecef;
        color: #2c3e50;
    }
    
    /* 选中的标签 */
    QTabBar::tab:selected {
        background-color: #ffffff;
        color: #2c3e50;
        border-top: 2px solid #007bff;
        font-weight: bold;
    }
    
    /* 禁用的标签 */
    QTabBar::tab:disabled {
        background-color: #f8f9fa;
        color: #adb5bd;
    }
""")

# 设置中文字体支持
font = QFont(StyleConfig.FONT_FAMILY, StyleConfig.FONT_SIZE_NORMAL)
app.setFont(font)

# 启动主窗口
main_window = MainWindow()
main_window.show()

# 运行应用
sys.exit(app.exec())
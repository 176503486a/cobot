import sys
import os
import time
import threading
import signal
import logging
from typing import Optional
from CPS import CPSClient, RbtClient

# ===================== 基础配置 =====================
# 配置日志系统：设置日志级别、格式、输出流
# 日志格式包含：文件名、行号、时间、日志级别、日志内容，便于问题定位
logging.basicConfig(
    level=logging.INFO,
    format="[%(filename)s][Ln-%(lineno)d][%(asctime)s]-[%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    stream=sys.stdout  # 日志输出到标准输出（控制台）
)
logger = logging.getLogger("root")  # 获取根日志器实例

# ===================== 核心常量定义 =====================
# 机器人连接配置
ROBOT_IP = "192.168.56.105"          # 机器人IP地址（本地回环地址，实际使用需修改为真实IP）
ROBOT_PORT = 10003              # 机器人通信端口
BOX_ID = 0                      # 机器人箱体ID，通常固定为0

# 监测与控制参数
MONITOR_INTERVAL = 0.02         # 编码器监测周期（秒），20ms一次，保证实时性
ENCODER_CHANGE_THRESHOLD = 0.001 # 编码器变化阈值，小于该值判定为无变化
MAX_RECONNECT = 5               # 最大重连次数，防止无限重连
RECONNECT_INTERVAL = 3          # 重连间隔（秒），避免频繁重连占用资源

# 机器人状态常量（需与机器人SDK定义保持一致）
RBT_STATE_PAUSE = 36            # 机器人脚本暂停状态码
RBT_STATE_RUNNING = 34          # 机器人脚本运行状态码

# 错误码与描述映射表，便于快速定位错误原因
ERROR_CODE_DESC = {
    39503: "Socket连接错误", 
    39504: "CPS连接失败", 
    20018: "连接已断开"
}

# ===================== 连接管理器（单例模式） =====================
class ConnectionManager:
    """
    机器人连接管理器（单例模式）
    功能：
    1. 管理CPSClient和RbtClient的连接/断开/重连
    2. 读取编码器值和机器人状态
    3. 根据编码器变化控制机器人启停
    4. 所有操作加锁，保证线程安全
    """
    # 单例模式核心变量
    _instance = None     # 单例实例
    _lock = threading.Lock()  # 单例创建锁

    def __new__(cls):
        """单例模式：确保全局只有一个ConnectionManager实例"""
        with cls._lock:
            if not cls._instance:
                cls._instance = super().__new__(cls)
                # 初始化客户端实例
                cls._instance.cps = CPSClient()          # CPS协议客户端
                cls._instance.connected = False          # 连接状态标记
                cls._instance.last_encoder = 0.0         # 上一次编码器值
                cls._instance.lock = threading.RLock()   # 可重入锁，保证线程安全
        return cls._instance

    def connect(self) -> bool:
        """
        建立机器人+CPS的完整连接
        返回值：True-连接成功，False-连接失败
        """
        with self.lock:  # 加锁防止多线程同时执行连接操作
            if self.connected:
                logger.info("✅ 已连接机器人，无需重复连接")
                return True
            
            # 连接CPS服务（机器人核心通信协议），内部会自动连接RbtClient
            cps_ret = self.cps.HRIF_Connect(BOX_ID, ROBOT_IP, ROBOT_PORT)
            if cps_ret != 0:
                logger.error(f"❌ CPS连接失败：{ERROR_CODE_DESC.get(cps_ret, cps_ret)}")
                return False
            
            # 连接成功，更新状态
            self.connected = True
            logger.info("✅ 机器人+CPS+RbtClient全部连接成功")
            return True

    def reconnect(self) -> bool:
        """
        重连机器人（封装connect方法，增加重连日志）
        返回值：True-重连成功，False-重连失败
        """
        logger.info(f"🔄 尝试重连机器人 {ROBOT_IP}:{ROBOT_PORT}")
        return self.connect()

    def disconnect(self):
        """
        安全断开机器人连接
        注意：CPS.HRIF_DisConnect会自动断开内部的RbtClient连接
        """
        with self.lock:
            self.cps.HRIF_DisConnect(BOX_ID)     # 断开CPS连接，内部会自动断开RbtClient
            self.connected = False               # 更新连接状态
            logger.info("🔌 机器人连接已断开")

    def read_encoder(self) -> Optional[float]:
        """
        读取传送带编码器值
        返回值：
        - float: 成功读取到的编码器值
        - None: 读取失败或未连接
        """
        with self.lock:
            if not self.connected:
                logger.warning("⚠️ 未连接机器人，跳过编码器读取")
                return None
        
        # 存储读取结果的列表（SDK要求传列表接收返回值）
        result = []
        # 使用CPSClient提供的HRIF_ReadConveyor方法读取编码器值
        ret_code = self.cps.HRIF_ReadConveyor(BOX_ID, result)
        
        # 校验读取结果：返回码为0且有有效数据
        if ret_code == 0 and len(result) >= 1:
            try:
                encoder_val = float(result[0])  # 转换为浮点型编码器值
                logger.info(f"📡 编码器值读取成功：{encoder_val}")
                return encoder_val
            except ValueError:
                # 数据格式错误（非数字）
                logger.error(f"❌ 编码器值解析失败：{result[0]}")
        else:
            # 读取失败，输出错误码对应的描述
            logger.error(f"❌ 编码器读取失败：{ERROR_CODE_DESC.get(ret_code, ret_code)}")
        return None

    def read_robot_state(self) -> int:
        """
        读取机器人当前运行状态
        返回值：
        - 状态码（如36=暂停，34=运行）：读取成功
        - -1：读取失败或未连接
        """
        with self.lock:
            if not self.connected:
                return -1
        
        res = []
        # 调用CPS接口读取机器人有限状态机（FSM）状态
        ret = self.cps.HRIF_ReadCurFSM(BOX_ID, 0, res)
        if ret != 0 or not res:
            logger.warning("⚠️ 读取机器人状态失败")
            return -1
        
        # 解析状态并输出友好日志
        state = int(res[0])
        state_desc = "暂停" if state == RBT_STATE_PAUSE else \
                     "运行中" if state == RBT_STATE_RUNNING else \
                     f"未知({state})"
        logger.info(f"🤖 机器人当前状态：{state_desc}")
        return state

    def control_robot(self, encoder_val: float):
        """
        根据编码器值变化控制机器人启停
        核心逻辑：
        1. 编码器无变化 + 机器人运行中 → 暂停机器人，DO0置低
        2. 编码器有变化 + 机器人暂停中 → 继续机器人，DO0置高
        参数：encoder_val - 当前读取的编码器值
        """
        # 先读取机器人当前状态，状态读取失败则直接返回
        rbt_state = self.read_robot_state()
        if rbt_state == -1:
            return
        print(f'{rbt_state}')
        # 计算编码器变化量（绝对值）
        encoder_change = abs(encoder_val - self.last_encoder)
        
        # 场景1：编码器无变化（变化量≤阈值）
        if encoder_change <= ENCODER_CHANGE_THRESHOLD:
            if rbt_state == RBT_STATE_RUNNING:
                # 暂停机器人脚本，并将数字输出口DO0置低
                if self.cps.HRIF_PauseScript(BOX_ID) == 0:
                    self.cps.HRIF_SetBoxDO(BOX_ID, 0, 0)
                    logger.info(f"⏸️ 编码器值{encoder_val}无变化，暂停机器人（DO0置低）")
            else:
                logger.info(f"ℹ️ 编码器值{encoder_val}无变化，机器人已暂停，无需操作")
        # 场景2：编码器有变化（变化量>阈值）
        else:
            if rbt_state == RBT_STATE_PAUSE:
                # 继续机器人脚本，并将数字输出口DO0置高
                self.cps.HRIF_SetBoxDO(BOX_ID, 0, 1)
                if self.cps.HRIF_ContinueScript(BOX_ID) == 0:
                    logger.info(f"▶️ 编码器值{encoder_val}变化，继续机器人（DO0置高）")
            else:
                logger.info(f"ℹ️ 编码器值{encoder_val}变化，机器人已运行，无需操作")
        # 更新last_encoder为当前值，用于下次比较
        self.last_encoder = encoder_val

# ===================== 主程序入口 =====================
def main():
    """
    程序主函数：
    1. 初始化连接管理器
    2. 注册信号处理（优雅退出）
    3. 建立初始连接
    4. 循环监测编码器并控制机器人
    5. 异常处理与重连机制
    6. 退出时清理资源
    """
    # 获取连接管理器单例
    conn = ConnectionManager()
    running = True          # 程序运行标记
    reconnect_count = 0     # 重连计数器

    # 定义信号处理函数（处理Ctrl+C、kill等退出信号）
    def signal_handler(signum, _):
        nonlocal running  # 使用外层函数的running变量
        logger.info(f"🛑 收到退出信号 {signum}，准备退出程序")
        running = False   # 置为False，触发循环退出

    # 注册信号处理：SIGINT(Ctrl+C)、SIGTERM(kill命令)
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    # 建立初始连接，失败则直接退出
    if not conn.connect():
        logger.error("❌ 初始连接失败，程序退出")
        return 1

    # 核心监测循环
    logger.info("🚀 程序启动，开始监测编码器（20ms/次）")
    loop_count = 0  # 循环计数器，用于输出心跳日志
    while running:
        try:
            loop_count += 1
            # 每100次循环输出一次心跳日志（约2秒），避免日志刷屏
            if loop_count % 100 == 0:
                logger.info(f"❤️ 程序正常运行中，已循环{loop_count}次")

            # 连接状态检查与重连逻辑
            if not conn.connected:
                reconnect_count += 1
                # 超过最大重连次数，退出程序
                if reconnect_count > MAX_RECONNECT:
                    logger.error(f"❌ 重连{MAX_RECONNECT}次失败，退出程序")
                    break
                # 尝试重连
                if conn.reconnect():
                    reconnect_count = 0
                    logger.info("✅ 机器人重连成功，恢复监测")
                else:
                    logger.warning(f"⚠️ 重连失败（第{reconnect_count}次），{RECONNECT_INTERVAL}秒后重试")
                    time.sleep(RECONNECT_INTERVAL)
                    continue  # 跳过本次循环，等待重连

            # 核心业务逻辑：读取编码器 → 控制机器人
            encoder = conn.read_encoder()
            if encoder is not None:
                conn.control_robot(encoder)

            # 严格控制监测周期（20ms）
            time.sleep(MONITOR_INTERVAL)

        except Exception as e:
            # 捕获所有异常，记录详细信息（包括堆栈），避免程序崩溃
            logger.error(f"❌ 循环异常：{str(e)}", exc_info=True)
            time.sleep(0.01)  # 异常时短暂休眠，降低CPU占用

    # 程序退出清理：DO0置低（防止机器人异常），断开连接
    logger.info("🧹 程序退出，清理资源（DO0置低）")
    conn.cps.HRIF_SetBoxDO(BOX_ID, 0, 0)
    conn.disconnect()
    logger.info("✅ 程序正常退出完成")
    return 0

# 程序入口
if __name__ == '__main__':
    # 启动前休眠1秒，确保机器人服务已就绪
    time.sleep(1)
    try:
        # 调用主函数并退出程序（使用os._exit避免线程残留）
        os._exit(main())
    except Exception as e:
        # 捕获启动阶段的所有异常，记录详细信息
        logger.error(f"❌ 程序启动失败：{str(e)}", exc_info=True)
        os._exit(1)

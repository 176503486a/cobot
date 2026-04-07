# 协作机器人辅助工具 (Cobot Tool)

一款基于 PySide6 开发的协作机器人控制与备份管理工具，支持通过 TCP/Socket 和 SSH/SFTP 与机器人控制器进行通信，实现点位管理、文件备份等功能。

## 功能特性

- **机器人点位管理**：连接机器人控制器，读取、编辑、写入点位数据，支持 Excel 导入/导出
- **SSH/SFTP 文件备份**：通过 SSH 连接远程机器人控制器，浏览文件系统，上传/下载文件
- **OnRobot 夹爪控制**：集成 OnRobot 夹爪测试与控制功能
- **多版本迭代**：从 v1.0 到 v2.5，持续优化界面与功能
- **PyInstaller 打包**：提供 `.spec` 配置文件，可直接打包为 Windows 可执行程序

## 项目结构

```
pyconda/
├── cobot_tool_v2.5.py          # 主程序（机器人辅助工具最新版）
├── backup_tool_v2.0.py         # SFTP 文件备份工具
├── CPS.py                      # 华研机器人 Python SDK (v1.1.0.0)
├── onrobot_gripper_test.py     # OnRobot 夹爪测试脚本
├── SetOrigin.py                # 设置原点工具
├── task_ScriptUserCustomize.py # 机器人任务脚本自定义
├── 机器人辅助工具.spec          # PyInstaller 打包配置（主工具）
├── 机器人控制工具.spec          # PyInstaller 打包配置（控制工具）
├── backup_tool.spec            # PyInstaller 打包配置（备份工具）
├── robot_icon.ico              # 程序图标
└── logs/                       # 运行日志目录（自动创建）
```

## 环境依赖

- Python 3.8+
- PySide6
- paramiko
- openpyxl

## 安装

```bash
# 克隆仓库
git clone https://github.com/YOUR_USERNAME/pyconda.git
cd pyconda

# 安装依赖
pip install -r requirements.txt

# 运行主程序
python cobot_tool_v2.5.py
```

## 打包为可执行文件

```bash
pip install pyinstaller
pyinstaller 机器人辅助工具.spec
```

打包完成后，可执行文件位于 `dist/` 目录。

## 兼容性

- 操作系统：Windows 10/11
- 机器人品牌：华研机器人（Huayan Robotics）及兼容 CPS SDK 的协作机器人
- 夹爪：OnRobot 系列

## 版本历史

| 版本 | 文件 | 说明 |
|------|------|------|
| v2.5 | cobot_tool_v2.5.py | 当前稳定版，完整 GUI |
| v2.4 | cobot_tool_v2.4.py | 功能迭代 |
| v2.0 | cobot_tool_v2.0.py | 架构重构 |
| v1.x | cobot_tool_v1.x.py | 早期版本 |

## License

MIT License - 详见 [LICENSE](LICENSE) 文件

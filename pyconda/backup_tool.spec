# backup_tool.spec
import sys
import os
from PyInstaller.building.api import EXE, PYZ
from PyInstaller.building.build_main import Analysis
from PyInstaller.utils.hooks import collect_data_files

# 基础配置
block_cipher = None

# 分析依赖和数据文件
a = Analysis(
    ['backup_tool.py'],  # 主程序入口
    hiddenimports=[
        'paramiko', 
        'paramiko.ssh_exception',
        'PySide6.QtCore',
        'PySide6.QtWidgets'
    ],  # 显式指定可能被隐藏的依赖
    datas=[('sftp_presets.json', '.')],  # 包含配置文件
    cipher=block_cipher,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

# 生成可执行文件
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    name='BackupTool',  # 可执行文件名称
    console=False,  # 隐藏控制台窗口（GUI程序）
    icon='robot_icon.ico'  # 图标文件路径
)
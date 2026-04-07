while True:
    # -------------------------------读取基坐标下位姿数据---------------------------#

    # 1. 读取机器人当前位置

    robot_pos_read = cc_client.ReadActPos()

    # 2. 提取数据

    joint_angles = robot_pos_read[0:6]  # 关节角度（索引0-5）
    pose_raw = robot_pos_read[6:12]  # 空间坐标位姿（索引6-11）
    tcp_params = robot_pos_read[12:18]  # 工具坐标参数（索引12-17）
    ucs_params = robot_pos_read[18:24]  # 用户坐标参数（索引18-23）

    # 3. 调用转换接口

    converted_base_pose = cc_client.UcsTcp2Base(
        UcsTcp=pose_raw,  # 用户坐标系下的目标位姿
        TCP=tcp_params,  # 工具坐标参数
        UCS=ucs_params  # 用户坐标参数
    )

    # 4. 转换为Base坐标系下位姿

    J1 = float(joint_angles[0])  # 关节1角度
    X, Y, Z, RX, RY, RZ = map(float, converted_base_pose)  # 转换后的基坐标位姿
    if  Y < 200:
        cc_client.setModbus("Modbus_1", "M_1_111", 1)
        cc_client.setModbus("Modbus_1", "M_1_108", 1)
    else:
        cc_client.setModbus("Modbus_1", "M_1_111", 0)
        cc_client.setModbus("Modbus_1", "M_1_108", 0)
    if Y > 100:
        cc_client.setModbus("Modbus_1", "M_1_107", 1)
        cc_client.setModbus("Modbus_1", "M_1_112", 1)
    else:
        cc_client.setModbus("Modbus_1", "M_1_107", 0)
        cc_client.setModbus("Modbus_1", "M_1_112", 0)

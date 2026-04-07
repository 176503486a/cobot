def Func_Move1(sleeptime, cc_client, control):
    global ACS_pos_J1
    global ACS_pos_J2
    global ACS_pos_J3
    global ACS_pos_J4
    global ACS_pos_J5
    global ACS_pos_J6
    global B000
    global B001
    global B002
    global B003
    global B004
    global B005
    global B006
    global B007
    global B008
    global B009
    global B010
    global B011
    global B012
    global B013
    global B014
    global B015
    global B016
    global B017
    global B018
    global B019
    global B020
    global B021
    global B022
    global B029
    global B030
    global B031
    global B032
    global B033
    global B034
    global B035
    global B036
    global B048
    global B049
    global B050
    global B051
    global B052
    global B053
    global B054
    global B055
    global B056
    global B059
    global B060
    global B063
    global B070
    global B100
    global B101
    global B102
    global B103
    global B104
    global B105
    global B106
    global B107
    global B108
    global B109
    global B110
    global B111
    global B112
    global B113
    global B114
    global B115
    global B116
    global B117
    global B118
    global B119
    global B120
    global B121
    global B122
    global B123
    global B124
    global B125
    global B126
    global B127
    global B128
    global B129
    global B130
    global B131
    global B132
    global B133
    global B134
    global B135
    global B136
    global B137
    global B138
    global B139
    global B140
    global B141
    global B142
    global B143
    global B144
    global B145
    global B146
    global B147
    global B148
    global B149
    global B150
    global B151
    global B152
    global B153
    global B154
    global B155
    global B156
    global B157
    global B158
    global B159
    global B160
    global B600
    global B601
    global B602
    global B603
    global B604
    global B605
    global B606
    global B607
    global B608
    global B609
    global B610
    global B611
    global B612
    global B613
    global B614
    global B615
    global B616
    global B617
    global B618
    global B619
    global B620
    global B621
    global B622
    global B623
    global B624
    global B625
    global B626
    global B627
    global B628
    global B629
    global B630
    global B631
    global B632
    global B633
    global B634
    global B635
    global B636
    global B637
    global B638
    global B639
    global B640
    global B641
    global B642
    global B643
    global B644
    global B645
    global B646
    global B647
    global B648
    global B649
    global B650
    global B651
    global B652
    global B653
    global B654
    global B655
    global B656
    global B657
    global B658
    global B659
    global B660
    global D000
    global D001
    global D002
    global D003
    global D004
    global D005
    global D006
    global D007
    global D008
    global D009
    global D010
    global D011
    global D012
    global D013
    global D014
    global D015
    global D016
    global D017
    global D018
    global D019
    global D020
    global J1
    global J1_Max
    global J1_Min
    global J2
    global J2_Max
    global J2_Min
    global J3
    global J3_Max
    global J3_Min
    global J4
    global J4_Max
    global J4_Min
    global J5
    global J5_Max
    global J5_Min
    global J6
    global J6_Max
    global J6_Min
    global LB001
    global Offset_Rx_00
    global Offset_Rx_01
    global Offset_Rx_02
    global Offset_Rx_03
    global Offset_Rx_04
    global Offset_Rx_05
    global Offset_Rx_06
    global Offset_Rx_07
    global Offset_Rx_08
    global Offset_Rx_09
    global Offset_Ry_00
    global Offset_Ry_01
    global Offset_Ry_02
    global Offset_Ry_03
    global Offset_Ry_04
    global Offset_Ry_05
    global Offset_Ry_06
    global Offset_Ry_07
    global Offset_Ry_08
    global Offset_Ry_09
    global Offset_Rz_00
    global Offset_Rz_01
    global Offset_Rz_02
    global Offset_Rz_03
    global Offset_Rz_04
    global Offset_Rz_05
    global Offset_Rz_06
    global Offset_Rz_07
    global Offset_Rz_08
    global Offset_Rz_09
    global Offset_X_00
    global Offset_X_01
    global Offset_X_02
    global Offset_X_03
    global Offset_X_04
    global Offset_X_05
    global Offset_X_06
    global Offset_X_07
    global Offset_X_08
    global Offset_X_09
    global Offset_Y_00
    global Offset_Y_01
    global Offset_Y_02
    global Offset_Y_03
    global Offset_Y_04
    global Offset_Y_05
    global Offset_Y_06
    global Offset_Y_07
    global Offset_Y_08
    global Offset_Y_09
    global Offset_Z_00
    global Offset_Z_01
    global Offset_Z_02
    global Offset_Z_03
    global Offset_Z_04
    global Offset_Z_05
    global Offset_Z_06
    global Offset_Z_07
    global Offset_Z_08
    global Offset_Z_09
    global P000
    global P001
    global P002
    global P003
    global P004
    global P005
    global P006
    global P007
    global P008
    global P009
    global P010
    global P011
    global P012
    global P013
    global P014
    global P015
    global P016
    global P017
    global P018
    global P019
    global P020
    global P021
    global P022
    global P023
    global P024
    global P025
    global P026
    global P027
    global P028
    global P029
    global P030
    global P031
    global P032
    global P033
    global P034
    global P035
    global P036
    global P037
    global P038
    global P039
    global P040
    global P041
    global P042
    global P043
    global P044
    global P045
    global P046
    global P047
    global P048
    global P049
    global P050
    global P051
    global P052
    global P053
    global P054
    global P055
    global P056
    global P057
    global P058
    global P059
    global P060
    global P061
    global P062
    global P063
    global P064
    global P065
    global P066
    global P067
    global P068
    global P069
    global P070
    global P071
    global P072
    global P073
    global P074
    global P075
    global P076
    global P077
    global P078
    global P079
    try:
        while True:
            loopCnt0380205131768D3B4740DBD3D08ED6CA = 0
            while ((control.before('0380205131768D3B4740DBD3D08ED6CA', 'Loop_21528', cc_client)) and (
                    loopCnt0380205131768D3B4740DBD3D08ED6CA < 1)):
                loopCnt0380205131768D3B4740DBD3D08ED6CA = loopCnt0380205131768D3B4740DBD3D08ED6CA + 1
                pass
                if ((control.before('23982678A0CC48F96DE593D0C7E1C843', 'If_214', cc_client)) and (D002 == 1)):
                    pass
                    control.before('9493DC5C697B2E4816CB5F093208B2BC', 'SetValue_14704', cc_client)
                    B004 = 0
                    control.before('0CE4797B77305F2743CF5B01395F2F9A', 'SetValue_215', cc_client)
                    B013 = B013 + 1
                    # Enter stack call
                    control.callstack('6DF58D0E064DC06BB183A3F61430C976', 'Call_216', cc_client)
                    Func_Position_Decode(sleeptime, cc_client, control)
                    # Exit stack call
                    control.exitcallstack('6DF58D0E064DC06BB183A3F61430C976', 'Call_216', cc_client)
                    control.before('BDCC424EDF664FD99C349E7BD81DD3D2', 'SetValue_515', cc_client)
                    B051 = B008
                    if ((control.before('8FEC319A8BC3A4693B058C3CB18A1C1F', 'If_2973', cc_client)) and (
                            B051 == 27 and B049 == 8 and cc_client.readCI(6) == 1)):
                        pass
                        control.before('5801EA98A5F92F0D2B2B86EEE95D5FF8', 'SetValue_2974', cc_client)
                        B005 = 2
                        control.before('EB22F3795520F404066C595E3E83C596', 'Break_21529', cc_client)
                        break
                    loopCnt1F5A1163EC5FB47E703E61E3B1D5FFE1 = 0
                    while ((control.before('1F5A1163EC5FB47E703E61E3B1D5FFE1', 'Loop_12621', cc_client)) and (
                            loopCnt1F5A1163EC5FB47E703E61E3B1D5FFE1 < 1)):
                        loopCnt1F5A1163EC5FB47E703E61E3B1D5FFE1 = loopCnt1F5A1163EC5FB47E703E61E3B1D5FFE1 + 1
                        pass
                        if ((control.before('869B2A14C1ED9FCD95C9DB584F84901F', 'If_16228', cc_client)) and (
                                B005 == 1 and B049 == 2)):
                            pass
                            if ((control.before('24BAA3A133AE5FA6823FCB007A210101', 'If_16229', cc_client)) and (
                                    (B050 == B051) and (B051 >= 22) and (B051 <= 25) and (B048 == 2))):
                                pass
                                if (control.before('82178F96D816E071BF2C1330DB84E87C', 'MoveL_16230', cc_client)):
                                    pass
                                    control.before('2E3402D8261AF9454C453C6AB5E67B88', 'WayPoint_16231', cc_client)
                                    cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                          [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                          [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                          "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                          '2E3402D8261AF9454C453C6AB5E67B88')
                                    control.waitBlendingDone(cc_client)

                                    control.before('87FCD08E978D22B8782E64904EE9A225', 'Wait_16232', cc_client)
                                    time.sleep(0.300000)
                                    control.before('1577588499D2631F930B7839C1753A14', 'SetValue_16233', cc_client)
                                    B004 = B013
                                    control.before('63F2D8B8FD30C393E7FAFAFEEF219B49', 'Break_16234', cc_client)
                                    break
                            elif ((control.before('006C428C6BE0CD995F21BB3C9E809787', 'Else If_16235', cc_client)) and (
                                    (B050 == B051) and (B051 >= 22) and (B051 <= 25) and (B048 == 8))):
                                pass
                                if ((control.before('BE194500A97920C154DDED0B4FB8A25F', 'If_16236', cc_client)) and (
                                (B051 == 22))):
                                    pass
                                    if ((
                                    control.before('16B13A7ABD544B46C625457C136499E0', 'If_16237', cc_client)) and (
                                            B052 == 1)):
                                        pass
                                        if (
                                        control.before('9D77C470EFD533281BAAF5DEBA485A4F', 'MoveL_16238', cc_client)):
                                            pass
                                            control.before('5B0F8C5FF422962604A789F69C4286DD', 'WayPoint_16239',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                                  [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                                  [0, 0, 1, 0, 0, 0], 0, 0, 485, 0, 0, 0, "TCP_08",
                                                                  "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                                  '5B0F8C5FF422962604A789F69C4286DD')
                                            control.before('EEF879052AD34CFA9F9C967664833B8D', 'WayPoint_16240',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                                  [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 1,
                                                                  [0, 1, 0, 0, 0, 0], -820, -40, 550, 0, 0, 0, "TCP_08",
                                                                  "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                                  'EEF879052AD34CFA9F9C967664833B8D')
                                            control.before('680CBA4C82A0510EDC66BFFB90CB94A7', 'WayPoint_16241',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                                  [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                                  [1, 0, 1, 0, 0, 0], -820, 0.000, 550, 0, 0, 0,
                                                                  "TCP_08", "Base", 2000.000, 2500.000, 20.000, 0, 0, 0,
                                                                  0, '680CBA4C82A0510EDC66BFFB90CB94A7')
                                            control.before('07BAD3B1E02C251C5458C964699CAFDC', 'WayPoint_16242',
                                                           cc_client)
                                            cc_client.wayPoint2([-549.970, -254.832, 539.909, 0.104, 0.051, -179.966],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [-151.125, 16.364, 95.131, 0.118, 101.228, 51.364],
                                                                "TCP_08", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0,
                                                                0, 0, '07BAD3B1E02C251C5458C964699CAFDC')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('20AD368AB5AAB7C40205783840D46405', 'MoveJ_16243', cc_client)):
                                            pass
                                            control.before('FC31127FFC419E192850B79E31AD07F1', 'WayPoint_16244',
                                                           cc_client)
                                            cc_client.wayPoint2([-600.036, -308.230, 885.741, 0.011, 0.015, -179.986],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [-157.137, 38.370, 109.146, -51.974, 29.534, 70.568],
                                                                "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0,
                                                                0, 'FC31127FFC419E192850B79E31AD07F1')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('0816342EB31AEE71118B057A8DBED059', 'MoveL_16245', cc_client)):
                                            pass
                                            control.before('F7688B3A8E51AF269E2BC8ACA22A1248', 'WayPoint_16246',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0,
                                                                  [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                                  [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                                  [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010,
                                                                  D011, "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0,
                                                                  0, 0, 0, 'F7688B3A8E51AF269E2BC8ACA22A1248')
                                            control.waitBlendingDone(cc_client)

                                            control.before('0F2C034D1F76DBA89903BE91E14B1AB5', 'Wait_16247', cc_client)
                                            time.sleep(0.300000)
                                            control.before('870E75743D0C3E468A661442720801F7', 'SetValue_16248',
                                                           cc_client)
                                            B004 = B013
                                            control.before('FFF383504826FE457ABBF81B51B1E3CE', 'Break_16249', cc_client)
                                            break
                                    elif ((control.before('8D541E2A9A2E2DAB77BB2A9C29F93C47', 'Else If_16250',
                                                          cc_client)) and (B052 == 2)):
                                        pass
                                        if (
                                        control.before('ABDF41A32C1215F03885E9D06F6EC7D5', 'MoveL_16251', cc_client)):
                                            pass
                                            control.before('B3C35F7541ADF36D057BFABA26EA8662', 'WayPoint_16252',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                                  [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                                  [0, 0, 1, 0, 0, 0], 0, 0, 485, 0, 0, 0, "TCP_08",
                                                                  "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                                  'B3C35F7541ADF36D057BFABA26EA8662')
                                            control.before('5DEB30F8134E09D4712E19A2AF866CF1', 'WayPoint_16253',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                                  [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                                  [1, 0, 1, 0, 0, 0], -820, 0.000, 550, 0, 0, 0,
                                                                  "TCP_08", "Base", 2000.000, 2500.000, 20.000, 0, 0, 0,
                                                                  0, '5DEB30F8134E09D4712E19A2AF866CF1')
                                            control.before('186FBE13C8360F1DB6D66121C9F03E4D', 'WayPoint_16254',
                                                           cc_client)
                                            cc_client.wayPoint2([-549.970, -254.832, 539.909, 0.104, 0.051, -179.966],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [-151.125, 16.364, 95.131, 0.118, 101.228, 51.364],
                                                                "TCP_08", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0,
                                                                0, 0, '186FBE13C8360F1DB6D66121C9F03E4D')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('6B80F3B3560E4ABF7565CA84E800C19E', 'MoveJ_16255', cc_client)):
                                            pass
                                            control.before('6ADD723F8B746C11E5740E379DBE442D', 'WayPoint_16256',
                                                           cc_client)
                                            cc_client.wayPoint2([-600.036, -308.230, 885.741, 0.011, 0.015, -179.986],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [-157.137, 38.370, 109.146, -51.974, 29.534, 70.568],
                                                                "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0,
                                                                0, '6ADD723F8B746C11E5740E379DBE442D')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('1037B84B73045BEA014127F1E7007D9E', 'MoveL_16257', cc_client)):
                                            pass
                                            control.before('658AB01A05D20128C80CBED1BB087C9A', 'WayPoint_16258',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0,
                                                                  [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                                  [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                                  [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010,
                                                                  D011, "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0,
                                                                  0, 0, 0, '658AB01A05D20128C80CBED1BB087C9A')
                                            control.waitBlendingDone(cc_client)

                                            control.before('0402A934F3929EF74A4BD58D46959A6A', 'Wait_16259', cc_client)
                                            time.sleep(0.300000)
                                            control.before('1B85A30AE238D197525143C1675D1ABC', 'SetValue_16260',
                                                           cc_client)
                                            B004 = B013
                                            control.before('530FABCEE535FC4A057D20169CEC5F5F', 'Break_16261', cc_client)
                                            break
                                    elif ((control.before('68000C7FE8105284A52403A4764B90FD', 'Else If_16262',
                                                          cc_client)) and (B052 == 3)):
                                        pass
                                        if (
                                        control.before('ACDB81D545C064A4FDFDA9CF05AD0B0E', 'MoveL_16263', cc_client)):
                                            pass
                                            control.before('FF92DC04749A54B5A4E32035D93074C1', 'WayPoint_16264',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                                  [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 1,
                                                                  [0, 0, 1, 0, 0, 0], 0, 0, 80, 0, 0, 0, "TCP_08",
                                                                  "Base", 2000.000, 2500.000, 20.000, 0, 0, 0, 0,
                                                                  'FF92DC04749A54B5A4E32035D93074C1')
                                            control.before('3D0268845B2B264666CEFC263CBE225C', 'WayPoint_16265',
                                                           cc_client)
                                            cc_client.wayPoint2([-549.970, -254.832, 539.909, 0.104, 0.051, -179.966],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [-151.125, 16.364, 95.131, 0.118, 101.228, 51.364],
                                                                "TCP_08", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0,
                                                                0, 0, '3D0268845B2B264666CEFC263CBE225C')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('B1BC22E7B4D30C0B907DC721279132A6', 'MoveJ_16266', cc_client)):
                                            pass
                                            control.before('7378113D0BB40B5E63BBBAD9A4C60C05', 'WayPoint_16267',
                                                           cc_client)
                                            cc_client.wayPoint2([-600.036, -308.230, 885.741, 0.011, 0.015, -179.986],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [-157.137, 38.370, 109.146, -51.974, 29.534, 70.568],
                                                                "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0,
                                                                0, '7378113D0BB40B5E63BBBAD9A4C60C05')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('5A83D211EAF6898FE5A5B588819681EB', 'MoveL_16268', cc_client)):
                                            pass
                                            control.before('9DCAF2E86D793E80DB6498F465FB4B23', 'WayPoint_16269',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0,
                                                                  [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                                  [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                                  [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010,
                                                                  D011, "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0,
                                                                  0, 0, 0, '9DCAF2E86D793E80DB6498F465FB4B23')
                                            control.waitBlendingDone(cc_client)

                                            control.before('0CEDD68296751F36BE4B650954D99D82', 'Wait_16270', cc_client)
                                            time.sleep(0.300000)
                                            control.before('D0764D6C8FEF053376933AE50CE87DC9', 'SetValue_16271',
                                                           cc_client)
                                            B004 = B013
                                            control.before('E01905A101093C0AC9D399ED3BE06A76', 'Break_16272', cc_client)
                                            break
                                    else:
                                        pass
                                        if (
                                        control.before('A25A6E3D67F599C820EECB9737352475', 'MoveL_16274', cc_client)):
                                            pass
                                            control.before('8CDA696ED327C008E81B14AF3F316411', 'WayPoint_16275',
                                                           cc_client)
                                            cc_client.wayPoint2([-549.970, -254.832, 539.909, 0.104, 0.051, -179.966],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [-151.125, 16.364, 95.131, 0.118, 101.228, 51.364],
                                                                "TCP_08", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0,
                                                                0, 0, '8CDA696ED327C008E81B14AF3F316411')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('D4FB2561C06941378281ECFCF54EEEE6', 'MoveJ_16276', cc_client)):
                                            pass
                                            control.before('30986DBBF0269F4B614CA0CEA332520B', 'WayPoint_16277',
                                                           cc_client)
                                            cc_client.wayPoint2([-600.036, -308.230, 885.741, 0.011, 0.015, -179.986],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [-157.137, 38.370, 109.146, -51.974, 29.534, 70.568],
                                                                "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0,
                                                                0, '30986DBBF0269F4B614CA0CEA332520B')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('CA3C20943D3C35EBFC510D810777FC3C', 'MoveL_16278', cc_client)):
                                            pass
                                            control.before('AEFA9C601BD2A11C14F50114D27927A3', 'WayPoint_16279',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0,
                                                                  [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                                  [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                                  [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010,
                                                                  D011, "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0,
                                                                  0, 0, 0, 'AEFA9C601BD2A11C14F50114D27927A3')
                                            control.waitBlendingDone(cc_client)

                                            control.before('5E8E16E7D9C4721D6F38F687642DC160', 'Wait_16280', cc_client)
                                            time.sleep(0.300000)
                                            control.before('42C93B509827B31F53A82CC05B0E0B8F', 'SetValue_16281',
                                                           cc_client)
                                            B004 = B013
                                            control.before('BF48B8767AE588DB83F5A81390CF3663', 'Break_16282', cc_client)
                                            break
                                elif ((control.before('2191D2DD8BFFBEA723F1B36F221B99E9', 'Else If_16283',
                                                      cc_client)) and ((B051 == 23))):
                                    pass
                                    if ((
                                    control.before('3302733DB5168F2502D8EE3CB7A71F88', 'If_16284', cc_client)) and (
                                            B052 == 3)):
                                        pass
                                        if (
                                        control.before('05A2D307CCB0B444F386CF8886064C28', 'MoveL_16285', cc_client)):
                                            pass
                                            control.before('8198A68C7F8755A2E75E01DBDECA971D', 'WayPoint_16286',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                                  [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 1,
                                                                  [0, 0, 1, 0, 0, 0], 0, 0, 50, 0, 0, 0, "TCP_08",
                                                                  "Base", 2000.000, 2500.000, 20.000, 0, 0, 0, 0,
                                                                  '8198A68C7F8755A2E75E01DBDECA971D')
                                            control.before('891AC1BAB3F3E3BBE37A1C9CDD328D25', 'WayPoint_16287',
                                                           cc_client)
                                            cc_client.wayPoint2([-684.175, 607.079, 540.059, 0.008, 0.001, 90.007],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [143.135, -15.771, 63.133, 0.005, 101.091, 75.630],
                                                                "TCP_08", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0,
                                                                0, 0, '891AC1BAB3F3E3BBE37A1C9CDD328D25')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('CDA0A0E228488C9DF12C3D2D437FEF72', 'MoveJ_16288', cc_client)):
                                            pass
                                            control.before('F089BA17C3570D2466A47A64B0198AC9', 'WayPoint_16289',
                                                           cc_client)
                                            cc_client.wayPoint2([-910.013, 655.940, 793.485, 0.010, 0.007, 89.997],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [155.745, -7.976, 80.846, -89.462, 65.753, 111.215],
                                                                "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0,
                                                                0, 'F089BA17C3570D2466A47A64B0198AC9')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('F5FB1813AA3BC0479C5BDE33B3F2A5D3', 'MoveL_16290', cc_client)):
                                            pass
                                            control.before('C82AC0E71EC9D7EF84648AC7AA00ADDA', 'WayPoint_16291',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0,
                                                                  [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                                  [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                                  [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010,
                                                                  D011, "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0,
                                                                  0, 0, 0, 'C82AC0E71EC9D7EF84648AC7AA00ADDA')
                                            control.waitBlendingDone(cc_client)

                                            control.before('1AC86F58726FD5C10CE157E5C86C4646', 'Wait_16292', cc_client)
                                            time.sleep(0.300000)
                                            control.before('A21B9D9949F611D4D2697D7F2593AA2F', 'SetValue_16293',
                                                           cc_client)
                                            B004 = B013
                                            control.before('83960531A8BC748D519811D1D71B3A3F', 'Break_16294', cc_client)
                                            break
                                    else:
                                        pass
                                        if (
                                        control.before('17032C7F9800BBAC3DAB77E4E1714A62', 'MoveL_16296', cc_client)):
                                            pass
                                            control.before('0974978D1A4CEBE1D17A3FCAC16EBAFC', 'WayPoint_16297',
                                                           cc_client)
                                            cc_client.wayPoint2([-684.175, 607.079, 540.059, 0.008, 0.001, 90.007],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [143.135, -15.771, 63.133, 0.005, 101.091, 75.630],
                                                                "TCP_08", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0,
                                                                0, 0, '0974978D1A4CEBE1D17A3FCAC16EBAFC')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('5A0865D489BF93DBC7F5DA3067202538', 'MoveJ_16298', cc_client)):
                                            pass
                                            control.before('5186238BE168B840CCC719BE57CCADE6', 'WayPoint_16299',
                                                           cc_client)
                                            cc_client.wayPoint2([-910.013, 655.940, 793.485, 0.010, 0.007, 89.997],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [155.745, -7.976, 80.846, -89.462, 65.753, 111.215],
                                                                "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0,
                                                                0, '5186238BE168B840CCC719BE57CCADE6')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('B0BAF1ACBC96C657070CECDD496C4DED', 'MoveL_16300', cc_client)):
                                            pass
                                            control.before('893DD8D7D461CDDC3BA634FC4E47F3DA', 'WayPoint_16301',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0,
                                                                  [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                                  [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                                  [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010,
                                                                  D011, "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0,
                                                                  0, 0, 0, '893DD8D7D461CDDC3BA634FC4E47F3DA')
                                            control.waitBlendingDone(cc_client)

                                            control.before('F3F2A35D00CA9DF203502E64460F2B20', 'Wait_16302', cc_client)
                                            time.sleep(0.300000)
                                            control.before('829BC9464CDDB73A7854F4861D3CD27A', 'SetValue_16303',
                                                           cc_client)
                                            B004 = B013
                                            control.before('61E56556ECAFB05E3AC3FFC1E9F4036D', 'Break_16304', cc_client)
                                            break
                                elif ((control.before('BB357BB8DA147008B66CE2E4141993A7', 'Else If_16305',
                                                      cc_client)) and ((B051 == 24))):
                                    pass
                                    if ((
                                    control.before('20E21E8D1E4F6147D1898C0C134D15B1', 'If_16306', cc_client)) and (
                                            B052 == 3)):
                                        pass
                                        if (
                                        control.before('3B4967694CE24918E046E8EE5C75B632', 'MoveL_16307', cc_client)):
                                            pass
                                            control.before('55F2CE2C1424772350157DDED29B120A', 'WayPoint_16308',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                                  [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 1,
                                                                  [0, 0, 1, 0, 0, 0], 0, 0, 50, 0, 0, 0, "TCP_08",
                                                                  "Base", 2000.000, 2500.000, 20.000, 0, 0, 0, 0,
                                                                  '55F2CE2C1424772350157DDED29B120A')
                                            control.before('296CA807BED7F8005314D40A95862818', 'WayPoint_16309',
                                                           cc_client)
                                            cc_client.wayPoint2([-104.111, 607.190, 539.971, 0.004, 0.006, 89.998],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [101.093, 16.153, 94.971, 0.005, 101.187, 33.596],
                                                                "TCP_08", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0,
                                                                0, 0, '296CA807BED7F8005314D40A95862818')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('67651DAA22FA78B6C939631F3C9D25E0', 'MoveJ_16310', cc_client)):
                                            pass
                                            control.before('55C1F22E8E82B2C211D49852B14FC5D7', 'WayPoint_16311',
                                                           cc_client)
                                            cc_client.wayPoint2([-329.987, 655.948, 793.437, 0.012, 0.009, 89.993],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [112.610, 34.742, 115.244, -68.373, 24.436, 88.984],
                                                                "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0,
                                                                0, '55C1F22E8E82B2C211D49852B14FC5D7')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('4A1FC88BEC9078D797E2611A0FE84F1F', 'MoveL_16312', cc_client)):
                                            pass
                                            control.before('D65CEEDC18AA91A90EFAEDF8019B2598', 'WayPoint_16313',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0,
                                                                  [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                                  [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                                  [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010,
                                                                  D011, "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0,
                                                                  0, 0, 0, 'D65CEEDC18AA91A90EFAEDF8019B2598')
                                            control.waitBlendingDone(cc_client)

                                            control.before('E3FF434437DD1B1BC92C2D7E3517D63B', 'Wait_16314', cc_client)
                                            time.sleep(0.300000)
                                            control.before('60F3C4A7E66C49F0DE7F164FB4884B47', 'SetValue_16315',
                                                           cc_client)
                                            B004 = B013
                                            control.before('EB6AB56A1A2E68EF9EC285AC54E6CB51', 'Break_16316', cc_client)
                                            break
                                    else:
                                        pass
                                        if (
                                        control.before('86179300F4B5B7A68B8C4D07E37944B2', 'MoveL_16318', cc_client)):
                                            pass
                                            control.before('A3EA4A3F0D3CBD8A98016D39DEE9D04A', 'WayPoint_16319',
                                                           cc_client)
                                            cc_client.wayPoint2([-104.111, 607.190, 539.971, 0.004, 0.006, 89.998],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [101.093, 16.153, 94.971, 0.005, 101.187, 33.596],
                                                                "TCP_08", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0,
                                                                0, 0, 'A3EA4A3F0D3CBD8A98016D39DEE9D04A')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('89B88A698550A4D4A5977FED18963FDF', 'MoveJ_16320', cc_client)):
                                            pass
                                            control.before('713B07C6AFA86842D7F0551F6815048B', 'WayPoint_16321',
                                                           cc_client)
                                            cc_client.wayPoint2([-329.987, 655.948, 793.437, 0.012, 0.009, 89.993],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [112.610, 34.742, 115.244, -68.373, 24.436, 88.984],
                                                                "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0,
                                                                0, '713B07C6AFA86842D7F0551F6815048B')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('EC9A132D7F2F0ED117B69E11196D0BB6', 'MoveL_16322', cc_client)):
                                            pass
                                            control.before('A786B1B3C2CE3D2A4062A102AEDC868E', 'WayPoint_16323',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0,
                                                                  [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                                  [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                                  [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010,
                                                                  D011, "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0,
                                                                  0, 0, 0, 'A786B1B3C2CE3D2A4062A102AEDC868E')
                                            control.waitBlendingDone(cc_client)

                                            control.before('B5F80DDAA9E96F544403AF0EA553921B', 'Wait_16324', cc_client)
                                            time.sleep(0.300000)
                                            control.before('03091D390111F93608551AC9B146BFA4', 'SetValue_16325',
                                                           cc_client)
                                            B004 = B013
                                            control.before('77B284D69CD8F2184BD462F112700BB8', 'Break_16326', cc_client)
                                            break
                                elif ((control.before('D1EF8F5B6383243FA07E29C28224E926', 'Else If_16327',
                                                      cc_client)) and ((B051 == 25))):
                                    pass
                                    if ((
                                    control.before('17ED50C14B8827FBE0A0495B64D489EA', 'If_16328', cc_client)) and (
                                            B052 == 3)):
                                        pass
                                        if (
                                        control.before('7F71EF6BF70317C54C11EC78ED1CC760', 'MoveL_16329', cc_client)):
                                            pass
                                            control.before('3B6B82095B2630B4D0BDD6E5777A69A4', 'WayPoint_16330',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                                  [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 1,
                                                                  [0, 0, 1, 0, 0, 0], 0, 0, 50, 0, 0, 0, "TCP_08",
                                                                  "Base", 2000.000, 2500.000, 20.000, 0, 0, 0, 0,
                                                                  '3B6B82095B2630B4D0BDD6E5777A69A4')
                                            control.before('225671EA5782F9EC5029539480C62FF8', 'WayPoint_16331',
                                                           cc_client)
                                            cc_client.wayPoint2([495.946, 607.164, 539.885, 0.004, 0.008, 90.000],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [45.569, -2.233, 78.525, -0.003, 99.250, -21.931],
                                                                "TCP_08", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0,
                                                                0, 0, '225671EA5782F9EC5029539480C62FF8')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('792CDA9D3826B9E8D94930F46867F636', 'MoveJ_16332', cc_client)):
                                            pass
                                            control.before('C5BDEE90D9250FCA70254D518D2EBF71', 'WayPoint_16333',
                                                           cc_client)
                                            cc_client.wayPoint2([250.010, 655.930, 793.469, 0.016, 0.006, 89.995],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [35.799, 14.431, 102.181, 88.371, 54.229, -64.707],
                                                                "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0,
                                                                0, 'C5BDEE90D9250FCA70254D518D2EBF71')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('45659415AE44B9FAE95DF1F7B8778E18', 'MoveL_16334', cc_client)):
                                            pass
                                            control.before('95C3E107B1831FAFFC91E5A5D1DB40E9', 'WayPoint_16335',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0,
                                                                  [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                                  [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                                  [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010,
                                                                  D011, "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0,
                                                                  0, 0, 0, '95C3E107B1831FAFFC91E5A5D1DB40E9')
                                            control.waitBlendingDone(cc_client)

                                            control.before('1BF3F2E9895AB0C25F83DD7D2A890543', 'Wait_16336', cc_client)
                                            time.sleep(0.300000)
                                            control.before('E96BAF9DF23700B565E7A09525790E8C', 'SetValue_16337',
                                                           cc_client)
                                            B004 = B013
                                            control.before('41841D55A0F9CB5236105FAF1CCCA8FC', 'Break_16338', cc_client)
                                            break
                                    else:
                                        pass
                                        if (
                                        control.before('ED6F1E3A32AC0A909DD251AAC4898B1F', 'MoveL_16340', cc_client)):
                                            pass
                                            control.before('E2A71B2C1E52E16B69760C0919FDE991', 'WayPoint_16341',
                                                           cc_client)
                                            cc_client.wayPoint2([495.946, 607.164, 539.885, 0.004, 0.008, 90.000],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [45.569, -2.233, 78.525, -0.003, 99.250, -21.931],
                                                                "TCP_08", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0,
                                                                0, 0, 'E2A71B2C1E52E16B69760C0919FDE991')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('AF77B2AAAE6654316D9637AFFBA59909', 'MoveJ_16342', cc_client)):
                                            pass
                                            control.before('3A4969E5252E1C5803CABD91C62F4D55', 'WayPoint_16343',
                                                           cc_client)
                                            cc_client.wayPoint2([250.010, 655.930, 793.469, 0.016, 0.006, 89.995],
                                                                [0, 0, 0, 0, 0, 0],
                                                                [35.799, 14.431, 102.181, 88.371, 54.229, -64.707],
                                                                "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0,
                                                                0, '3A4969E5252E1C5803CABD91C62F4D55')
                                            control.waitBlendingDone(cc_client)

                                        if (
                                        control.before('1F24C61983EB4E3AEC4E5FC0CC2E8E18', 'MoveL_16344', cc_client)):
                                            pass
                                            control.before('CCC0AFD57FEB4E5AB638A63AAFA2C5F0', 'WayPoint_16345',
                                                           cc_client)
                                            cc_client.WayPointRel(1, 0,
                                                                  [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                                  [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                                  [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010,
                                                                  D011, "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0,
                                                                  0, 0, 0, 'CCC0AFD57FEB4E5AB638A63AAFA2C5F0')
                                            control.waitBlendingDone(cc_client)

                                            control.before('2488CA9F1ED2808B0CE7BFEFE54234B4', 'Wait_16346', cc_client)
                                            time.sleep(0.300000)
                                            control.before('78040E1CCC772B4BC9B2B9D849B72CCA', 'SetValue_16347',
                                                           cc_client)
                                            B004 = B013
                                            control.before('633714FB4343160B590FCE34DE3DD722', 'Break_16348', cc_client)
                                            break
                            elif ((control.before('BF9E580AE93951B2B80D9E08E8047D63', 'Else If_16349', cc_client)) and (
                                    (B050 == B051) and (B051 >= 22) and (B051 <= 25) and (B048 == 10))):
                                pass
                                if ((control.before('C7D51F08F28E8A2F7088BDBD6A94D47E', 'If_16350', cc_client)) and (
                                (B051 == 22))):
                                    pass
                                    if (control.before('E10323E73A0AFB943C697A6BA161D2F5', 'MoveL_16351', cc_client)):
                                        pass
                                        control.before('65CF4298F1E4838209B3447758D1A9EF', 'WayPoint_16352', cc_client)
                                        cc_client.wayPoint2([-815.014, -46.276, 749.596, 0.097, 0.048, -179.989],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-176.177, 2.821, 83.452, 0.102, 99.410, -153.671],
                                                            "TCP_10", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '65CF4298F1E4838209B3447758D1A9EF')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('16E45648971E7AA0A055F8B7F3C8ADB1', 'MoveJ_16353', cc_client)):
                                        pass
                                        control.before('02700435D6CE57263540AE82A7CA35A8', 'WayPoint_16354', cc_client)
                                        cc_client.wayPoint2([-600.036, -308.230, 885.741, 0.011, 0.015, -179.986],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-157.137, 38.370, 109.146, -51.974, 29.534, 70.568],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '02700435D6CE57263540AE82A7CA35A8')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('7375B781E65169F97D81FC2E7D9D7F55', 'MoveL_16355', cc_client)):
                                        pass
                                        control.before('766E25D1090647D612B09A326CEE7194', 'WayPoint_16356', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '766E25D1090647D612B09A326CEE7194')
                                        control.waitBlendingDone(cc_client)

                                        control.before('730A3BFA6FC03D6238DDB9A41DF88D6B', 'Wait_16357', cc_client)
                                        time.sleep(0.300000)
                                        control.before('56155EEA766212BC40A3FF65FD9ABBAD', 'SetValue_16358', cc_client)
                                        B004 = B013
                                        control.before('6F0C40531A4F0CB017463E2E1FD63C2E', 'Break_16359', cc_client)
                                        break
                                elif ((control.before('3F74869EB8BDB870E5EB188015A24840', 'Else If_16360',
                                                      cc_client)) and ((B051 == 23))):
                                    pass
                                    if (control.before('93D3EB09982A828D86E4EFA05CD131C8', 'MoveL_16361', cc_client)):
                                        pass
                                        control.before('3448E8316159F8B7F49819EF3CBF7743', 'WayPoint_16362', cc_client)
                                        cc_client.wayPoint2([-680.004, 509.998, 749.650, 0.001, 0.021, 89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [152.402, -7.213, 73.087, 0.019, 99.709, -95.084], "TCP_10",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '3448E8316159F8B7F49819EF3CBF7743')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('83F9097EF1A97A0A7DAD77434F250356', 'MoveJ_16363', cc_client)):
                                        pass
                                        control.before('EF302DBC1CFA6F4FDF7CA628EF3848CA', 'WayPoint_16364', cc_client)
                                        cc_client.wayPoint2([-910.013, 655.940, 793.485, 0.010, 0.007, 89.997],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [155.745, -7.976, 80.846, -89.462, 65.753, 111.215],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'EF302DBC1CFA6F4FDF7CA628EF3848CA')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('1251040048A9B20D1806B64C71FAB830', 'MoveL_16365', cc_client)):
                                        pass
                                        control.before('48FB9730E204B8E9E0A9F888FA83F716', 'WayPoint_16366', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '48FB9730E204B8E9E0A9F888FA83F716')
                                        control.waitBlendingDone(cc_client)

                                        control.before('A177CE53038D001ABFCAF881AEDA0989', 'Wait_16367', cc_client)
                                        time.sleep(0.300000)
                                        control.before('A41DD75F4009855152409A2230D27D74', 'SetValue_16368', cc_client)
                                        B004 = B013
                                        control.before('7D39044FD68B0277D902E500128FF46E', 'Break_16369', cc_client)
                                        break
                                elif ((control.before('39BB198EF289DC8CA84BE63386D30CDE', 'Else If_16370',
                                                      cc_client)) and ((B051 == 24))):
                                    pass
                                    if (control.before('939E8D6BCD4CF54B122002E6C71D3394', 'MoveL_16371', cc_client)):
                                        pass
                                        control.before('FDB8219315D518F90DFE0D1F3F73B591', 'WayPoint_16372', cc_client)
                                        cc_client.wayPoint2([-99.790, 511.511, 749.616, 0.005, 0.021, 89.995],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [105.389, 30.322, 104.126, 0.011, 106.216, -142.103],
                                                            "TCP_10", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'FDB8219315D518F90DFE0D1F3F73B591')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('17F115A3E8358207678BD0E4A4ECFAF4', 'MoveJ_16373', cc_client)):
                                        pass
                                        control.before('7528660DED1599997F8FCE70326A9AF2', 'WayPoint_16374', cc_client)
                                        cc_client.wayPoint2([-329.987, 655.948, 793.437, 0.012, 0.009, 89.993],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [112.610, 34.742, 115.244, -68.373, 24.436, 88.984],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '7528660DED1599997F8FCE70326A9AF2')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('34EDF9412B09BC66089AE8034CA73D90', 'MoveL_16375', cc_client)):
                                        pass
                                        control.before('D609AF412CADF9642D21F04B767212F4', 'WayPoint_16376', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'D609AF412CADF9642D21F04B767212F4')
                                        control.waitBlendingDone(cc_client)

                                        control.before('B8EDA8AAFA5BAC8F7AF5D5DE09589D07', 'Wait_16377', cc_client)
                                        time.sleep(0.300000)
                                        control.before('582CE4F6537702994D1E7E030160B10D', 'SetValue_16378', cc_client)
                                        B004 = B013
                                        control.before('2C4F4EE737E46368897C1F600202E637', 'Break_16379', cc_client)
                                        break
                                elif ((control.before('F8E5CCEC80A1E1A7CD976A243E1BD6D3', 'Else If_16380',
                                                      cc_client)) and ((B051 == 25))):
                                    pass
                                    if (control.before('47E74F57FFBA33D50D4C3E57211C4998', 'MoveL_16381', cc_client)):
                                        pass
                                        control.before('B92BE13E64DDEAE32A94DB8276112AEA', 'WayPoint_16382', cc_client)
                                        cc_client.wayPoint2([508.333, 513.552, 749.736, 0.009, 0.006, 89.997],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [35.063, 6.402, 86.781, 0.000, 99.632, -212.434], "TCP_10",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'B92BE13E64DDEAE32A94DB8276112AEA')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('230FB3FB5E79DD34DC2764914B306107', 'MoveJ_16383', cc_client)):
                                        pass
                                        control.before('37DC194A67FA28380584A1E9543AB364', 'WayPoint_16384', cc_client)
                                        cc_client.wayPoint2([250.010, 655.930, 793.469, 0.016, 0.006, 89.995],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [35.799, 14.431, 102.181, 88.371, 54.229, -64.707],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '37DC194A67FA28380584A1E9543AB364')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('35517A6D8907123C2DA796C3CEF40123', 'MoveL_16385', cc_client)):
                                        pass
                                        control.before('4B3636BBB4881464E24D3712056715FF', 'WayPoint_16386', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '4B3636BBB4881464E24D3712056715FF')
                                        control.waitBlendingDone(cc_client)

                                        control.before('7F5D58F091F8C08A7854F8498514E89F', 'Wait_16387', cc_client)
                                        time.sleep(0.300000)
                                        control.before('B9DC00FE8C8DCED3C4484BF547FC3DEC', 'SetValue_16388', cc_client)
                                        B004 = B013
                                        control.before('AC05FC8E3CCF13AE2840A23D81932F3D', 'Break_16389', cc_client)
                                        break
                            elif ((control.before('38AFC420CD5BCCCAD963B3A210C734FD', 'Else If_16390', cc_client)) and (
                                    (B050 == 0) and (B051 >= 22) and (B051 <= 25) and (B048 == 8))):
                                pass
                                if ((control.before('AC8B4A14289756871B77FBD0B6CE46B0', 'If_16391', cc_client)) and (
                                (B051 == 22))):
                                    pass
                                    if (control.before('197A6748251B2F244611E1EFA0719CEE', 'MoveL_16392', cc_client)):
                                        pass
                                        control.before('F6EE637343BAB3147CA73BECE4CD4D71', 'WayPoint_16393', cc_client)
                                        cc_client.wayPoint2([-20.832, -617.216, 540.094, 0.011, 0.002, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.897, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'F6EE637343BAB3147CA73BECE4CD4D71')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('24470AF9BB6B257A757A13A7BAEDFB10', 'MoveJ_16394', cc_client)):
                                        pass
                                        control.before('D9C0F469B00CD5EDC31E12E96EB14261', 'WayPoint_16395', cc_client)
                                        cc_client.wayPoint2([-600.036, -308.230, 885.741, 0.011, 0.015, -179.986],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-157.137, 38.370, 109.146, -51.974, 29.534, 70.568],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'D9C0F469B00CD5EDC31E12E96EB14261')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('1C3883A688DB473CCEB3C562B3FC349C', 'MoveL_16396', cc_client)):
                                        pass
                                        control.before('8C5FCDCC5ABE251702A86BA2E462F987', 'WayPoint_16397', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '8C5FCDCC5ABE251702A86BA2E462F987')
                                        control.waitBlendingDone(cc_client)

                                        control.before('B4FDAD9A13C52C9A2A026D41B65A0CAC', 'Wait_16398', cc_client)
                                        time.sleep(0.300000)
                                        control.before('EBDAD60E23059D38B272B4897C8613AF', 'SetValue_16399', cc_client)
                                        B004 = B013
                                        control.before('B4FB0BCB6B35323431A638EDA8E5D51B', 'Break_16400', cc_client)
                                        break
                                elif ((control.before('87E37DA6321C43DC5F5AB21E19E1BBC7', 'Else If_16401',
                                                      cc_client)) and ((B051 == 23))):
                                    pass
                                    if (control.before('C3242781A855992555072E32CC7132F2', 'MoveL_16402', cc_client)):
                                        pass
                                        control.before('0CC6B4F524AE132C8E517A321A5F859F', 'WayPoint_16403', cc_client)
                                        cc_client.wayPoint2([-20.832, -617.216, 540.094, 0.011, 0.002, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.897, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '0CC6B4F524AE132C8E517A321A5F859F')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('176824EC68EC73D420B34E3A20F19896', 'MoveJ_16404', cc_client)):
                                        pass
                                        control.before('FF34C495E0D37856B199F7F5DFA4571B', 'WayPoint_16405', cc_client)
                                        cc_client.wayPoint2([-329.987, 655.948, 793.437, 0.012, 0.009, 89.993],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [112.610, 34.742, 115.244, -68.373, 24.436, 88.984],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'FF34C495E0D37856B199F7F5DFA4571B')
                                        control.waitBlendingDone(cc_client)

                                        control.before('2379110635F2E0F395DF0BF4BF272D03', 'WayPoint_16406', cc_client)
                                        cc_client.wayPoint2([-910.013, 655.940, 793.485, 0.010, 0.007, 89.997],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [155.745, -7.976, 80.846, -89.462, 65.753, 111.215],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '2379110635F2E0F395DF0BF4BF272D03')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('197BF824AFDCA7503F7A64522EDA589B', 'MoveL_16407', cc_client)):
                                        pass
                                        control.before('11649616ACD4C02760002458B4A31973', 'WayPoint_16408', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '11649616ACD4C02760002458B4A31973')
                                        control.waitBlendingDone(cc_client)

                                        control.before('76CEC0B4B498F2D0C75653390B6BD8B7', 'Wait_16409', cc_client)
                                        time.sleep(0.300000)
                                        control.before('3A14E9D38717F939D0FD130F969537D5', 'SetValue_16410', cc_client)
                                        B004 = B013
                                        control.before('A59A7B10856F2D2ACA4617CF2F6E0322', 'Break_16411', cc_client)
                                        break
                                elif ((control.before('25159F60560D5FC9924A51CAA917A50C', 'Else If_16412',
                                                      cc_client)) and ((B051 == 24))):
                                    pass
                                    if (control.before('46D985EED2E8FB8045ABA9B39C319FEA', 'MoveL_16413', cc_client)):
                                        pass
                                        control.before('BED1F14358B7491AB7EE149ACD6F83F9', 'WayPoint_16414', cc_client)
                                        cc_client.wayPoint2([-20.832, -617.216, 540.094, 0.011, 0.002, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.897, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'BED1F14358B7491AB7EE149ACD6F83F9')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('59A27E2445EBCA6B09646C25B6D65968', 'MoveJ_16415', cc_client)):
                                        pass
                                        control.before('E30C5099BB2E9EFDFF4018BBEB7CCA4A', 'WayPoint_16416', cc_client)
                                        cc_client.wayPoint2([-329.987, 655.948, 793.437, 0.012, 0.009, 89.993],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [112.610, 34.742, 115.244, -68.373, 24.436, 88.984],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'E30C5099BB2E9EFDFF4018BBEB7CCA4A')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('2AE1CB824676E9AAB0FCC15893E08E3E', 'MoveL_16417', cc_client)):
                                        pass
                                        control.before('C24EE21828CE3B77EE377ED2CB8FE864', 'WayPoint_16418', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'C24EE21828CE3B77EE377ED2CB8FE864')
                                        control.waitBlendingDone(cc_client)

                                        control.before('33ADE5CDCFA65609F68C0B13B1105069', 'Wait_16419', cc_client)
                                        time.sleep(0.300000)
                                        control.before('B2F40C06DF0BB57B847C418F3500DD0C', 'SetValue_16420', cc_client)
                                        B004 = B013
                                        control.before('C7D7E2BFB883FE3ED63DA1FFA3D2461C', 'Break_16421', cc_client)
                                        break
                                elif ((control.before('00980947517CF156713C46EEB8D26F57', 'Else If_16422',
                                                      cc_client)) and ((B051 == 25))):
                                    pass
                                    if (control.before('BA3B92DA6B065BD9085F76BA7193543D', 'MoveL_16423', cc_client)):
                                        pass
                                        control.before('B6D5EF0A61C913FB0FCE8C486910FE8C', 'WayPoint_16424', cc_client)
                                        cc_client.wayPoint2([-20.832, -617.216, 540.094, 0.011, 0.002, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.897, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'B6D5EF0A61C913FB0FCE8C486910FE8C')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('8C9671F7C7D491625675E2148067D7B9', 'MoveJ_16425', cc_client)):
                                        pass
                                        control.before('DB78C3A5C2BC65B5F96E3624A2743E18', 'WayPoint_16426', cc_client)
                                        cc_client.wayPoint2([495.946, 607.164, 539.885, 0.004, 0.008, 90.000],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [45.569, -2.233, 78.525, -0.003, 99.250, -21.931], "TCP_02",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'DB78C3A5C2BC65B5F96E3624A2743E18')
                                        control.waitBlendingDone(cc_client)

                                        control.before('A138FEE3B12E25022363B882D1B86775', 'WayPoint_16427', cc_client)
                                        cc_client.wayPoint2([250.010, 655.930, 793.469, 0.016, 0.006, 89.995],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [35.799, 14.431, 102.181, 88.371, 54.229, -64.707],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'A138FEE3B12E25022363B882D1B86775')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('767A6110007E2E4EC97477C50E21106C', 'MoveL_16428', cc_client)):
                                        pass
                                        control.before('EF0F963F3107BAEEBFCF69643F60C7F7', 'WayPoint_16429', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'EF0F963F3107BAEEBFCF69643F60C7F7')
                                        control.waitBlendingDone(cc_client)

                                        control.before('6E86095BEC8AF2DC6403300AEF27D31B', 'Wait_16430', cc_client)
                                        time.sleep(0.300000)
                                        control.before('3940165CA304435E75FA7F1A99143BCA', 'SetValue_16431', cc_client)
                                        B004 = B013
                                        control.before('212B7C97CEE7F7349BB3C4FFB90D82DD', 'Break_16432', cc_client)
                                        break
                            elif ((control.before('1C17705B49140B68F0A2AFCECF324E26', 'Else If_16433', cc_client)) and (
                                    (B050 == 21) and (B051 >= 22) and (B051 <= 25) and (B048 == 8) and (B052 == 0))):
                                pass
                                if ((control.before('3377A00BD515FFD0295D1D437DD0E93E', 'If_16434', cc_client)) and (
                                (B051 == 22))):
                                    pass
                                    if (control.before('95B81717B91FFF1C8BBD3EBDAD20F248', 'MoveL_16435', cc_client)):
                                        pass
                                        control.before('DF6C608B7FBEA1CC0F8A9C14C454B8E8', 'WayPoint_16436', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'DF6C608B7FBEA1CC0F8A9C14C454B8E8')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('93421DF72E20F81DB5AD8ADBF02A812C', 'MoveJ_16437', cc_client)):
                                        pass
                                        control.before('E414DF1970E6A4AD68345B3D7980F40D', 'WayPoint_16438', cc_client)
                                        cc_client.wayPoint2([-600.036, -308.230, 885.741, 0.011, 0.015, -179.986],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-157.137, 38.370, 109.146, -51.974, 29.534, 70.568],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'E414DF1970E6A4AD68345B3D7980F40D')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('B59E55FA8A224196C2C1C2DF889F6A56', 'MoveL_16439', cc_client)):
                                        pass
                                        control.before('AA0E18FFEE155C784152FE6C8624FE0A', 'WayPoint_16440', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'AA0E18FFEE155C784152FE6C8624FE0A')
                                        control.waitBlendingDone(cc_client)

                                        control.before('AA8EF3293A3896564CCB9F00C2D19514', 'Wait_16441', cc_client)
                                        time.sleep(0.300000)
                                        control.before('D7EDCAC9AA5ADBE876187DEF31344AFA', 'SetValue_16442', cc_client)
                                        B004 = B013
                                        control.before('59F7575C3805C1F3C7A5DF54AE44AF82', 'Break_16443', cc_client)
                                        break
                                elif ((control.before('F336FF1DCB642E2E60808D8421202EAF', 'Else If_16444',
                                                      cc_client)) and ((B051 == 23))):
                                    pass
                                    if (control.before('B8E13341641CFBB443C8F9D77C868590', 'MoveL_16445', cc_client)):
                                        pass
                                        control.before('E17C56350EC91BD6869FC8FAAAB3B96A', 'WayPoint_16446', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'E17C56350EC91BD6869FC8FAAAB3B96A')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('1DA3A1E89F8F5DBAC5262B116A5D5958', 'MoveJ_16447', cc_client)):
                                        pass
                                        control.before('9873CCB6F70152F0539B30D5264B2A66', 'WayPoint_16448', cc_client)
                                        cc_client.wayPoint2([-329.987, 655.948, 793.437, 0.012, 0.009, 89.993],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [112.610, 34.742, 115.244, -68.373, 24.436, 88.984],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '9873CCB6F70152F0539B30D5264B2A66')
                                        control.waitBlendingDone(cc_client)

                                        control.before('9543F2C33E99897FDCF2757B90990C5B', 'WayPoint_16449', cc_client)
                                        cc_client.wayPoint2([-910.013, 655.940, 793.485, 0.010, 0.007, 89.997],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [155.745, -7.976, 80.846, -89.462, 65.753, 111.215],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '9543F2C33E99897FDCF2757B90990C5B')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('D6AF310988163C477895938D3E1231F0', 'MoveL_16450', cc_client)):
                                        pass
                                        control.before('C0D3E98BE3D33320230DEE9038C8AB6A', 'WayPoint_16451', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'C0D3E98BE3D33320230DEE9038C8AB6A')
                                        control.waitBlendingDone(cc_client)

                                        control.before('77F59436CAB6B890D45F9432AEE65FF0', 'Wait_16452', cc_client)
                                        time.sleep(0.300000)
                                        control.before('C0E2CA75560123F1CC83DDC59435FEEB', 'SetValue_16453', cc_client)
                                        B004 = B013
                                        control.before('47D057231EFB0A4E8E292B43BE5E5313', 'Break_16454', cc_client)
                                        break
                                elif ((control.before('904E5D74FD604C52D0E5D733BEF5DA6C', 'Else If_16455',
                                                      cc_client)) and ((B051 == 24))):
                                    pass
                                    if (control.before('D5F7BB7AA98ED10807F6C9156513D702', 'MoveL_16456', cc_client)):
                                        pass
                                        control.before('713301D557362EAADC0E7E6A01F9E5BE', 'WayPoint_16457', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '713301D557362EAADC0E7E6A01F9E5BE')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('437843C6A8D2933CCC4E51DEDC79B52A', 'MoveJ_16458', cc_client)):
                                        pass
                                        control.before('2D3718C771523AEE0902E8F0F10133BA', 'WayPoint_16459', cc_client)
                                        cc_client.wayPoint2([-329.987, 655.948, 793.437, 0.012, 0.009, 89.993],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [112.610, 34.742, 115.244, -68.373, 24.436, 88.984],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '2D3718C771523AEE0902E8F0F10133BA')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('DBD63B1AB405E8C9D94B31EE8B0FDE86', 'MoveL_16460', cc_client)):
                                        pass
                                        control.before('9DB5E2832D0BAF05997716F206E3D650', 'WayPoint_16461', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '9DB5E2832D0BAF05997716F206E3D650')
                                        control.waitBlendingDone(cc_client)

                                        control.before('66365C1C51591673AC44FAF148999ABE', 'Wait_16462', cc_client)
                                        time.sleep(0.300000)
                                        control.before('6335E61D8F42C4AE5FF1CB68E776E9D1', 'SetValue_16463', cc_client)
                                        B004 = B013
                                        control.before('7E393ABCFECAC599F0E8A18D33D997F3', 'Break_16464', cc_client)
                                        break
                                elif ((control.before('9A8CE051F2D55A68550841C62BC530CD', 'Else If_16465',
                                                      cc_client)) and ((B051 == 25))):
                                    pass
                                    if (control.before('E52017EBC456761DCA5F4ED5BF425C14', 'MoveL_16466', cc_client)):
                                        pass
                                        control.before('ACCDCC50EE73B732F44C433E9C8EC94B', 'WayPoint_16467', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'ACCDCC50EE73B732F44C433E9C8EC94B')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('4DA27F0340B312AA0441112763F526D2', 'MoveJ_16468', cc_client)):
                                        pass
                                        control.before('00C648522F62AA7A482EDDAE61D52C4A', 'WayPoint_16469', cc_client)
                                        cc_client.wayPoint2([495.946, 607.164, 539.885, 0.004, 0.008, 90.000],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [45.569, -2.233, 78.525, -0.003, 99.250, -21.931], "TCP_02",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '00C648522F62AA7A482EDDAE61D52C4A')
                                        control.waitBlendingDone(cc_client)

                                        control.before('82E0595BB469FC304F7AA82CD8162CF1', 'WayPoint_16470', cc_client)
                                        cc_client.wayPoint2([250.010, 655.930, 793.469, 0.016, 0.006, 89.995],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [35.799, 14.431, 102.181, 88.371, 54.229, -64.707],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '82E0595BB469FC304F7AA82CD8162CF1')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('A57482C99CCA4C00C4D472E0FF539C54', 'MoveL_16471', cc_client)):
                                        pass
                                        control.before('D5D2DE6EBFE46778D39A90A8286F3111', 'WayPoint_16472', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'D5D2DE6EBFE46778D39A90A8286F3111')
                                        control.waitBlendingDone(cc_client)

                                        control.before('BF0B27B921563E42A5AA7EA5CE1E4B93', 'Wait_16473', cc_client)
                                        time.sleep(0.300000)
                                        control.before('CB0ACE83CD95A2AED646BE224D45B21C', 'SetValue_16474', cc_client)
                                        B004 = B013
                                        control.before('C9589313EF3BE1C060F7F6C15ECE05E6', 'Break_16475', cc_client)
                                        break
                            elif ((control.before('834E7141B45933F8540A6E061EC00D74', 'Else If_16476', cc_client)) and (
                                    (B050 == 21) and (B051 >= 22) and (B051 <= 28) and (B048 == 8) and (B052 == 3))):
                                pass
                                if ((control.before('B5F756557C7FD8C72197477486185A33', 'If_16477', cc_client)) and (
                                (B051 == 22))):
                                    pass
                                    if (control.before('C9D6B7C4956C3BAAC72DE8BB306AEF93', 'MoveL_16478', cc_client)):
                                        pass
                                        control.before('192A8C7EF3721BFCCDDC9A6E6CD017F9', 'WayPoint_16479', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 200, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '192A8C7EF3721BFCCDDC9A6E6CD017F9')
                                        control.before('A3E9052DA314985E8AA489841292ACE1', 'WayPoint_16480', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'A3E9052DA314985E8AA489841292ACE1')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('F8FF4C9B86AE7515C5C489BC3AB750CD', 'MoveJ_16481', cc_client)):
                                        pass
                                        control.before('A94D89F0E18CC4C8A2AE32775A3879BF', 'WayPoint_16482', cc_client)
                                        cc_client.wayPoint2([-600.036, -308.230, 885.741, 0.011, 0.015, -179.986],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-157.137, 38.370, 109.146, -51.974, 29.534, 70.568],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'A94D89F0E18CC4C8A2AE32775A3879BF')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('BF0563AD28F28EB012505852B092751F', 'MoveL_16483', cc_client)):
                                        pass
                                        control.before('6F8B04036019E7C3AF3504F178F93460', 'WayPoint_16484', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '6F8B04036019E7C3AF3504F178F93460')
                                        control.waitBlendingDone(cc_client)

                                        control.before('49CFA7FBE138F297C97E59B1CB01D1DB', 'Wait_16485', cc_client)
                                        time.sleep(0.300000)
                                        control.before('1C6790C4152B1C355C2C45D66143BF4E', 'SetValue_16486', cc_client)
                                        B004 = B013
                                        control.before('EE9BCB6D999D41762F17F8D4C99D6AD2', 'Break_16487', cc_client)
                                        break
                                elif ((control.before('58D669DFB4C189AC68724A4F43E2193E', 'Else If_16488',
                                                      cc_client)) and ((B051 == 23))):
                                    pass
                                    if (control.before('641E891AD80B87DD95F682CA02ECED8A', 'MoveL_16489', cc_client)):
                                        pass
                                        control.before('07C41380CF7536FE6AA24235F883BBC8', 'WayPoint_16490', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 200, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '07C41380CF7536FE6AA24235F883BBC8')
                                        control.before('CCCD53DD376BD822EAFD25E363FC01D1', 'WayPoint_16491', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'CCCD53DD376BD822EAFD25E363FC01D1')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('3C113208293D74A0809ABD704507D5C9', 'MoveJ_16492', cc_client)):
                                        pass
                                        control.before('7CE42D68790A1C77B1AA28493E8F34B2', 'WayPoint_16493', cc_client)
                                        cc_client.wayPoint2([-329.987, 655.948, 793.437, 0.012, 0.009, 89.993],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [112.610, 34.742, 115.244, -68.373, 24.436, 88.984],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '7CE42D68790A1C77B1AA28493E8F34B2')
                                        control.waitBlendingDone(cc_client)

                                        control.before('7BD17475EA371E4DCF35B8604FBE0483', 'WayPoint_16494', cc_client)
                                        cc_client.wayPoint2([-910.013, 655.940, 793.485, 0.010, 0.007, 89.997],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [155.745, -7.976, 80.846, -89.462, 65.753, 111.215],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '7BD17475EA371E4DCF35B8604FBE0483')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('8A3DE73CBD18C492467E704C3B51FC23', 'MoveL_16495', cc_client)):
                                        pass
                                        control.before('7E10A8164BC82E6F34C8A3CC7573972C', 'WayPoint_16496', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '7E10A8164BC82E6F34C8A3CC7573972C')
                                        control.waitBlendingDone(cc_client)

                                        control.before('1E13840585FA19D58A4B50303381FF6A', 'Wait_16497', cc_client)
                                        time.sleep(0.300000)
                                        control.before('0B3B78543A0857547A4584E3664A7779', 'SetValue_16498', cc_client)
                                        B004 = B013
                                        control.before('41191CB13C5D41B53CBD136FD7A6053C', 'Break_16499', cc_client)
                                        break
                                elif ((control.before('B8ED64F7A1319DF3C82E267DB4587329', 'Else If_16500',
                                                      cc_client)) and ((B051 == 24))):
                                    pass
                                    if (control.before('A6BE0A4624768E23DF5519A85DBD7393', 'MoveL_16501', cc_client)):
                                        pass
                                        control.before('DD7707B006ABBB09D60C277AC20A9B25', 'WayPoint_16502', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 200, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'DD7707B006ABBB09D60C277AC20A9B25')
                                        control.before('B1B0B2727400377F8B4A2609A66B32BF', 'WayPoint_16503', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'B1B0B2727400377F8B4A2609A66B32BF')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('A677C873CEAEA701CF64B36390D09E08', 'MoveJ_16504', cc_client)):
                                        pass
                                        control.before('A4889D5614148D32F8F6D942E9573AE5', 'WayPoint_16505', cc_client)
                                        cc_client.wayPoint2([-329.987, 655.948, 793.437, 0.012, 0.009, 89.993],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [112.610, 34.742, 115.244, -68.373, 24.436, 88.984],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'A4889D5614148D32F8F6D942E9573AE5')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('A563E4C3768C9CE47E0F7AAF04E3CBCD', 'MoveL_16506', cc_client)):
                                        pass
                                        control.before('2E5ABDB74B59AF7656820D96A91199A6', 'WayPoint_16507', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '2E5ABDB74B59AF7656820D96A91199A6')
                                        control.waitBlendingDone(cc_client)

                                        control.before('BB8A9F112EA2734A3E46BF5EC3E83BF9', 'Wait_16508', cc_client)
                                        time.sleep(0.300000)
                                        control.before('C9A0E66F33165EF4204CB8971506BFD9', 'SetValue_16509', cc_client)
                                        B004 = B013
                                        control.before('CA52689032EA91007A48A3FDB5D42168', 'Break_16510', cc_client)
                                        break
                                elif ((control.before('E6CE3EE2A807F2F5B0D89DA1A8480178', 'Else If_16511',
                                                      cc_client)) and ((B051 == 25))):
                                    pass
                                    if (control.before('0BFC788DA4E25CBC7561C81A23E71A45', 'MoveL_16512', cc_client)):
                                        pass
                                        control.before('3BFA4409C9413DA7176D22EFBBB88A07', 'WayPoint_16513', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 200, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '3BFA4409C9413DA7176D22EFBBB88A07')
                                        control.before('D16E70799C2C281B28C42EA36BD4C32E', 'WayPoint_16514', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'D16E70799C2C281B28C42EA36BD4C32E')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('4D8195283054AAD10DDB5A19C5CB7EB3', 'MoveJ_16515', cc_client)):
                                        pass
                                        control.before('EB5E41F8947FA55BAEB2FAF38DF8C313', 'WayPoint_16516', cc_client)
                                        cc_client.wayPoint2([495.946, 607.164, 539.885, 0.004, 0.008, 90.000],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [45.569, -2.233, 78.525, -0.003, 99.250, -21.931], "TCP_02",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'EB5E41F8947FA55BAEB2FAF38DF8C313')
                                        control.waitBlendingDone(cc_client)

                                        control.before('FB6D96B78BC91A6F645EB920FE04BFC4', 'WayPoint_16517', cc_client)
                                        cc_client.wayPoint2([250.010, 655.930, 793.469, 0.016, 0.006, 89.995],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [35.799, 14.431, 102.181, 88.371, 54.229, -64.707],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'FB6D96B78BC91A6F645EB920FE04BFC4')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('6153A27916A2182CBA843B84C8F35D86', 'MoveL_16518', cc_client)):
                                        pass
                                        control.before('3BF7C3166453D795695D61DA923A0571', 'WayPoint_16519', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_02", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '3BF7C3166453D795695D61DA923A0571')
                                        control.waitBlendingDone(cc_client)

                                        control.before('A853B848A1661681CB90627F1DA5FDAF', 'Wait_16520', cc_client)
                                        time.sleep(0.300000)
                                        control.before('8D18F507E423FEA6000B308F3846C93D', 'SetValue_16521', cc_client)
                                        B004 = B013
                                        control.before('87B79B2BA5DE4530557D4ED95C51084B', 'Break_16522', cc_client)
                                        break
                        elif ((control.before('C5E7A85A930A6B144802A0216DA3FF6C', 'Else If_16523', cc_client)) and (
                                B005 == 1 and B049 == 8)):
                            pass
                            if ((control.before('14E150E7DAD6B4151117F63558E01DFA', 'If_16524', cc_client)) and (
                                    (B050 == B051) and (B051 >= 21) and (B051 <= 28) and (B048 == 8) and (
                                    B052 == B053))):
                                pass
                                if (control.before('486642D6B5C296632F2D1633E236D7D1', 'MoveL_16525', cc_client)):
                                    pass
                                    control.before('7C9C5BB6309FF89489C3DE10017F89F0', 'WayPoint_16526', cc_client)
                                    cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                          [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                          [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                          "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                          '7C9C5BB6309FF89489C3DE10017F89F0')
                                    control.waitBlendingDone(cc_client)

                                    control.before('3E8BE53BEDD4373ED93C4B80D030E7D8', 'Wait_16527', cc_client)
                                    time.sleep(0.100000)
                                    control.before('8BE9D4BA6DE68F585BFC617D52B80F70', 'SetValue_16528', cc_client)
                                    B004 = B013
                                    control.before('9F20394C4BDE462FB78FB789687B4732', 'Break_16529', cc_client)
                                    break
                            elif ((control.before('CFBB685DE57B9E6B8E61901EEA53905B', 'Else If_16530', cc_client)) and (
                                    (B050 == B051) and (B051 >= 21) and (B051 <= 28) and (B048 == 8) and (
                                    B052 == 0) and (B052 != B053))):
                                pass
                                if ((control.before('5ED7D81B70128DC8D9871DCEC4763D0E', 'If_16531', cc_client)) and (
                                        (B051 == 21) and (B053 == 3))):
                                    pass
                                    control.before('6FBB2E1B56841B07782D1609D463FF9C', 'SetValue_16532', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('D19DB9F91C087856EDEBE8A3E6A9FC8A', 'MoveL_16533', cc_client)):
                                        pass
                                        control.before('0B45664E7D197134F230E8F0F45AB2BF', 'WayPoint_16534', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 20.000, 0, 0, 0, 0,
                                                              '0B45664E7D197134F230E8F0F45AB2BF')
                                        control.before('898A03716B9093C711763458D01C7B7C', 'WayPoint_16535', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '898A03716B9093C711763458D01C7B7C')
                                        control.before('F49166B023936AAD87BBD4468E5D58F0', 'WayPoint_16536', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'F49166B023936AAD87BBD4468E5D58F0')
                                        control.waitBlendingDone(cc_client)

                                        control.before('4633863EFE618F6211503E37E60D43E4', 'Wait_16537', cc_client)
                                        time.sleep(0.100000)
                                        control.before('45994A74B3E498A7868A6D6603BDBE8B', 'SetValue_16538', cc_client)
                                        B004 = B013
                                        control.before('6759AABDD65B061EF7BB3204E177ECBA', 'Break_16539', cc_client)
                                        break
                                elif ((control.before('1A04087DCECC210DCCB4ACF488B07F1C', 'Else If_16540',
                                                      cc_client)) and ((B051 == 22) and (B053 == 1 or B053 == 2))):
                                    pass
                                    control.before('D7DCBB139EE65D6FA0FF295C71D8DB64', 'SetValue_16541', cc_client)
                                    Offset_X_07 = -780
                                    if (control.before('FAD66F72D4C976C7D2031059C2999770', 'MoveL_16542', cc_client)):
                                        pass
                                        control.before('B130F4056ADDFAA26C87CDAF68DE840D', 'WayPoint_16543', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_07, Offset_Y_07, Offset_Z_07,
                                                              Offset_Rx_07, Offset_Ry_07, Offset_Rz_07, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'B130F4056ADDFAA26C87CDAF68DE840D')
                                        control.before('45A3FEB4608CAFC7CEDE3CE4460FC4A5', 'WayPoint_16544', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '45A3FEB4608CAFC7CEDE3CE4460FC4A5')
                                        control.before('7C8FC1A3D97C41889F921BD1CEEE7704', 'WayPoint_16545', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '7C8FC1A3D97C41889F921BD1CEEE7704')
                                        control.waitBlendingDone(cc_client)

                                        control.before('DD5CADE76B31E149324CFAD97F99AE0C', 'Wait_16546', cc_client)
                                        time.sleep(0.100000)
                                        control.before('8CFC943BFC0B2AFD0C5944CD559A8FD5', 'SetValue_16547', cc_client)
                                        B004 = B013
                                        control.before('5789611189AEAADECB1478B26AA2217C', 'Break_16548', cc_client)
                                        break
                                elif ((control.before('3CFDE3D18AEE59BA661526230B1A9E3B', 'Else If_16549',
                                                      cc_client)) and ((B051 == 22) and (B053 == 3))):
                                    pass
                                    if (control.before('F6B33F1F688F6D28275FB65D0C39D92E', 'MoveL_16550', cc_client)):
                                        pass
                                        control.before('8DF753D7F179EE1BC22812F63F1CCCDB', 'WayPoint_16551', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_07, Offset_Y_07, Offset_Z_07,
                                                              Offset_Rx_07, Offset_Ry_07, Offset_Rz_07, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '8DF753D7F179EE1BC22812F63F1CCCDB')
                                        control.before('C1A36A12BC1316D8DB236FBED2005FAF', 'WayPoint_16552', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'C1A36A12BC1316D8DB236FBED2005FAF')
                                        control.before('7CF74B894631BEFC8AEE35612EFC8B7F', 'WayPoint_16553', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '7CF74B894631BEFC8AEE35612EFC8B7F')
                                        control.waitBlendingDone(cc_client)

                                        control.before('821B3BDE581366BB9F3971557ACA3DEE', 'Wait_16554', cc_client)
                                        time.sleep(0.100000)
                                        control.before('8DFE6C6B83B73051A0725353F5BA5A65', 'SetValue_16555', cc_client)
                                        B004 = B013
                                        control.before('E32746000C87AF0C5A095C9F6D4AE81C', 'Break_16556', cc_client)
                                        break
                                elif ((control.before('11F9B48772B62157098D2520311F3B5E', 'Else If_16557',
                                                      cc_client)) and ((B051 == 23) and (B053 == 3))):
                                    pass
                                    if (control.before('CD01A1F2FB698B24BBAD59A6EB3D1789', 'MoveL_16558', cc_client)):
                                        pass
                                        control.before('E18C4C4636644BAB2082A740CAD51E73', 'WayPoint_16559', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'E18C4C4636644BAB2082A740CAD51E73')
                                        control.before('796E59F07C16792211594064BAE9F4D3', 'WayPoint_16560', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '796E59F07C16792211594064BAE9F4D3')
                                        control.waitBlendingDone(cc_client)

                                        control.before('00D5E8667B0170050C7C1C3DE1790020', 'Wait_16561', cc_client)
                                        time.sleep(0.100000)
                                        control.before('15699CFD39196F7CD797EAC663E051C0', 'SetValue_16562', cc_client)
                                        B004 = B013
                                        control.before('A8F7045A4BAF919CCBA1148EB63A9503', 'Break_16563', cc_client)
                                        break
                                elif ((control.before('911401DE6869900E48013D712C71CC5D', 'Else If_16564',
                                                      cc_client)) and ((B051 == 24) and (B053 == 3))):
                                    pass
                                    if (control.before('65701847625C43A88D79605F35723172', 'MoveL_16565', cc_client)):
                                        pass
                                        control.before('1075B19A1AAF6863C64A44188EAD825D', 'WayPoint_16566', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '1075B19A1AAF6863C64A44188EAD825D')
                                        control.before('499BD28260C7C9F35BBCD424BDAEB4B9', 'WayPoint_16567', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '499BD28260C7C9F35BBCD424BDAEB4B9')
                                        control.waitBlendingDone(cc_client)

                                        control.before('6BF7C2D6C5156DB631D2A7693F0B3138', 'Wait_16568', cc_client)
                                        time.sleep(0.100000)
                                        control.before('A19042A3984AC4E698A9B6144CBC2ACD', 'SetValue_16569', cc_client)
                                        B004 = B013
                                        control.before('E16864D39E5CB216A5E2A872948CF485', 'Break_16570', cc_client)
                                        break
                                elif ((control.before('657787BF7213BC12CFF027AAEBF6F4FB', 'Else If_16571',
                                                      cc_client)) and ((B051 == 25) and (B053 == 3))):
                                    pass
                                    if (control.before('24CF71454B5689ED28B21F4640FAFAB2', 'MoveL_16572', cc_client)):
                                        pass
                                        control.before('10451859075E4409D9664AB194B81AF1', 'WayPoint_16573', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '10451859075E4409D9664AB194B81AF1')
                                        control.before('5AA18E3CA3C3B534CB62D5E00A9C773A', 'WayPoint_16574', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '5AA18E3CA3C3B534CB62D5E00A9C773A')
                                        control.waitBlendingDone(cc_client)

                                        control.before('CBCB601B48BF82CE512CE6DC4F4744C4', 'Wait_16575', cc_client)
                                        time.sleep(0.100000)
                                        control.before('EF1313E97486CC41E47C96AA07758929', 'SetValue_16576', cc_client)
                                        B004 = B013
                                        control.before('EF53DCB9BAD7111520F1113F375E725A', 'Break_16577', cc_client)
                                        break
                                elif ((control.before('0D1B686160A4C161F32B62ABBD3AFAEB', 'Else If_16578',
                                                      cc_client)) and ((B051 == 26) and (B053 == 3))):
                                    pass
                                    control.before('AD6CF25CBF3555EFD47EC9CB05E38D63', 'SetValue_16579', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('61AAC58E775F8081A872371FE17D03F6', 'MoveL_16580', cc_client)):
                                        pass
                                        control.before('4C1D517220C9E3BF969C3FC1F6FF6FD3', 'WayPoint_16581', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '4C1D517220C9E3BF969C3FC1F6FF6FD3')
                                        control.before('19C3B40E08BD39FF1048274F18E85243', 'WayPoint_16582', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '19C3B40E08BD39FF1048274F18E85243')
                                        control.before('0A20BC26AEFA97CF33D6B999D86BE305', 'WayPoint_16583', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '0A20BC26AEFA97CF33D6B999D86BE305')
                                        control.waitBlendingDone(cc_client)

                                        control.before('1D835E715A1E19B5A00D14D21BB2D207', 'Wait_16584', cc_client)
                                        time.sleep(0.100000)
                                        control.before('E73645E628D931A58B2A9F8C18ACC3C5', 'SetValue_16585', cc_client)
                                        B004 = B013
                                        control.before('62B08FBCA7876AD49ECDC7B219B68BE5', 'Break_16586', cc_client)
                                        break
                                elif ((control.before('3CBC0A4C6796F9BA5FAF12806296A576', 'Else If_16587',
                                                      cc_client)) and ((B051 == 27) and (B053 == 3))):
                                    pass
                                    control.before('FD8EBEDC299F026CC01D11C6AAC61019', 'SetValue_16588', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('4A82754396F3FEF71E56BA6F6BF15495', 'MoveL_16589', cc_client)):
                                        pass
                                        control.before('278334AB4B7743333548E98A5B9E2608', 'WayPoint_16590', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '278334AB4B7743333548E98A5B9E2608')
                                        control.before('A8E73AEE4E005725422281C773F52334', 'WayPoint_16591', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'A8E73AEE4E005725422281C773F52334')
                                        control.before('799558787AFE147D3A86259FAD910023', 'WayPoint_16592', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '799558787AFE147D3A86259FAD910023')
                                        control.waitBlendingDone(cc_client)

                                        control.before('C38AC22653416830166B1649C509511D', 'Wait_16593', cc_client)
                                        time.sleep(0.100000)
                                        control.before('7C814405057BC2A7939D3AB32520AE5B', 'SetValue_16594', cc_client)
                                        B004 = B013
                                        control.before('EA03E64513504038DBB8B58F8A35ABFB', 'Break_16595', cc_client)
                                        break
                                elif ((control.before('437F8FCB5326829248DA14968FF0D57B', 'Else If_16596',
                                                      cc_client)) and ((B051 == 28) and (B053 == 3))):
                                    pass
                                    control.before('EC471BD2A7DBA4651FFA12D107313BF9', 'SetValue_16597', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('06F16C8E61AAD1D3070D284487571914', 'MoveL_16598', cc_client)):
                                        pass
                                        control.before('92A76B3469B664A6EC485E9D08E3FBBB', 'WayPoint_16599', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '92A76B3469B664A6EC485E9D08E3FBBB')
                                        control.before('404018B3E9EE21FD050F7F48CE7B7C55', 'WayPoint_16600', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '404018B3E9EE21FD050F7F48CE7B7C55')
                                        control.before('DD1D6A6A15F49199D078A7F147A05BCD', 'WayPoint_16601', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'DD1D6A6A15F49199D078A7F147A05BCD')
                                        control.waitBlendingDone(cc_client)

                                        control.before('EC244F5ED72003F43B9B02CC7852500B', 'Wait_16602', cc_client)
                                        time.sleep(0.100000)
                                        control.before('86DE0A574DE808CE7FA8B56805E081CC', 'SetValue_16603', cc_client)
                                        B004 = B013
                                        control.before('875F6BBB9C5E33F9057721B2C16E7A95', 'Break_16604', cc_client)
                                        break
                            elif ((control.before('34058ECCFEAA00D05CB13DA1E5209820', 'Else If_16605', cc_client)) and (
                                    (B050 == B051) and (B051 >= 22) and (B051 <= 25) and (B048 == 2))):
                                pass
                                if ((control.before('6A02B5052C4F71B4247B087215EDD5FF', 'If_16606', cc_client)) and (
                                        (B051 == 22) and (B053 == 1 or B053 == 2))):
                                    pass
                                    control.before('8218A98DAA1E3C800605FA1470F11EF1', 'SetValue_17119', cc_client)
                                    Offset_X_07 = -780
                                    if (control.before('3A76C228B2BBFC78D1033E94B53A1CD6', 'MoveJ_16608', cc_client)):
                                        pass
                                        control.before('AC732010AB414F25D71AE0D75FE2D605', 'WayPoint_16609', cc_client)
                                        cc_client.wayPoint2([-600.036, -308.230, 885.741, 0.011, 0.015, -179.986],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-157.137, 38.370, 109.146, -51.974, 29.534, 70.568],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'AC732010AB414F25D71AE0D75FE2D605')
                                        control.waitBlendingDone(cc_client)

                                        control.before('900303A070611D635185538FC642B764', 'WayPoint_16610', cc_client)
                                        cc_client.wayPoint2([-549.970, -254.832, 539.909, 0.104, 0.051, -179.966],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-151.125, 16.364, 95.131, 0.118, 101.228, 51.364],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '900303A070611D635185538FC642B764')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('62969C02D62157C2CFEBC54F7F4BCBBC', 'MoveL_16611', cc_client)):
                                        pass
                                        control.before('BF18247E9E071B7A625D5B693EAC72FC', 'WayPoint_17120', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_07, Offset_Y_07, Offset_Z_07,
                                                              Offset_Rx_07, Offset_Ry_07, Offset_Rz_07, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'BF18247E9E071B7A625D5B693EAC72FC')
                                        control.before('1DD4380DDB3ED967041759F533269605', 'WayPoint_16613', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '1DD4380DDB3ED967041759F533269605')
                                        control.before('1798E40CCA3698E23143E00D42647362', 'WayPoint_16614', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '1798E40CCA3698E23143E00D42647362')
                                        control.waitBlendingDone(cc_client)

                                        control.before('BF40EE0CC21925CAFAC736C00E632AF0', 'Wait_16615', cc_client)
                                        time.sleep(0.100000)
                                        control.before('CF9AF4572B78C37F6190DAA3CDD57DC9', 'SetValue_16616', cc_client)
                                        B004 = B013
                                        control.before('B46A26AAE3E647270CBA7A954F0AE6A1', 'Break_16617', cc_client)
                                        break
                                elif ((control.before('2CC256E670E1DDC01B7D2D4642F5BF2B', 'Else If_16618',
                                                      cc_client)) and ((B051 == 22) and (B053 == 3))):
                                    pass
                                    if (control.before('DD20AEFAC93F5ED365489794BCFD1D6E', 'MoveJ_16619', cc_client)):
                                        pass
                                        control.before('1E455495FA9CBF6831E360B114DC6FE3', 'WayPoint_16620', cc_client)
                                        cc_client.wayPoint2([-600.036, -308.230, 885.741, 0.011, 0.015, -179.986],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-157.137, 38.370, 109.146, -51.974, 29.534, 70.568],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '1E455495FA9CBF6831E360B114DC6FE3')
                                        control.waitBlendingDone(cc_client)

                                        control.before('E2BE39C8B4A0AC93805283483837EBAA', 'WayPoint_16621', cc_client)
                                        cc_client.wayPoint2([-549.970, -254.832, 539.909, 0.104, 0.051, -179.966],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-151.125, 16.364, 95.131, 0.118, 101.228, 51.364],
                                                            "TCP_02", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'E2BE39C8B4A0AC93805283483837EBAA')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('03800764D5695135636080B479FC6BF9', 'MoveL_16622', cc_client)):
                                        pass
                                        control.before('49B94A2D768112B15B640ACED8F14E8B', 'WayPoint_16623', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_07, Offset_Y_07, Offset_Z_07,
                                                              Offset_Rx_07, Offset_Ry_07, Offset_Rz_07, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '49B94A2D768112B15B640ACED8F14E8B')
                                        control.before('10E71C459010436A4F5604D94CB36DCF', 'WayPoint_16624', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '10E71C459010436A4F5604D94CB36DCF')
                                        control.before('4F60AF5E2C3E362C3E4A368C8BF86EE0', 'WayPoint_16625', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '4F60AF5E2C3E362C3E4A368C8BF86EE0')
                                        control.waitBlendingDone(cc_client)

                                        control.before('9C2BB1BA28FB290BAF7A73B4DA01C9B4', 'Wait_16626', cc_client)
                                        time.sleep(0.100000)
                                        control.before('C096538042C4984905C18FE043691082', 'SetValue_16627', cc_client)
                                        B004 = B013
                                        control.before('992590632BC702211CDE9F8204E4A57C', 'Break_16628', cc_client)
                                        break
                                elif ((control.before('3B80EA9AD71F7BEC161394C1281F48E3', 'Else If_16629',
                                                      cc_client)) and ((B051 == 23) and (B053 == 3))):
                                    pass
                                    if (control.before('449081F17401023EAB4D6D7B2E8F53E4', 'MoveL_16630', cc_client)):
                                        pass
                                        control.before('4D701B3EF5DD67E0A7BA9678DA0925BF', 'WayPoint_16631', cc_client)
                                        cc_client.wayPoint2([-910.013, 655.940, 793.485, 0.010, 0.007, 89.997],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [155.745, -7.976, 80.846, -89.462, 65.753, 111.215],
                                                            "TCP_02", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '4D701B3EF5DD67E0A7BA9678DA0925BF')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('7B55673C1457EDE7653EB259E44F810B', 'MoveJ_16632', cc_client)):
                                        pass
                                        control.before('CD0A85A4B46845129124C49A8094B8EB', 'WayPoint_16633', cc_client)
                                        cc_client.wayPoint2([-684.175, 607.079, 540.059, 0.008, 0.001, 90.007],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [143.135, -15.771, 63.133, 0.005, 101.091, 75.630],
                                                            "TCP_08", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'CD0A85A4B46845129124C49A8094B8EB')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('0761E0F7321994CE3CC23B581BD05DD5', 'MoveL_16634', cc_client)):
                                        pass
                                        control.before('F7C5E07713BEA48E2109A4905270CCB6', 'WayPoint_16635', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'F7C5E07713BEA48E2109A4905270CCB6')
                                        control.before('40158F770876B8B22C1281A692168D82', 'WayPoint_16636', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '40158F770876B8B22C1281A692168D82')
                                        control.waitBlendingDone(cc_client)

                                        control.before('3EE015B78695A5EB7048087347872D80', 'Wait_16637', cc_client)
                                        time.sleep(0.100000)
                                        control.before('E79066CD39D8F611596B4FAF480E58C9', 'SetValue_16638', cc_client)
                                        B004 = B013
                                        control.before('5CC505320C7A7F5E8A925CD43E7943A3', 'Break_16639', cc_client)
                                        break
                                elif ((control.before('48DAFE65B61F5B39252874C80F55F4B5', 'Else If_16640',
                                                      cc_client)) and ((B051 == 24) and (B053 == 2))):
                                    pass
                                    if (control.before('4616709CEEE3EA36EC3FDC87F770FC92', 'MoveL_16641', cc_client)):
                                        pass
                                        control.before('EBE675FBC16A21B263CF9754DBF4526A', 'WayPoint_22543', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                              [0, 1, 0, 0, 0, 0], 0, 800, 0, 0, 0, 0, "TCP_02", "Base",
                                                              250.000, 3000.000, 50.000, 1, 0, 0, 0,
                                                              'EBE675FBC16A21B263CF9754DBF4526A')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('280E13FC48ED1DD40CB674A486AB7620', 'MoveJ_16643', cc_client)):
                                        pass
                                        control.before('28DD5EF53CF17966054A467D38432235', 'WayPoint_16642', cc_client)
                                        cc_client.wayPoint2([-329.987, 655.948, 793.437, 0.012, 0.009, 89.993],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [112.610, 34.742, 115.244, -68.373, 24.436, 88.984],
                                                            "TCP_08", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '28DD5EF53CF17966054A467D38432235')
                                        control.waitBlendingDone(cc_client)

                                        control.before('6328F2250AA1A3C53A3651EBBF306AA7', 'WayPoint_16644', cc_client)
                                        cc_client.wayPoint2([-104.111, 607.190, 539.971, 0.004, 0.006, 89.998],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [101.093, 16.153, 94.971, 0.005, 101.187, 33.596], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '6328F2250AA1A3C53A3651EBBF306AA7')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('3666FBCD4DBA2D7B633B1870CAB1C0A0', 'MoveL_16645', cc_client)):
                                        pass
                                        control.before('EE89BB4063091CA7801DECBE19C43735', 'WayPoint_16646', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'EE89BB4063091CA7801DECBE19C43735')
                                        control.before('64ACFB5F8ABDADEA14E915365128DE7C', 'WayPoint_16647', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '64ACFB5F8ABDADEA14E915365128DE7C')
                                        control.waitBlendingDone(cc_client)

                                        control.before('867CD37DD3F2AB6C3FAF8503FC50E8E1', 'Wait_16648', cc_client)
                                        time.sleep(0.100000)
                                        control.before('A458F42193A36E151E51FC4A0EDDCC5E', 'SetValue_16649', cc_client)
                                        B004 = B013
                                        control.before('A5B0D5ACCF664915638370F99E254344', 'Break_16650', cc_client)
                                        break
                                elif ((control.before('F2C369A32E72BA7C188A1B25ABD0CD93', 'Else If_22559',
                                                      cc_client)) and ((B051 == 24) and (B053 == 3))):
                                    pass
                                    if (control.before('C52DD49778B793CF02CEA04A683425AF', 'MoveJ_22562', cc_client)):
                                        pass
                                        control.before('D4FA5F7F7EF077305A5968079CDE47DA', 'WayPoint_22563', cc_client)
                                        cc_client.wayPoint2([-329.987, 655.948, 793.437, 0.012, 0.009, 89.993],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [112.610, 34.742, 115.244, -68.373, 24.436, 88.984],
                                                            "TCP_08", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'D4FA5F7F7EF077305A5968079CDE47DA')
                                        control.waitBlendingDone(cc_client)

                                        control.before('AA64D33F7255D1F701C282F17FCE5784', 'WayPoint_22564', cc_client)
                                        cc_client.wayPoint2([-104.111, 607.190, 539.971, 0.004, 0.006, 89.998],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [101.093, 16.153, 94.971, 0.005, 101.187, 33.596], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'AA64D33F7255D1F701C282F17FCE5784')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('7104537858EB1EDB00CFD4F9409E6800', 'MoveL_22565', cc_client)):
                                        pass
                                        control.before('516D2F5BD78126EDE011524710EB90E7', 'WayPoint_22566', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '516D2F5BD78126EDE011524710EB90E7')
                                        control.before('B7E6F0CCD82580D4D2511C9A134AC170', 'WayPoint_22567', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'B7E6F0CCD82580D4D2511C9A134AC170')
                                        control.waitBlendingDone(cc_client)

                                        control.before('23DA25C5ECD904B9461791A8B5E9B176', 'Wait_22568', cc_client)
                                        time.sleep(0.100000)
                                        control.before('15A1DDC9F4079620B7984D9E2F4EFF53', 'SetValue_22569', cc_client)
                                        B004 = B013
                                        control.before('3D43059104C87232594F76F24A6A0073', 'Break_22570', cc_client)
                                        break
                                elif ((control.before('F7466EFE947EB5D02BBD503F3723BFA4', 'Else If_16651',
                                                      cc_client)) and ((B051 == 25) and (B053 == 3))):
                                    pass
                                    if (control.before('AB0846D4BA6206862C4DCFCF4806CFE6', 'MoveL_16652', cc_client)):
                                        pass
                                        control.before('B2A881AC7C7AFADDC0BEE0A117979E9D', 'WayPoint_16653', cc_client)
                                        cc_client.wayPoint2([250.010, 655.930, 793.469, 0.016, 0.006, 89.995],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [35.799, 14.431, 102.181, 88.371, 54.229, -64.707],
                                                            "TCP_02", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'B2A881AC7C7AFADDC0BEE0A117979E9D')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('8350DC5739D33A2942B54BFCEB2A1F51', 'MoveJ_16654', cc_client)):
                                        pass
                                        control.before('0EB3410F029CCB141F94FAC81C43A74A', 'WayPoint_16655', cc_client)
                                        cc_client.wayPoint2([495.946, 607.164, 539.885, 0.004, 0.008, 90.000],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [45.569, -2.233, 78.525, -0.003, 99.250, -21.931], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '0EB3410F029CCB141F94FAC81C43A74A')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('1CBBE1BDE1A837EB85E08BAAF929749B', 'MoveL_16656', cc_client)):
                                        pass
                                        control.before('B57319CEB36B123756879D27D00658C7', 'WayPoint_16657', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'B57319CEB36B123756879D27D00658C7')
                                        control.before('6E2950CBB1BF4604FABBE4D54338F0DD', 'WayPoint_16658', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '6E2950CBB1BF4604FABBE4D54338F0DD')
                                        control.waitBlendingDone(cc_client)

                                        control.before('D011F24654220AC29BCBCC4E6778E7A6', 'Wait_16659', cc_client)
                                        time.sleep(0.100000)
                                        control.before('C4B897F45A1E402E55C21C6251CA1FDB', 'SetValue_16660', cc_client)
                                        B004 = B013
                                        control.before('FD957CAAEAE963E58A9262DB85C8CA18', 'Break_16661', cc_client)
                                        break
                            elif ((control.before('70A363D07849E92FB8673D674354B5A6', 'Else If_16662', cc_client)) and (
                                    (B050 == B051) and (B051 >= 22) and (B051 <= 25) and (B048 == 10))):
                                pass
                                if ((control.before('1037AB65934C026B1B271229227C7891', 'If_16663', cc_client)) and (
                                        (B051 == 22) and (B053 == 1 or B053 == 2))):
                                    pass
                                    control.before('49D715008CFF927DBF3A63278B7C54E5', 'SetValue_17121', cc_client)
                                    Offset_X_07 = -780
                                    if (control.before('5B0A60418D930B7122D2E3B5974F4654', 'MoveL_16665', cc_client)):
                                        pass
                                        control.before('D2646D07DC201640910F781F49A3A6C1', 'WayPoint_16666', cc_client)
                                        cc_client.wayPoint2([-815.014, -46.276, 749.596, 0.097, 0.048, -179.989],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-176.177, 2.821, 83.452, 0.102, 99.410, -153.671],
                                                            "TCP_10", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'D2646D07DC201640910F781F49A3A6C1')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('80AF8AE7890579CCD56611E17851C0CC', 'MoveJ_16667', cc_client)):
                                        pass
                                        control.before('80B29B8BA0A5131DDBD96C7A34520D7E', 'WayPoint_16668', cc_client)
                                        cc_client.wayPoint2([-549.970, -254.832, 539.909, 0.104, 0.051, -179.966],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-151.125, 16.364, 95.131, 0.118, 101.228, 51.364],
                                                            "TCP_08", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '80B29B8BA0A5131DDBD96C7A34520D7E')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('CEB6F97D28C20E0B1A880669C4A0960D', 'MoveL_16669', cc_client)):
                                        pass
                                        control.before('821ED83353CFAF4BB2E08520E9E1B4C1', 'WayPoint_17122', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_07, Offset_Y_07, Offset_Z_07,
                                                              Offset_Rx_07, Offset_Ry_07, Offset_Rz_07, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '821ED83353CFAF4BB2E08520E9E1B4C1')
                                        control.before('E53FF087C62E6BED7C8449C7EBEF105C', 'WayPoint_16671', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'E53FF087C62E6BED7C8449C7EBEF105C')
                                        control.before('78BF59D4C7C30B4CF3F1CB0FEDF41977', 'WayPoint_16672', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '78BF59D4C7C30B4CF3F1CB0FEDF41977')
                                        control.waitBlendingDone(cc_client)

                                        control.before('1DE64917105DD8BCAAF674F153D8A00B', 'Wait_16673', cc_client)
                                        time.sleep(0.100000)
                                        control.before('BEB0F3C5E7354EFC75440D3479F42CAC', 'SetValue_16674', cc_client)
                                        B004 = B013
                                        control.before('CB8A652F7D78ADE20FE471F1E289C6A0', 'Break_16675', cc_client)
                                        break
                                elif ((control.before('8610EAD35233AFC5FAF8382BC205BD22', 'Else If_16676',
                                                      cc_client)) and ((B051 == 22) and (B053 == 3))):
                                    pass
                                    if (control.before('6CC3AFF815D8C941806D0C979FF83E17', 'MoveL_16677', cc_client)):
                                        pass
                                        control.before('B487E0E1AFCE097FC73670E9A9A80122', 'WayPoint_16678', cc_client)
                                        cc_client.wayPoint2([-815.014, -46.276, 749.596, 0.097, 0.048, -179.989],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-176.177, 2.821, 83.452, 0.102, 99.410, -153.671],
                                                            "TCP_10", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'B487E0E1AFCE097FC73670E9A9A80122')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('B634A68F334D1B8EAC68F5E31EFA6FE8', 'MoveJ_16679', cc_client)):
                                        pass
                                        control.before('ACF22D771E38504BC1FE2B7981C5B59B', 'WayPoint_16680', cc_client)
                                        cc_client.wayPoint2([-549.970, -254.832, 539.909, 0.104, 0.051, -179.966],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-151.125, 16.364, 95.131, 0.118, 101.228, 51.364],
                                                            "TCP_08", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'ACF22D771E38504BC1FE2B7981C5B59B')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('0FD887AE5768AFDE7DAC00971C227AD6', 'MoveL_16681', cc_client)):
                                        pass
                                        control.before('03C3849EAD4EBAF3033D82035185353F', 'WayPoint_16682', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_07, Offset_Y_07, Offset_Z_07,
                                                              Offset_Rx_07, Offset_Ry_07, Offset_Rz_07, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '03C3849EAD4EBAF3033D82035185353F')
                                        control.before('5CCDC02530EE26A4E803B80E8E6CDFAD', 'WayPoint_16683', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '5CCDC02530EE26A4E803B80E8E6CDFAD')
                                        control.before('AF055B460C1349F975B3401E82C5C945', 'WayPoint_16684', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'AF055B460C1349F975B3401E82C5C945')
                                        control.waitBlendingDone(cc_client)

                                        control.before('0C722B193196CB3C433DA2D912C6460C', 'Wait_16685', cc_client)
                                        time.sleep(0.100000)
                                        control.before('94B67CA03CC6CBC7732AAFEB2D3A3863', 'SetValue_16686', cc_client)
                                        B004 = B013
                                        control.before('01A98C76EA9CCE94B84C1CC51089D619', 'Break_16687', cc_client)
                                        break
                                elif ((control.before('9195C8C94A2CCDA81AA92E8677AC6928', 'Else If_16688',
                                                      cc_client)) and ((B051 == 23) and (B053 == 3))):
                                    pass
                                    if (control.before('36D71E2CA66F6B5EDD03864C38DD4953', 'MoveL_16689', cc_client)):
                                        pass
                                        control.before('84C7BE2C9D232E530DA32AB463ED7350', 'WayPoint_16690', cc_client)
                                        cc_client.wayPoint2([-680.004, 509.998, 749.650, 0.001, 0.021, 89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [152.402, -7.213, 73.087, 0.019, 99.709, -95.084], "TCP_10",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '84C7BE2C9D232E530DA32AB463ED7350')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('0C365E514E655F71C052787DB8D88E42', 'MoveJ_16691', cc_client)):
                                        pass
                                        control.before('700420CC189F046D1B2F86B50FF5D108', 'WayPoint_16692', cc_client)
                                        cc_client.wayPoint2([-684.175, 607.079, 540.059, 0.008, 0.001, 90.007],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [143.135, -15.771, 63.133, 0.005, 101.091, 75.630],
                                                            "TCP_08", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '700420CC189F046D1B2F86B50FF5D108')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('8A46C5DAACA71B5B1B4A1C2F3E129AA9', 'MoveL_16693', cc_client)):
                                        pass
                                        control.before('3B816163CE1DFF44132208C64009E02B', 'WayPoint_16694', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '3B816163CE1DFF44132208C64009E02B')
                                        control.before('03A526EB5F770A5F089E70A2319ACC60', 'WayPoint_16695', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '03A526EB5F770A5F089E70A2319ACC60')
                                        control.waitBlendingDone(cc_client)

                                        control.before('218ECEF141E1CD65A7DB825696DAC7F3', 'Wait_16696', cc_client)
                                        time.sleep(0.100000)
                                        control.before('B45FDDA04547FCAA9A9D840303E55910', 'SetValue_16697', cc_client)
                                        B004 = B013
                                        control.before('D7979BE3F4FF2BE6CEE1472CF5745A09', 'Break_16698', cc_client)
                                        break
                                elif ((control.before('54475972CEDF1FB3DAB3A6A71454BC4C', 'Else If_16699',
                                                      cc_client)) and ((B051 == 24) and (B053 == 3))):
                                    pass
                                    if (control.before('4FDC5AC4F061684F3F2E2C2BE5E0CBDC', 'MoveL_16700', cc_client)):
                                        pass
                                        control.before('B895E77E898F1DC368AE556384BFDC07', 'WayPoint_16701', cc_client)
                                        cc_client.wayPoint2([-99.790, 511.511, 749.616, 0.005, 0.021, 89.995],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [105.389, 30.322, 104.126, 0.011, 106.216, -142.103],
                                                            "TCP_10", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'B895E77E898F1DC368AE556384BFDC07')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('6C62458EF9743395EFE7BA4F72CACA8E', 'MoveJ_16702', cc_client)):
                                        pass
                                        control.before('4BABEF98192F6C168D0F31047877C2FE', 'WayPoint_16703', cc_client)
                                        cc_client.wayPoint2([-104.111, 607.190, 539.971, 0.004, 0.006, 89.998],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [101.093, 16.153, 94.971, 0.005, 101.187, 33.596], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '4BABEF98192F6C168D0F31047877C2FE')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('51C31F32E515CADB7FC661869A4F4563', 'MoveL_16704', cc_client)):
                                        pass
                                        control.before('7311B4110E717AA3C267FB85B64E643F', 'WayPoint_16705', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '7311B4110E717AA3C267FB85B64E643F')
                                        control.before('852E027D6F47408F51CE14C28E29B936', 'WayPoint_16706', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '852E027D6F47408F51CE14C28E29B936')
                                        control.waitBlendingDone(cc_client)

                                        control.before('F78AF7244FCB4DB5FB3E0F4F63B4CEB9', 'Wait_16707', cc_client)
                                        time.sleep(0.100000)
                                        control.before('347A7719DA9126441086C61146BDF935', 'SetValue_16708', cc_client)
                                        B004 = B013
                                        control.before('2BA4E3FFDD1AA46191613F8947605E20', 'Break_16709', cc_client)
                                        break
                                elif ((control.before('F059D9B1BA5375081CF9DA2F9731DA71', 'Else If_16710',
                                                      cc_client)) and ((B051 == 25) and (B053 == 3))):
                                    pass
                                    if (control.before('1F126D0375D67EB9A92FA0F0DE2D9749', 'MoveL_16711', cc_client)):
                                        pass
                                        control.before('5CD6ADFE295C7B8BCD1A5A032F3E92C1', 'WayPoint_16712', cc_client)
                                        cc_client.wayPoint2([508.333, 513.552, 749.736, 0.009, 0.006, 89.997],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [35.063, 6.402, 86.781, 0.000, 99.632, -212.434], "TCP_10",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '5CD6ADFE295C7B8BCD1A5A032F3E92C1')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('69E917E5D277FF078F29FA63829E6CAB', 'MoveJ_16713', cc_client)):
                                        pass
                                        control.before('1E6ADA09AEE81AEEEB24305E0DA2B3D9', 'WayPoint_16714', cc_client)
                                        cc_client.wayPoint2([495.946, 607.164, 539.885, 0.004, 0.008, 90.000],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [45.569, -2.233, 78.525, -0.003, 99.250, -21.931], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '1E6ADA09AEE81AEEEB24305E0DA2B3D9')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('474C1E6D4C9F373F79F790BBE4EA2012', 'MoveL_16715', cc_client)):
                                        pass
                                        control.before('87FC07EFE8AC0996E46E802A81E1E885', 'WayPoint_16716', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '87FC07EFE8AC0996E46E802A81E1E885')
                                        control.before('6E2E15CCAE38CF3E3E3FD51FF14BAC0F', 'WayPoint_16717', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '6E2E15CCAE38CF3E3E3FD51FF14BAC0F')
                                        control.waitBlendingDone(cc_client)

                                        control.before('68D183503C26206889AAF0C5586D8347', 'Wait_16718', cc_client)
                                        time.sleep(0.100000)
                                        control.before('37312A846AA6A2328BBD149BFB736D59', 'SetValue_16719', cc_client)
                                        B004 = B013
                                        control.before('080E49D48DE6613919D09A274E2AF397', 'Break_16720', cc_client)
                                        break
                            elif ((control.before('0E00342CBB8F0AD88E426AF00757A2D5', 'Else If_16721', cc_client)) and (
                                    (B050 == 0) and (B051 >= 21) and (B051 <= 28) and (B048 == 8) and (
                                    B053 == 1 or B053 == 2 or B053 == 3))):
                                pass
                                if ((control.before('7AB70333BA93C7D4736704459D5F0B55', 'If_16722', cc_client)) and (
                                        (B051 == 21) and (B053 == 3))):
                                    pass
                                    control.before('8AA7460DCE6937EDDADF45EF70BA23F1', 'SetValue_16723', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('11C137D8B13F88659BDEC936105B6CD2', 'MoveL_16724', cc_client)):
                                        pass
                                        control.before('13C00A93234CEE9AE80D58DA76E0A4FA', 'WayPoint_16725', cc_client)
                                        cc_client.wayPoint2([-20.832, -617.216, 540.094, 0.011, 0.002, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.897, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '13C00A93234CEE9AE80D58DA76E0A4FA')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('4372B1A4C5DE7D76F4FE3C7AF64114E4', 'MoveJ_16726', cc_client)):
                                        pass
                                        control.before('A06F2049C4108A633B4666C47CA5702A', 'WayPoint_16727', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'A06F2049C4108A633B4666C47CA5702A')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('D1CEFFDE3C489E99EA274FF8F09071D6', 'MoveL_16728', cc_client)):
                                        pass
                                        control.before('D8C8C4F3BA8F871ACBB4D1F6047A311E', 'WayPoint_16729', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'D8C8C4F3BA8F871ACBB4D1F6047A311E')
                                        control.before('78F83B93D74347EAF4369CBEA4663AA9', 'WayPoint_16730', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '78F83B93D74347EAF4369CBEA4663AA9')
                                        control.before('9963A8E1493E86122AB539032FEA777D', 'WayPoint_16731', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '9963A8E1493E86122AB539032FEA777D')
                                        control.waitBlendingDone(cc_client)

                                        control.before('1D77E437E72C0EA579D49EDC652CFB33', 'Wait_16732', cc_client)
                                        time.sleep(0.100000)
                                        control.before('FAD0829B37BA46A8C7F82C148820C746', 'SetValue_16733', cc_client)
                                        B004 = B013
                                        control.before('EF32FCF6677001DAAB5C63BA72842AF9', 'Break_16734', cc_client)
                                        break
                                elif ((control.before('B5A9C7AE6A0EA0B428DE49613AF97AC6', 'Else If_16735',
                                                      cc_client)) and ((B051 == 22) and (B053 == 1 or B053 == 2))):
                                    pass
                                    control.before('2C7354C21E364B13FECA173E98C3634C', 'SetValue_17123', cc_client)
                                    Offset_X_07 = -780
                                    if (control.before('A65D3C9099E52A1389F47FFC4EF6BB9C', 'MoveL_16737', cc_client)):
                                        pass
                                        control.before('5929B864816FAF7EC7942538A1907AE3', 'WayPoint_16738', cc_client)
                                        cc_client.wayPoint2([-20.832, -617.216, 540.094, 0.011, 0.002, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.897, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '5929B864816FAF7EC7942538A1907AE3')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('4A931E2D91D09C2A5E47550FA2054C33', 'MoveJ_16739', cc_client)):
                                        pass
                                        control.before('BC0AD12638BB800BFCB02EDE51F2E271', 'WayPoint_16740', cc_client)
                                        cc_client.wayPoint2([-549.970, -254.832, 539.909, 0.104, 0.051, -179.966],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-151.125, 16.364, 95.131, 0.118, 101.228, 51.364],
                                                            "TCP_08", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'BC0AD12638BB800BFCB02EDE51F2E271')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('BE571A462B550DCB5A44E75C63CC3177', 'MoveL_16741', cc_client)):
                                        pass
                                        control.before('813B0877A4E15652F853D9DA58D1E11A', 'WayPoint_17124', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_07, Offset_Y_07, Offset_Z_07,
                                                              Offset_Rx_07, Offset_Ry_07, Offset_Rz_07, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '813B0877A4E15652F853D9DA58D1E11A')
                                        control.before('96BE0DE479EDF6E2B5A779748D9F7BE9', 'WayPoint_16743', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '96BE0DE479EDF6E2B5A779748D9F7BE9')
                                        control.before('C37AC268E562B3EC8B35777D364F9740', 'WayPoint_16744', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'C37AC268E562B3EC8B35777D364F9740')
                                        control.waitBlendingDone(cc_client)

                                        control.before('5BDF1F055F8DEFF1CF4EFCCBEAFF3B74', 'Wait_16745', cc_client)
                                        time.sleep(0.100000)
                                        control.before('9BC313A80CC8924756594B218736E78E', 'SetValue_16746', cc_client)
                                        B004 = B013
                                        control.before('F5650D655F090E37E23832776DEC80E0', 'Break_16747', cc_client)
                                        break
                                elif ((control.before('37F46457B5217CA538EAB6C849F75F76', 'Else If_16748',
                                                      cc_client)) and ((B051 == 22) and (B053 == 3))):
                                    pass
                                    if (control.before('70B6362A6903785D495247FA364B4E39', 'MoveL_16749', cc_client)):
                                        pass
                                        control.before('A20E6574195FBA339FF6F836630959CE', 'WayPoint_16750', cc_client)
                                        cc_client.wayPoint2([-20.832, -617.216, 540.094, 0.011, 0.002, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.897, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'A20E6574195FBA339FF6F836630959CE')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('3D18B29953E4C877773FB46685BC0405', 'MoveJ_16751', cc_client)):
                                        pass
                                        control.before('CF42B96E7E86B43E13643F2C22DC45AE', 'WayPoint_16752', cc_client)
                                        cc_client.wayPoint2([-549.970, -254.832, 539.909, 0.104, 0.051, -179.966],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-151.125, 16.364, 95.131, 0.118, 101.228, 51.364],
                                                            "TCP_08", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'CF42B96E7E86B43E13643F2C22DC45AE')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('2053EA793C7B9D635B240290C7EF45E7', 'MoveL_16753', cc_client)):
                                        pass
                                        control.before('C3AF9B5D29E7DCB0E884030B46670ADB', 'WayPoint_16754', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_07, Offset_Y_07, Offset_Z_07,
                                                              Offset_Rx_07, Offset_Ry_07, Offset_Rz_07, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'C3AF9B5D29E7DCB0E884030B46670ADB')
                                        control.before('FD47AE871645E6AA8C36FDB55B99BF58', 'WayPoint_16755', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'FD47AE871645E6AA8C36FDB55B99BF58')
                                        control.before('76DF6982023127C933EB1F35824F7D2A', 'WayPoint_16756', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '76DF6982023127C933EB1F35824F7D2A')
                                        control.waitBlendingDone(cc_client)

                                        control.before('48852A6D657D979FCB977EC1E5D3315C', 'Wait_16757', cc_client)
                                        time.sleep(0.100000)
                                        control.before('C716B2329465A08F02C37ACE203AB3E8', 'SetValue_16758', cc_client)
                                        B004 = B013
                                        control.before('F6FEF1D0791E53E7867901D3B69929BA', 'Break_16759', cc_client)
                                        break
                                elif ((control.before('7D229AF88A042F7797593052E0C34D7F', 'Else If_16760',
                                                      cc_client)) and ((B051 == 23) and (B053 == 3))):
                                    pass
                                    if (control.before('66020B6AEED9555BDCB4E75C292C7C61', 'MoveL_16761', cc_client)):
                                        pass
                                        control.before('6B7AF986DAC3FA8C39E8693962C22998', 'WayPoint_16762', cc_client)
                                        cc_client.wayPoint2([-20.832, -617.216, 540.094, 0.011, 0.002, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.897, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '6B7AF986DAC3FA8C39E8693962C22998')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('3BE5FB9592B53F12A6D652A619D88830', 'MoveJ_16763', cc_client)):
                                        pass
                                        control.before('03EB6693C07A6DA6CE008168259B8017', 'WayPoint_16764', cc_client)
                                        cc_client.wayPoint2([-684.175, 607.079, 540.059, 0.008, 0.001, 90.007],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [143.135, -15.771, 63.133, 0.005, 101.091, 75.630],
                                                            "TCP_08", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '03EB6693C07A6DA6CE008168259B8017')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('171975A5A58E4C8E2CAC6389650390A5', 'MoveL_16765', cc_client)):
                                        pass
                                        control.before('0668503AE82217F7CE416484514C5672', 'WayPoint_16766', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '0668503AE82217F7CE416484514C5672')
                                        control.before('CB41EEE7D7BCE84C5903119DD7E3A2BA', 'WayPoint_16767', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'CB41EEE7D7BCE84C5903119DD7E3A2BA')
                                        control.waitBlendingDone(cc_client)

                                        control.before('919155B4198D31374CAF1A42F2128E07', 'Wait_16768', cc_client)
                                        time.sleep(0.100000)
                                        control.before('C9408BD87D279A171A3486E19072F2A2', 'SetValue_16769', cc_client)
                                        B004 = B013
                                        control.before('BA3653AB4F68B3533D674B15A368EDD6', 'Break_16770', cc_client)
                                        break
                                elif ((control.before('0B418B86A01E132F40F4901656892B71', 'Else If_16771',
                                                      cc_client)) and ((B051 == 24) and (B053 == 3))):
                                    pass
                                    if (control.before('9EC250B2B28B958DA5115325F59431F0', 'MoveL_16772', cc_client)):
                                        pass
                                        control.before('0709EF0027810C424E2D294D0220FFDE', 'WayPoint_16773', cc_client)
                                        cc_client.wayPoint2([-20.832, -617.216, 540.094, 0.011, 0.002, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.897, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '0709EF0027810C424E2D294D0220FFDE')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('1D2D9C26B417F6ACB8EC7AC909441734', 'MoveJ_16774', cc_client)):
                                        pass
                                        control.before('4D394A1922B4249EDA8024D45DD1C60C', 'WayPoint_16775', cc_client)
                                        cc_client.wayPoint2([-104.111, 607.190, 539.971, 0.004, 0.006, 89.998],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [101.093, 16.153, 94.971, 0.005, 101.187, 33.596], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '4D394A1922B4249EDA8024D45DD1C60C')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('734C3D6AB31560CC0FB0810B9F7D8B7E', 'MoveL_16776', cc_client)):
                                        pass
                                        control.before('68BD98A4F7706F218B0A1DE532A37671', 'WayPoint_16777', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '68BD98A4F7706F218B0A1DE532A37671')
                                        control.before('1D80C68D6A35A353AA22A8C99A133257', 'WayPoint_16778', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '1D80C68D6A35A353AA22A8C99A133257')
                                        control.waitBlendingDone(cc_client)

                                        control.before('9CB9BB0BEFE75FA4B080F763BBF14F65', 'Wait_16779', cc_client)
                                        time.sleep(0.100000)
                                        control.before('2774B485BF748A4624CB4A619084C36E', 'SetValue_16780', cc_client)
                                        B004 = B013
                                        control.before('36E7EFB08EB159E586991AC3829F7CE9', 'Break_16781', cc_client)
                                        break
                                elif ((control.before('EBDD5DB8A37E0CA8AC65064AFA56DBF3', 'Else If_16782',
                                                      cc_client)) and ((B051 == 25) and (B053 == 3))):
                                    pass
                                    if (control.before('4349F573AF02F9F713511A329DBAE4F7', 'MoveL_16783', cc_client)):
                                        pass
                                        control.before('814D5DC33A3BAD2480475A3EAF4650A9', 'WayPoint_16784', cc_client)
                                        cc_client.wayPoint2([-20.832, -617.216, 540.094, 0.011, 0.002, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.897, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '814D5DC33A3BAD2480475A3EAF4650A9')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('73CFCF311AF73BEB69299B549EE42F3C', 'MoveJ_16785', cc_client)):
                                        pass
                                        control.before('06DDAE455BE037CBFD3EADB9A72C11F4', 'WayPoint_16786', cc_client)
                                        cc_client.wayPoint2([495.946, 607.164, 539.885, 0.004, 0.008, 90.000],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [45.569, -2.233, 78.525, -0.003, 99.250, -21.931], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '06DDAE455BE037CBFD3EADB9A72C11F4')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('AEA4A7EB105FF9B54B8EF24F2FED8789', 'MoveL_16787', cc_client)):
                                        pass
                                        control.before('A54EBBEADACDD790B60D867EB1BB85CC', 'WayPoint_16788', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'A54EBBEADACDD790B60D867EB1BB85CC')
                                        control.before('736A7244C82092BDF8A9164AA7607924', 'WayPoint_16789', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '736A7244C82092BDF8A9164AA7607924')
                                        control.waitBlendingDone(cc_client)

                                        control.before('3D5869C086C0A89CC74EB08B25B61D11', 'Wait_16790', cc_client)
                                        time.sleep(0.100000)
                                        control.before('DAA9CED598E697657F43F3759C7A42BB', 'SetValue_16791', cc_client)
                                        B004 = B013
                                        control.before('64A228175503736C286058DD38C7A122', 'Break_16792', cc_client)
                                        break
                                elif ((control.before('D8318634A600D11E52F9A4ADA4557E6E', 'Else If_16793',
                                                      cc_client)) and ((B051 == 26) and (B053 == 3))):
                                    pass
                                    control.before('B1E928DBE19E1F623F33DD76A4B4AF04', 'SetValue_16794', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('E4C0A5127A3B538F15F67E9132281FF8', 'MoveL_16795', cc_client)):
                                        pass
                                        control.before('48FAB466D8AC867F3266446543454FEA', 'WayPoint_16796', cc_client)
                                        cc_client.wayPoint2([-20.832, -617.216, 540.094, 0.011, 0.002, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.897, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '48FAB466D8AC867F3266446543454FEA')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('64194654C1E522FB21689742AD0A2F76', 'MoveJ_16797', cc_client)):
                                        pass
                                        control.before('3BD891390356CDB94D5744ACD58B4D1F', 'WayPoint_16798', cc_client)
                                        cc_client.wayPoint2([436.454, -499.898, 540.067, 0.019, 0.008, -89.997],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-42.981, 9.473, 89.574, 0.019, 99.890, 69.519], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '3BD891390356CDB94D5744ACD58B4D1F')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('50DC9E2315EA197DF62C49346659F127', 'MoveL_16799', cc_client)):
                                        pass
                                        control.before('355EBE58A616B3C898D220E730BE53E4', 'WayPoint_16800', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '355EBE58A616B3C898D220E730BE53E4')
                                        control.before('CC1BE7D0CAD6155D1F1D53B5545B5574', 'WayPoint_16801', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'CC1BE7D0CAD6155D1F1D53B5545B5574')
                                        control.before('E8455131AF1C0981E0E30E914D9655C6', 'WayPoint_16802', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'E8455131AF1C0981E0E30E914D9655C6')
                                        control.waitBlendingDone(cc_client)

                                        control.before('9C956F5B3722FDBEFFC163F32A46909F', 'Wait_16803', cc_client)
                                        time.sleep(0.100000)
                                        control.before('9D309E40C07C09B2983C6E5719F70271', 'SetValue_16804', cc_client)
                                        B004 = B013
                                        control.before('7B168D68465B4D56FB729542906BEAF5', 'Break_16805', cc_client)
                                        break
                                elif ((control.before('6403CF239C9684E99DA876ACD545C705', 'Else If_16806',
                                                      cc_client)) and ((B051 == 27) and (B053 == 3))):
                                    pass
                                    control.before('9944F0409F4D42F7C6FFE11287BC2C3A', 'SetValue_16807', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('9842D908D536F996067CFA4DDBF66833', 'MoveL_16808', cc_client)):
                                        pass
                                        control.before('9DA9374EF732C4F3078E7A5DCAE7CABD', 'WayPoint_16809', cc_client)
                                        cc_client.wayPoint2([-20.832, -617.216, 540.094, 0.011, 0.002, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.897, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '9DA9374EF732C4F3078E7A5DCAE7CABD')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('85222D439D68DB573069CAB647126392', 'MoveJ_16810', cc_client)):
                                        pass
                                        control.before('8A9B143812F3E0148AEBBA58F41EE591', 'WayPoint_16811', cc_client)
                                        cc_client.wayPoint2([436.309, -499.944, 540.071, 0.014, -0.005, -89.999],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-42.984, 9.484, 89.585, 0.005, 99.885, 69.516], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '8A9B143812F3E0148AEBBA58F41EE591')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('A6FEAFEE67F48A31796E25B9F0BC3D06', 'MoveL_16812', cc_client)):
                                        pass
                                        control.before('73F1AB1652DD34E66278E2289871127F', 'WayPoint_16813', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '73F1AB1652DD34E66278E2289871127F')
                                        control.before('91B7EE25B604C6EB28D5671150405F52', 'WayPoint_16814', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '91B7EE25B604C6EB28D5671150405F52')
                                        control.before('A78C950EFF8751EAC120339DD093C2D3', 'WayPoint_16815', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'A78C950EFF8751EAC120339DD093C2D3')
                                        control.waitBlendingDone(cc_client)

                                        control.before('C911E6FD3690ED660667FD2C80D05CF5', 'Wait_16816', cc_client)
                                        time.sleep(0.100000)
                                        control.before('5F96C39EE1B2C15840A5D399E0DC736A', 'SetValue_16817', cc_client)
                                        B004 = B013
                                        control.before('FBFE3D13207E1D03E1AE1F982AA28F26', 'Break_16818', cc_client)
                                        break
                                elif ((control.before('3EC6CBABF8BFFE499D4464955443BCCE', 'Else If_16819',
                                                      cc_client)) and ((B051 == 28) and (B053 == 3))):
                                    pass
                                    control.before('E42EB37A8E0ADABA2978489EDE439FDB', 'SetValue_16820', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('76A432D34CBD6E20E9E1268AA536FD4D', 'MoveL_16821', cc_client)):
                                        pass
                                        control.before('DDCA6484A240B46CEA5D780264605325', 'WayPoint_16822', cc_client)
                                        cc_client.wayPoint2([-20.832, -617.216, 540.094, 0.011, 0.002, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.897, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'DDCA6484A240B46CEA5D780264605325')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('2A76E679E1B789A32B2DEFB1B8F3D8F3', 'MoveJ_16823', cc_client)):
                                        pass
                                        control.before('DC235B1A1E036A9758F8F1EA5653EB02', 'WayPoint_16824', cc_client)
                                        cc_client.wayPoint2([-20.768, -617.204, 540.087, 0.008, -0.003, -89.985],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.744, 16.073, 94.903, 0.008, 101.168, 19.742], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'DC235B1A1E036A9758F8F1EA5653EB02')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('FDC3E66F6D66FCEC0E94D9CD60101966', 'MoveL_16825', cc_client)):
                                        pass
                                        control.before('E71D853D3F617F4F947B092752CBAA1F', 'WayPoint_16826', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'E71D853D3F617F4F947B092752CBAA1F')
                                        control.before('05BB53E6C2D60CACB13C0B208FEC950E', 'WayPoint_16827', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '05BB53E6C2D60CACB13C0B208FEC950E')
                                        control.before('3CB007DD58A8F149C1FD9A3A0C4ADFE3', 'WayPoint_16828', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '3CB007DD58A8F149C1FD9A3A0C4ADFE3')
                                        control.waitBlendingDone(cc_client)

                                        control.before('C4B1CFE2506339243DC3C02210993CA7', 'Wait_16829', cc_client)
                                        time.sleep(0.100000)
                                        control.before('81BCEC15083AD7B1D03FF669C0331142', 'SetValue_16830', cc_client)
                                        B004 = B013
                                        control.before('CFA97CCDC3FC52AB0FAB9CCD49E0E09B', 'Break_16831', cc_client)
                                        break
                            elif ((control.before('61BCA532A76E743B9444236C24427E4C', 'Else If_16832', cc_client)) and (
                                    (B050 >= 23) and (B050 <= 25) and (B051 == 21) and (B048 == 8) and (B052 == 0) and (
                                    B053 == 3))):
                                pass
                                if ((control.before('7B59F4F55B5EF1580F7E09B9A97EED7E', 'If_16833', cc_client)) and (
                                (B050 == 23))):
                                    pass
                                    control.before('5BC16E5EED7A033DDD67945937EE30A3', 'SetValue_21593', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('D42A59B2A713CE3294FBE89C85B22F16', 'MoveL_16834', cc_client)):
                                        pass
                                        control.before('13DE3083EC24AC558C4C8FA73234E623', 'WayPoint_16836', cc_client)
                                        cc_client.wayPoint2([-684.175, 607.079, 540.059, 0.008, 0.001, 90.007],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [143.135, -15.771, 63.133, 0.005, 101.091, 75.630],
                                                            "TCP_08", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '13DE3083EC24AC558C4C8FA73234E623')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('33C28E5C28111B770CBE5C96866480CE', 'MoveJ_16837', cc_client)):
                                        pass
                                        control.before('99CC8E0B8D1FA3C53BE5043ABB99B396', 'WayPoint_16838', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '99CC8E0B8D1FA3C53BE5043ABB99B396')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('B6CFD8FFD1E490616BCF238D788E8D8F', 'MoveL_16839', cc_client)):
                                        pass
                                        control.before('F63F123F37210E5129A83AF2AA17C1E8', 'WayPoint_21596', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'F63F123F37210E5129A83AF2AA17C1E8')
                                        control.before('C4E595AD428F1522C6BAC3C0C5B3072E', 'WayPoint_16840', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'C4E595AD428F1522C6BAC3C0C5B3072E')
                                        control.before('5254CD205AC9FA886D8BF84B0DE92E74', 'WayPoint_16841', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '5254CD205AC9FA886D8BF84B0DE92E74')
                                        control.waitBlendingDone(cc_client)

                                        control.before('AE1DE51C35BFB92DA13C2AB036BF693D', 'Wait_16842', cc_client)
                                        time.sleep(0.100000)
                                        control.before('061CDAAECF2C7A7161AEA24D0D9C06FC', 'SetValue_16843', cc_client)
                                        B004 = B013
                                        control.before('828052D5DD5886B4E90D4481EC2BB2BA', 'Break_16844', cc_client)
                                        break
                                elif ((control.before('9F7A56F272385028C8F5AFFEBD4D0669', 'Else If_16845',
                                                      cc_client)) and ((B050 == 24))):
                                    pass
                                    control.before('D548A628793CBBF900A26BBE7B34022D', 'SetValue_21594', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('5B18490CC1227F64912469CEED8DBB44', 'MoveL_16846', cc_client)):
                                        pass
                                        control.before('9D1C53E40DBB1CF670913949149FE4FD', 'WayPoint_16848', cc_client)
                                        cc_client.wayPoint2([-104.111, 607.190, 539.971, 0.004, 0.006, 89.998],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [101.093, 16.153, 94.971, 0.005, 101.187, 33.596], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '9D1C53E40DBB1CF670913949149FE4FD')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('78C9C29799301CA334F868D2E3F11686', 'MoveJ_16849', cc_client)):
                                        pass
                                        control.before('1D76E9C33826D2A497A7ED5BB11B4C17', 'WayPoint_16850', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '1D76E9C33826D2A497A7ED5BB11B4C17')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('06274DD4E9E2E00773C7AF32247D8D8B', 'MoveL_16851', cc_client)):
                                        pass
                                        control.before('7EBB245366A2B08A07E7630A79FB9641', 'WayPoint_21597', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '7EBB245366A2B08A07E7630A79FB9641')
                                        control.before('AAED4C46CAA2A8AB07BD32C2040703F3', 'WayPoint_16852', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'AAED4C46CAA2A8AB07BD32C2040703F3')
                                        control.before('36F1B13EC5FDBA73306F0B68074ECC5F', 'WayPoint_16853', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '36F1B13EC5FDBA73306F0B68074ECC5F')
                                        control.waitBlendingDone(cc_client)

                                        control.before('123F6E257940E81227F4E838BB3252D4', 'Wait_16854', cc_client)
                                        time.sleep(0.100000)
                                        control.before('2243D605C0900C237316E09BE64F321A', 'SetValue_16855', cc_client)
                                        B004 = B013
                                        control.before('9EA5BE04399F5CD1E1A61F1D7962611E', 'Break_16856', cc_client)
                                        break
                                elif ((control.before('71F9C1871962AEB42C34AD5C6CD4B325', 'Else If_16857',
                                                      cc_client)) and ((B050 == 25))):
                                    pass
                                    control.before('BA05BAE3F053B59B721E87A0DE82753D', 'SetValue_21595', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('B2A0EC8449347D7883A3D9835E45A63E', 'MoveL_16858', cc_client)):
                                        pass
                                        control.before('71E3D13B64FEDEA1BDD1BF770FF80F57', 'WayPoint_16860', cc_client)
                                        cc_client.wayPoint2([495.946, 607.164, 539.885, 0.004, 0.008, 90.000],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [45.569, -2.233, 78.525, -0.003, 99.250, -21.931], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '71E3D13B64FEDEA1BDD1BF770FF80F57')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('CA8080B1E831F7968D82379D38AE7129', 'MoveJ_16861', cc_client)):
                                        pass
                                        control.before('8E829CAFE0E85CFD670BA0CA25A3B716', 'WayPoint_16862', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '8E829CAFE0E85CFD670BA0CA25A3B716')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('72270703A23CA237E7E8CB2F4E2CAF17', 'MoveL_16863', cc_client)):
                                        pass
                                        control.before('4318502091B520C801DFCD7B0C12958A', 'WayPoint_21598', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '4318502091B520C801DFCD7B0C12958A')
                                        control.before('DE08AE67BF214BEF9F3AD526C14BD0E5', 'WayPoint_16864', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'DE08AE67BF214BEF9F3AD526C14BD0E5')
                                        control.before('D69C5A5D49CBE9DFF87F4D675DB230D1', 'WayPoint_16865', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'D69C5A5D49CBE9DFF87F4D675DB230D1')
                                        control.waitBlendingDone(cc_client)

                                        control.before('560416EFADE8515CA2973725C6BE5BF9', 'Wait_16866', cc_client)
                                        time.sleep(0.100000)
                                        control.before('1F25E0924E01EA523DFDA35E14EFD82B', 'SetValue_16867', cc_client)
                                        B004 = B013
                                        control.before('927D26C6E5018B8226DA5BEB8F19A23A', 'Break_16868', cc_client)
                                        break
                            elif ((control.before('A7358467CB3DCA072F7D667D28101C8E', 'Else If_22463', cc_client)) and (
                                    (B050 >= 23) and (B050 <= 25) and (B051 == 21) and (B048 == 8) and (B052 == 3) and (
                                    B053 == 3))):
                                pass
                                if ((control.before('2754B8F6AA2BE0A8D62974F0051CA2C6', 'If_22464', cc_client)) and (
                                (B050 == 23))):
                                    pass
                                    control.before('9A00F107D505A1C3529BBF40E2B65919', 'SetValue_22465', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('28104C78DF44D75E71E7159301D0D92A', 'MoveL_22466', cc_client)):
                                        pass
                                        control.before('E503AC2B6AA31497856C6ED71689B700', 'WayPoint_22467', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 1,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 50, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 20.000, 0, 0, 0, 0,
                                                              'E503AC2B6AA31497856C6ED71689B700')
                                        control.before('C240832321A5883A926E9BC69BEA7CBF', 'WayPoint_22468', cc_client)
                                        cc_client.wayPoint2([-684.175, 607.079, 540.059, 0.008, 0.001, 90.007],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [143.135, -15.771, 63.133, 0.005, 101.091, 75.630],
                                                            "TCP_08", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'C240832321A5883A926E9BC69BEA7CBF')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('BCC71F84F0956378F87FD732BD8CA718', 'MoveJ_22469', cc_client)):
                                        pass
                                        control.before('64438CA1E4E589A06F57AFDE9A34BBAC', 'WayPoint_22470', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '64438CA1E4E589A06F57AFDE9A34BBAC')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('EB046155BC22FDD7DCC2E5A3F0E2AF77', 'MoveL_22471', cc_client)):
                                        pass
                                        control.before('9ACBA734754C764ED4A77D583B5F78D2', 'WayPoint_22472', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '9ACBA734754C764ED4A77D583B5F78D2')
                                        control.before('31EB78403BF82E46BDC9C8919189FB82', 'WayPoint_22473', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '31EB78403BF82E46BDC9C8919189FB82')
                                        control.before('CF94C1F93BD652E75DE89882AE3E486B', 'WayPoint_22474', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'CF94C1F93BD652E75DE89882AE3E486B')
                                        control.waitBlendingDone(cc_client)

                                        control.before('1E6D1C39B787787B01EA31A96E9D94BD', 'Wait_22475', cc_client)
                                        time.sleep(0.100000)
                                        control.before('C9D9CDBC79692FAEB1B192C82EB84FD2', 'SetValue_22476', cc_client)
                                        B004 = B013
                                        control.before('F7D504D90EDB2CCCF2D218E179C734AA', 'Break_22477', cc_client)
                                        break
                                elif ((control.before('26AA172F2C8CE75E2C88CB4E234A44D0', 'Else If_22478',
                                                      cc_client)) and ((B050 == 24))):
                                    pass
                                    control.before('B786239B25A1D11A78A38CA1C37928E7', 'SetValue_22479', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('53872995EB45D0EA7501DA26B976573E', 'MoveL_22480', cc_client)):
                                        pass
                                        control.before('44D4389FDA6F35CB887FC4A9DE2BECD6', 'WayPoint_22481', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 1,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 50, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 20.000, 0, 0, 0, 0,
                                                              '44D4389FDA6F35CB887FC4A9DE2BECD6')
                                        control.before('F6194F669A417A0A039A71F166739EFC', 'WayPoint_22482', cc_client)
                                        cc_client.wayPoint2([-104.111, 607.190, 539.971, 0.004, 0.006, 89.998],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [101.093, 16.153, 94.971, 0.005, 101.187, 33.596], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'F6194F669A417A0A039A71F166739EFC')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('66B23898E733B44546DF46987A1C6CCF', 'MoveJ_22483', cc_client)):
                                        pass
                                        control.before('FD42566767961487B7101DFA173B6E8E', 'WayPoint_22484', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'FD42566767961487B7101DFA173B6E8E')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('A793E453E6DE3F7E790633B8CF19A775', 'MoveL_22485', cc_client)):
                                        pass
                                        control.before('BAD3B5DAA0661EFA4603BD89F4D19F61', 'WayPoint_22486', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'BAD3B5DAA0661EFA4603BD89F4D19F61')
                                        control.before('ACD13C6D049C8E3F60F7D6C983EE8939', 'WayPoint_22487', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'ACD13C6D049C8E3F60F7D6C983EE8939')
                                        control.before('ECF7F4EE4062AA8F59FB143CDA3447D4', 'WayPoint_22488', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'ECF7F4EE4062AA8F59FB143CDA3447D4')
                                        control.waitBlendingDone(cc_client)

                                        control.before('4ABB818D5540E72434B9E3F7DC25EDB7', 'Wait_22489', cc_client)
                                        time.sleep(0.100000)
                                        control.before('5534F9B7A9AE7C7A3BBACE4D34C3A572', 'SetValue_22490', cc_client)
                                        B004 = B013
                                        control.before('AA9C4C1BF6CDBC2D54F9CC20A84CEDC7', 'Break_22491', cc_client)
                                        break
                                elif ((control.before('26043EFA64BA3524D68907892F852C8C', 'Else If_22492',
                                                      cc_client)) and ((B050 == 25))):
                                    pass
                                    control.before('8D990BE739BEF8BD7BF326C8B2C14775', 'SetValue_22493', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('B928CCE86E12F48C2FBE3C946D3BD0C5', 'MoveL_22494', cc_client)):
                                        pass
                                        control.before('A1771D74215009BE67935D2E75D3C36D', 'WayPoint_22495', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 1,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 50, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 20.000, 0, 0, 0, 0,
                                                              'A1771D74215009BE67935D2E75D3C36D')
                                        control.before('E6EEC777FEFA7A54A309FF512A84F4BA', 'WayPoint_22496', cc_client)
                                        cc_client.wayPoint2([495.946, 607.164, 539.885, 0.004, 0.008, 90.000],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [45.569, -2.233, 78.525, -0.003, 99.250, -21.931], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'E6EEC777FEFA7A54A309FF512A84F4BA')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('2A9BDE12AE6A2C25D9C14D6DC3C5478D', 'MoveJ_22497', cc_client)):
                                        pass
                                        control.before('B141B30B26203D82412C78EF70D646B4', 'WayPoint_22498', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'B141B30B26203D82412C78EF70D646B4')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('D1D0798ADBDBA30807408F807EB27D30', 'MoveL_22499', cc_client)):
                                        pass
                                        control.before('EAD1FA26B915124042B9181B110BFA0B', 'WayPoint_22500', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'EAD1FA26B915124042B9181B110BFA0B')
                                        control.before('CE214F08FCB7540905682A3675871176', 'WayPoint_22501', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'CE214F08FCB7540905682A3675871176')
                                        control.before('E32A02F9A27D3AAAF9CD065C3F3B1B30', 'WayPoint_22502', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'E32A02F9A27D3AAAF9CD065C3F3B1B30')
                                        control.waitBlendingDone(cc_client)

                                        control.before('4257187DBF16B43094FF923F233B08D9', 'Wait_22503', cc_client)
                                        time.sleep(0.100000)
                                        control.before('131FFFBD637E19103CDDEED40BF3691B', 'SetValue_22504', cc_client)
                                        B004 = B013
                                        control.before('31DD036F09E523C919592A8B5EA9244C', 'Break_22505', cc_client)
                                        break
                            elif ((control.before('1BF606606D133CC8DC9F1BB670039773', 'Else If_21556', cc_client)) and (
                                    (B050 >= 23) and (B050 <= 25) and (B051 == 28) and (B048 == 8) and (B052 == 0) and (
                                    B053 == 3))):
                                pass
                                if ((control.before('37CE0F3E28CA29AD768D3702F793CD46', 'If_21557', cc_client)) and (
                                (B050 == 23))):
                                    pass
                                    if (control.before('47AD91BF4160F9059478C515D019D049', 'MoveL_21558', cc_client)):
                                        pass
                                        control.before('57C6725CC34FED69C1ECA5B6568A7125', 'WayPoint_21560', cc_client)
                                        cc_client.wayPoint2([-684.175, 607.079, 540.059, 0.008, 0.001, 90.007],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [143.135, -15.771, 63.133, 0.005, 101.091, 75.630],
                                                            "TCP_08", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '57C6725CC34FED69C1ECA5B6568A7125')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('C84D1668B514D61E117F1D2628195E6D', 'MoveJ_21561', cc_client)):
                                        pass
                                        control.before('FC277FB7E017D885223440D9B942B46C', 'WayPoint_21562', cc_client)
                                        cc_client.wayPoint2([-20.768, -617.204, 540.087, 0.008, -0.003, -89.985],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.744, 16.073, 94.903, 0.008, 101.168, 19.742], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'FC277FB7E017D885223440D9B942B46C')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('C0A362668155377BA4AB05EC604FAE71', 'MoveL_21563', cc_client)):
                                        pass
                                        control.before('9F69DECC70252A3D062267139F68FA4F', 'WayPoint_21564', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '9F69DECC70252A3D062267139F68FA4F')
                                        control.before('4C7395A7D6440455318EFD043D8E49E6', 'WayPoint_21565', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '4C7395A7D6440455318EFD043D8E49E6')
                                        control.waitBlendingDone(cc_client)

                                        control.before('33115B4230ED0F4448DDB8447F4AE97C', 'Wait_21566', cc_client)
                                        time.sleep(0.100000)
                                        control.before('26E21FA51DAD39A6A76564195F05D05C', 'SetValue_21567', cc_client)
                                        B004 = B013
                                        control.before('801F539E8AE932969AF627DECDE0C74A', 'Break_21568', cc_client)
                                        break
                                elif ((control.before('9AB1EBF80C7744C2A19017792AF83B96', 'Else If_21569',
                                                      cc_client)) and ((B050 == 24))):
                                    pass
                                    if (control.before('670328E7CF5581DC35DD01EF1E990AD7', 'MoveL_21570', cc_client)):
                                        pass
                                        control.before('DE04EAA29865FCB350436C203BADB3F9', 'WayPoint_21572', cc_client)
                                        cc_client.wayPoint2([-104.111, 607.190, 539.971, 0.004, 0.006, 89.998],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [101.093, 16.153, 94.971, 0.005, 101.187, 33.596], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'DE04EAA29865FCB350436C203BADB3F9')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('B184CA3AAB544F8E19275B68AAE6CF7E', 'MoveJ_21573', cc_client)):
                                        pass
                                        control.before('1BCDB2B6B218FE5F987037F4E278CB44', 'WayPoint_21574', cc_client)
                                        cc_client.wayPoint2([-20.768, -617.204, 540.087, 0.008, -0.003, -89.985],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.744, 16.073, 94.903, 0.008, 101.168, 19.742], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '1BCDB2B6B218FE5F987037F4E278CB44')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('3E118528CFC8AAE4B9F31CDA647288D5', 'MoveL_21575', cc_client)):
                                        pass
                                        control.before('A787146CF9FA84C91B882A70864097DE', 'WayPoint_21576', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'A787146CF9FA84C91B882A70864097DE')
                                        control.before('9AAA023F7E3BA7CF5F6808B73FB10839', 'WayPoint_21577', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '9AAA023F7E3BA7CF5F6808B73FB10839')
                                        control.waitBlendingDone(cc_client)

                                        control.before('43DA2EFC0499CBDC140DD75EF8B30B00', 'Wait_21578', cc_client)
                                        time.sleep(0.100000)
                                        control.before('BE95747C049C9B489BDD98C84C3A407B', 'SetValue_21579', cc_client)
                                        B004 = B013
                                        control.before('C36DDC231180B3D2BA49C64843985CC6', 'Break_21580', cc_client)
                                        break
                                elif ((control.before('52526C138AFD2CAAA51E3C6322F0B031', 'Else If_21581',
                                                      cc_client)) and ((B050 == 25))):
                                    pass
                                    if (control.before('E89E6D72ED28FF837A29EB6D6623D081', 'MoveL_21582', cc_client)):
                                        pass
                                        control.before('F55C53807B95D32CF561437106D7D4ED', 'WayPoint_21584', cc_client)
                                        cc_client.wayPoint2([495.946, 607.164, 539.885, 0.004, 0.008, 90.000],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [45.569, -2.233, 78.525, -0.003, 99.250, -21.931], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'F55C53807B95D32CF561437106D7D4ED')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('E891D8F9F0F4DD8773BECEDE1538E214', 'MoveJ_21585', cc_client)):
                                        pass
                                        control.before('83CEAB49858BE326069F18888F9FB731', 'WayPoint_21586', cc_client)
                                        cc_client.wayPoint2([-20.768, -617.204, 540.087, 0.008, -0.003, -89.985],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.744, 16.073, 94.903, 0.008, 101.168, 19.742], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '83CEAB49858BE326069F18888F9FB731')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('43FF01412E6F984E58E2D6DA07A290B4', 'MoveL_21587', cc_client)):
                                        pass
                                        control.before('05F83EDD01D45A8D4033D3E5B252D420', 'WayPoint_21588', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '05F83EDD01D45A8D4033D3E5B252D420')
                                        control.before('14B8D5B1D0B1632565761F8646EC8FD2', 'WayPoint_21589', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '14B8D5B1D0B1632565761F8646EC8FD2')
                                        control.waitBlendingDone(cc_client)

                                        control.before('9604CBB97208D1D50164D0A5954BB348', 'Wait_21590', cc_client)
                                        time.sleep(0.100000)
                                        control.before('B2AC00CE79FBD1D9DB8BA91BDF42A738', 'SetValue_21591', cc_client)
                                        B004 = B013
                                        control.before('C806E01E231A60913E17CD26E6B33E9A', 'Break_21592', cc_client)
                                        break
                            elif ((control.before('9AE28389A806F3AFE80B852491248F34', 'Else If_22506', cc_client)) and (
                                    (B050 >= 23) and (B050 <= 25) and (B051 == 28) and (B048 == 8) and (B052 == 3) and (
                                    B053 == 3))):
                                pass
                                if ((control.before('A110FBE7FAD28855470A8890077903C0', 'If_22507', cc_client)) and (
                                (B050 == 23))):
                                    pass
                                    if (control.before('D0F1F311F34F415934765371CD5E565E', 'MoveL_22508', cc_client)):
                                        pass
                                        control.before('368B28F02C6FFEB208C346FE2655E99D', 'WayPoint_22509', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 1,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 50, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 20.000, 0, 0, 0, 0,
                                                              '368B28F02C6FFEB208C346FE2655E99D')
                                        control.before('F40B189DFA17FDCD5C2A349A0D22B2E2', 'WayPoint_22510', cc_client)
                                        cc_client.wayPoint2([-684.175, 607.079, 540.059, 0.008, 0.001, 90.007],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [143.135, -15.771, 63.133, 0.005, 101.091, 75.630],
                                                            "TCP_08", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'F40B189DFA17FDCD5C2A349A0D22B2E2')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('2AC230AC2008CFA6612477A40AB069EC', 'MoveJ_22511', cc_client)):
                                        pass
                                        control.before('44A7D9EE0AA2E504CA9F97F41820ABD4', 'WayPoint_22512', cc_client)
                                        cc_client.wayPoint2([-20.768, -617.204, 540.087, 0.008, -0.003, -89.985],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.744, 16.073, 94.903, 0.008, 101.168, 19.742], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '44A7D9EE0AA2E504CA9F97F41820ABD4')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('C1CF363E709B5070007D4996701AB58A', 'MoveL_22513', cc_client)):
                                        pass
                                        control.before('277C8E2A549FEF25E730D194137EB485', 'WayPoint_22514', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '277C8E2A549FEF25E730D194137EB485')
                                        control.before('6426EABE407B74668E7AD5B44F128759', 'WayPoint_22515', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '6426EABE407B74668E7AD5B44F128759')
                                        control.waitBlendingDone(cc_client)

                                        control.before('738807247A67A56BCCEDB5AE034FCDA2', 'Wait_22516', cc_client)
                                        time.sleep(0.100000)
                                        control.before('07C6BF18CD31B71DF8F2B75A8DFDEBC0', 'SetValue_22517', cc_client)
                                        B004 = B013
                                        control.before('146F3DC037823D55976862874BBDCCDE', 'Break_22518', cc_client)
                                        break
                                elif ((control.before('DEC8A9F1D7B7DB895BBEAEA71F98497A', 'Else If_22519',
                                                      cc_client)) and ((B050 == 24))):
                                    pass
                                    if (control.before('C586FEA3E5B27B7C44B77D296F22296C', 'MoveL_22520', cc_client)):
                                        pass
                                        control.before('CDB88673CF4017EF925749A7D1BD9BBE', 'WayPoint_22521', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 1,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 50, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 20.000, 0, 0, 0, 0,
                                                              'CDB88673CF4017EF925749A7D1BD9BBE')
                                        control.before('DF21C9015C685D256225C09F2758D983', 'WayPoint_22522', cc_client)
                                        cc_client.wayPoint2([-104.111, 607.190, 539.971, 0.004, 0.006, 89.998],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [101.093, 16.153, 94.971, 0.005, 101.187, 33.596], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'DF21C9015C685D256225C09F2758D983')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('9B04EF20178DB39CA028F7E904A0225C', 'MoveJ_22523', cc_client)):
                                        pass
                                        control.before('AEFD60EBB5508F2E7BD697085184686D', 'WayPoint_22524', cc_client)
                                        cc_client.wayPoint2([-20.768, -617.204, 540.087, 0.008, -0.003, -89.985],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.744, 16.073, 94.903, 0.008, 101.168, 19.742], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'AEFD60EBB5508F2E7BD697085184686D')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('0DCA39C2125A5426083D1769CE7F3F03', 'MoveL_22525', cc_client)):
                                        pass
                                        control.before('C34D8DC57DA5D11343392929FF7F7F05', 'WayPoint_22526', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'C34D8DC57DA5D11343392929FF7F7F05')
                                        control.before('83AB6EAE4F955EE5522E62830E6F28A1', 'WayPoint_22527', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '83AB6EAE4F955EE5522E62830E6F28A1')
                                        control.waitBlendingDone(cc_client)

                                        control.before('57EC728E564CACCB3F625132AADBB681', 'Wait_22528', cc_client)
                                        time.sleep(0.100000)
                                        control.before('05A1436A04D85D7F91AAF7AC5FFBAA79', 'SetValue_22529', cc_client)
                                        B004 = B013
                                        control.before('D171102BA7772410FE5A20A982773B55', 'Break_22530', cc_client)
                                        break
                                elif ((control.before('FD8A7445E0D48403C6B7D37183FA6437', 'Else If_22531',
                                                      cc_client)) and ((B050 == 25))):
                                    pass
                                    if (control.before('62825E686ECB0704841BE9A6148C9046', 'MoveL_22532', cc_client)):
                                        pass
                                        control.before('32DA4576CBB4AE11C6500D6081A9882E', 'WayPoint_22533', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 1,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 50, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 20.000, 0, 0, 0, 0,
                                                              '32DA4576CBB4AE11C6500D6081A9882E')
                                        control.before('6A6D9C826127ACE6556F7030CDE63CF6', 'WayPoint_22534', cc_client)
                                        cc_client.wayPoint2([495.946, 607.164, 539.885, 0.004, 0.008, 90.000],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [45.569, -2.233, 78.525, -0.003, 99.250, -21.931], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '6A6D9C826127ACE6556F7030CDE63CF6')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('4513951287D6B6E0F4A226F6AE8EE3D6', 'MoveJ_22535', cc_client)):
                                        pass
                                        control.before('C6D95255E5BCDC10FFA360EE6BF54258', 'WayPoint_22536', cc_client)
                                        cc_client.wayPoint2([-20.768, -617.204, 540.087, 0.008, -0.003, -89.985],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.744, 16.073, 94.903, 0.008, 101.168, 19.742], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'C6D95255E5BCDC10FFA360EE6BF54258')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('48F65889A452ADF10CE8BB293072AC14', 'MoveL_22537', cc_client)):
                                        pass
                                        control.before('011A5BF25B60446FE7284312763D30F3', 'WayPoint_22538', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '011A5BF25B60446FE7284312763D30F3')
                                        control.before('33D3DDD60BEA81A92990330C6E0DCAD7', 'WayPoint_22539', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '33D3DDD60BEA81A92990330C6E0DCAD7')
                                        control.waitBlendingDone(cc_client)

                                        control.before('DA6F641D6A0D5325B0D95C5D733589AA', 'Wait_22540', cc_client)
                                        time.sleep(0.100000)
                                        control.before('DA48516D1C9750AB81060194DC261F6E', 'SetValue_22541', cc_client)
                                        B004 = B013
                                        control.before('97E559BD6E058F4B7F40F8D207FD36A4', 'Break_22542', cc_client)
                                        break
                            elif ((control.before('61C1C1AA92662F2BBA77509623141F2F', 'Else If_16869', cc_client)) and (
                                    (B050 == 22) and (B051 == 21) and (B048 == 8) and (B053 == 3))):
                                pass
                                if ((control.before('194DE2150A6C1C28A4C200F098DC758C', 'If_16870', cc_client)) and (
                                        B052 == 1)):
                                    pass
                                    control.before('2B186F38DB38E3DE34AA213FAC89C8C4', 'SetValue_16871', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('EEE97F10D1667FFF3B04EE24874955D9', 'MoveL_16872', cc_client)):
                                        pass
                                        control.before('DD7B300C5A9847F37B5BF926FA55EE19', 'WayPoint_16873', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 500, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'DD7B300C5A9847F37B5BF926FA55EE19')
                                        control.before('494E80B6FA1CAFBDAEBF11B61B06194F', 'WayPoint_16874', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 1,
                                                              [0, 1, 0, 0, 0, 0], -820, -30, 550, 0, 0, 0, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '494E80B6FA1CAFBDAEBF11B61B06194F')
                                        control.before('E1E745BD0FED522250F32C3AAC9D8149', 'WayPoint_16875', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                              [1, 0, 1, 0, 0, 0], -820, 0.000, 550, 0, 0, 0, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 20.000, 0, 0, 0, 0,
                                                              'E1E745BD0FED522250F32C3AAC9D8149')
                                        control.before('BDAA55F31FC642D23BC9ECA1DA989D21', 'WayPoint_16876', cc_client)
                                        cc_client.wayPoint2([-549.970, -254.832, 539.909, 0.104, 0.051, -179.966],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-151.125, 16.364, 95.131, 0.118, 101.228, 51.364],
                                                            "TCP_08", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'BDAA55F31FC642D23BC9ECA1DA989D21')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('FD4E4765C6F86F6E6C8D84E5BA7DF0B1', 'MoveJ_16877', cc_client)):
                                        pass
                                        control.before('52E866C207510DA1B90768DEA03DF32A', 'WayPoint_16878', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '52E866C207510DA1B90768DEA03DF32A')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('9D49045D1B65A783A9CFFB346F974330', 'MoveL_16879', cc_client)):
                                        pass
                                        control.before('F812FBD3E93F3CA257391D91311CD33C', 'WayPoint_16880', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'F812FBD3E93F3CA257391D91311CD33C')
                                        control.before('016C428B13751CC22467A296CF1CA0B0', 'WayPoint_16881', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '016C428B13751CC22467A296CF1CA0B0')
                                        control.before('4F46439FB4C4D602C7CEF2136EE54823', 'WayPoint_16882', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '4F46439FB4C4D602C7CEF2136EE54823')
                                        control.waitBlendingDone(cc_client)

                                        control.before('E6310999EFFEE147EE9367974FF3F740', 'Wait_16883', cc_client)
                                        time.sleep(0.100000)
                                        control.before('080595473C906FE873AA7EA280975559', 'SetValue_16884', cc_client)
                                        B004 = B013
                                        control.before('2E53E46266EE215A2FF894FCE2F470DA', 'Break_16885', cc_client)
                                        break
                                elif ((control.before('652BBF903434F257437F1A1758BB4ABB', 'Else If_16886',
                                                      cc_client)) and (B052 == 2)):
                                    pass
                                    control.before('A5ABC52D9D63C2107E41BD16818976BD', 'SetValue_16887', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('A4607D1A741A8EDE9A9D999813AD052B', 'MoveL_16888', cc_client)):
                                        pass
                                        control.before('4B831A6895ED574817BE5AA110D4AEB5', 'WayPoint_16889', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 500, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '4B831A6895ED574817BE5AA110D4AEB5')
                                        control.before('4A39DE2B8B58F7A1B4225C9CFCAF3FBA', 'WayPoint_16890', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                              [1, 0, 1, 0, 0, 0], -820, 0.000, 550, 0, 0, 0, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 20.000, 0, 0, 0, 0,
                                                              '4A39DE2B8B58F7A1B4225C9CFCAF3FBA')
                                        control.before('2BF3A1F87E73217FD919C52F77646EBC', 'WayPoint_16891', cc_client)
                                        cc_client.wayPoint2([-549.970, -254.832, 539.909, 0.104, 0.051, -179.966],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-151.125, 16.364, 95.131, 0.118, 101.228, 51.364],
                                                            "TCP_08", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '2BF3A1F87E73217FD919C52F77646EBC')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('9A74F08F45CB68CD634152364187DA84', 'MoveJ_16892', cc_client)):
                                        pass
                                        control.before('5B23B78D856E1A02541629177DCFC705', 'WayPoint_16893', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '5B23B78D856E1A02541629177DCFC705')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('0679AC467027C7368389E3D19A6A57F9', 'MoveL_16894', cc_client)):
                                        pass
                                        control.before('E2A869A30C5C80931C83AD903498CDD5', 'WayPoint_16895', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'E2A869A30C5C80931C83AD903498CDD5')
                                        control.before('9C9CD3BDD2FE72C25F846EC32F7A880F', 'WayPoint_16896', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '9C9CD3BDD2FE72C25F846EC32F7A880F')
                                        control.before('53470A7D906F337F84EB95ED37C1F17D', 'WayPoint_16897', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '53470A7D906F337F84EB95ED37C1F17D')
                                        control.waitBlendingDone(cc_client)

                                        control.before('0B3306521E8F3D8B921AF8DDC8A35DA2', 'Wait_16898', cc_client)
                                        time.sleep(0.100000)
                                        control.before('F4908B4E29A11299454880AC9361C152', 'SetValue_16899', cc_client)
                                        B004 = B013
                                        control.before('74E6E0674CD67A924B9E8558A8DA6D07', 'Break_16900', cc_client)
                                        break
                                elif ((control.before('48C6B9414115D56D0CB624781C72282A', 'Else If_16901',
                                                      cc_client)) and (B052 == 3)):
                                    pass
                                    control.before('1AB05E7B2BE8C3ACD7DF1931712395F9', 'SetValue_16902', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('666DE1733061983CA2BD9F8D3404C4F7', 'MoveL_16903', cc_client)):
                                        pass
                                        control.before('0A3D6C60DF4AAE4AEFBB538A3A62ED7B', 'WayPoint_16904', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 1,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 80, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 20.000, 0, 0, 0, 0,
                                                              '0A3D6C60DF4AAE4AEFBB538A3A62ED7B')
                                        control.before('926EA0714D70FAC820369F69E6CE9CD9', 'WayPoint_16905', cc_client)
                                        cc_client.wayPoint2([-549.970, -254.832, 539.909, 0.104, 0.051, -179.966],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-151.125, 16.364, 95.131, 0.118, 101.228, 51.364],
                                                            "TCP_08", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '926EA0714D70FAC820369F69E6CE9CD9')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('163BD917D02BF92FEDCA59C545BCC74A', 'MoveJ_16906', cc_client)):
                                        pass
                                        control.before('85106632F88BC315AFF5B7239E696162', 'WayPoint_16907', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '85106632F88BC315AFF5B7239E696162')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('23CA4875A9A3403BDF13B4D96FFC521A', 'MoveL_16908', cc_client)):
                                        pass
                                        control.before('F42369514EFF34A7FFBCE7B051E31AD4', 'WayPoint_16909', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'F42369514EFF34A7FFBCE7B051E31AD4')
                                        control.before('AC7B744AB43C1165DE6DB0AB6D8BF7F2', 'WayPoint_16910', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'AC7B744AB43C1165DE6DB0AB6D8BF7F2')
                                        control.before('E23276F029E4E6B52030919E12E9CD67', 'WayPoint_16911', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'E23276F029E4E6B52030919E12E9CD67')
                                        control.waitBlendingDone(cc_client)

                                        control.before('0BA6452A18F1CDBC4040B90B992F8A9B', 'Wait_16912', cc_client)
                                        time.sleep(0.100000)
                                        control.before('22746603537B2866086CACB542E0214A', 'SetValue_16913', cc_client)
                                        B004 = B013
                                        control.before('33C9B5C7042662F60E32761B3127E25A', 'Break_16914', cc_client)
                                        break
                                else:
                                    pass
                                    control.before('3755BB504067FB44020A230975DC1722', 'SetValue_16916', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('7CE920755F3623316CF13D4A6EC06377', 'MoveL_16917', cc_client)):
                                        pass
                                        control.before('5C7EB3092E3B24FE5437AFEEF22E8084', 'WayPoint_16918', cc_client)
                                        cc_client.wayPoint2([-549.970, -254.832, 539.909, 0.104, 0.051, -179.966],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-151.125, 16.364, 95.131, 0.118, 101.228, 51.364],
                                                            "TCP_08", "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '5C7EB3092E3B24FE5437AFEEF22E8084')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('4C7DCD875044351C1FB66882B7F9B386', 'MoveJ_16919', cc_client)):
                                        pass
                                        control.before('2A94246F01C0237BC37368DEF5B8DBE9', 'WayPoint_16920', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '2A94246F01C0237BC37368DEF5B8DBE9')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('2EAF69B4F928AE79C7FAECAB50DB2E6B', 'MoveL_16921', cc_client)):
                                        pass
                                        control.before('FAF4F4CE80CA65CF9CD98E04BA1045C2', 'WayPoint_16922', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'FAF4F4CE80CA65CF9CD98E04BA1045C2')
                                        control.before('538524DD1D25ADE4774D5E2ADB2EB42E', 'WayPoint_16923', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '538524DD1D25ADE4774D5E2ADB2EB42E')
                                        control.before('3F248CE9E925EEEF86D33A15BB031F13', 'WayPoint_16924', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '3F248CE9E925EEEF86D33A15BB031F13')
                                        control.waitBlendingDone(cc_client)

                                        control.before('351CD5F2D12048FC537C842B6E710618', 'Wait_16925', cc_client)
                                        time.sleep(0.100000)
                                        control.before('2360C55347ADD87A1E53A48A4F1A3257', 'SetValue_16926', cc_client)
                                        B004 = B013
                                        control.before('A8C28FE29EEE0C1625B9331C91A132A0', 'Break_16927', cc_client)
                                        break
                            elif ((control.before('E25558658E9766E4BC79FA042C75EAEC', 'Else If_16928', cc_client)) and (
                                    (B050 == 28) and (B051 == 21) and (B048 == 8) and (B053 == 3))):
                                pass
                                control.before('BD2BF1E4D227E17AAB3625B32E09C2A2', 'SetValue_16929', cc_client)
                                Offset_Z_08 = 200
                                if (control.before('F223F531905EAC3844B9B82055FDA72F', 'MoveL_16932', cc_client)):
                                    pass
                                    control.before('6B1EAB77E9FBF8524EC4A39D73298F56', 'WayPoint_16931', cc_client)
                                    cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                          [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                          [0, 0, 1, 0, 0, 0], 0, 0, 200, 0, 0, 0, "TCP_08", "Base",
                                                          2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                          '6B1EAB77E9FBF8524EC4A39D73298F56')
                                    control.before('FFB7AE0520A3CCFA8DF21E8448B56004', 'WayPoint_16933', cc_client)
                                    cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                          [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                          [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                          Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08", "Base",
                                                          2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                          'FFB7AE0520A3CCFA8DF21E8448B56004')
                                    control.before('2962674BE19BC8BC9C460B1ED6AF4E0E', 'WayPoint_16934', cc_client)
                                    cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                          [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                          [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                          Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08", "Base",
                                                          2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                          '2962674BE19BC8BC9C460B1ED6AF4E0E')
                                    control.before('900C922319FE6A250B9F8C4D3F08E599', 'WayPoint_16935', cc_client)
                                    cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                          [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                          [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                          "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                          '900C922319FE6A250B9F8C4D3F08E599')
                                    control.waitBlendingDone(cc_client)

                                    control.before('0A3EC4B726F2ABF46BD65FF923A78AD8', 'Wait_16936', cc_client)
                                    time.sleep(0.100000)
                                    control.before('C3D79A4BF59D8DEEEBA1CEE874AA9FF1', 'SetValue_16937', cc_client)
                                    B004 = B013
                                    control.before('114F9EAF0663857E841875D265786275', 'Break_16938', cc_client)
                                    break
                            elif ((control.before('37C34445673B9F2EDF53AB1F0FC23439', 'Else If_16939', cc_client)) and (
                                    (B050 == 21) and (B051 >= 22) and (B051 <= 28) and (B048 == 8) and (B052 == 0))):
                                pass
                                if ((control.before('A395A5F60AADBF66ED855547775DBAB5', 'If_16940', cc_client)) and (
                                        (B051 == 22) and (B053 == 1 or B053 == 2))):
                                    pass
                                    control.before('9A57904198565935D8B9264C0D5F577A', 'SetValue_17125', cc_client)
                                    Offset_X_07 = -780
                                    if (control.before('19BC1DF3268177C946497DEA2FAFFC96', 'MoveL_16942', cc_client)):
                                        pass
                                        control.before('45E2F5E62328227C7A6BD0D03260A00C', 'WayPoint_16943', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '45E2F5E62328227C7A6BD0D03260A00C')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('BD1079342104E5B708A49FB743E905AB', 'MoveJ_16944', cc_client)):
                                        pass
                                        control.before('B5DCFF93C72CFD22D02A94361A13F378', 'WayPoint_16945', cc_client)
                                        cc_client.wayPoint2([-549.970, -254.832, 539.909, 0.104, 0.051, -179.966],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-151.125, 16.364, 95.131, 0.118, 101.228, 51.364],
                                                            "TCP_08", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'B5DCFF93C72CFD22D02A94361A13F378')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('0AEB50CE12AB7B724A95D9AF7AB7C635', 'MoveL_16946', cc_client)):
                                        pass
                                        control.before('09C0D7CA4BEFD87A2C669C2C424355FD', 'WayPoint_17126', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_07, Offset_Y_07, Offset_Z_07,
                                                              Offset_Rx_07, Offset_Ry_07, Offset_Rz_07, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '09C0D7CA4BEFD87A2C669C2C424355FD')
                                        control.before('37E58CD7780FECAC566E3F757E3C5AC5', 'WayPoint_16948', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '37E58CD7780FECAC566E3F757E3C5AC5')
                                        control.before('881C605C91402F60C73278F5B7B1703B', 'WayPoint_16949', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '881C605C91402F60C73278F5B7B1703B')
                                        control.waitBlendingDone(cc_client)

                                        control.before('BEA99E74DB0ED28B938848A110FC26C1', 'Wait_16950', cc_client)
                                        time.sleep(0.100000)
                                        control.before('0A09926147828D4995EB49245D0C6DEC', 'SetValue_16951', cc_client)
                                        B004 = B013
                                        control.before('B4F36534C3E4F3C6D9B584B95E490494', 'Break_16952', cc_client)
                                        break
                                elif ((control.before('081D1086BBD59924028B659EA8169A9B', 'Else If_16953',
                                                      cc_client)) and ((B051 == 22) and (B053 == 3))):
                                    pass
                                    if (control.before('A1D50FBC61D7CE1676131B4DEF5FDA60', 'MoveL_16954', cc_client)):
                                        pass
                                        control.before('C30F287A75C771DF05DB514A8D6F0301', 'WayPoint_16955', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'C30F287A75C771DF05DB514A8D6F0301')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('9252985BC737786B3A8C74C3BC870DC3', 'MoveJ_16956', cc_client)):
                                        pass
                                        control.before('23F22F06C3B6269E055163E5A25A059A', 'WayPoint_16957', cc_client)
                                        cc_client.wayPoint2([-549.970, -254.832, 539.909, 0.104, 0.051, -179.966],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-151.125, 16.364, 95.131, 0.118, 101.228, 51.364],
                                                            "TCP_08", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '23F22F06C3B6269E055163E5A25A059A')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('33B515AF2D35291C71D9D986C8C5F378', 'MoveL_16958', cc_client)):
                                        pass
                                        control.before('1E40DF55F1D83A9ED48B96DECF149B23', 'WayPoint_16959', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_07, Offset_Y_07, Offset_Z_07,
                                                              Offset_Rx_07, Offset_Ry_07, Offset_Rz_07, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '1E40DF55F1D83A9ED48B96DECF149B23')
                                        control.before('2363183FFEB06AAAB79F644EFB3F25EB', 'WayPoint_16960', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '2363183FFEB06AAAB79F644EFB3F25EB')
                                        control.before('C5B0D0D3F0F8E26B6F6F115DD0664D25', 'WayPoint_16961', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'C5B0D0D3F0F8E26B6F6F115DD0664D25')
                                        control.waitBlendingDone(cc_client)

                                        control.before('C0B53CC4824E6CD989621C3241AB8FDD', 'Wait_16962', cc_client)
                                        time.sleep(0.100000)
                                        control.before('A584D6A9EA172FF0D10C85D5E3455434', 'SetValue_16963', cc_client)
                                        B004 = B013
                                        control.before('4DAAE6C0253DB64F2B9B68FB87674B54', 'Break_16964', cc_client)
                                        break
                                elif ((control.before('836A0F0BC1BC9BCF14DE6A8247280C36', 'Else If_16965',
                                                      cc_client)) and ((B051 == 23) and (B053 == 3))):
                                    pass
                                    if (control.before('9B5D19921276B00F96F4DD84CE15F022', 'MoveL_16966', cc_client)):
                                        pass
                                        control.before('15A5EB58BAA4B7B5F18F92544DB67056', 'WayPoint_16967', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '15A5EB58BAA4B7B5F18F92544DB67056')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('5A5942093EF154C42AF1573B1321C409', 'MoveJ_16968', cc_client)):
                                        pass
                                        control.before('E5ED68E25AF0D6105D7BAFB0C290EB97', 'WayPoint_16969', cc_client)
                                        cc_client.wayPoint2([-684.175, 607.079, 540.059, 0.008, 0.001, 90.007],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [143.135, -15.771, 63.133, 0.005, 101.091, 75.630],
                                                            "TCP_08", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'E5ED68E25AF0D6105D7BAFB0C290EB97')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('E7FDBA6EBC1F39A258A0CB97CA2D7A7C', 'MoveL_16970', cc_client)):
                                        pass
                                        control.before('9B17C59A96B05FD43E63694BD491DFF5', 'WayPoint_16971', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '9B17C59A96B05FD43E63694BD491DFF5')
                                        control.before('2F667979C639D9A3888BD145840D1E76', 'WayPoint_16972', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '2F667979C639D9A3888BD145840D1E76')
                                        control.waitBlendingDone(cc_client)

                                        control.before('AFD4AE41A7BA0A9E48C51C3F25D80039', 'Wait_16973', cc_client)
                                        time.sleep(0.100000)
                                        control.before('A35F9F63421115B434B5938D711E0BEE', 'SetValue_16974', cc_client)
                                        B004 = B013
                                        control.before('42B1E24A20807C96DF4C266BAABDF9C0', 'Break_16975', cc_client)
                                        break
                                elif ((control.before('8EA8C369F2AA16712F5894FD7D3B84E0', 'Else If_16976',
                                                      cc_client)) and ((B051 == 24) and (B053 == 3))):
                                    pass
                                    if (control.before('FF7A1082B0E4067032B57653A138D465', 'MoveL_16977', cc_client)):
                                        pass
                                        control.before('186D69816FD5C2F7966316A7BB6EAE85', 'WayPoint_16978', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '186D69816FD5C2F7966316A7BB6EAE85')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('25450691E0076363A3AB462E2E9D4D57', 'MoveJ_16979', cc_client)):
                                        pass
                                        control.before('0D94584AAFDC34C10C287A196D1E95FF', 'WayPoint_16980', cc_client)
                                        cc_client.wayPoint2([-104.111, 607.190, 539.971, 0.004, 0.006, 89.998],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [101.093, 16.153, 94.971, 0.005, 101.187, 33.596], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '0D94584AAFDC34C10C287A196D1E95FF')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('CE46111A5B89A6A88049E178498751E3', 'MoveL_16981', cc_client)):
                                        pass
                                        control.before('6C5D6B9B5092836FFE74AE8EBA923EF1', 'WayPoint_16982', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '6C5D6B9B5092836FFE74AE8EBA923EF1')
                                        control.before('A92F7DF0DC7E53604C0B5BAC772073E0', 'WayPoint_16983', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'A92F7DF0DC7E53604C0B5BAC772073E0')
                                        control.waitBlendingDone(cc_client)

                                        control.before('8858AD2E8349EE137D17FD026C249FB7', 'Wait_16984', cc_client)
                                        time.sleep(0.100000)
                                        control.before('1E0BD8EF5AB755C5C58E2E7775305E9E', 'SetValue_16985', cc_client)
                                        B004 = B013
                                        control.before('262D32AB9051913A65C63D890D893D3D', 'Break_16986', cc_client)
                                        break
                                elif ((control.before('175894F4960D95962251A63B55CC4CBC', 'Else If_16987',
                                                      cc_client)) and ((B051 == 25) and (B053 == 3))):
                                    pass
                                    if (control.before('9D787A98213BDC0923B4DF58EEEA4D05', 'MoveL_16988', cc_client)):
                                        pass
                                        control.before('05F5EE9FB56B22653659797FE45FE540', 'WayPoint_16989', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '05F5EE9FB56B22653659797FE45FE540')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('063FB7243BB1299A73B125D23CC2973F', 'MoveJ_16990', cc_client)):
                                        pass
                                        control.before('9ED2DD8AD0100AF10C722B28431DEEB9', 'WayPoint_16991', cc_client)
                                        cc_client.wayPoint2([495.946, 607.164, 539.885, 0.004, 0.008, 90.000],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [45.569, -2.233, 78.525, -0.003, 99.250, -21.931], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '9ED2DD8AD0100AF10C722B28431DEEB9')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('62092EFB5769E8666097570EACFA0426', 'MoveL_16992', cc_client)):
                                        pass
                                        control.before('BF70EEAFB7B3C2E764F9E748062DABF2', 'WayPoint_16993', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'BF70EEAFB7B3C2E764F9E748062DABF2')
                                        control.before('782CC4F519B96BE83C8787BCE406373A', 'WayPoint_16994', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '782CC4F519B96BE83C8787BCE406373A')
                                        control.waitBlendingDone(cc_client)

                                        control.before('37926D4A95DC0C117258F46FC8418264', 'Wait_16995', cc_client)
                                        time.sleep(0.100000)
                                        control.before('4D046C5ECE7E35BF85A8A3AA40AC5799', 'SetValue_16996', cc_client)
                                        B004 = B013
                                        control.before('03A65B44EF76276978DD5AB72954B2AE', 'Break_16997', cc_client)
                                        break
                                elif ((control.before('6D644893F1600E2CEDA55A2716A25566', 'Else If_16998',
                                                      cc_client)) and ((B051 == 26) and (B053 == 3))):
                                    pass
                                    control.before('4D45E9BEC42EDE93CADEE19C84DA5E2F', 'SetValue_16999', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('850D5E933FC294CBC5733EF34CFD4CE1', 'MoveL_17000', cc_client)):
                                        pass
                                        control.before('0A5D6383F5AB8FC0E98C85440A3533BA', 'WayPoint_17001', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '0A5D6383F5AB8FC0E98C85440A3533BA')
                                        control.before('B27361692886D8705AAC1598F7105BB7', 'WayPoint_17002', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'B27361692886D8705AAC1598F7105BB7')
                                        control.before('1E170F40920DD2D9A2CD973E319E9A14', 'WayPoint_17003', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '1E170F40920DD2D9A2CD973E319E9A14')
                                        control.waitBlendingDone(cc_client)

                                        control.before('E7073CF857F7CC4DC1397998A245DD7D', 'Wait_17004', cc_client)
                                        time.sleep(0.100000)
                                        control.before('1E89CCE24CE30E8B0D58F7E21CA5E96B', 'SetValue_17005', cc_client)
                                        B004 = B013
                                        control.before('B972723DE0E531370B0CC4DF44471191', 'Break_17006', cc_client)
                                        break
                                elif ((control.before('EA9AFD8E6DF3AB04D00475D390079845', 'Else If_17007',
                                                      cc_client)) and ((B051 == 27) and (B053 == 3))):
                                    pass
                                    control.before('7E29F3A51696A0CC6FE10EDF93312B82', 'SetValue_17008', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('D9EE642FF37F12BE97E556C255308C06', 'MoveL_17009', cc_client)):
                                        pass
                                        control.before('ED6E787DC58EFE6F91C16955094563DF', 'WayPoint_17010', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'ED6E787DC58EFE6F91C16955094563DF')
                                        control.before('D49DC2964FC2248558F4EEEDBFEB8BE9', 'WayPoint_17011', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'D49DC2964FC2248558F4EEEDBFEB8BE9')
                                        control.before('8B2230926B91C70BE48386A9D02B6EDB', 'WayPoint_17012', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '8B2230926B91C70BE48386A9D02B6EDB')
                                        control.waitBlendingDone(cc_client)

                                        control.before('D815505578D88A80C009C6DDE35E9C7F', 'Wait_17013', cc_client)
                                        time.sleep(0.100000)
                                        control.before('DD6089B69B5BBED8030F4C88641D6A4F', 'SetValue_17014', cc_client)
                                        B004 = B013
                                        control.before('7CD105F8F53DA99C08A9FC1FCDC9C7D3', 'Break_17015', cc_client)
                                        break
                                elif ((control.before('9048B39B80CFCA9205410972C7A1009B', 'Else If_17016',
                                                      cc_client)) and ((B051 == 28) and (B053 == 3))):
                                    pass
                                    control.before('5571DA1C1FEA786EDEFDDC6AE40555C3', 'SetValue_17017', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('B4559AB93374616DDAC12AE1CACF8A24', 'MoveL_17018', cc_client)):
                                        pass
                                        control.before('FFDA806DC643372F707BD73A52422C30', 'WayPoint_17019', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'FFDA806DC643372F707BD73A52422C30')
                                        control.before('67743085A3747E08948084A6E0732DED', 'WayPoint_17020', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '67743085A3747E08948084A6E0732DED')
                                        control.before('B6F2870FE8A0412C2B6AC9DE82BFC1C5', 'WayPoint_17021', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'B6F2870FE8A0412C2B6AC9DE82BFC1C5')
                                        control.waitBlendingDone(cc_client)

                                        control.before('AFDEF1BE7C04013B8F42C50055053CA1', 'Wait_17022', cc_client)
                                        time.sleep(0.100000)
                                        control.before('6D5B91610676A1E1A3A23AC292CE4315', 'SetValue_17023', cc_client)
                                        B004 = B013
                                        control.before('BB061F11DAF8301EF527211649951345', 'Break_17024', cc_client)
                                        break
                            elif ((control.before('7D8ADB73E21703F35875B06888541244', 'Else If_17025', cc_client)) and (
                                    (B050 == 21) and (B051 >= 22) and (B051 <= 28) and (B048 == 8) and (B052 == 3))):
                                pass
                                if ((control.before('76606B71163733962E514FE7F9418436', 'If_17026', cc_client)) and (
                                        (B051 == 22) and (B053 == 1 or B053 == 2))):
                                    pass
                                    control.before('2E23044CD1536D69F1EC264AE32A2E69', 'SetValue_17127', cc_client)
                                    Offset_X_07 = -780
                                    if (control.before('FA5DA8CFBB2F108D9D68614F6F68ABE6', 'MoveL_17028', cc_client)):
                                        pass
                                        control.before('0FB3DF77A320555DAA8C5A6AA7E7DD0E', 'WayPoint_17029', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 200, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '0FB3DF77A320555DAA8C5A6AA7E7DD0E')
                                        control.before('C50EEF745CB70D5FD681F0DAE948D3DB', 'WayPoint_17030', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'C50EEF745CB70D5FD681F0DAE948D3DB')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('BB2247787FCA193FDCEC7C17C75ED713', 'MoveJ_17031', cc_client)):
                                        pass
                                        control.before('5B0DBD72E40ABC624E2583D964CDB9B6', 'WayPoint_17032', cc_client)
                                        cc_client.wayPoint2([-549.970, -254.832, 539.909, 0.104, 0.051, -179.966],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-151.125, 16.364, 95.131, 0.118, 101.228, 51.364],
                                                            "TCP_08", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '5B0DBD72E40ABC624E2583D964CDB9B6')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('6853898DF23EF9B1650CD6906426823E', 'MoveL_17033', cc_client)):
                                        pass
                                        control.before('DB3EE99155FEBE849CC027B7436954E7', 'WayPoint_17128', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_07, Offset_Y_07, Offset_Z_07,
                                                              Offset_Rx_07, Offset_Ry_07, Offset_Rz_07, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'DB3EE99155FEBE849CC027B7436954E7')
                                        control.before('7B5339AF2D26FACC574EBDB32089B735', 'WayPoint_17035', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '7B5339AF2D26FACC574EBDB32089B735')
                                        control.before('08C02395E58FB87ADF79C8BF6A8BE6E2', 'WayPoint_17036', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '08C02395E58FB87ADF79C8BF6A8BE6E2')
                                        control.waitBlendingDone(cc_client)

                                        control.before('3166758E725F106EE47A176862B7FBE7', 'Wait_17037', cc_client)
                                        time.sleep(0.100000)
                                        control.before('A4AF631D601FB6BFDFEB366E293D0C8B', 'SetValue_17038', cc_client)
                                        B004 = B013
                                        control.before('C0D2D05549C1500E3A6C53BE430948E7', 'Break_17039', cc_client)
                                        break
                                elif ((control.before('0A6771B46274416CBC965A7F5CE2898B', 'Else If_17040',
                                                      cc_client)) and ((B051 == 22) and (B053 == 3))):
                                    pass
                                    if (control.before('09ED2BA7A7E8DC81FB766824CEF52F85', 'MoveL_17041', cc_client)):
                                        pass
                                        control.before('F647BF4983ED0015128C4A5286166BEB', 'WayPoint_17042', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 200, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'F647BF4983ED0015128C4A5286166BEB')
                                        control.before('DA589C8147814B5BD8C1DBBB3F1B59D5', 'WayPoint_17043', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'DA589C8147814B5BD8C1DBBB3F1B59D5')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('78013EFB73BF90469DCE892D62C93C24', 'MoveJ_17044', cc_client)):
                                        pass
                                        control.before('8786824935609F1FEBEBF1142B1C2D54', 'WayPoint_17045', cc_client)
                                        cc_client.wayPoint2([-549.970, -254.832, 539.909, 0.104, 0.051, -179.966],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-151.125, 16.364, 95.131, 0.118, 101.228, 51.364],
                                                            "TCP_08", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '8786824935609F1FEBEBF1142B1C2D54')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('94FB35F3377A2DA9332734036243060E', 'MoveL_17046', cc_client)):
                                        pass
                                        control.before('2720BD32BDCA1E7C9CBD087EB06EAE3B', 'WayPoint_17047', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_07, Offset_Y_07, Offset_Z_07,
                                                              Offset_Rx_07, Offset_Ry_07, Offset_Rz_07, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '2720BD32BDCA1E7C9CBD087EB06EAE3B')
                                        control.before('E7E7B26C481031E5F69CAF973BED262C', 'WayPoint_17048', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'E7E7B26C481031E5F69CAF973BED262C')
                                        control.before('C1B864DA98BCA017B1D61114FDA66EE1', 'WayPoint_17049', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'C1B864DA98BCA017B1D61114FDA66EE1')
                                        control.waitBlendingDone(cc_client)

                                        control.before('E067EBA2F7E35EF3634E0B8C5E08053A', 'Wait_17050', cc_client)
                                        time.sleep(0.100000)
                                        control.before('EE32317B63034339F7AB4C83C6DC50CA', 'SetValue_17051', cc_client)
                                        B004 = B013
                                        control.before('3AA2523F349439DAE213CBC855B473F7', 'Break_17052', cc_client)
                                        break
                                elif ((control.before('BDC4A66CDFC27368FE6E08513EA96344', 'Else If_17053',
                                                      cc_client)) and ((B051 == 23) and (B053 == 3))):
                                    pass
                                    if (control.before('F464B640C686A5FB026F7F0F934E3CEA', 'MoveL_17054', cc_client)):
                                        pass
                                        control.before('A2918A37F2425EDED03E33E06A3ED995', 'WayPoint_17055', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 200, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'A2918A37F2425EDED03E33E06A3ED995')
                                        control.before('123B95E7599336102BF670FA920162C4', 'WayPoint_17056', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '123B95E7599336102BF670FA920162C4')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('A9A6937DFD9F86E70B5552AD2B29E467', 'MoveJ_17057', cc_client)):
                                        pass
                                        control.before('3975130682CC29BE38D598FFEC2D1D54', 'WayPoint_17058', cc_client)
                                        cc_client.wayPoint2([-684.175, 607.079, 540.059, 0.008, 0.001, 90.007],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [143.135, -15.771, 63.133, 0.005, 101.091, 75.630],
                                                            "TCP_08", "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '3975130682CC29BE38D598FFEC2D1D54')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('64C622E9A8AA711B5A4B3B2ED5F698F8', 'MoveL_17059', cc_client)):
                                        pass
                                        control.before('9B1A0C1EF6DE47CE10A4CA3390DBC413', 'WayPoint_17060', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '9B1A0C1EF6DE47CE10A4CA3390DBC413')
                                        control.before('FAD883B91932D07410E967E58424BB5A', 'WayPoint_17061', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'FAD883B91932D07410E967E58424BB5A')
                                        control.waitBlendingDone(cc_client)

                                        control.before('AD37ABB64820FD316D37779A397A6A10', 'Wait_17062', cc_client)
                                        time.sleep(0.100000)
                                        control.before('9645CF3E18CADA6C0419B9BE4AFD4E3F', 'SetValue_17063', cc_client)
                                        B004 = B013
                                        control.before('39755B000324861F686BC16C404C7722', 'Break_17064', cc_client)
                                        break
                                elif ((control.before('233AD3FAE9B0B74AD4167F4A48389E32', 'Else If_17065',
                                                      cc_client)) and ((B051 == 24) and (B053 == 3))):
                                    pass
                                    if (control.before('D78581E4E65B4DCC520E60CF0C72BFE0', 'MoveL_17066', cc_client)):
                                        pass
                                        control.before('7BB949B0C2E0FFB2E6A8B16EC64063B8', 'WayPoint_17067', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 200, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '7BB949B0C2E0FFB2E6A8B16EC64063B8')
                                        control.before('734FB52EB51E54B91C6C70EB7EEE4248', 'WayPoint_17068', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            '734FB52EB51E54B91C6C70EB7EEE4248')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('BBA5536C933B313A0D4CDD4C5DE61EB4', 'MoveJ_17069', cc_client)):
                                        pass
                                        control.before('7CEFECB1887B0AC20F74126A8156DB99', 'WayPoint_17070', cc_client)
                                        cc_client.wayPoint2([-104.111, 607.190, 539.971, 0.004, 0.006, 89.998],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [101.093, 16.153, 94.971, 0.005, 101.187, 33.596], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            '7CEFECB1887B0AC20F74126A8156DB99')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('01FDA40EA47F350C770E196557FB1D87', 'MoveL_17071', cc_client)):
                                        pass
                                        control.before('9196FC82968FD8B9AF316A527BCA8A80', 'WayPoint_17072', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '9196FC82968FD8B9AF316A527BCA8A80')
                                        control.before('808D416B79945E8DAEE303CE7E3B3501', 'WayPoint_17073', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '808D416B79945E8DAEE303CE7E3B3501')
                                        control.waitBlendingDone(cc_client)

                                        control.before('CA74D682D8CF4A96530CF605A0B9DCEC', 'Wait_17074', cc_client)
                                        time.sleep(0.100000)
                                        control.before('3D5B9F35CA185F37FB6162359B8C6F6C', 'SetValue_17075', cc_client)
                                        B004 = B013
                                        control.before('C0B317868DF646B17749BC2B8C9D60E4', 'Break_17076', cc_client)
                                        break
                                elif ((control.before('532D4A147651672C42368509032CE902', 'Else If_17077',
                                                      cc_client)) and ((B051 == 25) and (B053 == 3))):
                                    pass
                                    if (control.before('165401DE0B8CD129A9F6465F362CEB35', 'MoveL_17078', cc_client)):
                                        pass
                                        control.before('738E7A885F3FB344A598A723E323FE86', 'WayPoint_17079', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 200, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '738E7A885F3FB344A598A723E323FE86')
                                        control.before('AA02A5A9F2921A2520CF9D22E81F117C', 'WayPoint_17080', cc_client)
                                        cc_client.wayPoint2([-20.830, -617.173, 539.982, 0.011, 0.010, -89.990],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [-92.752, 16.068, 94.905, 0.011, 101.173, 19.740], "TCP_08",
                                                            "Base", 2000.000, 2500.000, 50.000, 1, 0, 0, 0, 0,
                                                            'AA02A5A9F2921A2520CF9D22E81F117C')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('EBFBE334E351905265EE05823F790AD1', 'MoveJ_17081', cc_client)):
                                        pass
                                        control.before('AA1081CCA5E2BC76A888F23483D0D477', 'WayPoint_17082', cc_client)
                                        cc_client.wayPoint2([495.946, 607.164, 539.885, 0.004, 0.008, 90.000],
                                                            [0, 0, 0, 0, 0, 0],
                                                            [45.569, -2.233, 78.525, -0.003, 99.250, -21.931], "TCP_08",
                                                            "Base", 100.000, 360.000, 50.000, 0, 1, 0, 0, 0,
                                                            'AA1081CCA5E2BC76A888F23483D0D477')
                                        control.waitBlendingDone(cc_client)

                                    if (control.before('11E556550889C21D6266013E15728248', 'MoveL_17083', cc_client)):
                                        pass
                                        control.before('B166034A1AD750BE4878C1C5473605ED', 'WayPoint_17084', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'B166034A1AD750BE4878C1C5473605ED')
                                        control.before('E0878E1C1E8D42DB22302EEA5C320CE1', 'WayPoint_17085', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'E0878E1C1E8D42DB22302EEA5C320CE1')
                                        control.waitBlendingDone(cc_client)

                                        control.before('D3F48C95576DE3AFAF0646BACD4F04D3', 'Wait_17086', cc_client)
                                        time.sleep(0.100000)
                                        control.before('8947D0792944232985C920C77E289BFD', 'SetValue_17087', cc_client)
                                        B004 = B013
                                        control.before('196481257B49285C03F9336A3DE46CFE', 'Break_17088', cc_client)
                                        break
                                elif ((control.before('4996510A6FC105761C849AA355A32B30', 'Else If_17089',
                                                      cc_client)) and ((B051 == 26) and (B053 == 3))):
                                    pass
                                    control.before('9122ABC991649EBA4451264FE9B75984', 'SetValue_17090', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('23D53CDAD9CFA37D17F8D11A7C1C8D15', 'MoveL_17091', cc_client)):
                                        pass
                                        control.before('1A972621E8E6F129E095DF5A96BE5F8C', 'WayPoint_47092', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 1,
                                                              [0, 1, 0, 0, 0, 0], 0, -8, 0, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '1A972621E8E6F129E095DF5A96BE5F8C')
                                        control.before('1A972621E8E6F129E095DF5A96BE5F9C', 'WayPoint_17092', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 200, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '1A972621E8E6F129E095DF5A96BE5F9C')
                                        control.before('2859099854AB452230AF62C902969CCF', 'WayPoint_17093', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '2859099854AB452230AF62C902969CCF')
                                        control.before('43C826B6B128FBD7BDDC7171110A5D2F', 'WayPoint_17094', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              '43C826B6B128FBD7BDDC7171110A5D2F')
                                        control.before('E88838A5CDB494644D549FE3B14FC411', 'WayPoint_17095', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              'E88838A5CDB494644D549FE3B14FC411')
                                        control.waitBlendingDone(cc_client)

                                        control.before('CEF1F840AD1A2A22C9E7D7658A1D2BD2', 'Wait_17096', cc_client)
                                        time.sleep(0.100000)
                                        control.before('33753D12AAB7A701227D51E775119C6A', 'SetValue_17097', cc_client)
                                        B004 = B013
                                        control.before('4DEFBC43987DBA8E2E4F9E80A0CE611E', 'Break_17098', cc_client)
                                        break
                                elif ((control.before('DE77001319011C785F95B6B0C2D89CBE', 'Else If_17099',
                                                      cc_client)) and ((B051 == 27) and (B053 == 3))):
                                    pass
                                    control.before('0BD8D8920EFC50D98386BC9A4E8155D9', 'SetValue_17100', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('68317D27A77AA75C2F06E61BBADB85EE', 'MoveL_17101', cc_client)):
                                        pass
                                        control.before('1A972621E8E6F129E095DF5A96BE5F7C', 'WayPoint_47102', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 1,
                                                              [0, 1, 0, 0, 0, 0], 0, -8, 0, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '1A972621E8E6F129E095DF5A96BE5F7C')
                                        control.before('3D6B38DCB9A7E8FEADA7F5C41B2278BB', 'WayPoint_17102', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 200, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '3D6B38DCB9A7E8FEADA7F5C41B2278BB')
                                        control.before('CEF674773986D4679C430E88F5056418', 'WayPoint_17103', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'CEF674773986D4679C430E88F5056418')
                                        control.before('F6765BDFAB6F571123665B66CF892922', 'WayPoint_17104', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'F6765BDFAB6F571123665B66CF892922')
                                        control.before('5775BBEEB7CBC5F37E2D4AB71887BD78', 'WayPoint_17105', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '5775BBEEB7CBC5F37E2D4AB71887BD78')
                                        control.waitBlendingDone(cc_client)

                                        control.before('F6C8424E0064924926347BF4A40B1B02', 'Wait_17106', cc_client)
                                        time.sleep(0.100000)
                                        control.before('29081D72A48D5F167B9BC57FBA73E6FA', 'SetValue_17107', cc_client)
                                        B004 = B013
                                        control.before('9D3F35B396A3C9B92736D6E51B9AB419', 'Break_17108', cc_client)
                                        break
                                elif ((control.before('93871A4C333ACC3CDEB90EA481138E04', 'Else If_17109',
                                                      cc_client)) and ((B051 == 28) and (B053 == 3))):
                                    pass
                                    control.before('E6268BA22A139DFB85248E575EB3BF45', 'SetValue_17110', cc_client)
                                    Offset_Z_08 = 200
                                    if (control.before('18EC438740FBC7EAD20A26C0C1D91FAB', 'MoveL_17111', cc_client)):
                                        pass
                                        control.before('A888C4E13B3DEC47378DB109E89C34ED', 'WayPoint_17112', cc_client)
                                        cc_client.WayPointRel(1, 0, [0.000, 0.000, 0.000, 0.000, 0.000, 0.000],
                                                              [0.000, 0.000, 0.000, 0.000, 0.000, 0.000], 0,
                                                              [0, 0, 1, 0, 0, 0], 0, 0, 200, 0, 0, 0, "TCP_08", "Base",
                                                              2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              'A888C4E13B3DEC47378DB109E89C34ED')
                                        control.before('3C03C699979457C458357A48B3339E91', 'WayPoint_17113', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_08, Offset_Y_08, Offset_Z_08,
                                                              Offset_Rx_08, Offset_Ry_08, Offset_Rz_08, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 50.000, 0, 0, 0, 0,
                                                              '3C03C699979457C458357A48B3339E91')
                                        control.before('F322014913AE4EF438221014E6B48006', 'WayPoint_17114', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], Offset_X_05, Offset_Y_05, Offset_Z_05,
                                                              Offset_Rx_05, Offset_Ry_05, Offset_Rz_05, "TCP_08",
                                                              "Base", 2000.000, 2500.000, 5.000, 0, 0, 0, 0,
                                                              'F322014913AE4EF438221014E6B48006')
                                        control.before('37FCE3D84237E3C7EDED8470E4E56455', 'WayPoint_17115', cc_client)
                                        cc_client.WayPointRel(1, 0, [5.498, 450.006, 649.855, 179.992, -0.011, -90.708],
                                                              [89.297, 24.593, 113.137, 0.008, 91.467, 0.005], 0,
                                                              [1, 1, 1, 1, 1, 1], D006, D007, D008, D009, D010, D011,
                                                              "TCP_08", "Base", 2000.000, 2500.000, 0.000, 0, 0, 0, 0,
                                                              '37FCE3D84237E3C7EDED8470E4E56455')
                                        control.waitBlendingDone(cc_client)

                                        control.before('F0B213725014E17A0BEC33B590108CEF', 'Wait_17116', cc_client)
                                        time.sleep(0.100000)
                                        control.before('7F2A9E3E69975CA04A419C48E97E5A6B', 'SetValue_17117', cc_client)
                                        B004 = B013
                                        control.before('E38C3EB8544BCC3BEAF4C47F4707B610', 'Break_17118', cc_client)
                                        break
                    if ((control.before('ED340928D576A477BD5C865F46D76A04', 'If_17129', cc_client)) and (B004 == B013)):
                        pass
                        control.before('BA879E900AEFA8F1FC82A9480940FB07', 'SetValue_17130', cc_client)
                        B048 = B049
                        control.before('476C35A6C79957365D1000DF7D7DD209', 'SetValue_17131', cc_client)
                        B050 = B051
                        control.before('8E19E7BE4DA23896D671C4333143AE55', 'SetValue_17132', cc_client)
                        B052 = B053
            # thread sleep
            break
    except Exception as e:
        errmsg = 'thread:' + str(control.thread_id) + '.cmdID:' + control.curCmd + '  msg:\n' + str(
            (traceback.format_exc()))
        cc_client.sendScriptError(errmsg)


######################################
Func_Move1(sleeptime, cc_client, control)
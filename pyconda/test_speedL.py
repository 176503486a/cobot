#!/usr/bin/env python
# -*- encoding: utf-8 -*-
'''
@Desc: 测试 Servo 10003 和 8892 端口功能
'''
import os.path as osp
import socket
import sys
import threading
import time


project = osp.dirname(osp.abspath(__file__))

  
def cnt(ip='127.0.0.1', port=10003):
  try:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((ip, port))
    return s
  except socket.error as err:
    print(err)
    sys.exit(1)
    
def send_recv(client, cmd=None):
  with threading.Lock():   
    client.send(cmd.encode())
    if client.getpeername()[1] == 10003:
      return
    res = client.recv(1024*1000).decode("utf-8","ignore")
    res = res.split(",")
    if len(res)<3:
      sys.exit(1)
    elif "Fail" == res[1]:
      pass
    else:
      return res



def test_speedl(ip, times=10):
  client = cnt(ip, 10003)
  while times >0:
    send_recv(client, 'SpeedL,0,-10,-10,-10,0,0,0,200,10,0.5,;')
    time.sleep(0.003)
    # print(1)
    times -= 1
  
   
if __name__ == "__main__":
  
  ip2="192.168.56.105"
  test_speedl(ip2, 1000)




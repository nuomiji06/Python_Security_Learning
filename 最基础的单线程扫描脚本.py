#写一个最基础的单线程扫描脚本。
#输入一个IP（比如 127.0.0.1）和一个端口（比如 8080），写 try...except 捕获异常。如果连接成功，打印“端口开放”；如果报错，打印“端口关闭”。
import socket

# 接收用户输入
ip = input("请输入目标IP：")
port = int(input("请输入目标端口："))

# 创建TCP套接字
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.settimeout(1)  # 1秒超时，避免长时间卡顿

try:
    sock.connect((ip, port))
    print("端口开放")
except Exception:
    print("端口关闭")
finally:
    sock.close()

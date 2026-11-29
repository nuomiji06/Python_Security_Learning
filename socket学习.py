#学 import socket。理解TCP连接。
#用 socket.socket(socket.AF_INET, socket.SOCK_STREAM) 写一段代码，尝试连接 www.baidu.com 的 80 端口（HTTP），打印连接成功。
import socket

tcp_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    tcp_socket.connect(("www.baidu.com", 80))
    print("TCP 连接建立成功")

    # 构造HTTP请求报文（TCP只传字节，字符串必须转成bytes）
    http_request = b"GET / HTTP/1.1\r\nHost: www.baidu.com\r\nConnection: close\r\n\r\n"
    # 第3步：发送数据
    tcp_socket.send(http_request)

    # 循环接收响应，一次最多读取1024字节
    response = b""
    while True:
        data = tcp_socket.recv(1024)
        if not data:  # 对方断开连接，数据接收完毕
            break
        response += data

    # 打印响应开头部分
    print("收到的响应开头：")
    print(response.decode("utf-8", errors="ignore")[:300])

except Exception as e:
    print("出错啦：", e)

finally:
    tcp_socket.close()

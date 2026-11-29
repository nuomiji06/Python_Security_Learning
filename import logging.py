#学 import logging，把 print 换成 logging.info() 或 logging.error()。
#这是写专业安全工具的第一步。
import socket
import logging

# level=logging.INFO：设置日志最低输出等级
# 等级顺序：DEBUG < INFO < WARNING < ERROR < CRITICAL
# INFO 及以上才会打印；DEBUG 会被忽略
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# 输入目标 IP 和端口
ip = input("请输入目标 IP：")
port = int(input("请输入目标端口："))

# 创建 TCP 套接字
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.settimeout(1)  # 超时 1 秒，防止卡死

try:
    sock.connect((ip, port))
    # logging.info：输出普通正常日志
    logging.info("端口开放")
except Exception:
    # logging.error：输出错误日志
    logging.error("端口关闭")
finally:
    # 不管成功失败，都关闭套接字，释放资源
    sock.close()

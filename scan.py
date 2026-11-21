#学 argparse 库，让脚本支持命令行传参。
import argparse
parser = argparse.ArgumentParser(description="简易扫描工具")

# 必填位置参数
parser.add_argument("host", help="目标主机")
# 可选参数
parser.add_argument("-p", "--port", type=int, default=80, help="端口，默认 80")
parser.add_argument("--timeout", type=int, default=3, help="超时时间")
parser.add_argument("--scan", action="store_true", help="是否开启扫描")

args = parser.parse_args()

print("目标：", args.host)
print("端口：", args.port)
print("超时：", args.timeout)
print("扫描：", args.scan)
"""单线程扫1个端口很快，但扫100个端口就会非常慢。
学 import threading，
或者直接用更简单的 from concurrent.futures import ThreadPoolExecutor（推荐这个，新手友好），
把昨天写的扫描逻辑放进多线程里执行。"""
"""完善周二的脚本。让脚本支持用户输入IP、起始端口和结束端口。加入 argparse 命令行参数。"""
import socket
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed

# 单个端口的扫描逻辑（线程执行的最小任务单元）
def scan_port(ip: str, port: int) -> tuple[int, bool]:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    try:
        sock.connect((ip, port))
        return (port, True)
    except Exception:
        return (port, False)
    finally:
        sock.close()

if __name__ == "__main__":
    # 创建命令行参数解析器
    parser = argparse.ArgumentParser(description="端口扫描工具")
    parser.add_argument("-i", "--ip", help="目标IP地址")
    parser.add_argument("-s", "--start", type=int, help="起始端口")
    parser.add_argument("-e", "--end", type=int, help="结束端口")
    parser.add_argument("-t", "--threads", type=int, default=50, help="最大并发线程数（默认50）")
    # 解析命令行参数
    args = parser.parse_args()

    # 使用命令行参数或默认值
    target_ip = args.ip if args.ip else input("请输入目标IP：")
    start_port = args.start if args.start is not None else int(input("请输入起始端口："))
    end_port = args.end if args.end is not None else int(input("请输入结束端口："))

    # 生成待扫描的端口范围
    port_range = range(start_port, end_port + 1)
    # 最大并发线程数：30-100 比较均衡，越大越快但占用资源越多
    MAX_WORKERS = args.threads

    print(f"\n开始扫描 {target_ip} 的端口 {start_port}-{end_port}...\n")

    # 线程池上下文：自动创建/销毁线程，不用手动管理
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        # 批量提交所有扫描任务
        future_tasks = [executor.submit(scan_port, target_ip, port) for port in port_range]

        # 任务完成一个就输出一个（不用按端口顺序等待）
        for future in as_completed(future_tasks):
            port, is_open = future.result()
            if is_open:
                print(f"[+] 端口 {port} 开放")

    print("\n扫描完成！")

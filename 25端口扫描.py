import socket

target_ip = "192.168.12.128"
target_port = 25

print(f"[*] 正在连接 {target_ip}:{target_port} ...")
try:
    # 创建 socket，设置 3 秒超时
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(3)
    s.connect((target_ip, target_port))
    print("[+] 连接成功！")
    
    # 发送一个换行符，尝试触发服务端的响应
    s.send(b"\r\n")
    
    # 接收对方返回的数据（Banner）
    banner = s.recv(1024)
    print(f"[+] 返回数据: {banner}")
    
    if not banner:
        print("[-] 连接上了，但对方没有返回任何数据（说明可能是假响应/防火墙欺骗）。")
        
    s.close()
except Exception as e:
    print(f"[-] 连接失败或超时: {e}")
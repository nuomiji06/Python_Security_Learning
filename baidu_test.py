import requests

url = "https://www.baidu.com"
headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}

resp = requests.get(url, headers=headers, timeout=10)

print("状态码:", resp.status_code)

# 百度页面声明可能是 UTF-8，但用 apparent_encoding 更稳妥，避免中文乱码
resp.encoding = resp.apparent_encoding
print("网页源码:")
print(resp.text[:500])  # 打印前 500 个字符
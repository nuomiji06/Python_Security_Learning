#写脚本。用 requests 访问 https://www.baidu.com，用正则提取标题。
import requests
import re

def extract_baidu_title():
    url = "https://www.baidu.com"
    # 模拟浏览器请求头，避免被反爬策略拦截
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    }

    try:
        # 发送 GET 请求，设置超时时间
        resp = requests.get(url, headers=headers, timeout=10)
        # 自动识别页面编码，解决中文乱码问题
        resp.encoding = resp.apparent_encoding
        html = resp.text

        # 正则匹配 <title> 标签内的文本
        # .*? 非贪婪匹配；re.IGNORECASE 兼容标签大小写；re.DOTALL 允许 . 匹配换行符
        pattern = r"<title>(.*?)</title>"
        res = re.search(pattern, html, re.IGNORECASE | re.DOTALL)

        if res:
            title = res.group(1).strip()
            print(f"提取到的页面标题：{title}")
            return title
        else:
            print("未在页面中找到 title 标签")
            return None

    except requests.exceptions.RequestException as e:
        print(f"请求失败，错误信息：{e}")
        return None

if __name__ == "__main__":
    extract_baidu_title()

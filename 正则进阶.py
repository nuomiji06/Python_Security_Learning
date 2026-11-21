import re
import requests
from urllib.parse import urljoin

# 1. 设置请求头
headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}

# 2. 获取百度首页 HTML
url = "https://www.baidu.com"
response = requests.get(url, headers=headers, timeout=10)

if response.status_code != 200:
    print("请求失败：", response.status_code)
    exit()

html = response.text

# 3. 正则提取 href
pattern = re.compile(r'<a[^>]*href=["\'](.*?)["\']', re.IGNORECASE)
raw_links = pattern.findall(html)

# 4. 清洗、补全、去重
cleaned = []
seen = set()
for link in raw_links:
    link = link.strip()
    if not link or link.startswith("#") or link.startswith("javascript:"):
        continue
    full = urljoin(url, link)
    if full not in seen:
        seen.add(full)
        cleaned.append(full)

# 5. 输出
print(f"原始匹配 {len(raw_links)} 条，清洗去重后 {len(cleaned)} 条\n")
for i, link in enumerate(cleaned, 1):
    print(f"{i:3d}. {link}")
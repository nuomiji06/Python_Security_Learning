#学用 requests.post() 发送数据。学 json.loads() 解析 JSON 返回包。
import requests
import json

url = "https://httpbin.org/post"
payload = {"username": "admin", "password": "123456"}
headers = {"User-Agent":"MyApp/1.0"}

try:
    resp = requests.post(url, json=payload, headers=headers, timeout=10)
    resp.raise_for_status()  # 检查请求是否成功
    try:
        result = json.loads(resp.text)  # 解析 JSON 返回包
    except json.JSONDecodeError as e:
        print("返回不是合法 JSON：", e)
        print("原始内容前200字符：", resp.text[:200])
        raise  # 重新抛出异常以便外层捕获
    print("code:",result.get("code"))
    print("json:",result.get("json"))
    print(json.dumps(result, indent=4, ensure_ascii=False))  # 美化输出 JSON
except requests.exceptions.Timeout:
    print("请求超时，请检查网络连接或服务器状态。")
except requests.exceptions.ConnectionError:
    print("连接错误，请检查网络连接或服务器状态。")
except requests.exceptions.HTTPError as e:
    print("HTTP 错误：", e)
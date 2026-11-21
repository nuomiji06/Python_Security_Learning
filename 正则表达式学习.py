#本机 Python：学 import re。掌握 re.search() 和 re.findall()，学习 \d、\w 等常用元字符。
import re

text = "a_bc123 hello! 456 test5_789 x"

# \d 数字
res1 = re.search(r"\d", text)
print("\\d 第一个数字：", res1.group())
print("\\d 所有数字：", re.findall(r"\d", text))

# \w 字母、数字、下划线
res2 = re.search(r"\w", text)
print("\\w 第一个单词字符：", res2.group())
print("\\w 所有单词字符片段：", re.findall(r"\w+", text))

# . 任意单个字符（除换行）
res3 = re.search(r".", text)
print(". 第一个任意字符：", res3.group())

# + 至少1次
print("\\d+ 连续数字：", re.findall(r"\d+", text))

# * 0次或多次
print("a\\w* 以a开头后面跟着0或多个单词字符：", re.findall(r"a\w*", text))

# ? 0次或1次
print("te?st：", re.findall(r"te?st", text))

# () 分组
res4 = re.search(r"(\w+?)(\d+)", text)#在量词后面加一个 `?`，就变成非贪婪（懒惰）：能少匹配就少匹配，满足规则就停下
print("分组全部：", res4.group())
print("分组第1组：", res4.group(1))
print("分组第2组：", res4.group(2))

# [] 字符集
print("[0-9a-z] 小写字母和数字：", re.findall(r"[0-9a-z]", text))

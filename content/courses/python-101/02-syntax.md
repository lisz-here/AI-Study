---
title: 基础语法
weight: 20
description: 变量、条件、循环、函数——把指令写清楚。
---

## 本节目标

掌握 Python 最常用的语法结构，能读懂并写出短程序。

## 1. 变量与类型

```python
name = "AI Ability"   # 字符串 str
age = 3               # 整数 int
price = 9.9           # 浮点数 float
is_open = True        # 布尔 bool

print(name, age, price, is_open)
```

## 2. 条件判断

```python
score = 85

if score >= 90:
    print("优秀")
elif score >= 60:
    print("及格")
else:
    print("继续加油")
```

## 3. 循环

```python
# for 循环
for i in range(1, 6):
    print(i)

# while 循环
n = 3
while n > 0:
    print(n)
    n -= 1
```

## 4. 函数

```python
def greet(name: str) -> str:
    return f"你好，{name}！"

print(greet("同学"))
```

## 小练习

1. 写一个函数 `is_even(n)`，判断数字是否为偶数
2. 用循环打印 1~20 中所有偶数
3. 写一个函数，根据分数返回等级（A/B/C/D）

## 下一节

[实战作业 →](../03-project/)

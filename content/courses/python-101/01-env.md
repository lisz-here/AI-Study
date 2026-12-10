---
title: 环境搭建
weight: 10
description: 安装 Python 与编辑器，跑通第一个程序。
---

## 本节目标

装好 Python 和 VS Code，运行你的第一个 `hello, world`。

## 1. 安装 Python

1. 访问 [python.org/downloads](https://www.python.org/downloads/) 下载最新稳定版
2. 安装时勾选 **Add Python to PATH**
3. 验证安装：

```bash
python --version
# 或
python3 --version
```

## 2. 安装编辑器

推荐 [Visual Studio Code](https://code.visualstudio.com/)：

1. 安装 VS Code
2. 安装扩展 **Python**（Microsoft 官方出品）
3. 新建文件 `hello.py`，输入：

```python
print("hello, world")
```

4. 终端运行：

```bash
python hello.py
```

## 3. 常见问题

| 问题 | 解决 |
|------|------|
| `command not found: python` | 安装时未勾选 Add to PATH，重新安装或手动配置环境变量 |
| 运行无输出 | 确认文件已保存，且在文件所在目录执行命令 |

## 小练习

写一个程序，依次输出你的名字、今天的心情、以及一个 emoji。

## 下一节

[基础语法 →](../02-syntax/)

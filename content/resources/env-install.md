---
title: 环境安装说明
description: 分系统的 Python 与开发工具安装步骤。
weight: 20
---

## 通用准备

| 工具 | 用途 | 下载 |
|------|------|------|
| Python 3.11+ | 运行课程代码 | [python.org](https://www.python.org/downloads/) |
| VS Code | 编辑代码 | [code.visualstudio.com](https://code.visualstudio.com/) |
| Git（可选） | 版本管理 | [git-scm.com](https://git-scm.com/) |

## Windows

1. 安装 Python 时勾选 **Add Python to PATH**
2. 打开 PowerShell 验证：

```powershell
python --version
```

3. VS Code 安装后安装扩展：**Python**、**Chinese (Simplified)**（可选）

## macOS

```bash
# 推荐用 Homebrew
brew install python
code .   # 在项目目录用 VS Code 打开
```

验证：

```bash
python3 --version
```

## Linux（Debian/Ubuntu）

```bash
sudo apt update
sudo apt install -y python3 python3-pip
```

## 验证清单

- [ ] `python --version` 能输出版本号
- [ ] VS Code 能打开 `.py` 文件并语法高亮
- [ ] 能运行上一节的 `hello.py`

遇到问题请先看 [FAQ](../faq/)，仍无法解决可在课程群反馈（附上报错截图）。

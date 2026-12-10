---
title: 实战作业
weight: 30
description: 完成一个命令行待办事项工具，串起全部知识点。
---

## 作业目标

综合运用变量、条件、循环与函数，完成一个**命令行待办清单（Todo List）**。

## 功能要求

程序启动后循环显示菜单，支持：

1. **添加**待办事项
2. **查看**全部待办（带序号，标记完成状态）
3. **完成**某一项（标记为已完成）
4. **退出**

## 参考结构

```python
def show_menu():
    print("==== Todo ====")
    print("1. 添加")
    print("2. 查看")
    print("3. 完成")
    print("4. 退出")

def main():
    todos = []  # 每项: {"title": str, "done": bool}
    while True:
        show_menu()
        choice = input("请选择: ")
        if choice == "1":
            title = input("标题: ")
            todos.append({"title": title, "done": False})
        elif choice == "2":
            for i, t in enumerate(todos, 1):
                mark = "✓" if t["done"] else " "
                print(f"{i}. [{mark}] {t['title']}")
        elif choice == "3":
            idx = int(input("序号: ")) - 1
            if 0 <= idx < len(todos):
                todos[idx]["done"] = True
        elif choice == "4":
            break

if __name__ == "__main__":
    main()
```

## 评分标准

| 标准 | 权重 |
|------|------|
| 四个功能全部可用 | 50% |
| 代码结构清晰、函数拆分合理 | 30% |
| 边界处理（无效输入不崩溃） | 20% |

## 提交方式

将源码文件上传至课程作业区，文件名：`姓名_todo.py`。

## 扩展挑战（选做）

- 支持删除待办
- 支持保存到文件，下次启动恢复
- 用颜色区分完成状态

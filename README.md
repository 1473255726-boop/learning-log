# 学习python

所有 Python 学习代码都直接放在 `D:\学习python` 根目录，Git 仓库也在这里。

## 目录结构

```
D:\学习python\
├─ 每日日记.py          # 运行一次，生成 notes\当天日期.md
├─ Gemini5.py           # 所有代码和练习都直接放在根目录
├─ 001.py
├─ notes\               # 每天的学习日志
├─ templates\           # 日记模板
├─ scripts\             # 旧脚本（可选）
├─ README.md
└─ .git\                # Git 仓库
```

## 每天怎么用

1. 运行 `每日日记.py`：
   ```powershell
   python "D:\学习python\每日日记.py"
   ```
   它会在 `notes\` 里生成当天的 `YYYY-MM-DD.md`。
2. 在 `D:\学习python` 根目录直接新建 `.py` 文件写代码（例如 `Gemini6.py`）。
3. 在 PyCharm 里提交和推送：`Ctrl+K` 提交，`Ctrl+Shift+K` 推送。

## 命名约定

| 前缀 | 用途 | 例子 |
|---|---|---|
| `learn_序号_主题.py` | 跟教程写的 | `learn_01_hello.py` |
| `exercise_序号_题目.py` | 练习题 | `exercise_01_fizzbuzz.py` |
| `GeminiN.py` | 用 AI 辅助练习的代码 | `Gemini5.py` |

规则只有一条：**一个文件只放一个主题**。

## Git

- 仓库根目录：`D:\学习python`
- 远程仓库：https://github.com/1473255726-boop/learning-log.git
- 分支：`main`

常用命令：

```powershell
cd D:\学习python
git status
git add .
git commit -m "day x: 今天学了什么"
git push
```

## 不要提交

- `.venv/`、`__pycache__/`（已在 `.gitignore` 排除）
- 密码、token、API key

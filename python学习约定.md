# Python 学习代码约定

所有 `.py` 文件直接放在 `D:\学习python` 根目录，不再按日期建子文件夹。

## 命名

| 前缀 | 用途 | 例子 |
|---|---|---|
| `learn_序号_主题.py` | 跟着教程/书写的代码 | `learn_03_loops.py` |
| `exercise_序号_题目.py` | 练习题 | `exercise_02_fizzbuzz.py` |
| `GeminiN.py` | 用 AI 辅助练习的代码 | `Gemini5.py` |
| `note.py` | 临时试验 | `note.py` |

规则：**一个文件只放一个主题**。

## 文件头写一行注释

```python
# 2026-12-17 练习：for 循环 + 累加
```

## 不要提交

- `.venv/`、`__pycache__/`
- 密码、token、API key

# -*- coding: utf-8 -*-
"""
每天生成学习日志。

用法：
    python 每日日记.py
    python 每日日记.py --open

所有 .py 文件都直接放在本文件所在的目录：D:\学习python
"""

from datetime import date
from pathlib import Path
import os
import sys

# 项目根目录 = 本文件所在目录（D:\学习python）
ROOT = Path(__file__).resolve().parent


def main() -> None:
    today = date.today().isoformat()
    note_dir = ROOT / "notes"
    note_path = note_dir / f"{today}.md"
    template = ROOT / "templates" / "daily.md"

    note_dir.mkdir(parents=True, exist_ok=True)

    if not note_path.exists():
        if template.exists():
            content = template.read_text(encoding="utf-8").replace("{{DATE}}", today)
        else:
            content = f"# {today} 学习日志\n"
        note_path.write_text(content, encoding="utf-8")
        print(f"[OK] 已创建日记：{note_path}")
    else:
        print(f"[..] 今天已有日记：{note_path}")

    print()
    print(f"[OK] 代码目录：{ROOT}")
    print("今天要做的：")
    print(f"  1. 打开 {note_path} 写学习日志")
    print(f"  2. 直接在 {ROOT} 里新建 .py 文件写代码")
    print("     例如：Gemini6.py、练习2.py、learn_01_xxx.py")

    if "--open" in sys.argv:
        os.startfile(note_path)


if __name__ == "__main__":
    main()

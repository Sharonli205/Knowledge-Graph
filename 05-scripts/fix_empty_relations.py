#!/usr/bin/env python3
"""Append an explicit note under '## 关系' when a card has no controlled edge.

Mechanical hygiene only: it never invents relations.
"""
import argparse
import re
from pathlib import Path

NEW_ROOT = Path(__file__).resolve().parents[1]
NOTE = "本章未出现适用的受控谓词关系；待谓词扩展或相关对象建卡后补写。"


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(NEW_ROOT))
    parser.add_argument("paths", nargs="*")
    args = parser.parse_args(argv)
    root = Path(args.root)
    units = root / "03-knowledge/units"
    targets = [root / p for p in args.paths] if args.paths else sorted(units.glob("*/*.md"))
    fixed = 0
    for card in targets:
        text = card.read_text(encoding="utf-8")
        if "## 关系" not in text:
            continue
        head, _, tail = text.partition("## 关系")
        if re.search(r"^- `", tail, re.M):
            continue
        if NOTE in tail:
            continue
        body = tail.rstrip("\n")
        body = body.rstrip()
        new = head + "## 关系\n\n" + (body.strip() + "\n\n" if body.strip() else "") + NOTE + "\n"
        card.write_text(new, encoding="utf-8")
        fixed += 1
    print(f"relations-note added: {fixed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

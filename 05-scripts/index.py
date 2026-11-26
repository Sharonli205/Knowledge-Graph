#!/usr/bin/env python3
"""Build 03-knowledge/units/_index.json and a readable index.md."""
import argparse
import json
from collections import Counter
from pathlib import Path

from validate import parse_frontmatter
from migrate_types import TYPES

NEW_ROOT = Path(__file__).resolve().parents[1]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Rebuild the KU index.")
    parser.add_argument("--root", default=str(NEW_ROOT))
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)
    root = Path(args.root)
    units = root / "03-knowledge/units"

    records = []
    counts = Counter()
    for card in sorted(units.glob("*/*.md")):
        fm, err = parse_frontmatter(card.read_text(encoding="utf-8"))
        if err:
            continue
        t = fm.get("type")
        if not t:
            continue
        counts[t] += 1
        records.append({
            "path": card.relative_to(units).as_posix(),
            "type": t,
            "sub_type": fm.get("sub_type"),
            "title": fm.get("title"),
            "name_en": fm.get("name_en"),
            "evidence_status": fm.get("evidence_status"),
            "confidence": fm.get("confidence"),
        })

    payload = {
        "version": 1,
        "counts": {t: counts.get(t, 0) for t in TYPES},
        "total": len(records),
        "units": records,
    }
    (units / "_index.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = ["# 知识元索引", "", f"共 {len(records)} 条。", "", "| 类型 | 数量 |", "|---|---:|"]
    for t in TYPES:
        lines.append(f"| `{t}` | {counts.get(t, 0)} |")
    lines.append(f"| **合计** | **{len(records)}** |")
    lines.append("")
    lines.append("| 卡片 | 类型 | 子类型 | 标题 | 状态 | 置信 |")
    lines.append("|---|---|---|---|---|---|")
    for r in records:
        title = str(r["title"] or "").replace("|", "\\|")
        lines.append(
            f"| [{r['path']}]({r['path']}) | `{r['type']}` | `{r['sub_type']}` | {title} "
            f"| `{r['evidence_status']}` | `{r['confidence']}` |"
        )
    lines.append("")
    (units / "index.md").write_text("\n".join(lines), encoding="utf-8")

    if not args.quiet:
        print(json.dumps({"total": len(records), "counts": payload["counts"]}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

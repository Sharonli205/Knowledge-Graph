#!/usr/bin/env python3
"""Build a per-chapter index of existing cards for coverage auditing."""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from validate import parse_frontmatter

NEW_ROOT = Path(__file__).resolve().parents[1]


def parse_registry(path):
    entries = {}
    current = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith("  ") and not line.startswith("    ") and line.strip().endswith(":"):
            current = line.strip()[:-1]
            entries[current] = {}
        elif current and line.startswith("    ") and ":" in line:
            k, v = line.strip().split(":", 1)
            entries[current][k.strip()] = v.strip().strip('"')
    return entries


def main():
    root = NEW_ROOT
    registry = parse_registry(root / "02-sources/registry.yml")
    units = root / "03-knowledge/units"
    by_chapter = defaultdict(list)
    anomalies = []
    for card in sorted(units.glob("*/*.md")):
        fm, err = parse_frontmatter(card.read_text(encoding="utf-8"))
        if err:
            anomalies.append({"card": card.relative_to(units).as_posix(), "error": err})
            continue
        sources = fm.get("sources") or []
        doc_ids = [s.get("doc_id") for s in sources if isinstance(s, dict) and s.get("doc_id")]
        if not doc_ids:
            anomalies.append({"card": card.relative_to(units).as_posix(), "error": "no doc_id"})
            continue
        for doc_id in doc_ids:
            if doc_id not in registry:
                anomalies.append({"card": card.relative_to(units).as_posix(), "error": f"unknown doc_id {doc_id}"})
                continue
            by_chapter[doc_id].append({
                "card": card.relative_to(units).as_posix(),
                "title": fm.get("title"),
                "name_en": fm.get("name_en"),
                "type": fm.get("type"),
                "sub_type": fm.get("sub_type"),
            })

    out = root / "04-processing/migration/coverage"
    out.mkdir(parents=True, exist_ok=True)
    payload = {
        "chapters": {},
        "anomalies": anomalies,
    }
    for doc_id, e in registry.items():
        cards = by_chapter.get(doc_id, [])
        payload["chapters"][doc_id] = {
            "title_zh": e.get("title_zh"),
            "volume": e.get("volume"),
            "chapter": e.get("chapter"),
            "count": len(cards),
            "by_type": dict(Counter(c["type"] for c in cards)),
            "cards": cards,
        }
    (out / "existing-by-chapter.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = ["# 现有卡片按章索引", "", "| 章 | 标题 | 卡片数 | 类型分布 |", "|---|---|---:|---|"]
    for doc_id, e in registry.items():
        info = payload["chapters"][doc_id]
        dist = ", ".join(f"{k} {v}" for k, v in sorted(info["by_type"].items()))
        title = str(e.get("title_zh", "")).replace("|", "\\|")
        lines.append(f"| `{doc_id}` | {title} | {info['count']} | {dist} |")
    lines.append("")
    lines.append(f"异常：{len(anomalies)} 条。")
    (out / "existing-by-chapter.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps({"chapters": len(registry), "cards": sum(v["count"] for v in payload["chapters"].values()), "anomalies": len(anomalies)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

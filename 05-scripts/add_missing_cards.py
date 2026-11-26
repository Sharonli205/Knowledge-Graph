#!/usr/bin/env python3
"""Create KDS cards + evidence from a reviewed JSONL batch.

Each input row:
{
  "type": "term", "sub_type": "classification",
  "name_zh": "智人", "name_en": "homo-sapiens",
  "summary": "...", "quote": "原文逐字...",
  "doc_id": "ch01", "source_span": "L59",
  "claim_scope": "basic_fact"
}
"""
import argparse
import json
import re
import unicodedata
from pathlib import Path

from migrate_types import NEW_SUBTYPES

NEW_ROOT = Path(__file__).resolve().parents[1]


def slugify(value, fallback):
    value = unicodedata.normalize("NFKD", str(value or ""))
    value = value.encode("ascii", "ignore").decode("ascii").lower()
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value or fallback


def yaml(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)
    return json.dumps(str(value), ensure_ascii=False)


def cell(value):
    return ("" if value is None else str(value)).replace("\n", " ").replace("|", "\\|").strip()


def main(argv=None):
    parser = argparse.ArgumentParser(description="Add missing KDS cards from a reviewed JSONL batch.")
    parser.add_argument("--input", required=True)
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)

    rows = [json.loads(line) for line in Path(args.input).read_text(encoding="utf-8").splitlines() if line.strip()]
    created = 0
    skipped = 0
    errors = []
    for r in rows:
        t = r.get("type")
        st = r.get("sub_type")
        if t not in NEW_SUBTYPES or st not in NEW_SUBTYPES[t]:
            errors.append((r.get("name_zh"), t, st))
            continue
        slug = slugify(r.get("name_en"), r.get("name_zh"))
        card = NEW_ROOT / "03-knowledge/units" / t / f"{slug}.md"
        evidence = NEW_ROOT / "03-knowledge/evidence" / t / f"{slug}.md"
        if card.exists():
            skipped += 1
            continue
        card.parent.mkdir(parents=True, exist_ok=True)
        evidence.parent.mkdir(parents=True, exist_ok=True)

        fm = [
            "---",
            f"title: {yaml(r.get('name_zh') + '（' + r.get('name_en', '') + '）')}",
            f"name_en: {yaml(r.get('name_en'))}",
            f"type: {yaml(t)}",
            f"sub_type: {yaml(st)}",
            "sources:",
            f"  - citation: {yaml('《世界设计史》' + r.get('doc_id', ''))}",
            f"    location: {yaml(r.get('source_span', '—'))}",
            f"    doc_id: {yaml(r.get('doc_id', 'unknown'))}",
            "created: 2026-11-12",
            "updated:",
            "  - date: 2026-11-12",
            "    note: 覆盖审计补建；结构建卡，语义待复核",
            f"aliases: {json.dumps([r.get('name_en', ''), r.get('name_zh', '')], ensure_ascii=False)}",
            "status: active",
            "conflicts: []",
            "evidence_status: source_backed",
            "confidence: medium",
            "links: []",
            f"location: {yaml(r.get('location', ''))}",
            "---",
            "",
            f"# {r.get('name_zh')}",
            "",
            "## 描述",
            "",
            r.get("summary") or "",
            "",
            "**English:** 未核（迁移；待翻译）。",
            "",
            "## 知识主体",
            "",
            f"- **来源陈述**：{r.get('quote', '')}",
            "",
            "## 来源语境",
            "",
            f"- 《世界设计史》{r.get('doc_id', '')}，{r.get('source_span', '—')}",
            "",
            "## 关系",
            "",
            "（暂无）",
            "",
        ]
        card.write_text("\n".join(fm).rstrip() + "\n", encoding="utf-8")

        ev = [
            f"# 证据：{r.get('name_zh')}",
            "",
            "| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |",
            "|---|---|---|---|---|---|---|---|---|",
            f"| evd-{slug}-001 | {t}/{slug} | 摘要 | {cell(r.get('doc_id'))} | {cell(r.get('source_span'))} "
            f"| {cell(r.get('quote'))} | {cell(r.get('claim_scope', 'basic_fact'))} | book_world-design-history | — |",
            "",
        ]
        evidence.write_text("\n".join(ev) + "\n", encoding="utf-8")
        created += 1

    if not args.quiet:
        print(json.dumps({"created": created, "skipped": skipped, "errors": errors}, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Render KDS cards + 9-column evidence tables from a JSON payload.

Mechanical only. Every semantic decision (type, sub_type, admission, fields,
quotes, relations) is supplied by the agent in the payload; this script just
writes the controlled format so that validate.py stays green.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from migrate_types import TYPES, NEW_SUBTYPES  # noqa: E402

NEW_ROOT = Path(__file__).resolve().parents[1]
HEADER = "| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |"


def q(text):
    return str(text).replace('"', '\\"')


def render_card(c, today):
    lines = ["---"]
    zh = c["title_zh"]
    en = c["name_en"]
    title = zh if en.lower() in zh.lower() else f"{zh}（{en}）"
    lines.append(f'title: "{q(title)}"')
    lines.append(f'name_en: "{q(c["name_en"])}"')
    lines.append(f'type: {c["type"]}')
    if c.get("sub_type"):
        lines.append(f'sub_type: {c["sub_type"]}')
    lines.append("sources:")
    lines.append(f'  - citation: "{q(c["citation"])}"')
    lines.append(f'    location: "{q(c["source_location"])}"')
    lines.append(f'    doc_id: {c["doc_id"]}')
    lines.append(f"created: {today}")
    lines.append("updated:")
    lines.append(f"  - date: {today}")
    lines.append(f'    note: "建卡；{q(c.get("note", "逐段阅读本章后新建"))}"')
    if c.get("aliases"):
        lines.append("aliases: [" + ", ".join(f'"{q(a)}"' for a in c["aliases"]) + "]")
    lines.append("status: active")
    lines.append("conflicts: []")
    if c.get("links"):
        lines.append("links: [" + ", ".join(f'"{q(x)}"' for x in c["links"]) + "]")
    else:
        lines.append("links: []")
    if c.get("place"):
        lines.append(f'location: "{q(c["place"])}"')
    lines.append("---")
    lines.append("")
    lines.append(f'# {c["title_zh"]}')
    lines.append("")
    lines.append("## 描述")
    lines.append("")
    lines.append(c["desc_zh"])
    lines.append("")
    lines.append(f'**English:** {c["desc_en"]} `machine_translated` draft; not independently verified.')
    lines.append("")
    lines.append("## 知识主体")
    lines.append("")
    if c.get("body_intro"):
        lines.append(c["body_intro"])
        lines.append("")
    lines.append("| 字段 | 值 |")
    lines.append("|---|---|")
    for row in c["fields"]:
        lines.append(f"| {row[0]} | {row[1]} |")
    lines.append("")
    lines.append("## 来源语境")
    lines.append("")
    lines.append(c["context"])
    lines.append("")
    if c.get("evaluation"):
        lines.append("## 评价与争议")
        lines.append("")
        lines.append(c["evaluation"])
        lines.append("")
    lines.append("## 关系")
    lines.append("")
    groups = {}
    for rel in c.get("relations", []):
        groups.setdefault(rel[0], []).append(rel)
    if not groups:
        lines.append("本章未出现可用的受控谓词关系；待相关对象建卡后补写。")
        lines.append("")
    for group, rels in groups.items():
        lines.append(f"**{group}**")
        for _, pred, direction, label, path, note in rels:
            lines.append(f"- `{pred}`（{direction}）：[{label}]({path})。{note}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_evidence(c, today):
    lines = [f'# 证据：{c["title_zh"]}', "", HEADER, "|---|---|---|---|---|---|---|---|---|"]
    for i, ev in enumerate(c["evidence"], 1):
        field, span, quote, scope = ev
        quote = str(quote).replace("|", "／")
        field = str(field).replace("|", "／")
        span = str(span).replace("|", "／")
        lines.append(
            f'| evd-{c["slug"]}-{i:03d} | units/{c["type"]}/{c["slug"]} | {field} | {c["doc_id"]} '
            f"| {span} | {quote} | {scope} | book_world-design-history | — |"
        )
    lines.append("")
    lines.append("> 引文为本章 `full.md` 逐字原文；OCR 讹字照录，以〔〕标注疑误。")
    lines.append("")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("payload")
    parser.add_argument("--root", default=str(NEW_ROOT))
    parser.add_argument("--date", default="2026-11-18")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    root = Path(args.root)
    units = root / "03-knowledge/units"
    evidence = root / "03-knowledge/evidence"
    payload = json.loads(Path(args.payload).read_text(encoding="utf-8"))

    written, skipped, problems = [], [], []
    for c in payload["cards"]:
        errs = []
        if c["type"] not in TYPES:
            errs.append(f'bad type {c["type"]}')
        elif c.get("sub_type") and c["sub_type"] not in NEW_SUBTYPES[c["type"]]:
            errs.append(f'bad sub_type {c["sub_type"]} for {c["type"]}')
        for key in ("slug", "title_zh", "name_en", "desc_zh", "desc_en", "fields", "context", "evidence", "source_location", "citation", "doc_id"):
            if not c.get(key):
                errs.append(f"missing {key}")
        if errs:
            problems.append({"slug": c.get("slug"), "errors": errs})
            continue
        card_path = units / c["type"] / f'{c["slug"]}.md'
        ev_path = evidence / c["type"] / f'{c["slug"]}.md'
        if card_path.exists():
            skipped.append(card_path.relative_to(root).as_posix())
            continue
        written.append(card_path.relative_to(root).as_posix())
        if args.dry_run:
            continue
        card_path.parent.mkdir(parents=True, exist_ok=True)
        ev_path.parent.mkdir(parents=True, exist_ok=True)
        card_path.write_text(render_card(c, args.date), encoding="utf-8")
        ev_path.write_text(render_evidence(c, args.date), encoding="utf-8")

    print(json.dumps({"written": len(written), "skipped": len(skipped), "problems": problems, "files": written}, ensure_ascii=False, indent=1))
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())

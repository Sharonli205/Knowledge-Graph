#!/usr/bin/env python3
"""Migrate legacy My-Agent JSONL KUs into KDS per-card Markdown + evidence tables.

This is a structural migration, not a semantic re-verification:
- legacy summaries are copied as Chinese description;
- English description is marked 未核（待翻译）;
- evidence original_quote is marked 转述, never presented as a verbatim quote.
"""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

NEW_ROOT = Path(__file__).resolve().parents[1]
OLD_ROOT = NEW_ROOT.parent / "My-Agent"


def slugify(value, fallback):
    value = unicodedata.normalize("NFKD", str(value or ""))
    value = value.encode("ascii", "ignore").decode("ascii").lower()
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value or fallback


def load_jsonl(path):
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]


def yaml(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)
    if value is None:
        return "null"
    return json.dumps(str(value), ensure_ascii=False)


def yaml_list(values):
    return "[" + ", ".join(yaml(v) for v in values) + "]"


def cell(value):
    return ("" if value is None else str(value)).replace("\n", " ").replace("|", "\\|").strip()


def parse_source_ref(ref):
    """Parse 'ch01::full.md §最早的工具' into citation/location/doc_id."""
    doc_id, _, rest = str(ref).partition("::")
    location = rest.split("§", 1)[1].strip() if "§" in rest else rest.strip()
    return {
        "citation": f"《世界设计史》{doc_id}",
        "location": location or "—",
        "doc_id": doc_id or "unknown",
    }


def build_paths(type_map, old_kus):
    by_id = {r["ku_id"]: r for r in type_map}
    ku_paths = {}
    used = set()
    for old in old_kus:
        m = by_id.get(old.get("ku_id"))
        if not m:
            continue
        base = slugify(old.get("name_en"), old["ku_id"])
        slug = base
        n = 2
        while (m["new_type"], slug) in used:
            slug = f"{base}-{n}"
            n += 1
        used.add((m["new_type"], slug))
        ku_paths[old["ku_id"]] = Path("units") / m["new_type"] / f"{slug}.md"
    local_to_canonical = {}
    for old in old_kus:
        for local in old.get("local_ids", []) or []:
            local_to_canonical[local] = old["ku_id"]
    return ku_paths, local_to_canonical


def relation_index(relations, local_to_canonical, ku_paths):
    rels = {}
    for r in relations:
        s = r.get("source_canonical") or local_to_canonical.get(r.get("source"))
        t = r.get("target_canonical") or local_to_canonical.get(r.get("target"))
        if not s or not t:
            continue
        rels.setdefault(s, []).append((r, t, "出"))
        rels.setdefault(t, []).append((r, s, "入"))
    return rels


def write_card(out, old, meta, ku_paths, rels_by_ku, ku_name):
    path = out / ku_paths[old["ku_id"]]
    sources = [parse_source_ref(x) for x in old.get("source_refs", []) or []] or [
        {"citation": "未核", "location": "—", "doc_id": "unknown"}
    ]
    attrs = old.get("attributes") or {}
    location = attrs.get("location") or attrs.get("country") or attrs.get("place") or ""

    lines = ["---"]
    lines.append(f"title: {yaml(old.get('name_zh') + '（' + (old.get('name_en') or '') + '）')}")
    lines.append(f"name_en: {yaml(old.get('name_en'))}")
    lines.append(f"type: {yaml(meta['new_type'])}")
    lines.append(f"sub_type: {yaml(meta['new_sub_type'])}")
    lines.append("sources:")
    for s in sources:
        lines.append(f"  - citation: {yaml(s['citation'])}")
        lines.append(f"    location: {yaml(s['location'])}")
        lines.append(f"    doc_id: {yaml(s['doc_id'])}")
    lines.append("created: 2026-11-12")
    lines.append("updated:")
    lines.append("  - date: 2026-11-12")
    lines.append("    note: 从 My-Agent 迁移；结构迁移，非语义重审")
    lines.append(f"aliases: {yaml_list(old.get('name_variants', []) or [])}")
    lines.append("status: active")
    lines.append("conflicts: []")
    lines.append(f"evidence_status: {yaml(old.get('evidence_status') or 'unverified')}")
    lines.append(f"confidence: {yaml('medium' if old.get('summary') else 'low')}")
    lines.append("links: []")
    lines.append(f"location: {yaml(location)}")
    lines.append("---")
    lines.append("")
    lines.append(f"# {old.get('name_zh') or old.get('name_en')}")
    lines.append("")
    lines.append("## 描述")
    lines.append("")
    lines.append(old.get("summary") or "（无摘要）")
    lines.append("")
    lines.append("**English:** 未核（迁移；待翻译）。")
    lines.append("")
    lines.append("## 知识主体")
    lines.append("")
    if attrs:
        lines.append("| 字段 | 值 |")
        lines.append("|---|---|")
        for k, v in attrs.items():
            lines.append(f"| {cell(k)} | {cell(v)} |")
        lines.append("")
    summaries = old.get("summaries_by_chapter") or {}
    if summaries:
        lines.append("### 分章摘要")
        lines.append("")
        for ch, text in summaries.items():
            lines.append(f"**{ch}**：{text}")
            lines.append("")
    lines.append("## 来源语境")
    lines.append("")
    for s in sources:
        lines.append(f"- {s['citation']}，{s['location']}（`{s['doc_id']}`）")
    lines.append("")
    lines.append("## 关系")
    lines.append("")
    rels = rels_by_ku.get(old["ku_id"], [])
    if not rels:
        lines.append("（迁移时暂无关系）")
        lines.append("")
    else:
        groups = {}
        for r, other, direction in rels:
            other_meta = ku_paths.get(other)
            other_type = other_meta.parts[1] if other_meta else "unknown"
            groups.setdefault(other_type, []).append((r, other, direction))
        for other_type, items in sorted(groups.items()):
            lines.append(f"**与{other_type}**")
            for r, other, direction in items:
                other_path = ku_paths.get(other)
                label = ku_name.get(other, other)
                link = f"[{label}](../{other_type}/{other_path.name})" if other_path else f"`{other}`"
                lines.append(f"- `{r.get('relation')}`（{direction}）：{link}。{r.get('evidence', '')}")
            lines.append("")
    (out / ku_paths[old["ku_id"]]).parent.mkdir(parents=True, exist_ok=True)
    (out / ku_paths[old["ku_id"]]).write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def write_evidence(out, old, meta, ku_paths):
    path = out / "evidence" / meta["new_type"] / ku_paths[old["ku_id"]].name
    sources = [parse_source_ref(x) for x in old.get("source_refs", []) or []]
    if not sources:
        sources = [{"citation": "未核", "location": "—", "doc_id": "unknown"}]
    lines = [
        f"# 证据：{old.get('name_zh')}",
        "",
        "| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for i, s in enumerate(sources, 1):
        quote = "转述：" + (old.get("summary") or "未核")[:120]
        lines.append(
            f"| evd-{slugify(old.get('name_en'), old['ku_id'])}-{i:03d} | {ku_paths[old['ku_id']].with_suffix('')} "
            f"| 摘要 | {cell(s['doc_id'])} | {cell(s['location'])} | {cell(quote)} "
            f"| source_claim | book_world-design-history | — |"
        )
    lines.append("")
    lines.append("> 迁移说明：旧数据没有逐字引文；本表 `original_quote` 为转述，不是原文。")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Migrate legacy KUs to KDS Markdown cards.")
    parser.add_argument("--chapter", default=None, help="only migrate KUs mentioning this chapter, e.g. ch01")
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--out", default=str(NEW_ROOT / "03-knowledge"))
    parser.add_argument("--old", default=str(OLD_ROOT))
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)

    old_root = Path(args.old)
    if not old_root.exists():
        print("旧 My-Agent 已移除；请用 --old 指定快照路径。", file=sys.stderr)
        return 1
    out = Path(args.out)
    type_map = load_jsonl(NEW_ROOT / "04-processing/migration/type-map.jsonl")
    all_kus = load_jsonl(old_root / "04-knowledge/units/all-ku.jsonl")
    claims = load_jsonl(old_root / "04-knowledge/quality/claims.jsonl")
    relations = load_jsonl(old_root / "04-knowledge/quality/relations.jsonl")

    ku_paths, local_to_canonical = build_paths(type_map, all_kus)
    rels_by_ku = relation_index(relations, local_to_canonical, ku_paths)
    ku_name = {r["ku_id"]: r.get("name_zh") or r.get("name_en") for r in all_kus}
    meta_by_id = {r["ku_id"]: r for r in type_map}

    selected = all_kus
    if args.chapter:
        selected = [r for r in selected if args.chapter in (r.get("chapters") or [])]
    if args.limit:
        selected = selected[: args.limit]

    for old in selected:
        meta = meta_by_id[old["ku_id"]]
        write_card(out, old, meta, ku_paths, rels_by_ku, ku_name)
        write_evidence(out, old, meta, ku_paths)

    # Review skeletons for the selected scope
    selected_ids = {r["ku_id"] for r in selected}
    claim_lines = []
    for c in claims:
        subjects = c.get("subject_canonical") or [local_to_canonical.get(x, x) for x in c.get("subject_ku", [])]
        if not any(s in selected_ids for s in subjects):
            continue
        claim_lines.append(json.dumps({
            "claim_id": c.get("claim_id"),
            "ku_ids": [ku_paths[s].with_suffix("").as_posix() for s in subjects if s in ku_paths],
            "text": c.get("text"),
            "outcome": "pending",
            "source_reviews": [],
        }, ensure_ascii=False))
    (out / "evidence/_claim_reviews.jsonl").write_text("\n".join(claim_lines) + ("\n" if claim_lines else ""), encoding="utf-8")

    rel_lines = []
    for r in relations:
        s = r.get("source_canonical") or local_to_canonical.get(r.get("source"))
        t = r.get("target_canonical") or local_to_canonical.get(r.get("target"))
        if s not in selected_ids and t not in selected_ids:
            continue
        rel_lines.append(json.dumps({
            "rel_id": r.get("rel_id"),
            "predicate": r.get("relation"),
            "source": ku_paths[s].with_suffix("").as_posix() if s in ku_paths else s,
            "target": ku_paths[t].with_suffix("").as_posix() if t in ku_paths else t,
            "evidence": r.get("evidence"),
            "verdict": "pending",
            "reviewed": False,
        }, ensure_ascii=False))
    (out / "evidence/_relation_reviews.jsonl").write_text("\n".join(rel_lines) + ("\n" if rel_lines else ""), encoding="utf-8")
    (out / "evidence/_review.yml").write_text("# evidence_id -> claim_ids/stance/support_review\n", encoding="utf-8")
    (out / "evidence/_support_bundles.yml").write_text("# claim_id -> member evidence ids\n", encoding="utf-8")

    if not args.quiet:
        print(json.dumps({
            "migrated": len(selected),
            "chapter": args.chapter,
            "claims": len(claim_lines),
            "relations": len(rel_lines),
            "out": str(out),
        }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

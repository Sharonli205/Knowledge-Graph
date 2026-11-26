#!/usr/bin/env python3
"""Apply WDH detailed-distillation proposals to existing KDS cards.

Reads proposals shaped like:
    {"chapter": "ch17", "new_items": [...], "updates": [...], "pending": [...]}

New items are built through build_from_proposals.py. Updates append verbatim
evidence, sources, body fields, notes and relations to existing cards.

Usage:
    python 05-scripts/apply_enrichments.py --dry-run 04-processing/wdh-proposals/*.json
    python 05-scripts/apply_enrichments.py --write   04-processing/wdh-proposals/*.json
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from build_from_proposals import (
    NEW_ROOT, UNITS, EVIDENCE, REGISTRY, POOLS, TODAY,
    parse_registry, parse_predicates, parse_groups, norm,
    canonical_predicate, existing_card_title, add_relation_to_existing,
)

SCRIPT = NEW_ROOT / "05-scripts/build_from_proposals.py"
CLAIM_SCOPES = {"entity_identity_only", "basic_fact", "bibliographic_fact", "source_claim", "interpretive_claim"}


def add_source(text, citation, location, doc_id):
    if re.search(rf'doc_id:\s*"?{re.escape(doc_id)}"?', text):
        return text, False
    lines = text.splitlines()
    try:
        si = next(i for i, l in enumerate(lines) if l.strip() == "sources:")
    except StopIteration:
        return text, False
    ei = len(lines)
    for i in range(si + 1, len(lines)):
        if lines[i] and not lines[i].startswith(" ") and ":" in lines[i]:
            ei = i
            break
    block = [
        "  - citation: " + json.dumps(citation, ensure_ascii=False),
        "    location: " + json.dumps(location, ensure_ascii=False),
        "    doc_id: " + json.dumps(doc_id, ensure_ascii=False),
    ]
    lines[ei:ei] = block
    return "\n".join(lines) + "\n", True


def add_updated(text, note):
    if note and note in text:
        return text
    lines = text.splitlines()
    try:
        ui = next(i for i, l in enumerate(lines) if l.strip() == "updated:")
    except StopIteration:
        return text
    ei = len(lines)
    for i in range(ui + 1, len(lines)):
        if lines[i] and not lines[i].startswith(" "):
            ei = i
            break
    block = [f"  - date: {TODAY}", "    note: " + json.dumps(note, ensure_ascii=False)]
    lines[ei:ei] = block
    return "\n".join(lines) + "\n"


def add_body_fields(text, fields):
    if not fields:
        return text, 0
    lines = text.splitlines()
    try:
        hi = next(i for i, l in enumerate(lines) if l.strip() == "## 知识主体")
    except StopIteration:
        return text, 0
    end = len(lines)
    for i in range(hi + 1, len(lines)):
        if lines[i].startswith("## "):
            end = i
            break
    header = None
    for i in range(hi + 1, end):
        if lines[i].strip() == "| 字段 | 值 |":
            header = i
            break
    added = 0
    if header is None:
        block = ["", "| 字段 | 值 |", "|---|---|"]
        for f in fields:
            block.append(f"| {f['field']} | {f['value']} |")
        lines[hi + 1:hi + 1] = block
        return "\n".join(lines) + "\n", len(fields)
    last = header + 1
    for i in range(header + 2, end):
        if lines[i].startswith("|"):
            last = i
        elif lines[i].strip():
            break
    existing = set()
    for i in range(header + 2, last + 1):
        m = re.match(r"\|\s*([^|]+?)\s*\|", lines[i])
        if m:
            existing.add(m.group(1).strip())
    block = []
    for f in fields:
        if f["field"] in existing:
            continue
        val = str(f["value"]).replace("|", "\\|").replace("\n", " ")
        block.append(f"| {f['field']} | {val} |")
        added += 1
    lines[last + 1:last + 1] = block
    return "\n".join(lines) + "\n", added


def add_note(text, note):
    if not note or note in text:
        return text, False
    lines = text.splitlines()
    try:
        hi = next(i for i, l in enumerate(lines) if l.strip() == "## 来源语境")
    except StopIteration:
        try:
            hi = next(i for i, l in enumerate(lines) if l.strip() == "## 关系")
        except StopIteration:
            hi = len(lines)
        lines[hi:hi] = ["", "## 来源语境", "", f"- {note}"]
        return "\n".join(lines) + "\n", True
    end = len(lines)
    for i in range(hi + 1, len(lines)):
        if lines[i].startswith("## "):
            end = i
            break
    insert = end
    while insert > hi + 1 and not lines[insert - 1].strip():
        insert -= 1
    lines.insert(insert, f"- {note}")
    return "\n".join(lines) + "\n", True


def evidence_append(path, slug, typ, claims, registry):
    text = path.read_text(encoding="utf-8") if path.exists() else (
        "# 证据：" + slug + "\n\n"
        "| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |\n"
        "|---|---|---|---|---|---|---|---|---|\n"
    )
    existing = set()
    maxn = 0
    for line in text.splitlines():
        if line.startswith("| evd-"):
            cols = [c.strip() for c in line.strip("|").split("|")]
            if len(cols) == 9:
                existing.add((cols[3], norm(cols[5])))
                m = re.search(rf"evd-{re.escape(slug)}-(\d+)", cols[0])
                if m:
                    maxn = max(maxn, int(m.group(1)))
    rows = []
    for c in claims:
        sig = (c["source_id"], norm(c.get("quote", "")))
        if sig in existing:
            continue
        maxn += 1
        group = registry[c["source_id"]].get("independence_group", "")
        accessed = registry[c["source_id"]].get("accessed_date", "—")
        quote = str(c.get("quote", "")).replace("|", "\\|").replace("\n", " ")
        span = str(c.get("span", "")).replace("|", "\\|")
        field = str(c.get("field", "")).replace("|", "\\|")
        rows.append(
            f"| evd-{slug}-{maxn:03d} | units/{typ}/{slug} | {field} | {c['source_id']} | {span} | {quote} | {c['scope']} | {group} | {accessed} |"
        )
        existing.add(sig)
    if rows:
        lines = text.splitlines()
        last = None
        for i, l in enumerate(lines):
            if l.startswith("| evd-"):
                last = i
        if last is None:
            for i, l in enumerate(lines):
                if l.startswith("|---") and i > 0:
                    last = i
                    break
        if last is None:
            last = len(lines) - 1
        lines[last + 1:last + 1] = rows
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(rows)


def verify(claims, registry, texts):
    good, bad = [], []
    for c in claims:
        sid = c.get("source_id", "")
        quote = c.get("quote", "")
        if sid not in registry:
            bad.append((sid, "unknown source")); continue
        if c.get("scope") not in CLAIM_SCOPES:
            bad.append((sid, "bad scope")); continue
        if not quote or quote.startswith("转述："):
            bad.append((sid, "not verbatim")); continue
        if norm(quote) not in norm(texts[sid]):
            bad.append((sid, "quote not found: " + quote[:60])); continue
        good.append(c)
    return good, bad


def apply_update(upd, registry, predicates, groups, texts, report, write):
    target = upd.get("target", "")
    m = re.match(r"(?:units/)?([a-z_]+)/([a-z0-9-]+)$", target)
    if not m:
        report["bad_updates"].append({"target": target, "reason": "bad target"})
        return
    typ, slug = m.group(1), m.group(2)
    card = UNITS / typ / f"{slug}.md"
    if not card.exists():
        report["bad_updates"].append({"target": target, "reason": "card not found"})
        return
    claims, bad = verify(upd.get("add_claims", []), registry, texts)
    for b in bad:
        report["bad_claims"].append({"target": target, "detail": b})
    if not claims and not upd.get("add_relations") and not upd.get("add_note") and not upd.get("add_body"):
        return
    if not write:
        report["updates_ok"] += 1
        report["claims_ok"] += len(claims)
        return
    text = card.read_text(encoding="utf-8")
    if claims:
        # ensure the source is on the card
        first = claims[0]
        e = registry[first["source_id"]]
        text, added_src = add_source(
            text,
            f"《{e.get('title_zh', first['source_id'])}》{('，' + first.get('span', '')) if first.get('span') else ''}",
            first.get("span", "—"),
            first["source_id"],
        )
        if added_src:
            report["sources_added"] += 1
        report["evidence_added"] += evidence_append(EVIDENCE / typ / f"{slug}.md", slug, typ, claims, registry)
        report["claims_ok"] += len(claims)
    if upd.get("add_body"):
        text, n = add_body_fields(text, upd["add_body"])
        report["fields_added"] += n
    if upd.get("add_note"):
        text, changed = add_note(text, upd["add_note"])
        if changed:
            report["notes_added"] += 1
    text = add_updated(text, f"{upd.get('_chapter', '')} 深蒸馏：补逐字证据与关系".strip())
    card.write_text(text, encoding="utf-8")
    report["updates_ok"] += 1
    # relations
    for rel in upd.get("add_relations", []):
        pred = rel.get("predicate", "")
        tgt = rel.get("target", "")
        if tgt.startswith("units/"):
            tgt = tgt[6:]
        if pred not in predicates or "/" not in tgt:
            report["bad_relations"].append({"target": target, "rel": rel})
            continue
        ttype, tslug = tgt.split("/", 1)
        tpath = UNITS / ttype / f"{tslug}.md"
        if not tpath.exists():
            report["bad_relations"].append({"target": target, "rel": rel, "reason": "missing target"})
            continue
        canon = canonical_predicate(pred, typ, ttype, predicates, groups)
        if not canon:
            report["bad_relations"].append({"target": target, "rel": rel, "reason": "domain/range"})
            continue
        ttitle = existing_card_title(tpath)
        stitle = existing_card_title(card)
        line_out = f"- `{canon}`（出）：[{ttitle}](../{ttype}/{tslug}.md)。{rel.get('note', '')}"
        add_relation_to_existing(card, ttype, line_out, report)
        inv = predicates[canon].get("inverse")
        if inv:
            line_in = f"- `{inv}`（入）：[{stitle}](../{typ}/{slug}.md)。{rel.get('note', '')}"
            add_relation_to_existing(tpath, typ, line_in, report)
        report["relations_added"] += 1


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--write", action="store_true")
    parser.add_argument("proposals", nargs="+")
    args = parser.parse_args(argv)
    if not args.dry_run and not args.write:
        raise SystemExit("use --dry-run or --write")

    registry = parse_registry(REGISTRY)
    predicates = parse_predicates(NEW_ROOT / "01-rules/predicates.yml")
    groups = parse_groups(NEW_ROOT / "01-rules/predicates.yml")
    texts = {sid: (NEW_ROOT / e["path"]).read_text(encoding="utf-8") for sid, e in registry.items() if (NEW_ROOT / e["path"]).exists()}
    report = {"updates_ok": 0, "claims_ok": 0, "evidence_added": 0, "sources_added": 0,
              "fields_added": 0, "notes_added": 0, "relations_added": 0,
              "bad_updates": [], "bad_claims": [], "bad_relations": []}

    for p in args.proposals:
        data = json.loads(Path(p).read_text(encoding="utf-8"))
        chapter = data.get("chapter", Path(p).stem)
        # 1) new items through the standard card builder
        if data.get("new_items"):
            if args.write:
                tmp = Path(tempfile.mkstemp(suffix=".json", prefix="wdh-new-")[1])
                tmp.write_text(json.dumps({"batch": f"wdh-{chapter}", "items": data["new_items"]}, ensure_ascii=False), encoding="utf-8")
                subprocess.run([sys.executable, str(SCRIPT), "--write", str(tmp)], cwd=str(NEW_ROOT), check=False)
                tmp.unlink(missing_ok=True)
            else:
                tmp = Path(tempfile.mkstemp(suffix=".json", prefix="wdh-new-")[1])
                tmp.write_text(json.dumps({"batch": f"wdh-{chapter}", "items": data["new_items"]}, ensure_ascii=False), encoding="utf-8")
                subprocess.run([sys.executable, str(SCRIPT), "--dry-run", str(tmp)], cwd=str(NEW_ROOT), check=False)
                tmp.unlink(missing_ok=True)
        # 2) updates to existing cards
        for upd in data.get("updates", []):
            upd["_chapter"] = chapter
            apply_update(upd, registry, predicates, groups, texts, report, args.write)

    if args.write:
        POOLS.mkdir(parents=True, exist_ok=True)
        for key in ("bad_updates", "bad_claims", "bad_relations"):
            if report[key]:
                (POOLS / f"wdh-{key}.jsonl").write_text(
                    "\n".join(json.dumps(x, ensure_ascii=False) for x in report[key]) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

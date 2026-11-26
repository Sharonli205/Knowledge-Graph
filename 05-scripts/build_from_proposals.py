#!/usr/bin/env python3
"""Build KDS cards + 9-column evidence from agent proposal JSON.

Mechanical only: merge/dedupe proposals, verify quotes against source full.md,
write cards, evidence tables, and bidirectional relation lines.

Usage:
    python 05-scripts/build_from_proposals.py --dry-run 04-processing/vkhutemas-proposals/*.json
    python 05-scripts/build_from_proposals.py --write   04-processing/vkhutemas-proposals/*.json
"""
import argparse
import datetime
import hashlib
import json
import re
import sys
from collections import Counter, OrderedDict
from pathlib import Path

from migrate_types import TYPES, NEW_SUBTYPES

NEW_ROOT = Path(__file__).resolve().parents[1]
UNITS = NEW_ROOT / "03-knowledge/units"
EVIDENCE = NEW_ROOT / "03-knowledge/evidence"
REGISTRY = NEW_ROOT / "02-sources/registry.yml"
POOLS = NEW_ROOT / "04-processing/pools"

TODAY = datetime.date.today().isoformat()
CLAIM_SCOPES = {"entity_identity_only", "basic_fact", "bibliographic_fact", "source_claim", "interpretive_claim"}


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


def parse_predicates(path):
    preds = {}
    in_section = False
    current = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip() == "predicates:":
            in_section = True
            continue
        if not in_section:
            continue
        if line.startswith("  ") and not line.startswith("    ") and line.rstrip().endswith(":"):
            current = line.strip()[:-1]
            preds[current] = {}
        elif current and line.startswith("    ") and ":" in line:
            k, v = line.strip().split(":", 1)
            preds[current][k.strip()] = v.strip()
    return preds


def parse_groups(path):
    groups = {}
    in_section = False
    current = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip() == "groups:":
            in_section = True
            continue
        if in_section and line.strip() == "predicates:":
            break
        if not in_section:
            continue
        if line.startswith("  ") and not line.startswith("    ") and ":" in line:
            name, val = line.strip().split(":", 1)
            current = name
            val = val.strip()
            if val.startswith("[") and val.endswith("]"):
                groups[current] = [x.strip() for x in val[1:-1].split(",") if x.strip()]
            else:
                groups[current] = []
        elif current and line.strip().startswith("- "):
            groups[current].append(line.strip()[2:])
    return groups


def expand_types(spec, groups):
    spec = str(spec).strip().strip("[]")
    out = set()
    for token in [x.strip() for x in spec.split(",") if x.strip()]:
        out.update(groups.get(token, [token]))
    return out


def canonical_predicate(pred, source_type, target_type, predicates, groups):
    """Return a predicate whose domain/range actually point source_type→target_type."""
    p = predicates.get(pred)
    if not p:
        return None
    if source_type in expand_types(p.get("domain", ""), groups) and target_type in expand_types(p.get("range", ""), groups):
        return pred
    inv = p.get("inverse")
    q = predicates.get(inv)
    if q and source_type in expand_types(q.get("domain", ""), groups) and target_type in expand_types(q.get("range", ""), groups):
        return inv
    return None


def existing_card_title(path):
    text = path.read_text(encoding="utf-8")
    m = re.search(r'(?m)^title:\s*"(.*)"\s*$', text)
    if m:
        return m.group(1)
    m = re.search(r"(?m)^title:\s*(.+)$", text)
    return m.group(1).strip() if m else path.stem


def norm(text):
    return re.sub(r"\s+", "", text)


def stable_id(prefix, *parts):
    h = hashlib.sha1("|".join(str(p) for p in parts).encode("utf-8")).hexdigest()[:10]
    return f"{prefix}-{h}"


def append_jsonl(path, records):
    if not records:
        return 0
    path.parent.mkdir(parents=True, exist_ok=True)
    existing = set()
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                existing.add(line)
    n = 0
    with path.open("a", encoding="utf-8") as fh:
        for rec in records:
            line = json.dumps(rec, ensure_ascii=False)
            if line in existing:
                continue
            fh.write(line + "\n")
            existing.add(line)
            n += 1
    return n


def source_text(entry):
    p = NEW_ROOT / entry["path"]
    return p.read_text(encoding="utf-8") if p.exists() else ""


def yaml_list(values):
    return "[" + ", ".join(json.dumps(str(v), ensure_ascii=False) for v in values) + "]"


def card_title(item):
    zh = item["title_zh"].strip()
    en = item["name_en"].strip()
    if en and en.lower() not in zh.lower():
        return f"{zh}（{en}）"
    return zh


def merge_items(items, report):
    merged = OrderedDict()
    for item in items:
        slug = item["slug"].strip()
        typ = item["type"].strip()
        key = (typ, slug)
        if key in merged:
            base = merged[key]
            seen_claims = {
                (c.get("source_id"), c.get("span"), c.get("quote"))
                for c in base.setdefault("claims", [])
            }
            for c in item.get("claims", []):
                sig = (c.get("source_id"), c.get("span"), c.get("quote"))
                if sig not in seen_claims:
                    base["claims"].append(c)
                    seen_claims.add(sig)
            seen_rels = {(r.get("predicate"), r.get("target")) for r in base.setdefault("relations", [])}
            for r in item.get("relations", []):
                sig = (r.get("predicate"), r.get("target"))
                if sig not in seen_rels:
                    base["relations"].append(r)
                    seen_rels.add(sig)
            base_body = base.setdefault("body", [])
            by_field = {f.get("field"): f for f in base_body}
            for field in item.get("body", []):
                name = field.get("field")
                if name in by_field:
                    old = str(by_field[name].get("value", ""))
                    new = str(field.get("value", ""))
                    if new and new not in old and len(new) > len(old):
                        by_field[name]["value"] = field.get("value")
                else:
                    base_body.append(field)
                    by_field[name] = field
            for alias in item.get("aliases", []):
                if alias not in base.setdefault("aliases", []):
                    base["aliases"].append(alias)
            for k in ("description_zh", "description_en", "context", "controversy", "location"):
                if item.get(k) and (not base.get(k) or len(str(item[k])) > len(str(base[k]))):
                    base[k] = item[k]
            report.setdefault("merged_items", []).append(f"{typ}/{slug}")
        else:
            merged[key] = dict(item)
    return merged


def apply_alias_map(items, aliases):
    """Rewrite item keys and relation targets through a type/slug alias map."""
    canonical = {}
    for item in items:
        key = f"{item['type']}/{item['slug']}"
        if key in aliases.values():
            canonical[key] = (item["type"], item.get("sub_type", ""))
    changed = 0
    for item in items:
        old = f"{item['type']}/{item['slug']}"
        new = aliases.get(old)
        if new and new != old:
            ntype, nslug = new.split("/", 1)
            item.setdefault("aliases", [])
            if old.split("/", 1)[1] not in item["aliases"]:
                item["aliases"].append(old.split("/", 1)[1])
            item["type"], item["slug"] = ntype, nslug
            if new in canonical and canonical[new][1]:
                item["sub_type"] = canonical[new][1]
            changed += 1
    inverse = {k: v for k, v in aliases.items() if k != v}
    for item in items:
        for rel in item.get("relations", []):
            if rel.get("target") in inverse:
                rel["target"] = inverse[rel["target"]]
    return changed


def verify_claims(item, registry, texts, report):
    valid = []
    for claim in item.get("claims", []):
        sid = claim.get("source_id", "").strip()
        quote = claim.get("quote", "")
        span = claim.get("span", "")
        scope = claim.get("scope", "")
        if sid not in registry:
            report.setdefault("dropped_claims", []).append({"item": item["slug"], "reason": f"unknown source {sid}"})
            continue
        if scope not in CLAIM_SCOPES:
            report.setdefault("dropped_claims", []).append({"item": item["slug"], "reason": f"bad scope {scope}"})
            continue
        check = quote[3:] if quote.startswith("转述：") else quote
        if not check.strip():
            report.setdefault("dropped_claims", []).append({"item": item["slug"], "reason": "empty quote"})
            continue
        if norm(check) not in norm(texts[sid]):
            report.setdefault("dropped_claims", []).append({
                "item": item["slug"], "source": sid, "span": span,
                "reason": "quote not found verbatim", "quote": quote[:80],
            })
            continue
        valid.append(claim)
    return valid


def build_sources(item, claims, registry):
    seen = OrderedDict()
    for claim in claims:
        sid = claim["source_id"]
        if sid in seen:
            continue
        e = registry[sid]
        span = claim.get("span", "")
        seen[sid] = {
            "citation": f"《{e.get('title_zh', sid)}》{('，' + span) if span else ''}",
            "location": span or "—",
            "doc_id": sid,
        }
    return list(seen.values())


def build_card(item, claims, relations_out, relations_in):
    typ = item["type"]
    slug = item["slug"]
    sources = item["_sources"]
    lines = [
        "---",
        f"title: {json.dumps(card_title(item), ensure_ascii=False)}",
        f"name_en: {json.dumps(item['name_en'], ensure_ascii=False)}",
        f"type: {json.dumps(typ, ensure_ascii=False)}",
        f"sub_type: {json.dumps(item['sub_type'], ensure_ascii=False)}",
        "sources:",
    ]
    for s in sources:
        lines += [
            "  - citation: " + json.dumps(s["citation"], ensure_ascii=False),
            "    location: " + json.dumps(s["location"], ensure_ascii=False),
            "    doc_id: " + json.dumps(s["doc_id"], ensure_ascii=False),
        ]
    aliases = item.get("aliases") or []
    lines += [
        f"created: {TODAY}",
        "updated:",
        f"  - date: {TODAY}",
        f"    note: {json.dumps((('《世界设计史》深蒸馏建卡' if item.get('_batch', '').startswith('wdh-') else '从 Vkhutemas 解析成果蒸馏建卡') + '（' + item.get('_batch', '') + '）'), ensure_ascii=False)}",
    ]
    if aliases:
        lines.append("aliases: " + yaml_list(aliases))
    lines += [
        "status: active",
        "conflicts: []",
        'evidence_status: "unverified"',
        'confidence: "low"',
        "links: []",
    ]
    if item.get("location"):
        lines.append("location: " + json.dumps(item["location"], ensure_ascii=False))
    lines += ["---", "", f"# {item['title_zh']}", "", "## 描述", ""]
    lines.append(item.get("description_zh") or "（来源未给出可转述的描述。）")
    lines.append("")
    en = (item.get("description_en") or "").strip()
    lines.append("**English:** " + (en if en else "未核（蒸馏；待翻译）"))
    lines.append("")
    lines.append("## 知识主体")
    lines.append("")
    body = item.get("body") or []
    if body:
        lines += ["| 字段 | 值 |", "|---|---|"]
        for f in body:
            field = str(f.get("field", "")).replace("|", "\\|")
            value = str(f.get("value", "")).replace("|", "\\|").replace("\n", " ")
            lines.append(f"| {field} | {value} |")
    else:
        lines.append("（无结构化属性；见描述与证据表。）")
    lines += ["", "## 来源语境", ""]
    lines.append(item.get("context") or "；".join(s["doc_id"] for s in sources) + " 的陈述。")
    if item.get("controversy"):
        lines += ["", "## 评价与争议", "", item["controversy"]]
    lines += ["", "## 关系", ""]
    lines += render_relations(relations_out, relations_in)
    lines.append("")
    return "\n".join(lines)


def render_relations(out_edges, in_edges):
    lines = []
    groups = OrderedDict()
    seen = set()
    for e in out_edges:
        sig = (e["target_type"], e["target_slug"], e["predicate"])
        if sig in seen:
            continue
        seen.add(sig)
        groups.setdefault(e["target_type"], []).append(
            f"- `{e['predicate']}`（出）：[{e['target_title']}](../{e['target_type']}/{e['target_slug']}.md)。{e['note']}"
        )
    for e in in_edges:
        sig = (e["source_type"], e["source_slug"], e["predicate"])
        if sig in seen:
            continue
        seen.add(sig)
        groups.setdefault(e["source_type"], []).append(
            f"- `{e['inverse']}`（入）：[{e['source_title']}](../{e['source_type']}/{e['source_slug']}.md)。{e['note']}"
        )
    for typ, rels in groups.items():
        lines.append(f"**与{typ}**")
        lines.extend(rels)
        lines.append("")
    if not lines:
        lines = ["（暂无已放行关系。）"]
    return lines


def evidence_table(slug, typ, claims, registry):
    lines = [
        "# 证据：" + slug,
        "",
        "| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for i, c in enumerate(claims, start=1):
        sid = c["source_id"]
        group = registry[sid].get("independence_group", "")
        quote = str(c.get("quote", "")).replace("|", "\\|").replace("\n", " ")
        span = str(c.get("span", "")).replace("|", "\\|")
        field = str(c.get("field", "")).replace("|", "\\|")
        lines.append(
            f"| evd-{slug}-{i:03d} | units/{typ}/{slug} | {field} | {sid} | {span} | {quote} | {c['scope']} | {group} | — |"
        )
    lines.append("")
    return "\n".join(lines)


def add_relation_to_existing(path, group_type, line, report):
    text = path.read_text(encoding="utf-8")
    link = re.search(r"\]\(([^)]+)\)", line)
    if link and link.group(1) in text:
        return False
    if line in text.splitlines():
        return False
    lines = text.splitlines()
    try:
        start = next(i for i, l in enumerate(lines) if l.strip() == "## 关系")
    except StopIteration:
        lines += ["", "## 关系", "", f"**与{group_type}**", line]
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return True
    end = len(lines)
    for i in range(start + 1, len(lines)):
        if lines[i].startswith("## "):
            end = i
            break
    section = lines[start:end]
    headers = [i for i, l in enumerate(section) if l.strip() == f"**与{group_type}**"]
    if headers:
        h = start + headers[0]
        insert = h + 1
        while insert < end and not section[insert - start].startswith("**与") and section[insert - start].strip():
            insert += 1
    else:
        insert = end
        while insert > start + 1 and not lines[insert - 1].strip():
            insert -= 1
        section_new = ["", f"**与{group_type}**", line]
        lines[insert:insert] = section_new
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return True
    lines.insert(insert, line)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return True


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--aliases", default=str(NEW_ROOT / "04-processing/vkhutemas-proposals/_dedupe-map.json"))
    parser.add_argument("proposals", nargs="+")
    args = parser.parse_args(argv)
    if not args.dry_run and not args.write:
        raise SystemExit("use --dry-run or --write")

    registry = parse_registry(REGISTRY)
    predicates = parse_predicates(NEW_ROOT / "01-rules/predicates.yml")
    groups = parse_groups(NEW_ROOT / "01-rules/predicates.yml")
    texts = {sid: source_text(e) for sid, e in registry.items()}
    report = Counter()

    all_items = []
    for p in args.proposals:
        data = json.loads(Path(p).read_text(encoding="utf-8"))
        for item in data.get("items", []):
            item["_batch"] = data.get("batch", Path(p).stem)
            all_items.append(item)
        report["proposals"] += 1
        report["raw_items"] += len(data.get("items", []))
        for note in data.get("merge_notes", []):
            note["_batch"] = data.get("batch", Path(p).stem)
            path = POOLS / "vkhutemas-merge-notes.jsonl"
            if not args.dry_run:
                path.parent.mkdir(parents=True, exist_ok=True)
                with path.open("a", encoding="utf-8") as fh:
                    fh.write(json.dumps(note, ensure_ascii=False) + "\n")

    aliases = {}
    if Path(args.aliases).exists():
        aliases = json.loads(Path(args.aliases).read_text(encoding="utf-8")).get("aliases", {})
        report["alias_rewrites"] = apply_alias_map(all_items, aliases)

    merged = merge_items(all_items, report)

    valid_items = {}
    for key, item in merged.items():
        typ, slug = key
        if typ not in TYPES:
            report["dropped_items"] += 1
            print(f"DROP {typ}/{slug}: invalid type", file=sys.stderr)
            continue
        if item.get("sub_type") and item["sub_type"] not in NEW_SUBTYPES[typ]:
            report["dropped_items"] += 1
            print(f"DROP {typ}/{slug}: invalid sub_type {item['sub_type']}", file=sys.stderr)
            continue
        claims = verify_claims(item, registry, texts, report)
        if not claims:
            report["dropped_items"] += 1
            print(f"DROP {typ}/{slug}: no verified claims", file=sys.stderr)
            continue
        item["claims"] = claims
        item["_sources"] = build_sources(item, claims, registry)
        valid_items[key] = item

    # Canonicalise relation direction, then drop duplicate edges.
    pending_relations = []
    for key, item in valid_items.items():
        typ, slug = key
        kept = []
        seen = set()
        for rel in item.get("relations", []):
            pred = rel.get("predicate", "")
            target = rel.get("target", "")
            if target.startswith("units/"):
                target = target[6:]
            if pred not in predicates:
                pending_relations.append({"item": f"{typ}/{slug}", "reason": f"unknown predicate {pred}", **rel})
                continue
            if "/" not in target:
                pending_relations.append({"item": f"{typ}/{slug}", "reason": "target not type/slug", **rel})
                continue
            ttype, tslug = target.split("/", 1)
            canon = canonical_predicate(pred, typ, ttype, predicates, groups)
            if not canon:
                pending_relations.append({"item": f"{typ}/{slug}", "reason": f"domain/range mismatch {pred}", **rel})
                continue
            sig = (canon, ttype, tslug)
            if sig in seen:
                continue
            seen.add(sig)
            kept.append({**rel, "predicate": canon})
        item["relations"] = kept

    # Build relation edges only when both ends resolve.
    out_edges = {k: [] for k in valid_items}
    in_edges = {k: [] for k in valid_items}
    existing_edges = []
    for key, item in valid_items.items():
        typ, slug = key
        for rel in item.get("relations", []):
            pred = rel.get("predicate", "")
            target = rel.get("target", "")
            if target.startswith("units/"):
                target = target[6:]
            if pred not in predicates:
                pending_relations.append({"item": f"{typ}/{slug}", "reason": f"unknown predicate {pred}", **rel})
                continue
            if "/" not in target:
                pending_relations.append({"item": f"{typ}/{slug}", "reason": "target not type/slug", **rel})
                continue
            ttype, tslug = target.split("/", 1)
            tkey = (ttype, tslug)
            tpath = UNITS / ttype / f"{tslug}.md"
            if tkey in valid_items:
                titem = valid_items[tkey]
                ttitle = titem["title_zh"]
                exists = False
            elif tpath.exists():
                ttitle = existing_card_title(tpath)
                exists = True
            else:
                pending_relations.append({"item": f"{typ}/{slug}", "reason": "target card not found", **rel})
                continue
            if predicates[pred].get("same_type") == "true" and ttype != typ:
                pending_relations.append({"item": f"{typ}/{slug}", "reason": "same_type violated", **rel})
                continue
            inv = predicates[pred].get("inverse")
            out_edges[key].append({
                "predicate": pred, "target_type": ttype, "target_slug": tslug,
                "target_title": ttitle, "note": rel.get("note", ""),
            })
            if inv:
                edge = {
                    "predicate": inv, "inverse": pred,
                    "source_type": typ, "source_slug": slug, "source_title": item["title_zh"],
                    "target_type": ttype, "target_slug": tslug, "target_title": ttitle,
                    "note": rel.get("note", ""),
                }
                if tkey in in_edges:
                    in_edges[tkey].append(edge)
                elif exists:
                    existing_edges.append((tpath, typ, edge))

    # Write cards
    written = []
    claim_reviews = []
    relation_reviews = []
    for key, item in valid_items.items():
        typ, slug = key
        card_path = UNITS / typ / f"{slug}.md"
        ev_path = EVIDENCE / typ / f"{slug}.md"
        if card_path.exists():
            report["skipped_existing_cards"] += 1
            print(f"SKIP existing {typ}/{slug}", file=sys.stderr)
            continue
        if not args.dry_run:
            card_path.parent.mkdir(parents=True, exist_ok=True)
            ev_path.parent.mkdir(parents=True, exist_ok=True)
            card_path.write_text(build_card(item, item["claims"], out_edges[key], in_edges[key]), encoding="utf-8")
            ev_path.write_text(evidence_table(slug, typ, item["claims"], registry), encoding="utf-8")
        written.append(f"{typ}/{slug}")
        report["cards"] += 1
        report[f"type_{typ}"] += 1
        for c in item["claims"]:
            claim_reviews.append({
                "claim_id": stable_id("clm-vkh", typ, slug, c.get("span", ""), c.get("quote", "")),
                "ku_ids": [f"units/{typ}/{slug}"],
                "text": c.get("quote", ""),
                "outcome": "pending",
                "source_reviews": [],
            })
        for e in out_edges[key]:
            relation_reviews.append({
                "rel_id": stable_id("rel-vkh", typ, slug, e["predicate"], e["target_type"], e["target_slug"]),
                "predicate": e["predicate"],
                "source": f"units/{typ}/{slug}",
                "target": f"units/{e['target_type']}/{e['target_slug']}",
                "evidence": e["note"],
                "verdict": "pending",
                "reviewed": False,
            })

    if not args.dry_run:
        for path, stype, edge in existing_edges:
            line = f"- `{edge['inverse']}`（入）：[{edge['source_title']}](../{edge['source_type']}/{edge['source_slug']}.md)。{edge['note']}"
            add_relation_to_existing(path, stype, line, report)
            report["existing_card_relations"] += 1
        report["claim_reviews"] = append_jsonl(EVIDENCE / "_claim_reviews.jsonl", claim_reviews)
        report["relation_reviews"] = append_jsonl(EVIDENCE / "_relation_reviews.jsonl", relation_reviews)
        POOLS.mkdir(parents=True, exist_ok=True)
        (POOLS / "vkhutemas-pending-relations.jsonl").write_text(
            "\n".join(json.dumps(r, ensure_ascii=False) for r in pending_relations) + ("\n" if pending_relations else ""),
            encoding="utf-8",
        )

    print(json.dumps({
        "proposals": report["proposals"], "raw_items": report["raw_items"],
        "unique_items": len(merged), "valid_items": len(valid_items),
        "cards_written": report["cards"], "skipped_existing": report["skipped_existing_cards"],
        "dropped_items": report["dropped_items"],
        "dropped_claims": len(report.get("dropped_claims", [])),
        "pending_relations": len(pending_relations),
        "existing_card_relations": report["existing_card_relations"],
        "claim_reviews_added": report["claim_reviews"],
        "relation_reviews_added": report["relation_reviews"],
        "by_type": {k[5:]: v for k, v in report.items() if k.startswith("type_")},
    }, ensure_ascii=False, indent=2))
    if report.get("dropped_claims"):
        print(json.dumps({"dropped_claims": report["dropped_claims"][:15]}, ensure_ascii=False, indent=2), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

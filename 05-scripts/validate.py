#!/usr/bin/env python3
"""Validate KDS Markdown cards, evidence tables, and relation review skeletons."""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from migrate_types import TYPES, NEW_SUBTYPES

NEW_ROOT = Path(__file__).resolve().parents[1]
CLAIM_SCOPES = {"entity_identity_only", "basic_fact", "bibliographic_fact", "source_claim", "interpretive_claim"}
REQUIRED = ["title", "name_en", "type", "sources", "created", "updated"]


def parse_value(text):
    text = text.strip()
    if text.startswith("[") and text.endswith("]"):
        inner = text[1:-1].strip()
        return [parse_value(x) for x in inner.split(",") if x.strip()]
    if text.startswith('"') and text.endswith('"'):
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            return text.strip('"')
    if text in ("true", "false"):
        return text == "true"
    if text == "null":
        return None
    return text


def parse_frontmatter(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, "missing frontmatter"
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return {}, "unclosed frontmatter"
    data = {}
    current = None
    for raw in lines[1:end]:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw.startswith("  - ") and current in ("sources", "updated"):
            data[current].append({})
            rest = raw[4:]
            if ":" in rest:
                k, v = rest.split(":", 1)
                data[current][-1][k.strip()] = parse_value(v)
            continue
        if raw.startswith("    ") and current in ("sources", "updated") and data[current]:
            rest = raw.strip()
            if ":" in rest:
                k, v = rest.split(":", 1)
                data[current][-1][k.strip()] = parse_value(v)
            continue
        if ":" in raw:
            k, v = raw.split(":", 1)
            k = k.strip()
            v = v.strip()
            if v == "":
                data[k] = []
                current = k
            else:
                data[k] = parse_value(v)
                current = None
    return data, None


def load_predicates(path):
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


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate KDS cards and evidence.")
    parser.add_argument("--root", default=str(NEW_ROOT))
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)
    root = Path(args.root)
    units = root / "03-knowledge/units"
    evidence = root / "03-knowledge/evidence"
    predicates = load_predicates(root / "01-rules/predicates.yml")

    errors = []
    warnings = []
    counts = Counter()

    for card in sorted(units.glob("*/*.md")):
        text = card.read_text(encoding="utf-8")
        fm, err = parse_frontmatter(text)
        name = card.relative_to(units).as_posix()
        if err:
            errors.append(f"{name}: {err}")
            continue
        for key in REQUIRED:
            if key not in fm or fm[key] in ("", [], None):
                errors.append(f"{name}: missing {key}")
        t = fm.get("type")
        st = fm.get("sub_type")
        if t not in TYPES:
            errors.append(f"{name}: invalid type {t!r}")
        else:
            counts[t] += 1
            if st and st not in NEW_SUBTYPES[t]:
                errors.append(f"{name}: invalid sub_type {st!r} for {t}")
        sources = fm.get("sources") or []
        if not isinstance(sources, list) or not sources:
            errors.append(f"{name}: sources must be a non-empty list")
        else:
            for s in sources:
                if not isinstance(s, dict) or not all(k in s for k in ("citation", "location", "doc_id")):
                    errors.append(f"{name}: source lacks citation/location/doc_id")
                    break
        ev = evidence / t / card.name if t else None
        if not ev or not ev.exists():
            errors.append(f"{name}: missing evidence table")
        else:
            ev_text = ev.read_text(encoding="utf-8")
            if "| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |" not in ev_text:
                errors.append(f"{name}: evidence header is not 9 columns")
            for line in ev_text.splitlines():
                if line.startswith("| evd-"):
                    cols = [c.strip() for c in line.strip("|").split("|")]
                    if len(cols) != 9:
                        errors.append(f"{name}: evidence row has {len(cols)} columns")
                    elif cols[5] in ("", "未核"):
                        warnings.append(f"{name}: evidence quote is empty/unchecked")
                    elif cols[6] not in CLAIM_SCOPES:
                        errors.append(f"{name}: invalid claim_scope {cols[6]!r}")

    rel_path = evidence / "_relation_reviews.jsonl"
    if rel_path.exists():
        for line in rel_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("predicate") not in predicates:
                errors.append(f"{r.get('rel_id')}: unknown predicate {r.get('predicate')!r}")

    result = {
        "cards": sum(counts.values()),
        "by_type": {t: counts.get(t, 0) for t in TYPES},
        "errors": len(errors),
        "warnings": len(warnings),
    }
    if not args.quiet:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        for e in errors[:50]:
            print("ERROR", e, file=sys.stderr)
        for w in warnings[:20]:
            print("WARN", w, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

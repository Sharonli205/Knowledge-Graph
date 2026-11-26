#!/usr/bin/env python3
"""Build a de-duplication index over existing KU cards.

Indexes normalised forms of title (Chinese + parenthesised English), name_en,
and aliases, so that a candidate object can be checked against every existing
card before a new one is created.

Mechanical only: this script does NOT decide identity, type, or admission.
"""
import argparse
import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

from validate import parse_frontmatter

NEW_ROOT = Path(__file__).resolve().parents[1]

PAREN = re.compile(r"[（(]([^）)]*)[）)]")
NON_WORD = re.compile(r"[\s\-_·・.,:;'\"’‘“”！？!?、，。·/\\|&()（）\[\]【】]+")


def norm(text):
    if not text:
        return ""
    text = unicodedata.normalize("NFKC", str(text)).lower()
    return NON_WORD.sub("", text)


def split_title(title):
    """'亨利·福特（Henry Ford）' -> ['亨利·福特', 'henryford']"""
    keys = []
    raw = str(title or "")
    for inner in PAREN.findall(raw):
        if inner.strip():
            keys.append(inner)
    keys.append(PAREN.sub("", raw))
    return [k for k in keys if k.strip()]


def build(root):
    units = root / "03-knowledge/units"
    index = defaultdict(list)
    cards = []
    for card in sorted(units.glob("*/*.md")):
        fm, err = parse_frontmatter(card.read_text(encoding="utf-8"))
        if err:
            continue
        rel = card.relative_to(units).as_posix()
        record = {
            "path": rel,
            "type": fm.get("type"),
            "sub_type": fm.get("sub_type"),
            "title": fm.get("title"),
            "name_en": fm.get("name_en"),
        }
        cards.append(record)
        forms = set(split_title(fm.get("title")))
        if fm.get("name_en"):
            forms.add(str(fm.get("name_en")))
        aliases = fm.get("aliases") or []
        if isinstance(aliases, list):
            for a in aliases:
                forms.add(str(a))
        elif aliases:
            forms.add(str(aliases))
        for form in forms:
            key = norm(form)
            if len(key) < 2:
                continue
            if record not in index[key]:
                index[key].append(record)
    return cards, index


def report(root, query, limit=12):
    cache = root / "04-processing/catalog/dedup-index.json"
    if cache.exists():
        payload = json.loads(cache.read_text(encoding="utf-8"))
        index = {k: [{"path": p} for p in v] for k, v in payload["keys"].items()}
        total = payload["total_cards"]
    else:
        cards, index_raw = build(root)
        index = {k: [{"path": r["path"], "type": r["type"]} for r in v] for k, v in index_raw.items()}
        total = len(cards)
    key = norm(query)
    hits = index.get(key, [])
    if not hits and len(key) >= 3:
        hits = [rec for k, recs in index.items() if key in k or k in key for rec in recs]
    uniq = []
    for h in hits:
        if h not in uniq:
            uniq.append(h)
    return {"query": query, "normalised": key, "hits": len(uniq), "cards": uniq[:limit], "total_cards": total}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Dedup index over existing KU cards.")
    parser.add_argument("--root", default=str(NEW_ROOT))
    parser.add_argument("--write", action="store_true", help="write 04-processing/catalog/dedup-index.json")
    parser.add_argument("--query", action="append", default=[], help="check one or more candidate names")
    args = parser.parse_args(argv)
    root = Path(args.root)

    if args.query:
        out = [report(root, q) for q in args.query]
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    cards, index = build(root)
    if args.write:
        out_dir = root / "04-processing/catalog"
        out_dir.mkdir(parents=True, exist_ok=True)
        payload = {
            "version": 1,
            "total_cards": len(cards),
            "total_keys": len(index),
            "keys": {k: [r["path"] for r in v] for k, v in sorted(index.items())},
        }
        (out_dir / "dedup-index.json").write_text(
            json.dumps(payload, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
        )
    print(json.dumps({"cards": len(cards), "keys": len(index)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

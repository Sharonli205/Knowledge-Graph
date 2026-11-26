#!/usr/bin/env python3
"""Derive evidence_status / confidence from evidence tables.

Default: report only. --fix writes the derived values back to card frontmatter.
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

from validate import parse_frontmatter

NEW_ROOT = Path(__file__).resolve().parents[1]
STATUS_ORDER = ["unverified", "source_backed", "partially_verified", "externally_verified"]


def derive(evidence_path):
    if not evidence_path.exists():
        return "unverified", "low", 0, 0
    groups = set()
    rows = 0
    for line in evidence_path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| evd-"):
            continue
        cols = [c.strip() for c in line.strip("|").split("|")]
        if len(cols) != 9:
            continue
        rows += 1
        if cols[7]:
            groups.add(cols[7])
    if rows == 0:
        return "unverified", "low", 0, 0
    if len(groups) >= 2:
        return "partially_verified", "high", rows, len(groups)
    return "source_backed", "medium", rows, len(groups)


def set_field(text, key, value):
    """Replace a frontmatter field, inserting it when absent (upsert)."""
    pattern = rf"(?m)^{re.escape(key)}: .*$"
    if re.search(pattern, text):
        return re.sub(pattern, f'{key}: "{value}"', text, count=1)
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return text
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return text
    lines.insert(end, f'{key}: "{value}"')
    return "\n".join(lines) + ("\n" if text.endswith("\n") else "")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Derive KDS evidence status.")
    parser.add_argument("--root", default=str(NEW_ROOT))
    parser.add_argument("--fix", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)
    root = Path(args.root)
    units = root / "03-knowledge/units"
    evidence = root / "03-knowledge/evidence"

    diffs = []
    counts = Counter()
    for card in sorted(units.glob("*/*.md")):
        text = card.read_text(encoding="utf-8")
        fm, err = parse_frontmatter(text)
        if err:
            continue
        t = fm.get("type")
        if not t:
            continue
        status, conf, rows, groups = derive(evidence / t / card.name)
        counts[status] += 1
        if fm.get("evidence_status") != status or fm.get("confidence") != conf:
            diffs.append({
                "card": card.relative_to(units).as_posix(),
                "old_status": fm.get("evidence_status"),
                "new_status": status,
                "old_confidence": fm.get("confidence"),
                "new_confidence": conf,
                "evidence_rows": rows,
                "groups": groups,
            })
            if args.fix:
                text = set_field(text, "evidence_status", status)
                text = set_field(text, "confidence", conf)
                card.write_text(text, encoding="utf-8")

    result = {"cards": sum(counts.values()), "by_status": dict(counts), "diffs": len(diffs)}
    if not args.quiet:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        for d in diffs[:30]:
            print("DIFF", json.dumps(d, ensure_ascii=False), file=sys.stderr)
    if args.check and diffs:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

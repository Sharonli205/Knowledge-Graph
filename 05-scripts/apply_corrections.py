#!/usr/bin/env python3
"""Apply reviewed type/sub_type corrections to cards, evidence, and links."""
import argparse
import json
import re
from pathlib import Path

from migrate_types import NEW_SUBTYPES

NEW_ROOT = Path(__file__).resolve().parents[1]


def set_field(text, key, value):
    return re.sub(rf"(?m)^{re.escape(key)}: .*$", f'{key}: "{value}"', text, count=1)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Apply reviewed card type corrections.")
    parser.add_argument("--input", required=True)
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)
    root = NEW_ROOT
    units = root / "03-knowledge/units"
    evidence = root / "03-knowledge/evidence"
    corrections = [json.loads(line) for line in Path(args.input).read_text(encoding="utf-8").splitlines() if line.strip()]

    applied = []
    errors = []
    for c in corrections:
        old_rel = Path(c["card"])
        old_type = old_rel.parts[0]
        filename = old_rel.name
        new_type = c["new_type"]
        new_sub_type = c["new_sub_type"]
        if new_type not in NEW_SUBTYPES or new_sub_type not in NEW_SUBTYPES[new_type]:
            errors.append((str(old_rel), "invalid new type/sub_type"))
            continue
        src = units / old_rel
        if not src.exists():
            errors.append((str(old_rel), "card not found"))
            continue
        dst = units / new_type / filename
        if dst.exists() and src != dst:
            errors.append((str(old_rel), "target exists"))
            continue

        text = src.read_text(encoding="utf-8")
        text = set_field(text, "type", new_type)
        text = set_field(text, "sub_type", new_sub_type)
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(text, encoding="utf-8")
        if src != dst:
            src.unlink()

        # Evidence: move and update ku_id column
        ev_src = evidence / old_type / filename
        ev_dst = evidence / new_type / filename
        if ev_src.exists():
            ev_text = ev_src.read_text(encoding="utf-8")
            old_stem = f"{old_type}/{filename[:-3]}"
            new_stem = f"{new_type}/{filename[:-3]}"
            ev_text = ev_text.replace(old_stem, new_stem)
            ev_dst.parent.mkdir(parents=True, exist_ok=True)
            ev_dst.write_text(ev_text, encoding="utf-8")
            if ev_src != ev_dst:
                ev_src.unlink()

        # Rewrite links in all cards
        old_link = f"../{old_type}/{filename}"
        new_link = f"../{new_type}/{filename}"
        for card in units.glob("*/*.md"):
            if card == dst:
                continue
            body = card.read_text(encoding="utf-8")
            if old_link in body:
                card.write_text(body.replace(old_link, new_link), encoding="utf-8")

        # Rewrite review skeleton paths
        for name in ("_relation_reviews.jsonl", "_claim_reviews.jsonl"):
            p = evidence / name
            if not p.exists():
                continue
            body = p.read_text(encoding="utf-8")
            old_stem = f"{old_type}/{filename[:-3]}"
            new_stem = f"{new_type}/{filename[:-3]}"
            if old_stem in body:
                p.write_text(body.replace(old_stem, new_stem), encoding="utf-8")

        applied.append({"card": str(old_rel), "new_type": new_type, "new_sub_type": new_sub_type, "reason": c.get("reason", "")})

    out = root / "04-processing/migration/type-corrections.jsonl"
    if applied:
        with open(out, "a", encoding="utf-8") as fh:
            for a in applied:
                fh.write(json.dumps(a, ensure_ascii=False) + "\n")
    if not args.quiet:
        print(json.dumps({"applied": len(applied), "errors": errors}, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

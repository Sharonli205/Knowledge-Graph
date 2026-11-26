#!/usr/bin/env python3
"""Build 03-knowledge/structure/_index.json from structure nodes."""
import argparse
import json
import re
from pathlib import Path

NEW_ROOT = Path(__file__).resolve().parents[1]
LAYERS = ["topics", "themes", "dimensions", "domains"]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Rebuild the structure index.")
    parser.add_argument("--root", default=str(NEW_ROOT))
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)
    root = Path(args.root)
    structure = root / "03-knowledge/structure"
    index = {"version": 1, "layers": {}}
    for layer in LAYERS:
        nodes = []
        for p in sorted((structure / layer).glob("**/*.md")):
            text = p.read_text(encoding="utf-8")
            title = next((line.lstrip("# ").strip() for line in text.splitlines() if line.startswith("# ")), p.stem)
            nodes.append({"path": p.relative_to(structure).as_posix(), "title": title})
        index["layers"][layer] = {"count": len(nodes), "nodes": nodes}
    (structure / "_index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if not args.quiet:
        print(json.dumps({k: v["count"] for k, v in index["layers"].items()}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

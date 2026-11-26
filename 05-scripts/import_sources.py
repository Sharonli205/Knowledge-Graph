#!/usr/bin/env python3
"""Copy the parsed World Design History folders into 02-sources and rewrite registry paths."""
import json
import shutil
import sys
from pathlib import Path

NEW_ROOT = Path(__file__).resolve().parents[1]
REGISTRY = NEW_ROOT / "02-sources/registry.yml"
TARGET = NEW_ROOT / "02-sources/world-design-history"
EXTERNAL_ROOT = Path("/Users/sharon/Desktop/世界设计史/世界设计史解析完的文件")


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


def main():
    entries = parse_registry(REGISTRY)
    TARGET.mkdir(parents=True, exist_ok=True)
    copied = []
    missing = []
    registered_dirs = set()

    for doc_id, e in entries.items():
        src = Path(e.get("path", ""))
        src_dir = Path(e.get("source_dir_original") or src.parent)
        if not src_dir.exists():
            missing.append(doc_id)
            continue
        registered_dirs.add(src_dir.name)
        volume = "vol2" if "世界设计史II" in str(src_dir) else "vol1"
        dst = TARGET / volume / doc_id
        shutil.copytree(
            src_dir,
            dst,
            dirs_exist_ok=True,
            ignore=shutil.ignore_patterns(".DS_Store", "_result.zip", "images"),
        )
        # Rewrite registry entry to internal path
        e["path"] = f"02-sources/world-design-history/{volume}/{doc_id}/full.md"
        pdfs = sorted(dst.glob("*_origin.pdf"))
        if pdfs:
            e["original_path"] = f"02-sources/world-design-history/{volume}/{doc_id}/{pdfs[0].name}"
            e["source_note"] = "含 PDF + Markdown + JSON"
        else:
            e["original_path"] = "—"
            e["source_note"] = "仅 Markdown + JSON；无 PDF/images"
        e["title_zh"] = src_dir.name
        e["volume"] = "I" if volume == "vol1" else "II"
        e["chapter"] = int(doc_id[2:])
        e["source_dir_original"] = str(src_dir)
        copied.append(doc_id)

    # Copy front matter (dirs not registered as chapters)
    for volume in ("世界设计史I", "世界设计史II"):
        vol_dir = EXTERNAL_ROOT / volume
        if not vol_dir.exists():
            continue
        target_vol = TARGET / ("vol1" if volume.endswith("I") and not volume.endswith("II") else "vol2")
        for d in sorted(vol_dir.iterdir()):
            if not d.is_dir() or d.name in registered_dirs:
                continue
            shutil.copytree(
                d,
                target_vol / "front-matter" / d.name,
                dirs_exist_ok=True,
                ignore=shutil.ignore_patterns(".DS_Store", "_result.zip", "images"),
            )

    # Copy INDEX.md
    index = EXTERNAL_ROOT / "INDEX.md"
    if index.exists():
        shutil.copy2(index, TARGET / "INDEX.md")

    # Rewrite registry
    lines = ["# KDS 来源登记", "# 同书不同章节共用 work_id 与 independence_group。", "sources:"]
    for doc_id, e in entries.items():
        lines.append(f"  {doc_id}:")
        for key in ("kind", "path", "original_path", "work_id", "independence_group", "bytes", "sha256_16", "title_zh", "volume", "chapter", "source_note"):
            if key in e:
                val = e[key]
                if key in ("bytes", "chapter"):
                    lines.append(f"    {key}: {val}")
                else:
                    lines.append(f"    {key}: {json.dumps(str(val), ensure_ascii=False)}")
    REGISTRY.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps({"copied": len(copied), "missing": missing, "target": str(TARGET)}, ensure_ascii=False, indent=2))
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())

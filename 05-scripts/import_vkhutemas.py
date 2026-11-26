#!/usr/bin/env python3
"""Import Vkhutemas parsed sources into 02-sources and append registry entries.

Mechanical only: copy full.md + JSON + source.txt (skip images), compute bytes/SHA16,
append to 02-sources/registry.yml, and write a readable index.

Usage:
    python 05-scripts/import_vkhutemas.py --dry-run
    python 05-scripts/import_vkhutemas.py
"""
import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path

NEW_ROOT = Path(__file__).resolve().parents[1]
REGISTRY = NEW_ROOT / "02-sources/registry.yml"
SOURCE_ROOT = Path("/Users/sharon/Desktop/Vkhutemas_解析成果")
TARGET = NEW_ROOT / "02-sources/vkhutemas"
MANIFEST = SOURCE_ROOT / "manifest.json"

SKIP_NAMES = {".DS_Store"}
SKIP_DIRS = {"images"}


def sha16(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


def parse_registry_keys(path):
    keys = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("  ") and not line.startswith("    ") and line.strip().endswith(":"):
            keys.add(line.strip()[:-1])
    return keys


def source_note(doc, entry):
    bits = [f"{doc['lang']} / OCR={doc['ocr']}", doc["method"]]
    if entry.get("backmatter"):
        bits.append("书末资料（非正文）")
    if entry.get("oversized"):
        bits.append("超大文件，建议二次拆分")
    if doc["work_id"] == "arkhitektura-vkhutemas-1920-1927-ocr":
        bits.append("既有乱码 OCR，不得作逐字引文")
    bits.append("无 PDF/images；图片留在原解析目录")
    return "；".join(bits)


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    existing = parse_registry_keys(REGISTRY)
    entries_out = []
    copied = skipped = 0

    for doc in manifest["documents"]:
        for seq, entry in enumerate(doc["entries"], start=1):
            sid = entry["source_id"]
            if sid in existing:
                skipped += 1
                continue
            src_dir = SOURCE_ROOT / sid
            full = src_dir / "full.md"
            if not full.exists():
                raise SystemExit(f"missing full.md: {src_dir}")
            dst = TARGET / doc["work_id"] / sid
            if not args.dry_run:
                dst.mkdir(parents=True, exist_ok=True)
                for child in src_dir.iterdir():
                    if child.name in SKIP_NAMES or child.name in SKIP_DIRS:
                        continue
                    if child.is_dir():
                        shutil.copytree(child, dst / child.name, dirs_exist_ok=True,
                                        ignore=shutil.ignore_patterns(*SKIP_NAMES))
                    else:
                        shutil.copy2(child, dst / child.name)
                copied += 1
            entries_out.append({
                "source_id": sid,
                "kind": "text",
                "path": f"02-sources/vkhutemas/{doc['work_id']}/{sid}/full.md",
                "original_path": "—",
                "work_id": doc["work_id"],
                "independence_group": doc["independence_group"],
                "bytes": full.stat().st_size,
                "sha256_16": sha16(full),
                "title_zh": entry.get("label") if entry.get("label") != "全文" else doc["title_zh"],
                "chapter": seq,
                "source_note": source_note(doc, entry),
            })

    # The 163rd source is legacy page-by-page OCR, listed only under ocr_txt.
    for ocr in [manifest.get("ocr_txt")] if isinstance(manifest.get("ocr_txt"), dict) else manifest.get("ocr_txt", []):
        sid = ocr["source_id"]
        if sid in existing:
            skipped += 1
            continue
        src_dir = SOURCE_ROOT / sid
        full = src_dir / "full.md"
        if not full.exists():
            raise SystemExit(f"missing full.md: {src_dir}")
        dst = TARGET / sid / sid
        if not args.dry_run:
            dst.mkdir(parents=True, exist_ok=True)
            for child in src_dir.iterdir():
                if child.name in SKIP_NAMES or child.name in SKIP_DIRS:
                    continue
                if child.is_dir():
                    shutil.copytree(child, dst / child.name, dirs_exist_ok=True,
                                    ignore=shutil.ignore_patterns(*SKIP_NAMES))
                else:
                    shutil.copy2(child, dst / child.name)
            copied += 1
        entries_out.append({
            "source_id": sid,
            "kind": "text",
            "path": f"02-sources/vkhutemas/{sid}/{sid}/full.md",
            "original_path": "—",
            "work_id": sid,
            "independence_group": f"book_{sid}",
            "bytes": full.stat().st_size,
            "sha256_16": sha16(full),
            "title_zh": "呼捷马斯建筑系作品（逐页乱码 OCR）",
            "chapter": 1,
            "source_note": "ru；既有逐页 OCR 合并，质量差（reopened_source_drift），不得作逐字引文；无 PDF/images",
        })

    if args.dry_run:
        print(json.dumps({"would_copy": len(entries_out), "skipped": skipped,
                          "sample": entries_out[:2]}, ensure_ascii=False, indent=2))
        return 0

    lines = ["", "# Vkhutemas 解析成果（2026-11-14 导入）"]
    for e in entries_out:
        lines.append(f"  {e['source_id']}:")
        for key in ("kind", "path", "original_path", "work_id", "independence_group",
                    "bytes", "sha256_16", "title_zh", "chapter", "source_note"):
            val = e[key]
            if key in ("bytes", "chapter"):
                lines.append(f"    {key}: {val}")
            else:
                lines.append(f"    {key}: {json.dumps(str(val), ensure_ascii=False)}")
    with REGISTRY.open("a", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")

    # Readable index for the new source family.
    md = [
        "# Vkhutemas 解析成果来源索引",
        "",
        "机器源：`02-sources/registry.yml`。原始解析目录：`/Users/sharon/Desktop/Vkhutemas_解析成果`。",
        "",
        "| source_id | work_id | 标题 | 字节 | SHA16 | 备注 |",
        "|---|---|---|---:|---|---|",
    ]
    for e in entries_out:
        title = str(e["title_zh"]).replace("|", "\\|")
        note = str(e["source_note"]).replace("|", "\\|")
        md.append(
            f"| `{e['source_id']}` | `{e['work_id']}` | {title} "
            f"| {e['bytes']} | `{e['sha256_16']}` | {note} |"
        )
    md += ["", f"共 {len(entries_out)} 个来源；本次新导入 {copied} 个目录，已登记跳过 {skipped} 个。", ""]
    (TARGET / "INDEX.md").write_text("\n".join(md), encoding="utf-8")

    print(json.dumps({"copied": copied, "skipped": skipped, "registered": len(entries_out)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

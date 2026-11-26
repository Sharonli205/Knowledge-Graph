#!/usr/bin/env python3
"""Refresh registry.yml and source-index.md from the copied sources."""
import hashlib
import json
from pathlib import Path

NEW_ROOT = Path(__file__).resolve().parents[1]
REGISTRY = NEW_ROOT / "02-sources/registry.yml"
TARGET = NEW_ROOT / "02-sources/world-design-history"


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


def sha16(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


def main():
    entries = parse_registry(REGISTRY)
    rows = []
    for doc_id, e in entries.items():
        volume = e.get("volume") or ("II" if int(doc_id[2:]) >= 20 else "I")
        vol_dir = "vol2" if volume == "II" else "vol1"
        target = TARGET / vol_dir / doc_id
        full = target / "full.md"
        if not full.exists():
            continue
        pdfs = sorted(target.glob("*_origin.pdf"))
        e["path"] = f"02-sources/world-design-history/{vol_dir}/{doc_id}/full.md"
        e["original_path"] = (
            f"02-sources/world-design-history/{vol_dir}/{doc_id}/{pdfs[0].name}" if pdfs else "—"
        )
        e["bytes"] = full.stat().st_size
        e["sha256_16"] = sha16(full)
        e["source_note"] = "含 PDF + Markdown + JSON" if pdfs else "仅 Markdown + JSON；无 PDF/images"
        rows.append((doc_id, e))

    lines = ["# KDS 来源登记", "# 同书不同章节共用 work_id 与 independence_group。", "sources:"]
    for doc_id, e in rows:
        lines.append(f"  {doc_id}:")
        for key in ("kind", "path", "original_path", "work_id", "independence_group", "bytes", "sha256_16", "title_zh", "volume", "chapter", "source_note"):
            if key not in e:
                continue
            val = e[key]
            if key in ("bytes", "chapter"):
                lines.append(f"    {key}: {val}")
            else:
                lines.append(f"    {key}: {json.dumps(str(val), ensure_ascii=False)}")
    REGISTRY.write_text("\n".join(lines) + "\n", encoding="utf-8")

    md = [
        "# 来源登记",
        "",
        "机器源：`02-sources/registry.yml`。",
        "",
        "| doc_id | 卷 | 章 | 标题 | 字节 | SHA16 | PDF |",
        "|---|---|---|---|---:|---|---|",
    ]
    for doc_id, e in rows:
        title = str(e.get("title_zh", "")).replace("|", "\\|")
        md.append(
            f"| `{doc_id}` | {e.get('volume', '')} | {e.get('chapter', '')} | {title} "
            f"| {e.get('bytes', '')} | `{e.get('sha256_16', '')}` | {'有' if e.get('original_path') != '—' else '—'} |"
        )
    md.append("")
    md.append(f"共 {len(rows)} 个来源；`work_id: world-design-history`，`independence_group: book_world-design-history`。")
    (NEW_ROOT / "02-sources/source-index.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(json.dumps({"sources": len(rows), "pdf": sum(1 for _, e in rows if e.get("original_path") != "—")}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    raise SystemExit(main())

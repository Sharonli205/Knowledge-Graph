#!/usr/bin/env python3
"""Build 02-sources/registry.yml and a readable source index from the legacy index."""
import json
import sys
from pathlib import Path

NEW_ROOT = Path(__file__).resolve().parents[1]
OLD_ROOT = NEW_ROOT.parent / "My-Agent"


def main():
    if not OLD_ROOT.exists():
        print("旧 My-Agent 已移除；registry.yml 已存在，无需重建。", file=sys.stderr)
        return 1
    old = OLD_ROOT / "02-sources/source-index.jsonl"
    rows = [json.loads(line) for line in old.read_text(encoding="utf-8").splitlines() if line.strip()]
    out = NEW_ROOT / "02-sources"
    out.mkdir(parents=True, exist_ok=True)

    lines = ["# KDS 来源登记", "# 同书不同章节共用 work_id 与 independence_group。", "sources:"]
    for r in rows:
        doc_id = r.get("doc_id")
        path = r.get("path", "")
        note = ""
        manifest = OLD_ROOT / "03-processing" / doc_id / "manifest.json"
        if manifest.exists():
            m = json.loads(manifest.read_text(encoding="utf-8"))
            resolved = m.get("source_md_resolved")
            if resolved and not Path(path).exists():
                path = resolved
                note = m.get("source_note", "使用镜像解析结果")
        lines.extend([
            f"  {doc_id}:",
            "    kind: text",
            f"    path: {json.dumps(path, ensure_ascii=False)}",
            "    original_path: —",
            "    work_id: world-design-history",
            "    independence_group: book_world-design-history",
            f"    bytes: {r.get('bytes', 0)}",
            f"    sha256_16: {json.dumps(r.get('sha256_16', ''), ensure_ascii=False)}",
        ])
        if note:
            lines.append(f"    source_note: {json.dumps(note, ensure_ascii=False)}")
    (out / "registry.yml").write_text("\n".join(lines) + "\n", encoding="utf-8")

    md = [
        "# 来源登记",
        "",
        "机器源：`02-sources/registry.yml`。",
        "",
        "| doc_id | 卷 | 章 | 标题 | 字节 | SHA16 |",
        "|---|---|---|---|---:|---|",
    ]
    for r in rows:
        title = str(r.get("title_zh", "")).replace("|", "\\|")
        md.append(
            f"| `{r.get('doc_id')}` | {r.get('volume', '')} | {r.get('chapter', '')} "
            f"| {title} | {r.get('bytes', '')} | `{r.get('sha256_16', '')}` |"
        )
    md.append("")
    md.append(f"共 {len(rows)} 个来源，全部归入 `book_world-design-history` 独立性组。")
    (out / "source-index.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"wrote {len(rows)} sources")


if __name__ == "__main__":
    raise SystemExit(main())

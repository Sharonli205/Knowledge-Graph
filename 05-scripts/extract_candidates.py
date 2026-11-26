#!/usr/bin/env python3
"""Mechanically extract candidate knowledge-unit mentions from chapter full.md.

This is a *recall* aid only. It does not decide identity, type, or admission.
Outputs one JSONL per chapter: candidate surface form, surface kind, section,
context snippet, and whether the de-duplication index already has a hit.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dedup_index import build, norm  # noqa: E402

NEW_ROOT = Path(__file__).resolve().parents[1]

# 《...》 titles
BOOK = re.compile(r"《([^》]{1,40})》")
# （English Name） / (English Name)
PAREN_EN = re.compile(r"[（(]([A-Za-z][A-Za-z0-9 .,'’\-&/:]{2,60})[）)]")
# figure captions: 图1.01：xxx
CAPTION = re.compile(r"^图\s*\d+[.\-]\d+\s*[：:]?\s*(.{4,120})$")
# quoted terms  “...”
QUOTED = re.compile(r"[“\"]([^”\"]{2,20})[”\"]")
# institution-ish suffixes
ORG = re.compile(
    r"([\u4e00-\u9fa5A-Za-z·\-]{2,24}(?:公司|学院|大学|博物馆|美术馆|协会|联盟|学会|工厂|工场|事务所|工作室|出版社|杂志社|报社|剧院|剧院|学校|研究会|委员会|基金会|银行|百货|商行|工厂|车间|合作社|公社|政府|部|局))"
)
# person-ish: Chinese name followed by （English） handled by PAREN_EN; also 姓氏·名
DOTTED = re.compile(r"([\u4e00-\u9fa5]{1,4}·[\u4e00-\u9fa5]{1,8})")
YEAR = re.compile(r"(1[5-9]\d{2}|20[0-2]\d)\s*年")


def sections(lines):
    """Yield (section_title, [line_no, text])."""
    current = "（开头）"
    buf = []
    for i, line in enumerate(lines, 1):
        s = line.strip()
        if s.startswith("#"):
            if buf:
                yield current, buf
            current = s.lstrip("#").strip() or current
            buf = []
            continue
        if s:
            buf.append((i, s))
    if buf:
        yield current, buf


def candidates_for(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    out = []
    for section, items in sections(lines):
        for ln, text in items:
            if text.startswith("版权信息") or "Wikimedia" in text or "http" in text:
                continue
            for m in BOOK.finditer(text):
                out.append(("book_title", m.group(1), section, ln, text))
            for m in PAREN_EN.finditer(text):
                out.append(("paren_en", m.group(1).strip(), section, ln, text))
            for m in QUOTED.finditer(text):
                out.append(("quoted", m.group(1), section, ln, text))
            for m in ORG.finditer(text):
                out.append(("org_suffix", m.group(1), section, ln, text))
            for m in DOTTED.finditer(text):
                out.append(("dotted_name", m.group(1), section, ln, text))
            cm = CAPTION.match(text)
            if cm:
                out.append(("caption", cm.group(1), section, ln, text))
    return out


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(NEW_ROOT))
    parser.add_argument("--source-root", default="/Users/研究生/设计书籍/世界设计史/世界设计史解析完的文件")
    parser.add_argument("--out", default=None)
    parser.add_argument("--chapter", action="append", default=[])
    args = parser.parse_args(argv)

    root = Path(args.root)
    src = Path(args.source_root)
    out_dir = Path(args.out) if args.out else root / "04-processing/catalog/candidates"
    out_dir.mkdir(parents=True, exist_ok=True)

    _, index = build(root)

    files = [p for p in sorted(src.glob("世界设计史*/*/full.md")) if "_对照_pipeline" not in p.as_posix()]
    if args.chapter:
        files = [p for p in files if any(c in p.parent.name for c in args.chapter)]

    summary = {}
    for path in files:
        rows = candidates_for(path)
        seen = {}
        for kind, surface, section, ln, text in rows:
            key = (kind, norm(surface))
            if not key[1]:
                continue
            if key in seen:
                seen[key]["count"] += 1
                continue
            hit = index.get(key[1], [])
            seen[key] = {
                "kind": kind,
                "surface": surface,
                "section": section,
                "line": ln,
                "count": 1,
                "existing": [h["path"] for h in hit][:3],
                "context": text[:160],
            }
        recs = list(seen.values())
        name = path.parent.name.replace("/", "_")
        (out_dir / f"{name}.jsonl").write_text(
            "\n".join(json.dumps(r, ensure_ascii=False) for r in recs) + "\n", encoding="utf-8"
        )
        total = len(recs)
        new = sum(1 for r in recs if not r["existing"])
        summary[path.parent.name] = {"total": total, "unmatched": new}
    print(json.dumps({"chapters": len(summary), **{"detail": summary}}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

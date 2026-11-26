#!/usr/bin/env python3
"""Normalize reviewed relations and build relations.json / graph.json / graph.html."""
import argparse
import html
import json
from collections import Counter
from pathlib import Path

NEW_ROOT = Path(__file__).resolve().parents[1]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Build KDS relation and graph exports.")
    parser.add_argument("--root", default=str(NEW_ROOT))
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)
    root = Path(args.root)
    knowledge = root / "03-knowledge"
    index_path = knowledge / "units/_index.json"
    index = json.loads(index_path.read_text(encoding="utf-8")) if index_path.exists() else {"units": []}
    by_path = {u["path"]: u for u in index.get("units", [])}

    reviews = knowledge / "evidence/_relation_reviews.jsonl"
    edges = []
    pending = 0
    if reviews.exists():
        for line in reviews.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("verdict") == "supported" and r.get("reviewed") is True:
                edges.append({
                    "rel_id": r.get("rel_id"),
                    "source": r.get("source"),
                    "predicate": r.get("predicate"),
                    "target": r.get("target"),
                    "evidence": r.get("evidence"),
                })
            else:
                pending += 1

    (knowledge / "relations.json").write_text(json.dumps(edges, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    nodes = [
        {"id": p, "label": u.get("title") or p, "type": u.get("type")}
        for p, u in by_path.items()
    ]
    links = [{"source": e["source"], "target": e["target"], "predicate": e["predicate"]} for e in edges]
    graph = {"nodes": nodes, "links": links, "pending_relations": pending}
    (knowledge / "graph.json").write_text(json.dumps(graph, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    degree = Counter()
    for e in edges:
        degree[e["source"]] += 1
        degree[e["target"]] += 1
    preds = Counter(e["predicate"] for e in edges)
    hub_rows = []
    for pid, deg in degree.most_common(30):
        rel = pid.replace("units/", "")
        u = by_path.get(rel + ".md", {})
        label = html.escape(u.get("title") or pid)
        typ = html.escape(u.get("type", ""))
        hub_rows.append(
            f'<tr><td><a href="../03-knowledge/units/{html.escape(rel)}.md">{label}</a></td>'
            f"<td>{typ}</td><td>{deg}</td></tr>"
        )
    pred_rows = "".join(
        f"<tr><td><code>{html.escape(p)}</code></td><td>{n}</td></tr>"
        for p, n in preds.most_common()
    )
    page = f"""<!doctype html>
<html lang="zh"><meta charset="utf-8"><title>KDS 知识图谱</title>
<style>
 body{{font-family:system-ui,-apple-system,sans-serif;max-width:980px;margin:50px auto;line-height:1.7;color:#111}}
 a{{color:#2563eb;text-decoration:none}} a:hover{{text-decoration:underline}}
 .stats{{display:flex;gap:14px;flex-wrap:wrap;margin:18px 0}}
 .stats div{{background:#f3f4f6;padding:10px 14px;border-radius:8px}}
 table{{border-collapse:collapse;width:100%;margin-top:18px;font-size:14px}}
 th,td{{border-bottom:1px solid #e5e7eb;padding:8px;text-align:left;vertical-align:top}}
 th{{background:#fafafa}}
 code{{background:#f3f4f6;padding:2px 5px;border-radius:4px}}
</style>
<h1>KDS 知识图谱</h1>
<p>已放行关系组成的静态统计页。完整节点/边数据见 <code>graph.json</code> 与 <code>relations.json</code>。</p>
<div class="stats">
 <div>节点 <b>{len(nodes)}</b></div>
 <div>已放行边 <b>{len(edges)}</b></div>
 <div>非 supported <b>{pending}</b></div>
</div>
<p><a href="../../06-ui-preview/structure.html">← 知识结构（五层）</a> ｜ <a href="../units/index.md">知识元索引</a></p>
<h2>高连接节点（前 30）</h2>
<table><tr><th>知识元</th><th>类型</th><th>度数</th></tr>{''.join(hub_rows)}</table>
<h2>谓词分布</h2>
<table><tr><th>谓词</th><th>边数</th></tr>{pred_rows}</table>
</html>
"""
    (knowledge / "graph.html").write_text(page, encoding="utf-8")

    if not args.quiet:
        print(json.dumps({"nodes": len(nodes), "edges": len(edges), "pending": pending}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

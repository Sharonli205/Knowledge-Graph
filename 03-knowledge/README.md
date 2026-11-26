# 03-knowledge 交接物

> 下游只读本目录；不在这里维护第二套规则。

| 路径 | 内容 |
|---|---|
| `units/<type>/<slug>.md` | 知识卡：14 项元数据 + 五节内容 + 关系区 |
| `units/_index.json` | 派生索引（`index.py`） |
| `units/index.md` | 可读索引 |
| `evidence/<type>/<slug>.md` | 9 列证据表 |
| `evidence/_review.yml` | 证据行级判读 |
| `evidence/_claim_reviews.jsonl` | 陈述句级判读 |
| `evidence/_support_bundles.yml` | 多段/多源组合支持 |
| `evidence/_relation_reviews.jsonl` | 关系门禁 |
| `structure/` | Topic / Theme / Dimension / Domain |
| `external/` | 外部全文缓存 |
| `relations.json` | 已放行关系（派生） |
| `graph.json` / `graph.html` | 图谱（派生） |

## 边界

1. 卡片由 Agent/人写入；派生文件由脚本重建。
2. `relations.json` 只含经门禁放行的边；`pending` 不进入。
3. `evidence_status` / `confidence` 由 `status.py` 派生。
4. 旧 `My-Agent` 已于 2026-11-12 移至废纸篓；迁移账本见 `04-processing/migration/`。

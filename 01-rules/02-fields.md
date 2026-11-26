# 02 元数据 14 项

> 全局统一，任何类型不得新增元数据字段。类型专有信息写入内容五节。

| # | 字段 | 必填 | 说明 |
|---|---|---|---|
| 1 | `title` | 是 | `中文名（English name）` |
| 2 | `name_en` | 是 | 标准英文名 |
| 3 | `type` | 是 | 15 类之一 |
| 4 | `sources` | 是 | 每条含 `citation`、`location`、`doc_id` |
| 5 | `created` | 是 | 建卡日期 `YYYY-MM-DD` |
| 6 | `updated` | 是 | 每次实质更新一行：日期 + 摘要 |
| 7 | `aliases` | 否 | 显示名之外的一切名称形式 |
| 8 | `sub_type` | 否 | 受控子类，见 `01-sub-types.md` |
| 9 | `status` | 否 | `active / superseded` |
| 10 | `conflicts` | 否 | 异文与各自依据 |
| 11 | `evidence_status` | 派生 | 不手填；由 `status.py` 计算 |
| 12 | `confidence` | 派生 | 不手填；由 `status.py` 计算 |
| 13 | `links` | 否 | Wikidata / Wikipedia / 权威库 |
| 14 | `location` | 否 | 粗粒度所在地 |

## Frontmatter 示例

```yaml
---
title: 亨利·福特（Henry Ford）
name_en: Henry Ford
type: person
sub_type: industrialist
sources:
  - citation: "《世界设计史》第 17 章，L88–99"
    location: "亨利·福特与大规模生产一节"
    doc_id: world-design-history-ch17
created: 2026-11-11
updated:
  - date: 2026-11-11
    note: 建卡；录入生卒、身份与流水线
aliases: [Ford, Henry]
status: active
conflicts: []
evidence_status: source_backed
confidence: medium
links: []
location: 美国
---
```

## 硬规则

1. `evidence_status` 与 `confidence` 只能由 `status.py` 写入；手填视为错误。
2. `sources[].doc_id` 必须精确等于 `02-sources/registry.yml` 的 source id。
3. `title` 与 `name_en` 不得为空；`title` 必须含中文名与英文名。
4. 无内容的可选字段整段省略，不写 `待补`、`None`、`不详`。
5. 日期用 ISO 或明确精度；未知用 `未核 / 未载 / 不适用`。

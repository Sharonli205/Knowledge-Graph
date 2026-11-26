# 05 证据记录 9 列

| 列 | 要求 |
|---|---|
| `evidence_id` | 全局唯一，`evd-<slug>-<NNN>` |
| `ku_id` | 对应卡片路径或稳定 ID |
| `field` | 被支持的字段/陈述 |
| `source_id` | 精确等于卡 `sources[].doc_id` |
| `source_span` | 章/印刷页/行段；网页小节 + 访问日期 |
| `original_quote` | 原书逐字；外部网页按需摘引；无法逐字写「转述：」 |
| `claim_scope` | 五级之一，见 `05-claim-scope.md` |
| `independence_group` | 见 `05-independence.md` |
| `accessed_date` | 外部来源必填 |

## 表格写法

```markdown
| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-henry-ford-001 | units/person/henry-ford | 生卒 | world-design-history-ch17 | L88 | 亨利·福特（Henry Ford, 1863—1947）是美国汽车制造商 | basic_fact | book_world-design-history-ch17 | — |
```

## 硬规则

1. `evidence_id` 不得重复；改名需保留旧 ID 映射。
2. `source_id` 必须是 `02-sources/registry.yml` 中存在的来源。
3. 原书来源 `original_quote` 为空 → 证据无效。
4. 外部来源必须填 `accessed_date`。
5. 不得把摘要当原文；不得补写引文。

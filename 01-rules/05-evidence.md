# 05 证据模型

> 有值必有证据；状态由证据派生。
> 证据不写在卡片正文里，单独放 `03-knowledge/evidence/<type>/<slug>.md`。

## 三层

| 层 | 文件 | 作用 |
|---|---|---|
| 证据行 | `evidence/<type>/<slug>.md` | 9 列表格，逐条可回访 |
| 行级判读 | `evidence/_review.yml` | evidence_id → claim_ids / stance / support_review |
| 陈述级判读 | `evidence/_claim_reviews.jsonl` | claim_id → outcome |
| 组合判读 | `evidence/_support_bundles.yml` | 多段/多源合证 |

## 硬规则

1. 原书来源 `original_quote` 必填逐字；外部网页按需摘引，不反译。
2. 引文不能逐字时写「转述：……」，不得把摘要加引号当原文。
3. 单一来源一律封顶 `source_backed`。
4. `claim_scope` 不越级；`entity_identity_only` 不能证明具体事实。
5. 同组来源不算独立第二来源。
6. 审阅完成 ≠ 支持成立；`partial / unsupported / unverifiable` 必须保留并报告。

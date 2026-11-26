# 04-processing 过程与审计

> 追溯用；下游不读本目录。

| 路径 | 内容 |
|---|---|
| `catalog/` | 分类账：逐对象 admit / reject / pending |
| `pools/` | Other / 候选关系 / 字段候选 / 休眠 |
| `reports/` | 来源处理、迁移、审阅报告 |
| `migration/` | 8→15 类型账本、复核队列、旧→新对照 |

## 当前

- `migration/type-map.jsonl`：2,325 条类型映射。
- `migration/review-queue.jsonl`：306 条待复核。
- `reports/migration-report.md`：迁移报告。

## 规则

1. 不在这里维护第二套规则。
2. 报告只陈述状态，不替代语义裁决。
3. 迁移账本保留旧 `ku_id` 与新路径映射，便于回滚。

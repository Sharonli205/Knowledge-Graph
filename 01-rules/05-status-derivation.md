# 05 状态派生

> `evidence_status` 与 `confidence` 是派生字段，不手填。
> 顺序：逐陈述 claim → 证据 → 字段状态 → 整卡取最低。

## evidence_status

| 条件 | 状态 |
|---|---|
| 缺证据／支持待核／仅模型推断 | `unverified` |
| 有可回访来源，支持关系已显式核准，无独立印证 | `source_backed` |
| 同一陈述有 ≥2 个独立分组支持，无未决冲突 | `partially_verified` |
| 完整独立核实（仅人工授权） | `externally_verified` |

## confidence

| 条件 | 置信度 |
|---|---|
| 有缺口 | `low` |
| 全部有支持但仍有单源 | `medium` |
| 全部独立印证且无冲突 | `high` |

## 硬规则

1. 脚本只报告，默认不回写；`--fix` 需用户授权。
2. 单源一律封顶 `source_backed`。
3. 不得因来源数量机械推导 `confidence`；看独立性与一致性。
4. 冲突未决 → 整卡降级，保留异文。
5. 书目型字段（研究文献、评价）不参与状态派生。
6. `externally_verified` 只能人工赋值，脚本不得自动写入。

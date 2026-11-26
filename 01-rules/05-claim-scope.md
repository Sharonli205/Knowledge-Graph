# 05 claim_scope 五级

| 级别 | 能证明什么 | 典型证据 |
|---|---|---|
| `entity_identity_only` | 只证明对象存在/身份 | 名录、标题、QID |
| `basic_fact` | 一个基本事实（生卒、地点、年代） | 原书一句明确陈述 |
| `bibliographic_fact` | 书目信息 | 版权页、书目记录 |
| `source_claim` | 来源里这样说了 | 作者判断、二手叙述 |
| `interpretive_claim` | 解释性主张 | 史学解释、评价 |

## 封顶规则

- 单一 `entity_identity_only` → 最高 `partially_verified` 的字段级证据，不能证明具体事实。
- 单一 `source_claim` → 整卡最高 `source_backed`。
- `interpretive_claim` 不参与事实字段的 `externally_verified` 判定。
- `bibliographic_fact` 只支持书目字段，不自动提升事实字段。

## 越级禁止

- 不得把 `entity_identity_only` 写成 `basic_fact`。
- 不得把维基页面存在写成 `externally_verified`。
- 不得把模型推断写成 `source_claim`。

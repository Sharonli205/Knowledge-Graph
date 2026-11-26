# 04 候选关系池

> 新谓词先入池，不直接进 `predicates.yml`。

## 进入条件

- 现有 44 个谓词无法表达；
- 至少 5 条关系，或跨 3 个来源；
- 有明确的 domain/range 与反向谓词；
- 不是 `related_to` / `associated_with` 这类泛关联。

## 记录格式

`04-processing/pools/relation-candidates.md`：

| 候选谓词 | domain | range | 反向 | 出现次数 | 来源 | 例子 | 状态 |
|---|---|---|---:|---|---|---|---|
| `trained_by` | person | institution | `trained` | 3 | ch20, ch28 | 某人在某校受训 | pending |

## 转正

1. 攒够 5 条或跨 3 来源。
2. 写明 domain/range、反向、语义边界。
3. 同步 `predicates.yml`、`04-relations.md`、`05-scripts/validate.py` 与测试。
4. 旧关系不自动重写；需要时另立迁移批次。

## 淘汰

- 长期无使用、与现有谓词重复、语义过宽 → 标 `dormant`，不删除。
- 历史关系保留原谓词，不因淘汰而改写。

# 迁移报告（2026-11-12）

> 来源：旧 `My-Agent/`（已于 2026-11-12 移至废纸篓）；目标：本目录。
> 性质：**结构迁移**，不是语义重审。
> 后续：ch01–ch37 高显著度覆盖审计新增 366 张，当前 **2,691 张**；详见 `04-processing/reports/coverage-report.md`。

## 一、总量

| 项 | 数量 |
|---|---:|
| 旧 KU | 2,325 |
| 新卡片 | 2,325 |
| 证据表 | 2,325 |
| claim 审阅骨架 | 462 |
| relation 审阅骨架 | 1,666 |
| 类型映射待复核 | 306 |

## 二、15 类计数

| 类型 | 数量 |
|---|---:|
| person | 734 |
| family | 0 |
| institution | 396 |
| political_entity | 75 |
| civilization | 23 |
| culture | 73 |
| place | 76 |
| building | 50 |
| work | 400 |
| publication | 170 |
| archive | 1 |
| term | 43 |
| concept | 85 |
| event | 110 |
| procedure | 89 |
| **合计** | **2,325** |

## 三、待复核类型（306）

| 旧类型/子类型 | 新类型 | 数量 | 待复核点 |
|---|---|---|---:|---|
| `place/polity` | `political_entity` | 75 | 子类型（empire/kingdom/republic/…）未定 |
| `term/concept` | `concept` | 73 | 观念 vs 术语 |
| `work/building` | `building` | 50 | 建筑子类型未定 |
| `term/style` | `culture` | 38 | 文化 vs 术语 |
| `term/movement` | `culture` | 35 | 文化 vs 术语 |
| `place/cultural_region` | `civilization` | 23 | 文明 vs 文化 vs 地点 |
| `term/principle` | `concept` | 6 | 观念 vs 术语 |
| `term/theory` | `concept` | 6 | 观念 vs 术语 |

账本：`04-processing/migration/type-map.jsonl`
复核队列：`04-processing/migration/review-queue.jsonl`

## 四、证据与状态

- 旧数据没有逐字引文；证据表 `original_quote` 为「转述」，`claim_scope: source_claim`。
- 全部 2,325 张卡当前 `evidence_status: source_backed`、`confidence: medium`（单来源、单组）。
- 462 条 claim 全部 `pending`。
- 1,666 条 relation 全部 `pending`；`relations.json` 当前为空，`graph.json` 0 条边。

## 五、机械门禁

| 检查 | 结果 |
|---|---|
| `validate.py` | 2,325 卡，0 error，0 warning |
| `status.py --check` | 0 差异 |
| `index.py` | 2,325 卡，15 类索引 |
| `graph.py` | 2,325 节点，0 边，1,666 待审 |
| `structure_build.py` | 0 Topic/Theme/Dimension/Domain |
| `unittest` | 10 tests 通过 |
| `check_pipeline.py` | 机械通过 |
| `check_pipeline.py --transcription` | 37 个来源路径全部存在，0 缺失 |
| `check_pipeline.py --semantic` | 462 claim + 1,666 relation 待审，按预期非零 |

## 六、已知缺口

1. **英文描述**：全部标「未核（迁移；待翻译）」。
2. **逐字引文**：迁移证据为转述，不是原书原文。
3. **语义审阅**：462 claim + 1,666 relation 待审。
4. **类型复核**：306 条待确认。
5. **知识结构**：Topic/Theme/Dimension/Domain 尚未从 KU 涌现。

## 七、下一步

1. 逐条复核 `review-queue.jsonl`，锁定 15 类与子类型。
2. 按章补逐字引文与语义判读（`_review.yml` / `_claim_reviews.jsonl` / `_relation_reviews.jsonl`）。
3. 关系门禁放行后重建 `relations.json` / `graph.json`。
4. 攒够 20 个新 KU 后触发知识发现。
5. 机械 + 语义门禁均通过后，再切换旧 `My-Agent` 为 legacy。

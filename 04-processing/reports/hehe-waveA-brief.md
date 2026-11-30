# 和合文化第一波：天台地方研究 6 份

> 6 个 agent，目标 58 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字中文 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## A1. 寒山拾得与「和合」（8 张）

- 源文：`02-sources/hanshan-shide-and-hehe/full.md`，source_id `hanshan-shide-and-hehe`。
- 重点：寒山/拾得生平传说、和合神、和合二仙、天台二圣。
- 输出：`04-processing/wdh-proposals/hanshan-shide-and-hehe-batch1.json`。

## A2. “和合二仙”符号演变与设计衍生（10 张）

- 源文：`02-sources/hehe-erxian-symbol-evolution-design/full.md`，source_id `hehe-erxian-symbol-evolution-design`。
- 重点：符号演变、建筑构件、日常用品、文人意境、现代设计“形意神”延展。
- 输出：`04-processing/wdh-proposals/hehe-erxian-symbol-evolution-design-batch1.json`。

## A3. 天台山和合文化论纲（10 张）

- 源文：`02-sources/tiantai-hehe-culture-outline-2017/full.md`，source_id `tiantai-hehe-culture-outline-2017`。
- 重点：天台山文化意义、和合文化确立、“一体两翼三个层面”、三教和合、中华和合文化典型。
- 输出：`04-processing/wdh-proposals/tiantai-hehe-culture-outline-2017-batch1.json`。

## A4. 天台山和合文化研究综述（8 张）

- 源文：`02-sources/tiantai-hehe-research-review-2017/full.md`，source_id `tiantai-hehe-research-review-2017`。
- 重点：研究综述、探源方法、内涵、地位、价值。
- 输出：`04-processing/wdh-proposals/tiantai-hehe-research-review-2017-batch1.json`。

## A5. 天台山文化“和合学”概论（10 张）

- 源文：`02-sources/tiantai-hehexue-introduction-zhouqi/full.md`，source_id `tiantai-hehexue-introduction-zhouqi`。
- 重点：自然人文地理、天人和合论、社会和合论、三教和合。
- 输出：`04-processing/wdh-proposals/tiantai-hehexue-introduction-zhouqi-batch1.json`。

## A6. 叶凌君《天台山——“和合文化”之源》（12 张）

- 源文：`02-sources/ye-lingjun-tiantai-source-of-hehe-2008/full.md`，source_id `ye-lingjun-tiantai-source-of-hehe-2008`。
- 重点：天台山作为和合文化之源、寒山拾得、和合二圣、历史脉络。
- 输出：`04-processing/wdh-proposals/ye-lingjun-tiantai-source-of-hehe-2008-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

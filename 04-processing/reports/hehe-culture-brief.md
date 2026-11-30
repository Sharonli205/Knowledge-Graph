# 天台“和合”文化 3 份蒸馏规范

> 3 个 agent，目标 30 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字中文 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## A1. 和合文化论文（10 张）

- 源文：`02-sources/hehe-culture-in-tiantai/full.md`，source_id `hehe-culture-in-tiantai`。
- 重点：“和合”词源/词义、三大源头、天台山语境、和合二仙信仰与图像。
- 输出：`04-processing/wdh-proposals/hehe-culture-in-tiantai-batch1.json`。

## A2. 和合二仙博物馆藏品图录（15 张）

- 源文：`02-sources/hehe-museum-collection/full.md`，source_id `hehe-museum-collection`。
- 重点：石格窗、石刻门架、石雕门构件、木雕/造像、和合二仙图像、博物馆收藏与展示。
- 只取连续正文/展签；图版说明不建卡。
- 输出：`04-processing/wdh-proposals/hehe-museum-collection-batch1.json`。

## A3. 天台县非遗名录（5 张）

- 源文：`02-sources/tiantai-intangible-heritage/full.md`，source_id `tiantai-intangible-heritage`。
- 重点：国家级/省级/市级/县级非遗项目、和合文化相关项目、传承与保护。
- 输出：`04-processing/wdh-proposals/tiantai-intangible-heritage-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

# 经典书目第三波：Baudrillard / Miller / Kubler《The Shape of Time》

> 3 个 agent，每个 15 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## C1. Baudrillard, The System of Objects（15 张）

- 源文：`02-sources/baudrillard-system-of-objects-1968/full.md`，source_id `baudrillard-system-of-objects-1968`。
- 重点：物体系、消费社会、符号价值、模型/系列、室内环境、小工具/自动机、信贷、广告、收藏。
- 以 concept/term 为主；已有卡只写 relations。
- 输出：`04-processing/wdh-proposals/baudrillard-system-of-objects-1968-batch1.json`。

## C2. Miller, Material Culture and Mass Consumption（15 张）

- 源文：`02-sources/miller-material-culture-and-mass-consumption-1987/full.md`，source_id `miller-material-culture-and-mass-consumption-1987`。
- 重点：物质文化、大众消费、对象化、辩证关系、购物、消费的社会性、人类学视角。
- 以 concept/term 为主；已有 `person/daniel-miller` 若存在，只写 relations。
- 输出：`04-processing/wdh-proposals/miller-material-culture-and-mass-consumption-1987-batch1.json`。

## C3. Kubler, The Shape of Time（15 张）

- 源文：`02-sources/kubler-shape-of-time-1962/full.md`，source_id `kubler-shape-of-time-1962`。
- 重点：物的历史、prime/latched sequence、duration、艺术事件、生物/物理隐喻、风格、经典、时间。
- 以 concept/term 为主；输出：`04-processing/wdh-proposals/kubler-shape-of-time-1962-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

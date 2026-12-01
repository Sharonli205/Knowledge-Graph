# 设计建筑第四批第三波：建筑/设计 6 份

> 6 个 agent，目标 64 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## C1. Design for London（12 张）

- 源文：`02-sources/design-for-london-urban-thinking/full.md`，source_id `design-for-london-urban-thinking`。
- 重点：伦敦设计政策、城市设计、Design for London 机构、公共空间项目。
- 输出：`04-processing/wdh-proposals/design-for-london-urban-thinking-batch1.json`。

## C2. The Venice Variations（12 张）

- 源文：`02-sources/psarra-the-venice-variations/full.md`，source_id `psarra-the-venice-variations`。
- 重点：威尼斯建筑/城市、空间句法、城市形态、案例。
- 输出：`04-processing/wdh-proposals/psarra-the-venice-variations-batch1.json`。

## C3. Renaissance Fun Machines（12 张）

- 源文：`02-sources/renaissance-fun-machines-behind-the-scenes/full.md`，source_id `renaissance-fun-machines-behind-the-scenes`。
- 重点：文艺复兴剧场机械、舞台装置、自动机、透视布景。
- 输出：`04-processing/wdh-proposals/renaissance-fun-machines-behind-the-scenes-batch1.json`。

## C4. Richard Neutra Architecture（12 张）

- 源文：`02-sources/richard-neutra-architecture/full.md`，source_id `richard-neutra-architecture`。
- 重点：Neutra 建筑、国际风格到加州现代、住宅与景观。
- 输出：`04-processing/wdh-proposals/richard-neutra-architecture-batch1.json`。

## C5. Olivetti Identities / Walter Ballmer（10 张）

- 源文：`02-sources/barbieri-fornari-walter-ballmer-olivetti/full.md`，source_id `barbieri-fornari-walter-ballmer-olivetti`。
- 重点：Olivetti 企业形象、空间与语言、Walter Ballmer、品牌/平面设计。
- 输出：`04-processing/wdh-proposals/barbieri-fornari-walter-ballmer-olivetti-batch1.json`。

## C6. Digital Design History（6 张）

- 源文：`02-sources/conte-marechal-the-prodigious-decades/full.md`，source_id `conte-marechal-the-prodigious-decades`。
- 重点：数字设计史、方法论、数字转向、史学问题。
- 输出：`04-processing/wdh-proposals/conte-marechal-the-prodigious-decades-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

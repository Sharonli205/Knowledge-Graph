# 经典书目第四波：Kubler《古代美洲》/ Grabar / Heskett

> 3 个 agent，每个 15–25 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## D1. Kubler, The Art and Architecture of Ancient America（25 张）

- 源文：`02-sources/kubler-art-and-architecture-of-ancient-america-1962/full.md`，source_id `kubler-art-and-architecture-of-ancient-america-1962`。
- 重点：墨西哥文明（奥尔梅克、特奥蒂瓦坎、托尔特克、阿兹特克）、玛雅、安第斯（查文、莫切、纳斯卡、蒂瓦纳科、印加）；建筑、城市、雕刻、材料、年代。
- 已有 `civilization/mesoamerica`（很薄）、`latin-america-design`、`prehistoric-and-early-technology`；先 grep，已有卡只写 relations。
- 输出：`04-processing/wdh-proposals/kubler-art-and-architecture-of-ancient-america-1962-batch1.json`。

## D2. Grabar, The Formation of Islamic Art（20 张）

- 源文：`02-sources/grabar-formation-of-islamic-art-1973/full.md`，source_id `grabar-formation-of-islamic-art-1973`。
- 重点：伊斯兰艺术的形成、早期伊斯兰、伍麦叶/阿拔斯、清真寺与宫殿、装饰与器物、形式移植、史学方法。
- 已有 Hillenbrand 的伊斯兰建筑/术语卡；先 grep，已有卡只写 relations。
- 输出：`04-processing/wdh-proposals/grabar-formation-of-islamic-art-1973-batch1.json`。

## D3. Heskett, Design and the Creation of Value（15 张）

- 源文：`02-sources/heskett-design-and-the-creation-of-value-2017/full.md`，source_id `heskett-design-and-the-creation-of-value-2017`。
- 重点：设计价值、商业与设计、设计职业、价值创造、设计政策、案例。
- 以 concept/institution/person 为主；先 grep，已有卡只写 relations。
- 输出：`04-processing/wdh-proposals/heskett-design-and-the-creation-of-value-2017-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

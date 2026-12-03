# 南肯辛顿/博览会第二波：Owen Jones 与南肯辛顿 4 份

> 4 个 agent，目标 30 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、展品清单行不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接；OCR 空格/断行按原文保留。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## B1. Ashmore, Owen Jones and the V&A Collections（8 张）

- 源文：`02-sources/ashmore-owen-jones-and-the-va-collections/full.md`，source_id `ashmore-owen-jones-and-the-va-collections`。
- 重点：Owen Jones、印度艺术、V&A 收藏形成、Grammar of Ornament 的流通。
- 输出：`04-processing/wdh-proposals/ashmore-owen-jones-and-the-va-collections-batch1.json`。

## B2. Dohmen, South Kensington Method Revisited（8 张）

- 源文：`02-sources/dohmen-south-kensington-method-revisited/full.md`，source_id `dohmen-south-kensington-method-revisited`。
- 重点：南肯辛顿教学法、自然法则、艺术与工业、课程/图表。
- 输出：`04-processing/wdh-proposals/dohmen-south-kensington-method-revisited-batch1.json`。

## B3. Robertson, South Kensington Museum in Context（8 张）

- 源文：`02-sources/robertson-south-kensington-museum-in-context/full.md`，source_id `robertson-south-kensington-museum-in-context`。
- 重点：南肯辛顿博物馆语境、另类历史、机构形成、收藏与展示。
- 输出：`04-processing/wdh-proposals/robertson-south-kensington-museum-in-context-batch1.json`。

## B4. V&A, Collecting Islam（6 张）

- 源文：`02-sources/va-collecting-islam-kensington-connection/full.md`，source_id `va-collecting-islam-kensington-connection`。
- 重点：伊斯兰收藏、Owen Jones、Alhambra、Grammar of Ornament、V&A 收藏脉络。
- 输出：`04-processing/wdh-proposals/va-collecting-islam-kensington-connection-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

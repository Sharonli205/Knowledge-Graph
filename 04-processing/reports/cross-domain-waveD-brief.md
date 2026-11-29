# 跨域文献第四波：设计史方法 + 东京 1964 + 古巴漫画

> 4 个 agent，目标 30 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## D1. Julier《Beyond Borders》（6 张）

- 源文：`02-sources/julier-beyond-borders-design-history/full.md`，source_id `julier-beyond-borders-design-history`。
- 重点：设计史跨国/全球转向、国族身份、全球化、核心—边缘。
- 输出：`04-processing/wdh-proposals/julier-beyond-borders-design-history-batch1.json`。

## D2. Lees-Maffei《The Production-Consumption-Mediation Paradigm》（8 张）

- 源文：`02-sources/lees-maffei-production-consumption-mediation/full.md`，source_id `lees-maffei-production-consumption-mediation`。
- 重点：生产—消费—中介范式、设计史学科状态、跨大西洋论争、中介渠道与证据。
- 输出：`04-processing/wdh-proposals/lees-maffei-production-consumption-mediation-batch1.json`。

## D3. Pongvarut 1964 东京奥运图形设计（8 张）

- 源文：`02-sources/pongvarut-olympic-poster-tokyo-1964/full.md`，source_id `pongvarut-olympic-poster-tokyo-1964`。
- 重点：东京 1964 奥运视觉系统、海报、符号、日本设计、国际接受。
- 输出：`04-processing/wdh-proposals/pongvarut-olympic-poster-tokyo-1964-batch1.json`。

## D4. Rubira 古巴漫画与《Cinelandia》（8 张）

- 源文：`02-sources/rubira-usos-comerciales-caricatura-cuba/full.md`，source_id `rubira-usos-comerciales-caricatura-cuba`。
- 重点：Conrado Walter Massaguer、古巴漫画、《Cinelandia》、好莱坞明星制、商业视觉文化。
- 输出：`04-processing/wdh-proposals/rubira-usos-comerciales-caricatura-cuba-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

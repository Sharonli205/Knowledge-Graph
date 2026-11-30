# 设计文献第一波：巴西 3 份 + 理论/政策/健康 4 份

> 7 个 agent，目标 52 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## A1. Warchavchik 现代住宅家具（8 张）

- 源文：`02-sources/anatomia-de-um-movel-moderno/full.md`，source_id `anatomia-de-um-movel-moderno`。
- 重点：Casa Modernista 家具、Warchavchik、现代主义/民族材料/工业化。
- 输出：`04-processing/wdh-proposals/anatomia-de-um-movel-moderno-batch1.json`。

## A2. Lina Bo Bardi 修复经验（8 张）

- 源文：`02-sources/bo-bardi-experiencia-restauracao-brasil/full.md`，source_id `bo-bardi-experiencia-restauracao-brasil`。
- 重点：Bo Bardi 修复理论/实践、历史建筑、材料与时间、巴西语境。
- 输出：`04-processing/wdh-proposals/bo-bardi-experiencia-restauracao-brasil-batch1.json`。

## A3. 巴西“作者家具”市场（8 张）

- 源文：`02-sources/circuitos-valorizacao-moveis-de-autor/full.md`，source_id `circuitos-valorizacao-moveis-de-autor`。
- 重点：作者家具、市场/收藏、国际化、画廊与展览。
- 输出：`04-processing/wdh-proposals/circuitos-valorizacao-moveis-de-autor-batch1.json`。

## A4. 协同设计政策与系统设计（8 张）

- 源文：`02-sources/co-ordinated-design-policy-comprehensive-systems/full.md`，source_id `co-ordinated-design-policy-comprehensive-systems`。
- 重点：从单件设计到综合设计系统、协同方法、政策。
- 输出：`04-processing/wdh-proposals/co-ordinated-design-policy-comprehensive-systems-batch1.json`。

## A5. Fiocruz 健康设计（8 张）

- 源文：`02-sources/design-promocao-saude-fiocruz/full.md`，source_id `design-promocao-saude-fiocruz`。
- 重点：Fiocruz 实验室设计、健康促进、设计政策/历史。
- 输出：`04-processing/wdh-proposals/design-promocao-saude-fiocruz-batch1.json`。

## A6. Julier《Locating Design Cultures》（6 张）

- 源文：`02-sources/julier-locating-design-cultures/full.md`，source_id `julier-locating-design-cultures`。
- 重点：全球/关系/密集/地方设计文化。
- 输出：`04-processing/wdh-proposals/julier-locating-design-cultures-batch1.json`。

## A7. Lees-Maffei《Knowing Hands》（6 张）

- 源文：`02-sources/lees-maffei-knowing-hands/full.md`，source_id `lees-maffei-knowing-hands`。
- 重点：具身研究、写作方法、感官自我、学术规范。
- 输出：`04-processing/wdh-proposals/lees-maffei-knowing-hands-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

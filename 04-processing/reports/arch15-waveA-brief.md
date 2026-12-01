# 设计/建筑文献第一波：建筑/建造/物质 4 份

> 4 个 agent，目标 53 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## A1. Between Design and Making（15 张）

- 源文：`02-sources/between-design-and-making/full.md`，source_id `between-design-and-making`。
- 重点：1600–1800 建筑与建造/工艺之间、图纸与工匠知识、建造组织、材料与技艺。
- 输出：`04-processing/wdh-proposals/between-design-and-making-batch1.json`。

## A2. Frampton, Tadao Ando（8 张）

- 源文：`02-sources/frampton-tadao-ando/full.md`，source_id `frampton-tadao-ando`。
- 重点：安藤忠雄建筑、场所、抽象、自然、透明性、混凝土。
- 输出：`04-processing/wdh-proposals/frampton-tadao-ando-batch1.json`。

## A3. Getty Decorative Arts Summary Catalogue（15 张）

- 源文：`02-sources/getty-decorative-arts-summary-catalogue/full.md`，source_id `getty-decorative-arts-summary-catalogue`。
- 重点：Getty 装饰艺术藏品类型、生产中心、材料/技法、年代与风格。
- 输出：`04-processing/wdh-proposals/getty-decorative-arts-summary-catalogue-batch1.json`。

## A4. Things that Travelled: Mediterranean Glass（15 张）

- 源文：`02-sources/things-that-travelled-mediterranean-glass/full.md`，source_id `things-that-travelled-mediterranean-glass`。
- 重点：地中海玻璃（罗马/拜占庭/伊斯兰/中世纪）、成分分析、生产中心、器型、贸易与流通。
- 输出：`04-processing/wdh-proposals/things-that-travelled-mediterranean-glass-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

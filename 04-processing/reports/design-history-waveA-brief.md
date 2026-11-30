# 设计史文献第一波：19 世纪装饰/家具 5 份

> 5 个 agent，目标 63 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## A1. Arts and Crafts Essays（15 张）

- 源文：`02-sources/arts-and-crafts-essays-1893/full.md`，source_id `arts-and-crafts-essays-1893`。
- 重点：工艺美术运动论文集、设计改革、手工艺、材料、装饰、教育与产业。
- 输出：`04-processing/wdh-proposals/arts-and-crafts-essays-1893-batch1.json`。

## A2. Chippendale《The Gentleman and Cabinet-Maker's Director》（12 张）

- 源文：`02-sources/chippendale-gentleman-and-cabinet-makers-director-1754/full.md`，source_id `chippendale-gentleman-and-cabinet-makers-director-1754`。
- 重点：18 世纪英国家具图录、家具类型、装饰语汇、比例/结构、市场与订阅者。
- 输出：`04-processing/wdh-proposals/chippendale-gentleman-and-cabinet-makers-director-1754-batch1.json`。

## A3. Walter Crane《Ideals in Art》（12 张）

- 源文：`02-sources/crane-ideals-in-art-1905/full.md`，source_id `crane-ideals-in-art-1905`。
- 重点：工艺美术运动理论、艺术与劳动、装饰设计、书籍/壁纸、社会主义与艺术教育。
- 输出：`04-processing/wdh-proposals/crane-ideals-in-art-1905-batch1.json`。

## A4. Lewis F. Day《Nature in Ornament》（12 张）

- 源文：`02-sources/day-nature-in-ornament-1892/full.md`，source_id `day-nature-in-ornament-1892`。
- 重点：自然母题的装饰化、程式化、植物纹样、材料与工艺、设计教育。
- 输出：`04-processing/wdh-proposals/day-nature-in-ornament-1892-batch1.json`。

## A5. Ruskin《The Seven Lamps of Architecture》（12 张）

- 源文：`02-sources/ruskin-seven-lamps-of-architecture-1849/full.md`，source_id `ruskin-seven-lamps-of-architecture-1849`。
- 重点：牺牲/真理/力量/美/生命/记忆/服从七盏灯、建筑伦理、修复论、工艺。
- 输出：`04-processing/wdh-proposals/ruskin-seven-lamps-of-architecture-1849-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

# Dresser/设计理论第一波：Dresser/Burges/Hay 5 份

> 5 个 agent，目标 50 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、展品清单行不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接；OCR 空格/断行按原文保留。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## A1. Dresser, Japan（12 张）

- 源文：`02-sources/dresser-japan-architecture-art-manufactures-1882/full.md`，source_id `dresser-japan-architecture-art-manufactures-1882`。
- 重点：Dresser 日本观察、建筑/工艺、日本设计对英国的影响。
- 输出：`04-processing/wdh-proposals/dresser-japan-architecture-art-manufactures-1882-batch1.json`。

## A2. Dresser, Unity in Variety（12 张）

- 源文：`02-sources/dresser-unity-in-variety-1876/full.md`，source_id `dresser-unity-in-variety-1876`。
- 重点：植物形态→装饰法则、统一与多样、设计原理。
- 输出：`04-processing/wdh-proposals/dresser-unity-in-variety-1876-batch1.json`。

## A3. Dresser in Context（8 张）

- 源文：`02-sources/dhs-dresser-in-context/full.md`，source_id `dhs-dresser-in-context`。
- 重点：Dresser 研究现状、1876 赠日、研讨会论点。
- 输出：`04-processing/wdh-proposals/dhs-dresser-in-context-batch1.json`。

## A4. Burges, Art Applied to Industry（10 张）

- 源文：`02-sources/burges-art-applied-to-industry-lectures-1865/full.md`，source_id `burges-art-applied-to-industry-lectures-1865`。
- 重点：Burges 讲演、工业艺术、材料/工艺、中世纪主义。
- 输出：`04-processing/wdh-proposals/burges-art-applied-to-industry-lectures-1865-batch1.json`。

## A5. Hay, Harmonious Colouring（8 张）

- 源文：`02-sources/hay-laws-of-harmonious-colouring-1850/full.md`，source_id `hay-laws-of-harmonious-colouring-1850`。
- 重点：色彩和谐法则、室内装饰、对比/补色。
- 输出：`04-processing/wdh-proposals/hay-laws-of-harmonious-colouring-1850-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

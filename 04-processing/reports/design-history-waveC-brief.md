# 设计史文献第三波：MoMA 建筑/家具 5 份

> 5 个 agent，目标 52 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；策展人/作者解释用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## C1. MoMA《Built in USA: 1932–1944》（10 张）

- 源文：`02-sources/moma-built-in-usa-1932-1944/full.md`，source_id `moma-built-in-usa-1932-1944`。
- 重点：美国现代建筑、区域主义、材料/结构、住宅/公共建筑、MoMA 经典化。
- 输出：`04-processing/wdh-proposals/moma-built-in-usa-1932-1944-batch1.json`。

## C2. Hitchcock & Drexler《Built in USA: Post-war Architecture》（10 张）

- 源文：`02-sources/hitchcock-drexler-built-in-usa-post-war-architecture-1944/full.md`，source_id `hitchcock-drexler-built-in-usa-post-war-architecture-1944`。
- 重点：战后美国建筑、新影响、材料与结构、新形式、住宅。
- 输出：`04-processing/wdh-proposals/hitchcock-drexler-built-in-usa-post-war-architecture-1944-batch1.json`。

## C3. Johnson《Mies van der Rohe》（1947）（12 张）

- 源文：`02-sources/johnson-mies-van-der-rohe-1947/full.md`，source_id `johnson-mies-van-der-rohe-1947`。
- 重点：密斯生平/建筑、巴塞罗那馆、图根哈特、材料与结构、少即是多。
- 输出：`04-processing/wdh-proposals/johnson-mies-van-der-rohe-1947-batch1.json`。

## C4. MoMA《Mies van der Rohe: Furniture and Drawings》（10 张）

- 源文：`02-sources/moma-mies-van-der-rohe-furniture-and-drawings/full.md`，source_id `moma-mies-van-der-rohe-furniture-and-drawings`。
- 重点：密斯家具、MR 椅、巴塞罗那椅、材料/制造、图纸。
- 输出：`04-processing/wdh-proposals/moma-mies-van-der-rohe-furniture-and-drawings-batch1.json`。

## C5. MoMA《Alvar Aalto: Furniture and Glass》（10 张）

- 源文：`02-sources/moma-alvar-aalto-furniture-and-glass/full.md`，source_id `moma-alvar-aalto-furniture-and-glass`。
- 重点：阿尔托家具与玻璃、弯木、Paimio 椅、堆叠椅、Savoy 花瓶。
- 输出：`04-processing/wdh-proposals/moma-alvar-aalto-furniture-and-glass-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

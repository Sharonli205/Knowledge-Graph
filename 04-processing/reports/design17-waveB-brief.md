# 设计文献第二波：MoMA 建筑/设计 5 份

> 5 个 agent，目标 51 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；策展人/作者解释用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## B1. MoMA《Built to Live In》（8 张）

- 源文：`02-sources/moma-built-to-live-in/full.md`，source_id `moma-built-to-live-in`。
- 重点：现代住宅/建筑展、现代建筑定义、模型与住房。
- 输出：`04-processing/wdh-proposals/moma-built-to-live-in-batch1.json`。

## B2. MoMA《Modern Architecture: International Exhibition》（1932）（15 张）

- 源文：`02-sources/moma-modern-architecture-international-exhibition/full.md`，source_id `moma-modern-architecture-international-exhibition`。
- 重点：1932 国际风格展、Hitchcock/Johnson、参展建筑师、住房、国际风格经典化。
- 输出：`04-processing/wdh-proposals/moma-modern-architecture-international-exhibition-batch1.json`。

## B3. MoMA《Road to Victory》（8 张）

- 源文：`02-sources/moma-road-to-victory/full.md`，source_id `moma-road-to-victory`。
- 重点：Steichen 战争摄影展、Four Freedoms、宣传/展览设计。
- 输出：`04-processing/wdh-proposals/moma-road-to-victory-batch1.json`。

## B4. MoMA《Useful Objects in Wartime》（8 张）

- 源文：`02-sources/moma-useful-objects-in-wartime/full.md`，source_id `moma-useful-objects-in-wartime`。
- 重点：战时日用品、好设计、War Production Board、材料限制。
- 输出：`04-processing/wdh-proposals/moma-useful-objects-in-wartime-batch1.json`。

## B5. Rudofsky《Architecture without Architects》（12 张）

- 源文：`02-sources/rudofsky-architecture-without-architects/full.md`，source_id `rudofsky-architecture-without-architects`。
- 重点：非正统/乡土建筑、无建筑师建筑、地域案例、现代主义批判。
- 输出：`04-processing/wdh-proposals/rudofsky-architecture-without-architects-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

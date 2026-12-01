# 设计/建筑文献第二波：MoMA 7 份

> 7 个 agent，目标 52 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；策展人/作者解释用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## B1. Antonelli, Useful Objects（6 张）

- 源文：`02-sources/antonelli-useful-objects/full.md`，source_id `antonelli-useful-objects`。
- 重点：实用物品、MoMA 设计收藏、日常物与设计史。
- 输出：`04-processing/wdh-proposals/antonelli-useful-objects-batch1.json`。

## B2. MoMA, Art of the Twenties（10 张）

- 源文：`02-sources/moma-art-of-the-twenties/full.md`，source_id `moma-art-of-the-twenties`。
- 重点：1920 年代艺术运动、维也纳、城市、年代脉络。
- 输出：`04-processing/wdh-proposals/moma-art-of-the-twenties-batch1.json`。

## B3. MoMA, Good Design: Home Furnishings（8 张）

- 源文：`02-sources/moma-good-design-home-furnishings/full.md`，source_id `moma-good-design-home-furnishings`。
- 重点：1950 好设计家居展、MoMA/Merchandise Mart、设计师与选件标准。
- 输出：`04-processing/wdh-proposals/moma-good-design-home-furnishings-batch1.json`。

## B4. MoMA, Japanese Exhibition House（6 张）

- 源文：`02-sources/moma-japanese-exhibition-house/full.md`，source_id `moma-japanese-exhibition-house`。
- 重点：吉村顺三、1954 日本展屋、传统住宅、MoMA 展览。
- 输出：`04-processing/wdh-proposals/moma-japanese-exhibition-house-batch1.json`。

## B5. MoMA, Mies in Berlin（8 张）

- 源文：`02-sources/moma-mies-in-berlin/full.md`，source_id `moma-mies-in-berlin`。
- 重点：密斯柏林时期、建成/未建成项目、城市住宅。
- 输出：`04-processing/wdh-proposals/moma-mies-in-berlin-batch1.json`。

## B6. MoMA, Objects 1900 and Today（8 张）

- 源文：`02-sources/moma-objects-1900-and-today/full.md`，source_id `moma-objects-1900-and-today`。
- 重点：1900 与当代设计对照、装饰/实用物、风格与生产。
- 输出：`04-processing/wdh-proposals/moma-objects-1900-and-today-batch1.json`。
- **注意**：文件尾部混入无关中文 OCR 文本，只取设计史段落。

## B7. MoMA, The Un-Private House（6 张）

- 源文：`02-sources/moma-the-un-private-house/full.md`，source_id `moma-the-un-private-house`。
- 重点：1999 当代住宅展、私密性、家庭/工作、住宅类型。
- 输出：`04-processing/wdh-proposals/moma-the-un-private-house-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

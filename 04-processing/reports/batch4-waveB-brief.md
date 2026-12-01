# 设计建筑第四批第二波：MoMA 7 份

> 7 个 agent，目标 59 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；策展人/作者解释用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## B1. MoMA, Aalto: Architecture and Furniture（8 张）

- 源文：`02-sources/moma-aalto-architecture-and-furniture/full.md`，source_id `moma-aalto-architecture-and-furniture`。
- 重点：阿尔托建筑、家具、弯木技术、芬兰语境。
- 输出：`04-processing/wdh-proposals/moma-aalto-architecture-and-furniture-batch1.json`。

## B2. MoMA, Architecture of Museums（8 张）

- 源文：`02-sources/moma-architecture-of-museums/full.md`，source_id `moma-architecture-of-museums`。
- 重点：1968 博物馆建筑展、博物馆类型、展陈与建筑关系。
- 输出：`04-processing/wdh-proposals/moma-architecture-of-museums-batch1.json`。

## B3. MoMA, Armin Hofmann Posters（5 张）

- 源文：`02-sources/moma-armin-hofmann-posters/full.md`，source_id `moma-armin-hofmann-posters`。
- 重点：Hofmann 海报、瑞士平面设计、1981 展。
- 输出：`04-processing/wdh-proposals/moma-armin-hofmann-posters-batch1.json`。

## B4. MoMA, Art Nouveau（12 张）

- 源文：`02-sources/moma-art-nouveau/full.md`，source_id `moma-art-nouveau`。
- 重点：新艺术运动、跨地域（法/比/奥/德/西/美）、装饰与设计、展览论点。
- 输出：`04-processing/wdh-proposals/moma-art-nouveau-batch1.json`。

## B5. MoMA, Early Modern Architecture: Chicago（10 张）

- 源文：`02-sources/moma-early-modern-architecture-chicago/full.md`，source_id `moma-early-modern-architecture-chicago`。
- 重点：芝加哥 1870–1910、摩天楼、Richardson/Sullivan、钢框架。
- 输出：`04-processing/wdh-proposals/moma-early-modern-architecture-chicago-batch1.json`。

## B6. MoMA, Making Choices: Third Floor（8 张）

- 源文：`02-sources/moma-making-choices-third-floor/full.md`，source_id `moma-making-choices-third-floor`。
- 重点：2000 年馆藏展、策展选择、现代主义叙事、作品群。
- 输出：`04-processing/wdh-proposals/moma-making-choices-third-floor-batch1.json`。

## B7. MoMA, Useful Objects under Ten Dollars（8 张）

- 源文：`02-sources/moma-useful-objects-under-ten-dollars/full.md`，source_id `moma-useful-objects-under-ten-dollars`。
- 重点：十美元以下实用物品、工业设计新标准、材料类别、选件。
- 输出：`04-processing/wdh-proposals/moma-useful-objects-under-ten-dollars-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

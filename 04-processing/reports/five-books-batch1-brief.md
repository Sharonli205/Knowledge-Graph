# 五本新书第一批蒸馏规范

> 五本：Fallan、Barringer & Flynn、Appadurai、Drucker & McVarish、Hillenbrand。
> 每本 20–25 条，只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是源文 `full.md` 连续原文；`span` 写 `L<行号>`。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有 4,039 张卡不重复。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。
6. 优先“设计史可连边”的实体：work、procedure、term、concept、institution、person、place、event、publication；不要泛泛的人物传记或纯政治史。

## 1. Fallan, Design History: Understanding Theory and Method（20 张）

- 源文：`02-sources/fallan-design-history-2010/full.md`，source_id `fallan-design-history-2010`。
- 重点：设计史学科方法、史学史、物质文化研究、设计史 vs 设计研究、文化史转向、分期/风格/经典/中介/消费等概念。
- 这本书偏概念，`concept`/`term` 为主；人物只收有实质方法论述者（如 Pevsner、Giedion、Banham 等，若来源有）。
- 输出：`04-processing/wdh-proposals/fallan-design-history-2010-batch1.json`。

## 2. Barringer & Flynn, Colonialism and the Object（20–25 张）

- 源文：`02-sources/barringer-flynn-colonialism-and-the-object-1998/full.md`，source_id `barringer-flynn-colonialism-and-the-object-1998`。
- 重点：殖民主义与物、博物馆（V&A、Pitt Rivers、Horniman 等）、殖民博览会、非西方器物、收藏与展示政治。
- 优先 `work`、`institution`、`event`、`concept`；已有博物馆/博览会卡用 relations 连。
- 输出：`04-processing/wdh-proposals/barringer-flynn-colonialism-and-the-object-1998-batch1.json`。

## 3. Appadurai, The Social Life of Things（15–20 张）

- 源文：`02-sources/appadurai-social-life-of-things-1986/full.md`，source_id `appadurai-social-life-of-things-1986`。
- 重点：商品与价值政治、物的社会生命、singularization、regimes of value、礼物/商品、Kopytoff 的“物的传记”。
- 以 `concept`/`term` 为主；人物只收 Kopytoff、Appadurai 等有实质论述者。
- 输出：`04-processing/wdh-proposals/appadurai-social-life-of-things-1986-batch1.json`。

## 4. Drucker & McVarish, Graphic Design History（25 张）

- 源文：`02-sources/drucker-mcvarish-graphic-design-history-2009/full.md`，source_id `drucker-mcvarish-graphic-design-history-2009`。
- 重点：平面设计史的关键人物、作品、机构、技术、术语、运动；优先 19–20 世纪，兼顾非西方。
- 输出：`04-processing/wdh-proposals/drucker-mcvarish-graphic-design-history-2009-batch1.json`。

## 5. Hillenbrand, Islamic Art and Architecture（25 张）

- 源文：`02-sources/hillenbrand-islamic-art-and-architecture-1999/full.md`，source_id `hillenbrand-islamic-art-and-architecture-1999`。
- 重点：伊斯兰建筑、装饰、材料、工艺、王朝与地域；优先 `building`、`work`、`term`、`procedure`、`place`、`political_entity`。
- 输出：`04-processing/wdh-proposals/hillenbrand-islamic-art-and-architecture-1999-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

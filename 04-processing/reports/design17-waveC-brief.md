# 设计文献第三波：MoMA 织物/艺术 + 字体分类 5 份

> 5 个 agent，目标 50 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；策展人/作者解释用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## C1. MoMA《Wall Hangings》（10 张）

- 源文：`02-sources/constantine-larsen-wall-hangings/full.md`，source_id `constantine-larsen-wall-hangings`。
- 重点：壁挂/织物艺术、艺术家、材料与技法、MoMA 收藏与展览。
- 输出：`04-processing/wdh-proposals/constantine-larsen-wall-hangings-batch1.json`。

## C2. MoMA《Gunta Stölzl / Anni Albers》（10 张）

- 源文：`02-sources/moma-gunta-stolzl-anni-albers/full.md`，source_id `moma-gunta-stolzl-anni-albers`。
- 重点：两位纺织艺术家、包豪斯编织工坊、作品、1990 展。
- 输出：`04-processing/wdh-proposals/moma-gunta-stolzl-anni-albers-batch1.json`。

## C3. Seitz《The Art of Assemblage》（12 张）

- 源文：`02-sources/seitz-the-art-of-assemblage/full.md`，source_id `seitz-the-art-of-assemblage`。
- 重点：集合艺术定义、艺术家、物件/拼贴/现成品、1961 MoMA 展。
- 输出：`04-processing/wdh-proposals/seitz-the-art-of-assemblage-batch1.json`。

## C4. Seitz《The Responsive Eye》（10 张）

- 源文：`02-sources/seitz-the-responsive-eye/full.md`，source_id `seitz-the-responsive-eye`。
- 重点：欧普艺术、知觉/视觉机制、艺术家、1965 MoMA 展。
- 输出：`04-processing/wdh-proposals/seitz-the-responsive-eye-batch1.json`。

## C5. 字体分类系统与印刷教育（8 张）

- 源文：`02-sources/typeface-categorization-systems-typographic-education/full.md`，source_id `typeface-categorization-systems-typographic-education`。
- 重点：字体分类体系、印刷教育、分类史的修正性遗产。
- 输出：`04-processing/wdh-proposals/typeface-categorization-systems-typographic-education-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

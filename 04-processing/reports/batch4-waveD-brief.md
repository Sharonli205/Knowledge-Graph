# 设计建筑第四批第四波：设计史/档案 7 份

> 7 个 agent，目标 47 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## D1. Imbert, Why History Matters to Graphic Design（6 张）

- 源文：`02-sources/imbert-why-history-matters-to-graphic-design/full.md`，source_id `imbert-why-history-matters-to-graphic-design`。
- 重点：图形设计史与教学、历史对设计实践的作用、史学论争。
- 输出：`04-processing/wdh-proposals/imbert-why-history-matters-to-graphic-design-batch1.json`。

## D2. Julier, Pleasurable Sustainable Spoons and Cities（5 张）

- 源文：`02-sources/julier-pleasurable-sustainable-spoons-and-cities/full.md`，source_id `julier-pleasurable-sustainable-spoons-and-cities`。
- 重点：愉悦与可持续、外在/内在/关系愉悦、设计尺度。
- 输出：`04-processing/wdh-proposals/julier-pleasurable-sustainable-spoons-and-cities-batch1.json`。

## D3. Lees-Maffei, Design History: State of the Art（6 张）

- 源文：`02-sources/lees-maffei-design-history-state-of-the-art/full.md`，source_id `lees-maffei-design-history-state-of-the-art`。
- 重点：设计史学科现状、从艺术史独立、综述方法。
- 输出：`04-processing/wdh-proposals/lees-maffei-design-history-state-of-the-art-batch1.json`。

## D4. Lees-Maffei & Huppatz, Why Design History?（6 张）

- 源文：`02-sources/lees-maffei-huppatz-why-design-history/full.md`，source_id `lees-maffei-huppatz-why-design-history`。
- 重点：设计史定义、人文与设计教育、高等教育现状。
- 输出：`04-processing/wdh-proposals/lees-maffei-huppatz-why-design-history-batch1.json`。

## D5. Lees-Maffei, Professionalization of Interior Design（8 张）

- 源文：`02-sources/lees-maffei-professionalization-of-interior-design/full.md`，source_id `lees-maffei-professionalization-of-interior-design`。
- 重点：室内设计职业化、教育、社会正义、去殖民。
- 输出：`04-processing/wdh-proposals/lees-maffei-professionalization-of-interior-design-batch1.json`。

## D6. Thornton, Archaeologists in Print（10 张）

- 源文：`02-sources/thornton-archaeologists-in-print/full.md`，source_id `thornton-archaeologists-in-print`。
- 重点：印刷中的考古学家、出版/图像/公众考古、帝国语境。
- 输出：`04-processing/wdh-proposals/thornton-archaeologists-in-print-batch1.json`。

## D7. Willcocks, Archives, Collections, Curatorship（6 张）

- 源文：`02-sources/willcocks-archives-collections-curatorship/full.md`，source_id `willcocks-archives-collections-curatorship`。
- 重点：档案、收藏与策展、Basic Design Archive 项目、教学框架。
- 输出：`04-processing/wdh-proposals/willcocks-archives-collections-curatorship-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

# 小批：测绘/可视化/罗经 3 份

> 3 个 agent，目标 22 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、统计表逐行不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接；中文 OCR 空格/断行按原文保留。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## A1. 冯桂芬测绘方法（8 张）

- 源文：`02-sources/feng-guifen-cartographic-method-modern-china/full.md`，source_id `feng-guifen-cartographic-method-modern-china`。
- 重点：四隅立柱、方格绘图、测向/测距、传统技法与近代测绘转型。
- 输出：`04-processing/wdh-proposals/feng-guifen-cartographic-method-modern-china-batch1.json`。

## A2. Radial vs Linear Charts（8 张）

- 源文：`02-sources/radial-vs-linear-charts-daily-patterns/full.md`，source_id `radial-vs-linear-charts-daily-patterns`。
- 重点：研究问题、图表类型、实验结果、设计启示；统计表逐行不建。
- 输出：`04-processing/wdh-proposals/radial-vs-linear-charts-daily-patterns-batch1.json`。

## A3. 万安罗经审美与文化价值（6 张）

- 源文：`02-sources/wanan-luojing-aesthetic-cultural-value/full.md`，source_id `wanan-luojing-aesthetic-cultural-value`。
- 重点：万安罗盘历史源流、徽学审美、工艺、艺术文化价值。
- 输出：`04-processing/wdh-proposals/wanan-luojing-aesthetic-cultural-value-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

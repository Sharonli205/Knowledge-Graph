# 南肯辛顿/博览会第三波：Pugin/绘图教育/Sydenham 3 份

> 3 个 agent，目标 30 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、展品清单行不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接；OCR 空格/断行按原文保留。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## C1. Pugin, True Principles（10 张）

- 源文：`02-sources/pugin-true-principles-of-pointed-or-christian-architecture-1841/full.md`，source_id `pugin-true-principles-of-pointed-or-christian-architecture-1841`。
- 重点：Pugin 的尖拱/基督教建筑原则、构造诚实、装饰与功能、中世纪主义。
- 输出：`04-processing/wdh-proposals/pugin-true-principles-of-pointed-or-christian-architecture-1841-batch1.json`。

## C2. Robertson, Ruling the Line（12 张）

- 源文：`02-sources/robertson-ruling-the-line-learning-to-draw/full.md`，source_id `robertson-ruling-the-line-learning-to-draw`。
- 重点：绘图教育、机械复制时代、教学法、图像与权力。
- 输出：`04-processing/wdh-proposals/robertson-ruling-the-line-learning-to-draw-batch1.json`。

## C3. Varela Braga, Sydenham architectural courts（8 张）

- 源文：`02-sources/varela-braga-vuelta-al-mundo-80-minutos/full.md`，source_id `varela-braga-vuelta-al-mundo-80-minutos`。
- 重点：Sydenham 水晶宫建筑庭院、展示策略、世界巡游、建筑复制。
- 输出：`04-processing/wdh-proposals/varela-braga-vuelta-al-mundo-80-minutos-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

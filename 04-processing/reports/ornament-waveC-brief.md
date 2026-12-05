# 伊斯兰装饰第三波：Muqarnas/几何与色彩 2 份

> 2 个 agent，目标 14 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接；OCR 空格/断行按原文保留。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## C1. A Grammar of Muqarnas（8 张）

- 源文：`02-sources/gamiz-gordo-ferrer-grammar-of-muqarnas/full.md`，source_id `gamiz-gordo-ferrer-grammar-of-muqarnas`。
- 重点：Jones/Goury 的 Alhambra muqarnas 图纸、几何构成、记录与出版、1834–1845。
- 输出：`04-processing/wdh-proposals/gamiz-gordo-ferrer-grammar-of-muqarnas-batch1.json`。

## C2. Through the Looking Glass of the Orient（6 张）

- 源文：`02-sources/varela-braga-through-the-looking-glass-of-the-orient/full.md`，source_id `varela-braga-through-the-looking-glass-of-the-orient`。
- 重点：伊斯兰几何与色彩、西方接受、19 世纪至 20 世纪初、装饰理论。
- 输出：`04-processing/wdh-proposals/varela-braga-through-the-looking-glass-of-the-orient-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

# 经典书目第一波：Pevsner / Giedion / Banham

> 3 个 agent，每个 20–25 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations，不重复建。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## A1. Pevsner, Pioneers of Modern Design（20 张）

- 源文：`02-sources/pevsner-pioneers-of-modern-design-1936/full.md`，source_id `pevsner-pioneers-of-modern-design-1936`。
- 重点：从莫里斯到格罗皮乌斯的现代设计谱系、19 世纪艺术与工艺/设计改革、机器美学、标准与批量生产、英国/德国/包豪斯线索。
- 已有 `person/nikolaus-pevsner`；`publication/mechanization-takes-command` 是 Giedion 的书，不要混。
- 输出：`04-processing/wdh-proposals/pevsner-pioneers-of-modern-design-1936-batch1.json`。

## A2. Giedion, Mechanization Takes Command（25 张）

- 源文：`02-sources/giedion-mechanization-takes-command-1948/full.md`，source_id `giedion-mechanization-takes-command-1948`。
- 重点：机械化、匿名史、装配线、标准化、工具与机器、家务机械化、舒适与卫生、批量生产对日常物的重塑。
- 已有 `publication/mechanization-takes-command` 卡；本书全文作为来源，不重复建该书卡。
- 输出：`04-processing/wdh-proposals/giedion-mechanization-takes-command-1948-batch1.json`。

## A3. Banham, Theory and Design in the First Machine Age（20 张）

- 源文：`02-sources/banham-theory-and-design-first-machine-age-1960/full.md`，source_id `banham-theory-and-design-first-machine-age-1960`。
- 重点：第一机器时代的建筑/设计理论、未来主义、构成主义、风格派、包豪斯、CIAM、机器美学与“新传统”。
- 输出：`04-processing/wdh-proposals/banham-theory-and-design-first-machine-age-1960-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

# 经典书目第二波：Forty / Sparke / Conway

> 3 个 agent，每个 15–20 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## B1. Forty, Objects of Desire（20 张）

- 源文：`02-sources/forty-objects-of-desire-1986/full.md`，source_id `forty-objects-of-desire-1986`。
- 重点：设计与社会 1750–1980、进步与机械化、消费与家庭、性别与设计、设计职业、用户与趣味。
- 输出：`04-processing/wdh-proposals/forty-objects-of-desire-1986-batch1.json`。

## B2. Sparke, An Introduction to Design and Culture（20 张）

- 源文：`02-sources/sparke-introduction-to-design-and-culture-1986/full.md`，source_id `sparke-introduction-to-design-and-culture-1986`。
- 重点：1900 至今的设计文化、消费与身份、现代主义与后现代、设计师/消费者/中介、全球化。
- 输出：`04-processing/wdh-proposals/sparke-introduction-to-design-and-culture-1986-batch1.json`。

## B3. Conway (ed.), Design History: A Students' Handbook（15 张）

- 源文：`02-sources/conway-design-history-students-handbook-1987/full.md`，source_id `conway-design-history-students-handbook-1987`。
- 重点：设计史学科方法、对象与证据、生产/消费、设计史与相关学科、教学与档案。
- 输出：`04-processing/wdh-proposals/conway-design-history-students-handbook-1987-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

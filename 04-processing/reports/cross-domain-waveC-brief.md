# 跨域文献第三波：英国工业化与工艺美术 3 份

> 3 个 agent，目标 36 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## C1. British Industrialisation and Design, 1830–1851（20 张）

- 源文：`02-sources/british-industrialisation-and-design-1830-1851/full.md`，source_id `british-industrialisation-and-design-1830-1851`。
- 重点：1830–1851 英国工业化与设计、设计教育、机械与设计、印花布/花式织造、工匠、童工、设计改革。
- 输出：`04-processing/wdh-proposals/british-industrialisation-and-design-1830-1851-batch1.json`。

## C2. 菅靖子论 Ashbee（8 张）

- 源文：`02-sources/suga-ashbee-arts-and-crafts-modernism-1999/full.md`，source_id `suga-ashbee-arts-and-crafts-modernism-1999`。
- 重点：Ashbee 再评价、机械文明观、行会与工坊原理、产业设计与“标准”问题。
- 输出：`04-processing/wdh-proposals/suga-ashbee-arts-and-crafts-modernism-1999-batch1.json`。

## C3. Thomas 女性、企业所有权与工艺美术运动（8 张）

- 源文：`02-sources/thomas-between-art-and-commerce/full.md`，source_id `thomas-between-art-and-commerce`。
- 重点：女性工艺企业主、艺术与商业之间、E. C. Woodward & Agnes Withers、Ruth Cross、Florence Rimmington 等。
- 输出：`04-processing/wdh-proposals/thomas-between-art-and-commerce-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

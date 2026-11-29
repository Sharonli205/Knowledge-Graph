# 跨域文献第四波：贝扎莱尔工艺学校 + 土耳其家具设计史

> 2 个 agent，目标 22 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## D1. Bentley《The Bezalel School of Arts and Crafts, 1906–1929》（12 张）

- 源文：`02-sources/bentley-bezalel-school-1906-1929/full.md`，source_id `bentley-bezalel-school-1906-1929`。
- 重点：贝扎莱尔工艺学校、Boris Schatz、耶路撒冷、工艺教育、展览与市场、巴勒斯坦/伊舒夫设计、犹太民族风格。
- 输出：`04-processing/wdh-proposals/bentley-bezalel-school-1906-1929-batch1.json`。

## D2. Can-Gürpınar《The Furniture Design History of Turkey, 1800–2000》（10 张）

- 源文：`02-sources/can-gurpinar-furniture-design-history-turkey-2021/full.md`，source_id `can-gurpinar-furniture-design-history-turkey-2021`。
- 重点：晚期奥斯曼家具、早期共和建筑师、战后工业化、教授与专业人士、土耳其现代家具设计。
- 输出：`04-processing/wdh-proposals/can-gurpinar-furniture-design-history-turkey-2021-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

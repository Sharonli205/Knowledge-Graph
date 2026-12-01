# 设计/建筑文献第三波：设计文化/制度/字体/时尚 4 份

> 4 个 agent，目标 33 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## C1. Julier, Design and the Accumulation of Cultural Value（5 张）

- 源文：`02-sources/julier-design-cultural-value/full.md`，source_id `julier-design-cultural-value`。
- 重点：设计文化价值、价值积累、设计市场/中介。
- 输出：`04-processing/wdh-proposals/julier-design-cultural-value-batch1.json`。

## C2. Julier, Design Institutions and the Transition to Democracy（8 张）

- 源文：`02-sources/julier-design-institutions-transition-democracy/full.md`，source_id `julier-design-institutions-transition-democracy`。
- 重点：西班牙/匈牙利设计制度、民主转型、巴塞罗那设计中心、匈牙利状况。
- 输出：`04-processing/wdh-proposals/julier-design-institutions-transition-democracy-batch1.json`。

## C3. Swiss Graphic Design Histories（导论）（12 张）

- 源文：`02-sources/swiss-graphic-design-histories-introduction/full.md`，source_id `swiss-graphic-design-histories-introduction`。
- 重点：瑞士平面设计史研究、学术路径、史料重建、传播与“未完成的故事”。
- 输出：`04-processing/wdh-proposals/swiss-graphic-design-histories-introduction-batch1.json`。

## C4. Scarpa & Kanamaru, MASP 巴西现代时尚（8 张）

- 源文：`02-sources/questao-moda-moderna-brasileira-masp/full.md`，source_id `questao-moda-moderna-brasileira-masp`。
- 重点：巴西现代时尚、MASP、织物/编织、包豪斯与美国学校、博物馆收藏。
- 输出：`04-processing/wdh-proposals/questao-moda-moderna-brasileira-masp-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

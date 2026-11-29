# 跨域文献第五波：美洲与全球冷战设计 4 份

> 4 个 agent，目标 38 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## E1. Sheppard 论 Clara Porset（10 张）

- 源文：`02-sources/sheppard-clara-porset-mexico-2018/full.md`，source_id `sheppard-clara-porset-mexico-2018`。
- 重点：Clara Porset、加勒比/墨西哥路径、革命现代主义、艺术与日常生活、家具与设计教育。
- 输出：`04-processing/wdh-proposals/sheppard-clara-porset-mexico-2018-batch1.json`。

## E2. UNAM 1968 墨西哥政治海报（12 张）

- 源文：`02-sources/unam-political-poster-1968-mexico/full.md`，source_id `unam-political-poster-1968-mexico`。
- 重点：1968 墨西哥政治海报、美国/墨西哥历史语境、意识形态、图形技术、艺术家与集体。
- 输出：`04-processing/wdh-proposals/unam-political-poster-1968-mexico-batch1.json`。

## E3. Eames《The India Report》（8 张）

- 源文：`02-sources/eames-india-report-1958/full.md`，source_id `eames-india-report-1958`。
- 重点：印度设计教育、国家设计学院（NID）、传统/现代、Eames 的方法与建议。
- 输出：`04-processing/wdh-proposals/eames-india-report-1958-batch1.json`。

## E4. MoMA《Buildings for Business and Government》（8 张）

- 源文：`02-sources/moma-buildings-for-business-and-government-1957/full.md`，source_id `moma-buildings-for-business-and-government-1957`。
- 重点：1957 MoMA 展、美国企业/政府建筑、国际风格、冷战现代主义、建筑师与作品。
- 输出：`04-processing/wdh-proposals/moma-buildings-for-business-and-government-1957-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

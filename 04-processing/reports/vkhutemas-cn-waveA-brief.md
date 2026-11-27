# 呼捷玛斯中文文献第一波：韩林飞 ×2 + 邓璐杰

> 3 个 agent，每个 8–10 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字中文 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续中文原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者的解释/评价用 `source_claim` 或 `interpretive_claim`，不要把二手解释写成 basic_fact。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## A1. 韩林飞《孪生兄弟》（10 张）

- 源文：`02-sources/han-linfen-twin-brothers-vkhutemas-bauhaus/full.md`，source_id `han-linfen-twin-brothers-vkhutemas-bauhaus`。
- 重点：两校社会基础、1920 年代苏德文化交流、大师在两校间的穿梭（柯布西耶、康定斯基、利西茨基、凡·杜斯伯格）、教学思想异同、两校不同命运、双中心视角。
- 已有 Vkhutemas/Bauhaus 通史卡；优先建“比较/交流/命运”类新实体。
- 输出：`04-processing/wdh-proposals/han-linfen-twin-brothers-vkhutemas-bauhaus-batch1.json`。

## A2. 韩林飞《纪念呼捷玛斯一百年》（10 张）

- 源文：`02-sources/han-linfen-vkhutemas-centenary/full.md`，source_id `han-linfen-vkhutemas-centenary`。
- 重点：呼捷玛斯 1920–1930、苏俄前卫艺术积淀、教育创新与实验、理论归纳、对苏俄前卫艺术的贡献。
- 输出：`04-processing/wdh-proposals/han-linfen-vkhutemas-centenary-batch1.json`。

## A3. 邓璐杰《包豪斯和呼捷玛斯：相交的平行线》（8 张）

- 源文：`02-sources/deng-lujie-bauhaus-vkhutemas-parallel-lines/full.md`，source_id `deng-lujie-bauhaus-vkhutemas-parallel-lines`。
- 重点：建校背景、艺术与技术结合、基础课程、工作坊制度、两校“平行线”比较。
- 输出：`04-processing/wdh-proposals/deng-lujie-bauhaus-vkhutemas-parallel-lines-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

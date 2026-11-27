# 呼捷玛斯中文文献第二波：蒋德赛 / 王景山 / 浦安原 ×2

> 4 个 agent，每个 8 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字中文 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## B1. 蒋德赛《苏联呼捷玛斯的教学基础与艺术基础课程》（8 张）

- 源文：`02-sources/jiang-desai-teaching-foundation-vkhutemas/full.md`，source_id `jiang-desai-teaching-foundation-vkhutemas`。
- 重点：呼捷玛斯历史、基础部（Basic Department）、色彩/图形/体积课程、基础课程特征。
- 输出：`04-processing/wdh-proposals/jiang-desai-teaching-foundation-vkhutemas-batch1.json`。

## B2. 王景山《构成主义转向与呼捷玛斯基础学部的发展研究》（8 张）

- 源文：`02-sources/wang-jingshan-constructivist-turn-foundation/full.md`，source_id `wang-jingshan-constructivist-turn-foundation`。
- 重点：构成作为综合性艺术的本质原则、构成理念辩论、卡尔·约根森作品分析、基础学部与教学。
- 输出：`04-processing/wdh-proposals/wang-jingshan-constructivist-turn-foundation-batch1.json`。

## B3. 浦安原《呼捷玛斯一百年：早期现代主义图景残缺的一角》（8 张）

- 源文：`02-sources/pu-anyuan-vkhutemas-100-years/full.md`，source_id `pu-anyuan-vkhutemas-100-years`。
- 重点：呼捷玛斯缘起与结束、苏联现代主义背景、重估其兴衰与影响。
- 输出：`04-processing/wdh-proposals/pu-anyuan-vkhutemas-100-years-batch1.json`。

## B4. 浦安原《呼捷玛斯悖论：构成主义的国家身份和功能再造》（8 张）

- 源文：`02-sources/pu-anyuan-vkhutemas-paradox/full.md`，source_id `pu-anyuan-vkhutemas-paradox`。
- 重点：构成主义的革命意识与社会现场、从大众教育到教育大众、构成基础教学、功能再造与制度变迁、国家身份。
- 输出：`04-processing/wdh-proposals/pu-anyuan-vkhutemas-paradox-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

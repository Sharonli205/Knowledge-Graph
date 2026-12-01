# 寒山/和合第二波：图像/寺院/源头 6 份

> 6 个 agent，目标 50 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字中文 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接；OCR 空格/断行按原文保留。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## B1. 从“禅门散圣”到“和合二仙”（10 张）

- 源文：`02-sources/li-shunchen-hanshi-image-evolution/full.md`，source_id `li-shunchen-hanshi-image-evolution`。
- 重点：寒拾形象演变、伪闾丘胤序、佛门散圣、和合二仙、展卷持帚/捧盒持荷。
- 输出：`04-processing/wdh-proposals/li-shunchen-hanshi-image-evolution-batch1.json`。

## B2. 《大天台山记》 gazed representation（8 张）

- 源文：`02-sources/lin-yunrou-tiantai-record-gaze-representation/full.md`，source_id `lin-yunrou-tiantai-record-gaze-representation`。
- 重点：天台山记、宗教文化记忆、行旅书写、凝视与再现。
- 输出：`04-processing/wdh-proposals/lin-yunrou-tiantai-record-gaze-representation-batch1.json`。

## B3. 国清寺与延历寺（8 张）

- 源文：`02-sources/li-ka-guoqing-temple-enryakuji/full.md`，source_id `li-ka-guoqing-temple-enryakuji`。
- 重点：国清寺/延历寺历史变迁、景观特征、天台宗传播。
- 输出：`04-processing/wdh-proposals/li-ka-guoqing-temple-enryakuji-batch1.json`。

## B4. 夏荆山寒山拾得图像（8 张）

- 源文：`02-sources/yang-zhenqin-xia-jingshan-hanshan-shide/full.md`，source_id `yang-zhenqin-xia-jingshan-hanshan-shide`。
- 重点：夏荆山、寒山拾得图像、笔墨表现、禅画传承。
- 输出：`04-processing/wdh-proposals/yang-zhenqin-xia-jingshan-hanshan-shide-batch1.json`。

## B5. 寒山拾得图像与禅宗美学（8 张）

- 源文：`02-sources/zhou-min-hanshan-shide-images-zen-aesthetics/full.md`，source_id `zhou-min-hanshan-shide-images-zen-aesthetics`。
- 重点：图像系统、人物形象演变、展卷持帚/蓬头大笑/丑怪/睡、逸品画法。
- 输出：`04-processing/wdh-proposals/zhou-min-hanshan-shide-images-zen-aesthetics-batch1.json`。

## B6. 中华和合文化源头新探（8 张）

- 源文：`02-sources/yang-gongfa-origins-of-hehe-culture/full.md`，source_id `yang-gongfa-origins-of-hehe-culture`。
- 重点：五行、阴阳、伏羲八卦、河图洛书、和合文化思想之源。
- 输出：`04-processing/wdh-proposals/yang-gongfa-origins-of-hehe-culture-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

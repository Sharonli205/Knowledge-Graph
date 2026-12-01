# 寒山/和合第一波：文本与传播 7 份

> 7 个 agent，目标 52 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字中文 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接；OCR 空格/断行按原文保留。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## A1. 寒山诗在法国的传播（6 张）

- 源文：`02-sources/jiang-xiangyan-hanshan-poems-in-france/full.md`，source_id `jiang-xiangyan-hanshan-poems-in-france`。
- 重点：法国传播、译者/哲学家（如拉康/德里达语境）、意义。
- 输出：`04-processing/wdh-proposals/jiang-xiangyan-hanshan-poems-in-france-batch1.json`。

## A2. Snyder 英译寒山诗的生生特性（6 张）

- 源文：`02-sources/liu-yanfen-snyder-hanshan-poems-sheng-sheng/full.md`，source_id `liu-yanfen-snyder-hanshan-poems-sheng-sheng`。
- 重点：生生之源/缘/境、意象建构、生态意识、跨文化再生。
- 输出：`04-processing/wdh-proposals/liu-yanfen-snyder-hanshan-poems-sheng-sheng-batch1.json`。

## A3. 《寒山子诗集》早期刊本（8 张）

- 源文：`02-sources/liu-yucai-hanshanzi-poems-early-editions/full.md`，source_id `liu-yucai-hanshanzi-poems-early-editions`。
- 重点：宋元刊本、高丽/朝鲜刊本、版本谱系、题跋。
- 输出：`04-processing/wdh-proposals/liu-yucai-hanshanzi-poems-early-editions-batch1.json`。

## A4. Snyder 手稿与底本（8 张）

- 源文：`02-sources/snyder-hanshan-manuscript-source-text/full.md`，source_id `snyder-hanshan-manuscript-source-text`。
- 重点：手稿来源/内容、底本信息、伯克利馆藏、翻译过程。
- 输出：`04-processing/wdh-proposals/snyder-hanshan-manuscript-source-text-batch1.json`。

## A5. 寒山诗与日本俳句（8 张）

- 源文：`02-sources/wang-shunyi-hanshan-poems-japanese-haiku/full.md`，source_id `wang-shunyi-hanshan-poems-japanese-haiku`。
- 重点：寒山诗对日本俳句影响、物哀/幽玄、日本俳句对中国小诗的回流。
- 输出：`04-processing/wdh-proposals/wang-shunyi-hanshan-poems-japanese-haiku-batch1.json`。

## A6. 福田佛教月志（8 张）

- 源文：`02-sources/futian-magazine-198/full.md`，source_id `futian-magazine-198`。
- 重点：天台/佛教/寒山相关文章、期刊栏目、1980 年代佛教出版。
- 输出：`04-processing/wdh-proposals/futian-magazine-198-batch1.json`。

## A7. 和合神身份历史辨析（8 张）

- 源文：`02-sources/lu-binghua-hehe-god-identity-history/full.md`，source_id `lu-binghua-hehe-god-identity-history`。
- 重点：万回、寒山拾得、冼夫人/冯宝、路遥/马力、神圣与凡俗。
- 输出：`04-processing/wdh-proposals/lu-binghua-hehe-god-identity-history-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

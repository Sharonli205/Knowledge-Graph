# 和合学第二波：张立文四本

> 4 个 agent，目标 48 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字中文 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## B1. 《和合与东亚意识》（12 张）

- 源文：`02-sources/zhang-liwen-hehe-and-east-asian-consciousness-2001/full.md`，source_id `zhang-liwen-hehe-and-east-asian-consciousness-2001`。
- 重点：和合与东亚意识、全球化、儒教/东亚价值、和合精神。
- 输出：`04-processing/wdh-proposals/zhang-liwen-hehe-and-east-asian-consciousness-2001-batch1.json`。

## B2. 《和合学》上卷（12 张）

- 源文：`02-sources/zhang-liwen-hehexue-vol1/full.md`，source_id `zhang-liwen-hehexue-vol1`。
- 重点：和合学理论体系、三和/五和、和合原则、范畴。
- 输出：`04-processing/wdh-proposals/zhang-liwen-hehexue-vol1-batch1.json`。

## B3. 《和合学》下卷（12 张）

- 源文：`02-sources/zhang-liwen-hehexue-vol2/full.md`，source_id `zhang-liwen-hehexue-vol2`。
- 重点：和合学的展开、历史/文化应用、现代价值。
- 输出：`04-processing/wdh-proposals/zhang-liwen-hehexue-vol2-batch1.json`。

## B4. 《中国和合文化导论》（12 张）

- 源文：`02-sources/zhang-liwen-introduction-chinese-hehe-culture/full.md`，source_id `zhang-liwen-introduction-chinese-hehe-culture`。
- 重点：中国和合文化源流、各家各派、和合精神、当代意义。
- 输出：`04-processing/wdh-proposals/zhang-liwen-introduction-chinese-hehe-culture-batch1.json`。

## 共享 slug 约定（避免跨书重复）

- 核心概念优先用：`concept/hehexue`、`concept/three-harmonies`、`concept/five-harmonies`、`concept/hehe-spirit`、`concept/hehe-principle`、`concept/east-asian-consciousness`。
- 如果已有上述 slug，直接复用同一 slug；不要另造 `hehexue-theory`、`harmony-cooperation` 等同义 slug。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

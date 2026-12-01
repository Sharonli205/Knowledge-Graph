# 设计建筑第四批第一波：全球货物/乡绅宅邸 7 份

> 7 个 agent，目标 62 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## A1. Farmer in India（8 张）

- 源文：`02-sources/farmer-william-gamul-farmer-in-india/full.md`，source_id `farmer-william-gamul-farmer-in-india`。
- 重点：William Gamul Farmer 的东印度公司生涯、印度经历、书信、家族与财富。
- 输出：`04-processing/wdh-proposals/farmer-william-gamul-farmer-in-india-batch1.json`。

## A2. Osterley / East India Company（8 张）

- 源文：`02-sources/osterley-east-india-company-indian-ocean/full.md`，source_id `osterley-east-india-company-indian-ocean`。
- 重点：Osterley 宅邸、Child 家族、东印度公司、印度洋贸易与室内陈设。
- 输出：`04-processing/wdh-proposals/osterley-east-india-company-indian-ocean-batch1.json`。

## A3. Global Goods and the Country House（12 张）

- 源文：`02-sources/stobart-global-goods-country-house/full.md`，source_id `stobart-global-goods-country-house`。
- 重点：全球货物进入英国乡绅宅邸、贸易网络、物质类别、消费与展示。
- 输出：`04-processing/wdh-proposals/stobart-global-goods-country-house-batch1.json`。

## A4. Chinese Export Embroideries（8 张）

- 源文：`02-sources/yoshida-chinese-export-embroideries-met/full.md`，source_id `yoshida-chinese-export-embroideries-met`。
- 重点：Met 藏中国外销刺绣、贸易故事、工艺与图案、市场。
- 输出：`04-processing/wdh-proposals/yoshida-chinese-export-embroideries-met-batch1.json`。

## A5. Textiles and Ornaments of India（10 张）

- 源文：`02-sources/moma-textiles-and-ornaments-of-india/full.md`，source_id `moma-textiles-and-ornaments-of-india`。
- 重点：印度织物与纹样、地域类型、技法、图案体系。
- 输出：`04-processing/wdh-proposals/moma-textiles-and-ornaments-of-india-batch1.json`。

## A6. American Japanned Furniture（8 张）

- 源文：`02-sources/englund-american-japanned-furniture/full.md`，source_id `englund-american-japanned-furniture`。
- 重点：美式日本漆家具、技法、生产中心、工匠与市场。
- 输出：`04-processing/wdh-proposals/englund-american-japanned-furniture-batch1.json`。

## A7. Design, Fotografia, Inclusão Social（8 张）

- 源文：`02-sources/costa-design-fotografia-inclusao-social/full.md`，source_id `costa-design-fotografia-inclusao-social`。
- 重点：设计/摄影与巴西遗产的社会包容、 patrimônio 政策、图像工具。
- 输出：`04-processing/wdh-proposals/costa-design-fotografia-inclusao-social-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

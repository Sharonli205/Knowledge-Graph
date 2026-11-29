# 跨域文献第一波：包豪斯与先锋派 5 份

> 5 个 agent，目标 72 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## A1. Bauhaus Imaginista 展览指南（15 张）

- 源文：`02-sources/bauhaus-imaginista-exhibition-guide/full.md`，source_id `bauhaus-imaginista-exhibition-guide`。
- 重点：全球包豪斯、跨文化接受、Kōsei 教育、Bauhaus Bücher、Calcutta 展、工艺连续体、教学材料、殖民/后殖民语境。
- 输出：`04-processing/wdh-proposals/bauhaus-imaginista-exhibition-guide-batch1.json`。

## A2. James-Chakraborty 编《Bauhaus Culture》（20 张）

- 源文：`02-sources/james-chakraborty-bauhaus-culture-2006/full.md`，source_id `james-chakraborty-bauhaus-culture-2006`。
- 重点：包豪斯文化史、教学与学习、设计实验室、政治、摄影、建筑、女性、魏玛/德绍/柏林阶段。
- 输出：`04-processing/wdh-proposals/james-chakraborty-bauhaus-culture-2006-batch1.json`。

## A3. Conrad 编《Programs and Manifestoes》节选（10 张）

- 源文：`02-sources/conrad-programs-and-manifestoes-excerpt/full.md`，source_id `conrad-programs-and-manifestoes-excerpt`。
- 重点：van de Velde、Poelzig、Loos、Wright、Muthesius 的纲领/宣言；艺术与工业、装饰与罪恶、Werkbund 论争。
- 输出：`04-processing/wdh-proposals/conrad-programs-and-manifestoes-excerpt-batch1.json`。

## A4. Lissitzky/Arp《Die Kunstismen》（12 张）

- 源文：`02-sources/lissitzky-arp-die-kunstismen-1925/full.md`，source_id `lissitzky-arp-die-kunstismen-1925`。
- 重点：现代艺术运动词典、立体主义/未来主义/表现主义/至上主义/构成主义等；运动定义与代表作。
- 输出：`04-processing/wdh-proposals/lissitzky-arp-die-kunstismen-1925-batch1.json`。

## A5. Wilk《Marcel Breuer: Furniture and Interiors》（15 张）

- 源文：`02-sources/wilk-marcel-breuer-furniture-and-interiors-1981/full.md`，source_id `wilk-marcel-breuer-furniture-and-interiors-1981`。
- 重点：Breuer 家具与室内、De Stijl 影响、包豪斯木工/金属工坊、钢管家具、悬臂椅、标准化、美国阶段。
- 输出：`04-processing/wdh-proposals/wilk-marcel-breuer-furniture-and-interiors-1981-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

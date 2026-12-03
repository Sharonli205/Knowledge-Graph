# 南肯辛顿/博览会第一波：博览会与帝国 6 份

> 6 个 agent，目标 50 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、展品清单行不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接；OCR 空格/断行按原文保留。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## A1. Auerbach, Empire under Glass（8 张）

- 源文：`02-sources/auerbach-empire-under-glass-crystal-palace/full.md`，source_id `auerbach-empire-under-glass-crystal-palace`。
- 重点：Crystal Palace 1851–1911、帝国展示、玻璃/展馆、大众教育。
- 输出：`04-processing/wdh-proposals/auerbach-empire-under-glass-crystal-palace-batch1.json`。

## A2. 1855 巴黎英国展区目录（10 张）

- 源文：`02-sources/catalogue-british-section-paris-1855/full.md`，source_id `catalogue-british-section-paris-1855`。
- 重点：英国展区分类、代表性展品/生产地、工业与殖民地原料。
- 输出：`04-processing/wdh-proposals/catalogue-british-section-paris-1855-batch1.json`。
- **注意**：大目录，以“展区—类别—代表性展品/生产地”为主，逐条清单不建。

## A3. Dias, India in Panoramas（8 张）

- 源文：`02-sources/dias-making-space-for-empire-india-panoramas/full.md`，source_id `dias-making-space-for-empire-india-panoramas`。
- 重点：印度全景画/立体景观、1830–1851、帝国空间生产。
- 输出：`04-processing/wdh-proposals/dias-making-space-for-empire-india-panoramas-batch1.json`。

## A4. 1851 英属亚洲展区目录（10 张）

- 源文：`02-sources/great-exhibition-1851-catalogue-british-possessions-asia/full.md`，source_id `great-exhibition-1851-catalogue-british-possessions-asia`。
- 重点：1851 英属亚洲展区、原料/器物类别、印度/中国/锡兰等。
- 输出：`04-processing/wdh-proposals/great-exhibition-1851-catalogue-british-possessions-asia-batch1.json`。
- **注意**：大目录，逐条展品不建。

## A5. V&A 19 世纪博览会档案指南（6 张）

- 源文：`02-sources/va-archives-nineteenth-century-international-exhibitions/full.md`，source_id `va-archives-nineteenth-century-international-exhibitions`。
- 重点：V&A 档案、1851/1862/1867 等博览会、档案类型与研究入口。
- 输出：`04-processing/wdh-proposals/va-archives-nineteenth-century-international-exhibitions-batch1.json`。

## A6. Woodson-Boulton, Capturing the World（8 张）

- 源文：`02-sources/woodson-boulton-capturing-the-world-exhibition-trophies/full.md`，source_id `woodson-boulton-capturing-the-world-exhibition-trophies`。
- 重点：展览奖杯、民族志、帝国权力展示、社会进化论。
- 输出：`04-processing/wdh-proposals/woodson-boulton-capturing-the-world-exhibition-trophies-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

# 19 世纪装饰/设计改革第一波：Dresser / Jones / Ruskin / Morris ×2

> 5 个 agent，目标 60 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## A1. Dresser《Principles of Decorative Design》（15 张）

- 源文：`02-sources/dresser-principles-of-decorative-design-1873/full.md`，source_id `dresser-principles-of-decorative-design-1873`。
- 重点：装饰设计原则、形式/色彩/材料、适合性、工业艺术、植物纹样、设计职业。
- 输出：`04-processing/wdh-proposals/dresser-principles-of-decorative-design-1873-batch1.json`。

## A2. Owen Jones《The Grammar of Ornament》（15 张）

- 源文：`02-sources/jones-grammar-of-ornament-1856/full.md`，source_id `jones-grammar-of-ornament-1856`。
- 重点：装饰语法、37 条命题、形式/色彩原则、各文明风格、图版分类、设计教育。
- 输出：`04-processing/wdh-proposals/jones-grammar-of-ornament-1856-batch1.json`。

## A3. Ruskin《The Nature of Gothic》（12 张）

- 源文：`02-sources/ruskin-nature-of-gothic-1853/full.md`，source_id `ruskin-nature-of-gothic-1853`。
- 重点：哥特本质、savageness/changefulness/naturalism/grotesqueness/rigidity/redundance、工匠伦理、中世纪主义。
- 输出：`04-processing/wdh-proposals/ruskin-nature-of-gothic-1853-batch1.json`。

## A4. Morris《Hopes and Fears for Art》（12 张）

- 源文：`02-sources/morris-hopes-and-fears-for-art/full.md`，source_id `morris-hopes-and-fears-for-art`。
- 重点：艺术与人民、生活的美、尽力而为、建筑的前景、艺术与社会主义。
- 输出：`04-processing/wdh-proposals/morris-hopes-and-fears-for-art-batch1.json`。

## A5. Morris《Useful Work versus Useless Toil》（6 张）

- 源文：`02-sources/morris-useful-work-versus-useless-toil/full.md`，source_id `morris-useful-work-versus-useless-toil`。
- 重点：有用劳动与无用苦役、劳动/休息/艺术、社会主义与工艺。
- 输出：`04-processing/wdh-proposals/morris-useful-work-versus-useless-toil-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

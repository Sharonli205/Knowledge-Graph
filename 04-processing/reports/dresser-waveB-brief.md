# Dresser/南肯辛顿第二波：Cole/设计学校/V&A/Alhambra 4 份

> 4 个 agent，目标 44 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、会议逐条记录不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接；OCR 空格/断行按原文保留。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## B1. Cole, Fifty Years of Public Work, Vol. I（12 张）

- 源文：`02-sources/cole-fifty-years-of-public-work-vol-i-1884/full.md`，source_id `cole-fifty-years-of-public-work-vol-i-1884`。
- 重点：Cole 公务生涯、南肯辛顿、1851 博览会、设计教育改革、机构建立。
- 输出：`04-processing/wdh-proposals/cole-fifty-years-of-public-work-vol-i-1884-batch1.json`。
- **注意**：回忆录按“机构—人物—政策—事件”提炼，逐条公务记录不建。

## B2. Government School of Design Minutes（12 张）

- 源文：`02-sources/minutes-council-government-school-of-design-1846-1847/full.md`，source_id `minutes-council-government-school-of-design-1846-1847`。
- 重点：理事会成员、课程/教学、学生管理、与制造商关系、政策争论。
- 输出：`04-processing/wdh-proposals/minutes-council-government-school-of-design-1846-1847-batch1.json`。
- **注意**：会议纪要按议题/机构/政策提炼，逐次会议不建。

## B3. V&A Donors and Collectors Guide（10 张）

- 源文：`02-sources/va-donors-and-collectors-research-guide/full.md`，source_id `va-donors-and-collectors-research-guide`。
- 重点：V&A 重要捐赠者/收藏家、收藏构成、档案入口。
- 输出：`04-processing/wdh-proposals/va-donors-and-collectors-research-guide-batch1.json`。

## B4. Jones, The Alhambra Court（10 张）

- 源文：`02-sources/jones-alhambra-court-crystal-palace-1854/full.md`，source_id `jones-alhambra-court-crystal-palace-1854`。
- 重点：Sydenham Alhambra Court、摩尔装饰、色彩体系、建筑复制。
- 输出：`04-processing/wdh-proposals/jones-alhambra-court-crystal-palace-1854-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

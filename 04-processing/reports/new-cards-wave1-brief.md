# 新增卡第一波：37 章 80 张

> 4 个 agent，每个 2 章 × 10 张。沿用 `new-cards-pilot-brief.md` 的 schema 与准入规则。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已存在实体不新建。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## 候选筛选

- 只取 `existing == []` 的候选。
- 优先 `dotted_name`、`paren_en`、`book_title`、`caption`；`org_suffix` 只取上下文确为机构名的。
- 跳过 regex 断句噪声（如“以及苏联成为了部”“并为剧院”）、图版署名、纯缩写。
- 每条候选回 `full.md` 读整段；只有一句的不建。

## W1：ch12 新艺术 + ch13 美国（20 张）

- 候选：`04-processing/catalog/candidates/第12章 新艺术和装饰的冲动.jsonl`、`第13章美国.jsonl`
- 源文：`02-sources/world-design-history/vol1/ch12/full.md`、`vol1/ch13/full.md`
- 重点：新艺术运动各国分支、装饰与工业；美国工业设计、广告、博览会、企业设计部门。
- 输出：`04-processing/wdh-proposals/new-cards-wdh-w1.json`

## W2：ch18 先锋派 + ch21 魏玛德国（20 张）

- 候选：`第18章 先锋派的艺术与文学.jsonl`、`第21章魏玛德国.jsonl`
- 源文：`vol1/ch18/full.md`、`vol2/ch21/full.md`
- 重点：先锋派刊物/人物/宣言；包豪斯、魏玛制度、住宅与展览。
- 输出：`04-processing/wdh-proposals/new-cards-wdh-w2.json`

## W3：ch08 工业革命 + ch07 文化的交汇（20 张）

- 候选：`第8章 欧洲与美国的工业革命.jsonl`、`第7章文化的交汇.jsonl`
- 源文：`vol1/ch08/full.md`、`vol1/ch07/full.md`
- 重点：工业技术/交通/展览；跨文化器物、图像与贸易。
- 输出：`04-processing/wdh-proposals/new-cards-wdh-w3.json`

## W4：ch31 英联邦 + ch36 日本（20 张）

- ch31 无候选文件，直接读 `02-sources/world-design-history/vol2/ch31/full.md`；ch36 用 `第36章亚洲：日本.jsonl`，源文 `vol2/ch36/full.md`。
- 重点：加拿大/澳大利亚/新西兰/南非的机构、展览、出版物；日本设计制度、百货、广告、战后机构。
- ch31 按“人物/机构/出版物/事件”抽 10 条；先 grep 去重。
- 输出：`04-processing/wdh-proposals/new-cards-wdh-w4.json`

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

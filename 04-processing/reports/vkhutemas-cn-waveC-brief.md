# 呼捷玛斯中文文献第三波：三篇硕士论文

> 3 个 agent，每篇 15 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字中文 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## C1. 朱倩荷《1927 年莫斯科首届现代建筑展》（15 张）

- 源文：`02-sources/zhu-qianhe-1927-moscow-exhibition-vkhutemas-bauhaus/full.md`，source_id `zhu-qianhe-1927-moscow-exhibition-vkhutemas-bauhaus`。
- 重点：1927 莫斯科首届现代建筑展的组织、参展者与作品、呼捷玛斯/包豪斯互动、展览影响与接受。
- 输出：`04-processing/wdh-proposals/zhu-qianhe-1927-moscow-exhibition-vkhutemas-bauhaus-batch1.json`。

## C2. 邱岩《呼捷玛斯在构成与造型领域的历史价值》（15 张）

- 源文：`02-sources/qiu-yan-vkhutemas-composition-and-form/full.md`，source_id `qiu-yan-vkhutemas-composition-and-form`。
- 重点：构成与造型教学、课程与方法、历史价值、对中国当代建筑造型教育的启示。
- 输出：`04-processing/wdh-proposals/qiu-yan-vkhutemas-composition-and-form-batch1.json`。

## C3. 张思宇《将现代教育作为一种创新的方法》（15 张）

- 源文：`02-sources/zhang-siyu-modern-education-as-method/full.md`，source_id `zhang-siyu-modern-education-as-method`。
- 重点：呼捷玛斯建筑系教学、现代教育方法、课程/工作坊/师资、中国接受。
- 输出：`04-processing/wdh-proposals/zhang-siyu-modern-education-as-method-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

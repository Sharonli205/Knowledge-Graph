# 数字人文第三波：遗产/知识图谱 5 份

> 5 个 agent，目标 38 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字中文 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接；OCR 空格/断行按原文保留。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## C1. 文化遗产数字化保护与应用研究综述（8 张）

- 源文：`02-sources/geng-guohua-heritage-digitization-review/full.md`，source_id `geng-guohua-heritage-digitization-review`。
- 重点：三维扫描、智慧博物馆、知识图谱、数字化采集与建模方法。
- 输出：`04-processing/wdh-proposals/geng-guohua-heritage-digitization-review-batch1.json`。

## C2. 文化遗产图像远读可视化（8 张）

- 源文：`02-sources/hou-xilong-digital-humanities-distant-reading/full.md`，source_id `hou-xilong-digital-humanities-distant-reading`。
- 重点：数字人文、远读、图像可视化、理论基础与调查。
- 输出：`04-processing/wdh-proposals/hou-xilong-digital-humanities-distant-reading-batch1.json`。

## C3. 以藏品为核心的知识图谱（6 张）

- 源文：`02-sources/liu-fang-collection-centric-knowledge-graph/full.md`，source_id `liu-fang-collection-centric-knowledge-graph`。
- 重点：藏品知识图谱建模、技术架构、知识抽取/融合。
- 输出：`04-processing/wdh-proposals/liu-fang-collection-centric-knowledge-graph-batch1.json`。

## C4. 非遗时空可视化（8 张）

- 源文：`02-sources/wang-wei-ich-digital-spatiotemporal-visualization/full.md`，source_id `wang-wei-ich-digital-spatiotemporal-visualization`。
- 重点：非遗数字资源、时空维度、传承可视化、湖口青阳腔案例。
- 输出：`04-processing/wdh-proposals/wang-wei-ich-digital-spatiotemporal-visualization-batch1.json`。

## C5. 非遗跨模态知识图谱（8 张）

- 源文：`02-sources/xia-lixin-ich-crossmodal-knowledge-graph/full.md`，source_id `xia-lixin-ich-crossmodal-knowledge-graph`。
- 重点：图文数据、跨模态知识图谱、构建方法、非遗数字资源组织。
- 输出：`04-processing/wdh-proposals/xia-lixin-ich-crossmodal-knowledge-graph-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

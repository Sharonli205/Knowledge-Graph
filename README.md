# 知识蒸馏系统（KDS）

> 从学术来源提炼知识元，记录证据与关系，再由知识元涌现知识结构。
> 规则正文以 `01-rules/` 为准；本文件是搭建与使用总览。

[在线打开三维力导向知识图谱](https://sharonli205.github.io/Knowledge-Graph/)

---

## 一句话

把一本书、一个数据集读成一张张可追溯的知识卡，卡与卡之间连关系，关系再聚成主题。

## 六个工作区

```text
知识蒸馏系统/
├── 01-rules/          规则：15 类、字段、关系、证据、发现、门禁
├── 02-sources/        来源原文 + registry.yml（只追加）
├── 03-knowledge/      交接物：卡片、证据、结构、关系、图谱
├── 04-processing/    过程与审计：分类账、池、报告、迁移
├── 05-scripts/       校验、状态、索引、图谱、结构、门禁
└── 06-ui-preview/    静态可视化原型
```

## 当前状态（2026-11-19）

| 项 | 数量 |
|---|---:|
| 知识元卡片 | 3,374 |
| 类型 | 15 类 |
| 来源 | 235：37 章《世界设计史》＋ Vkhutemas 163 个 source-id ＋ 35 个外部网页快照 |
| 证据表 | 3,374 |
| claim 审阅骨架 | 2,158（全部 pending） |
| relation 审阅骨架 | 2,375（全部 pending） |
| 已放行关系 | 0 |
| 待复核类型 | 306 |

15 类计数：

| 类型 | 数量 |
|---|---:|
| person | 1,051 |
| family | 2 |
| institution | 593 |
| political_entity | 91 |
| civilization | 26 |
| culture | 92 |
| place | 97 |
| building | 74 |
| work | 514 |
| publication | 252 |
| archive | 19 |
| term | 127 |
| concept | 158 |
| event | 158 |
| procedure | 120 |

### 2026-11-14/19 Vkhutemas 批次

- 全量导入 24 部文献、163 个 source-id 到 `02-sources/vkhutemas/`，登记 `registry.yml`。
- 第一批蒸馏 9 部核心文献，产出 **127 张新卡、498 条证据、238 条关系骨架**。
- 第二批蒸馏 Khan ch02/ch03、Pionery ch01–04、Popova 教学与晚期，产出 **209 张新卡、570 条证据、267 条关系骨架**。
- 新增卡为 `source_backed` 或 `partially_verified`，无 `externally_verified`。
- 报告：`04-processing/reports/vkhutemas-import-report.md`；队列：`04-processing/catalog/vkhutemas-core-queue.md`；抽取规范：`04-processing/reports/vkhutemas-distillation-brief.md`。

### 2026-11-19 《世界设计史》二次深蒸馏

- 对既有迁移卡补逐字引文、遗漏知识元与关系；旧「转述」证据保留。
- 已完成 ch17、ch24a（荷兰/比利时/瑞士）、ch25、ch28、ch37：**158 张新卡、约 500 条逐字证据**。
- ch24 西班牙/希腊段因 API 内容风控未完成，待人工拆读。
- 报告：`04-processing/reports/wdh-ch17-report.md`；队列：`04-processing/catalog/wdh-detailed-queue.md`；规范：`04-processing/reports/wdh-detailed-brief.md`。

### 2026-11-19 外部补足

- **35 个外部网页快照**：33 份 Wikipedia（`wikimedia`）＋ 2 份机构/企业官网（`independent_web`）。
- 三批共覆盖 **33 张卡**，补 **170 条**外部逐字证据；`accessed_date` 为 2026-11-19。
- 外部证据使部分卡机械派生为 `partially_verified`，但不等于人工外部核实；`externally_verified` 仍为 0。
- 报告：`external-wikipedia-batch1-report.md`、`batch2-report.md`、`batch3-report.md`；规范：`external-supplement-brief.md`。

## 快速开始

```bash
python 05-scripts/validate.py
python 05-scripts/status.py --check
python 05-scripts/index.py
python 05-scripts/graph.py
python 05-scripts/structure_build.py
python -m unittest discover -s 05-scripts/tests -q
python 05-scripts/check_pipeline.py
```

## 重要边界

1. **Agent 做语义，脚本做机械**；脚本不判类型、不判关系方向、不判知识结构。
2. **证据状态是派生的**；`evidence_status` / `confidence` 不手填。
3. **关系须经门禁**；未审阅的关系保持 `pending`，不进入 `relations.json`。
4. **迁移不是语义验收**：本系统从旧 `My-Agent` 结构迁移，摘要为中文转述，英文描述待翻译，逐字引文待补。
5. **旧 `My-Agent` 已移除**：2026-11-12 已移至 macOS 废纸篓；本系统是唯一工作根。

## 迁移说明

- 类型迁移账本：`04-processing/migration/type-map.jsonl`
- 复核队列：`04-processing/migration/review-queue.jsonl`
- 迁移报告：`04-processing/reports/migration-report.md`
- 旧系统：已于 2026-11-12 移至废纸篓；迁移账本与报告仍保留在新目录。

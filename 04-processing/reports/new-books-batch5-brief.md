# 新书第五批蒸馏作业规范（2026-11-26）

> 适用：四本新书 batch4 报告里仍未覆盖、但可能有实质陈述的细目。
> 原则：**有实质陈述才建；只有一句提及、图版说明或材料清单的，不硬建。**
> 产出：每本一份 proposal JSON，交 `05-scripts/build_from_proposals.py` 统一建卡。

## 必读

1. `04-processing/reports/new-books-distillation-brief.md`
2. `04-processing/reports/new-books-batch4-brief.md`
3. `01-rules/01-taxonomy.md`、`01-sub-types.md`、`02-fields.md`、`02-content-fields.md`、`03-content.md`、`04-relations.md`、`predicates.yml`、`admission.md`
4. 样例：`04-processing/vkhutemas-proposals/arvatov-gan.json`

## 硬性要求

1. **先 grep 去重**：`grep -ril "关键词" 03-knowledge/units/`；已存在实体不新建。
2. **逐字引文**：`quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；每条 2–5 条 claims。
3. 每条至少 2 条有实质内容的 claims；不足 2 条的不建，记入返回报告的“跳过”清单。
4. **relations**：只用 `predicates.yml` 谓词，target 必须是已存在卡或本批 item。
5. 只写 proposal JSON；不改 registry、不建卡、不改现有卡。
6. 写完跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`，按 `dropped_claims` 修正。

## 输出

`04-processing/wdh-proposals/<book-slug>-batch5.json`

## 各书本批重点（只建有实质陈述者）

### global-design-history-2011
- B. G. Tilak（Kesari 主办人）、Abanindranath Tagore（泛亚洲反殖民）、Paul Rohrbach（《大德意志》合著者）、Ravi Varma Studio、Calcutta Art School、Gramophone Company of India、Franz Reauleaux（「cheap and bad」提出者）。
- 若只有一句提及，不建；在返回中列出。

### chinese-arts-crafts-2006
- 桃花坞年画、杨家埠年画、东阳木雕、潮州木雕、福州木雕、家具细类、玩具细类。
- 北京西派皮影、纸玩具、三星堆金面罩/金杖、元代银槎、明牙雕人像、十二生肖牙雕、累丝：batch4 已判断为过薄，本批**不建**，除非找到第二条实质陈述。

### designing-modern-japan-2022
- D'Urban、Spiral、Bunkamura、Japan Creative、Kashiwagi Hiroshi、Awazu Kiyoshi、《Dezain no hakken》、Tsubame 产业—设计师配对计划。
- G-Mark/Good Design Selection、Sankōshi/IAI 改组已有 merge_note，不重复建。

### thinking-through-craft-2007
- Carlo Scarpa、felt Untitled（1967）、Addendum（1967）、Turner Prize、thinking in situations。
- 其余 batch4 已覆盖，不重复。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations、跳过清单及原因。

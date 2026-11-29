# 跨域文献第二波：日本 7 份 / 6 组

> 5 个 agent，目标 67 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## B1. Weisenfeld《The Fine Art of Persuasion》（25 张）

- 源文：`02-sources/weisenfeld-fine-art-of-persuasion-2025/full.md`，source_id `weisenfeld-fine-art-of-persuasion-2025`。
- 重点：日本广告设计 1900–1945、商业美术、印刷/字体、摄影蒙太奇、广告世界、国家风格、消费与现代女性。
- 输出：`04-processing/wdh-proposals/weisenfeld-fine-art-of-persuasion-2025-batch1.json`。

## B2. Weisenfeld《Selling Shiseido》节选 02+03（12 张，合并组）

- 源文：`02-sources/weisenfeld-selling-shiseido-essay-02/full.md`、`02-sources/weisenfeld-selling-shiseido-essay-03/full.md`。
- source_id 分别用 `weisenfeld-selling-shiseido-essay-02`、`-03`；proposal 的 `source_ids` 列两者。
- 重点：资生堂设计部、营销与展示、消费者俱乐部、宣传品、专门刊物、《Shiseido Graph》、橱窗、跨国美容图像。
- 输出：`04-processing/wdh-proposals/selling-shiseido-excerpts-batch1.json`。

## B3. 日本百货公司：Fujioka + Tamari（16 张）

- 源文：`02-sources/fujioka-department-stores-japan-2014/full.md`（8 张）、`02-sources/tamari-department-store-japan-mitsukoshi/full.md`（8 张）。
- source_id 分别用 `fujioka-department-stores-japan-2014`、`tamari-department-store-japan-mitsukoshi`；proposal 的 `source_ids` 列两者。
- 重点：日本百货公司 1900s–1930s、三越、商品陈列、消费空间、新中产生活方式、模型房间。
- 输出：`04-processing/wdh-proposals/japan-department-stores-batch1.json`。

## B4. Ishimura 日本曲木椅技术（8 张）

- 源文：`02-sources/ishimura-bentwood-chairs-japan-2000/full.md`，source_id `ishimura-bentwood-chairs-japan-2000`。
- 重点：欧洲曲木技术、农商务省阔叶树利用、日本曲木椅制作引入、技术转移。
- 输出：`04-processing/wdh-proposals/ishimura-bentwood-chairs-japan-2000-batch1.json`。

## B5. Iwata 战后日本设计（6 张）

- 源文：`02-sources/iwata-postwar-japanese-design/full.md`，source_id `iwata-postwar-japanese-design`。
- 重点：战后复兴期设计、东京站前广场、丸之内线车辆设计、设计的社会作用。
- 输出：`04-processing/wdh-proposals/iwata-postwar-japanese-design-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

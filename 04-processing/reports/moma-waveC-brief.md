# MoMA 图录第三波：Italy / Eames / Thonet / Organic Design / 8 Automobiles

> 5 个 agent，目标 58 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；策展人/作者的解释用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## C1. Ambasz 编《Italy: The New Domestic Landscape》（20 张）

- 源文：`02-sources/ambasz-italy-new-domestic-landscape-1972/full.md`，source_id `ambasz-italy-new-domestic-landscape-1972`。
- 重点：1972 MoMA 意大利设计展、domestic landscape、激进设计/反设计、对象与环境、意大利设计工业。
- 输出：`04-processing/wdh-proposals/ambasz-italy-new-domestic-landscape-1972-batch1.json`。

## C2. MoMA《Charles Eames Furniture》（10 张）

- 源文：`02-sources/moma-charles-eames-furniture/full.md`，source_id `moma-charles-eames-furniture`。
- 重点：Eames 家具收藏、胶合板/玻璃纤维/金属网、椅子、设计过程。
- 输出：`04-processing/wdh-proposals/moma-charles-eames-furniture-batch1.json`。

## C3. MoMA《Thonet Furniture 1830–1953》（10 张）

- 源文：`02-sources/moma-thonet-furniture-1830-1953/full.md`，source_id `moma-thonet-furniture-1830-1953`。
- 重点：Thonet 曲木史、No.14、批量生产、现代家具经典化。
- 输出：`04-processing/wdh-proposals/moma-thonet-furniture-1830-1953-batch1.json`。

## C4. Noyes《Organic Design in Home Furnishings》（10 张）

- 源文：`02-sources/noyes-organic-design-in-home-furnishings-1941/full.md`，source_id `noyes-organic-design-in-home-furnishings-1941`。
- 重点：1941 MoMA 有机设计竞赛、Eames/Saarinen、家具、有机设计概念。
- 输出：`04-processing/wdh-proposals/noyes-organic-design-in-home-furnishings-1941-batch1.json`。

## C5. MoMA《8 Automobiles》（8 张）

- 源文：`02-sources/moma-8-automobiles/full.md`，source_id `moma-8-automobiles`。
- 重点：1951 MoMA 汽车设计展、汽车美学、设计师、车身与工业设计。
- 输出：`04-processing/wdh-proposals/moma-8-automobiles-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

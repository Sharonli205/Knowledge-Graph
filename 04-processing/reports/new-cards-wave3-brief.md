# 新增卡第三波：四本新书 40 张

> 2 个 agent，每个 2 本 × 10 张。沿用 `new-cards-pilot-brief.md` 的 schema 与准入规则。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是源文 `full.md` 连续原文；`span` 写 `L<行号>`。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有 batch1–6 卡不重复。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## B1：Global + Chinese（20 张）

- 源文：`02-sources/global-design-history-2011/full.md`（source_id `global-design-history-2011`）、`02-sources/chinese-arts-crafts-2006/full.md`（`chinese-arts-crafts-2006`）。
- 每本 10 张。
- Global：补跨文化器物/贸易/展示/地方行动者；先对照 `04-processing/wdh-proposals/global-design-history-2011-batch*.json` 的 items，避免重复。
- Chinese：补工艺门类/产区/器类/工序；先对照 `chinese-arts-crafts-2006-batch*.json`。
- 输出：`04-processing/wdh-proposals/new-books-batch7-global-chinese.json`。

## B2：Japan + Craft（20 张）

- 源文：`02-sources/designing-modern-japan-2022/full.md`（`designing-modern-japan-2022`）、`02-sources/thinking-through-craft-2007/full.md`（`thinking-through-craft-2007`）。
- 每本 10 张。
- Japan：补机构/事件/品牌/设计师；先对照 `designing-modern-japan-2022-batch*.json`。
- Craft：补理论/艺术家/作品/机构；先对照 `thinking-through-craft-2007-batch*.json`。
- 输出：`04-processing/wdh-proposals/new-books-batch7-japan-craft.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

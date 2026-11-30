# 设计史文献第四波：巴西 4 篇 + Getty 洛可可 + 田中一光

> 6 个 agent，目标 49 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## D1. MASP 时尚（8 张）

- 源文：`02-sources/a-moda-no-masp-pietro-maria-bardi/full.md`，source_id `a-moda-no-masp-pietro-maria-bardi`。
- 重点：Pietro Maria Bardi、MASP 时尚部、时装展览、博物馆与现代生活。
- 输出：`04-processing/wdh-proposals/a-moda-no-masp-pietro-maria-bardi-batch1.json`。

## D2. Buffoni 海报到壁画（8 张）

- 源文：`02-sources/buffoni-do-cartaz-ao-mural/full.md`，source_id `buffoni-do-cartaz-ao-mural`。
- 重点：Bramante Buffoni、海报/壁画、1950 年代圣保罗意巴环境、MAC USP 收藏。
- 输出：`04-processing/wdh-proposals/buffoni-do-cartaz-ao-mural-batch1.json`。

## D3. Perriand / Bo Bardi（6 张）

- 源文：`02-sources/perriand-bo-bardi-corpos-cadeiras-colares/full.md`，source_id `perriand-bo-bardi-corpos-cadeiras-colares`。
- 重点：Charlotte Perriand、Lina Bo Bardi、身体/椅子/项链、现代主义与装饰。
- 输出：`04-processing/wdh-proposals/perriand-bo-bardi-corpos-cadeiras-colares-batch1.json`。

## D4. Sergio Rodrigues（6 张）

- 源文：`02-sources/sergio-rodrigues-melancolia-do-moderno/full.md`，source_id `sergio-rodrigues-melancolia-do-moderno`。
- 重点：Sergio Rodrigues、被遗忘的现代家具、巴西现代主义/木材/手工艺。
- 输出：`04-processing/wdh-proposals/sergio-rodrigues-melancolia-do-moderno-batch1.json`。

## D5. Getty 法国洛可可家具（15 张）

- 源文：`02-sources/getty-french-rococo-ebenisterie/full.md`，source_id `getty-french-rococo-ebenisterie`。
- 重点：法国洛可可 ébénisterie、木材/漆艺、家具师、收藏史、Getty 藏品。
- 输出：`04-processing/wdh-proposals/getty-french-rococo-ebenisterie-batch1.json`。

## D6. 田中一光海报印刷技法（6 张）

- 源文：`02-sources/tanaka-ikko-archive-poster-printing-techniques/full.md`，source_id `tanaka-ikko-archive-poster-printing-techniques`。
- 重点：田中一光档案、海报印刷技法、丝网/胶印/特殊工艺。
- 输出：`04-processing/wdh-proposals/tanaka-ikko-archive-poster-printing-techniques-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

# MoMA 经典图录第二波：Bauhaus / Machine Art / Modern Poster / Word and Image

> 4 个 agent，目标 59 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；策展人/作者的解释用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## B1. MoMA《Bauhaus 1919–1928》（20 张）

- 源文：`02-sources/moma-bauhaus-1919-1928/full.md`，source_id `moma-bauhaus-1919-1928`。
- 重点：1938 MoMA 展、包豪斯历史/教学/工坊/人物/作品、MoMA 对包豪斯的经典化。
- 输出：`04-processing/wdh-proposals/moma-bauhaus-1919-1928-batch1.json`。

## B2. MoMA《Machine Art》（12 张）

- 源文：`02-sources/moma-machine-art-1934/full.md`，source_id `moma-machine-art-1934`。
- 重点：1934 机器艺术展、机器美学、工业产品、策展论点、设计/艺术边界。
- 输出：`04-processing/wdh-proposals/moma-machine-art-1934-batch1.json`。

## B3. MoMA《The Modern Poster》（15 张）

- 源文：`02-sources/moma-the-modern-poster/full.md`，source_id `moma-the-modern-poster`。
- 重点：现代海报史、设计师、主题、技术、MoMA 收藏与展览。
- 输出：`04-processing/wdh-proposals/moma-the-modern-poster-batch1.json`。

## B4. Constantine《Word and Image》（12 张）

- 源文：`02-sources/constantine-word-and-image-1968/full.md`，source_id `constantine-word-and-image-1968`。
- 重点：MoMA 海报收藏、文字/图像关系、字体与广告、艺术家海报。
- 输出：`04-processing/wdh-proposals/constantine-word-and-image-1968-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

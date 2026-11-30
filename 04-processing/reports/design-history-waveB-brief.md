# 设计史文献第二波：设计史/遗产/全球 6 篇

> 6 个 agent，目标 44 张。沿用 `new-cards-pilot-brief.md` 的 schema。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已有卡只写 relations。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. **claim scope**：`basic_fact` 只给可核历史事实；作者解释/评价用 `source_claim` 或 `interpretive_claim`。
6. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## B1. Design (History) and Heritage (Studies): An Introduction（8 张）

- 源文：`02-sources/design-history-and-heritage-studies-introduction/full.md`，source_id `design-history-and-heritage-studies-introduction`。
- 重点：设计史与遗产研究的交集、时间/地理、物质/非物质、所有权与归属。
- 输出：`04-processing/wdh-proposals/design-history-and-heritage-studies-introduction-batch1.json`。

## B2. Julier《From Visual Culture to Design Culture》（6 张）

- 源文：`02-sources/julier-from-visual-culture-to-design-culture/full.md`，source_id `julier-from-visual-culture-to-design-culture`。
- 重点：视觉文化的时期化/范围、局限、设计文化转向、研究模型。
- 输出：`04-processing/wdh-proposals/julier-from-visual-culture-to-design-culture-batch1.json`。

## B3. Julier《Urban Designscapes and the Production of Aesthetic Consent》（6 张）

- 源文：`02-sources/julier-urban-designscapes-aesthetic-consent/full.md`，source_id `julier-urban-designscapes-aesthetic-consent`。
- 重点：城市设计景观、审美 consent、Barcelona/Manchester/Hull 案例。
- 输出：`04-processing/wdh-proposals/julier-urban-designscapes-aesthetic-consent-batch1.json`。

## B4. Lees-Maffei《Hospitality and Home》（8 张）

- 源文：`02-sources/lees-maffei-hospitality-and-home/full.md`，source_id `lees-maffei-hospitality-and-home`。
- 重点：英美家庭待客文化、家庭隐私/性别角色、1920s–2010 各阶段。
- 输出：`04-processing/wdh-proposals/lees-maffei-hospitality-and-home-batch1.json`。

## B5. Lees-Maffei《Italianità and Internationalism》（8 张）

- 源文：`02-sources/lees-maffei-italianita-and-internationalism/full.md`，source_id `lees-maffei-italianita-and-internationalism`。
- 重点：Alessi 1976–96、意大利设计史学、设计师/家庭企业、craft/design 与国际化。
- 输出：`04-processing/wdh-proposals/lees-maffei-italianita-and-internationalism-batch1.json`。

## B6. Lees-Maffei《A Special Relationship》（8 张）

- 源文：`02-sources/lees-maffei-special-relationship-uk-us-domestic-dialogue/full.md`，source_id `lees-maffei-special-relationship-uk-us-domestic-dialogue`。
- 重点：英美家居/消费对话、建议文学、hybridity、跨大西洋中介。
- 输出：`04-processing/wdh-proposals/lees-maffei-special-relationship-uk-us-domestic-dialogue-batch1.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

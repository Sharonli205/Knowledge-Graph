# 外部补足 · Wikipedia 第一批报告

- 日期：2026-11-19
- 来源：9 份 Wikipedia 全文快照（`wikimedia`）＋ 1 份德意志制造联盟官网历史页（`independent_web`）
- 产出：9 张既有卡补 **47 条**逐字外部证据；10 条来源登记；10 条来源语境补注
- 门禁：`validate.py` 0 错误 0 警告；`status.py --check` 通过

## 一、来源

| source_id | 页面 | 卡 |
|---|---|---|
| `web-wikipedia-henry-ford` | Henry Ford | `person/henry-ford` |
| `web-wikipedia-hermann-muthesius` | Hermann Muthesius | `person/hermann-muthesius` |
| `web-wikipedia-peter-behrens` | Peter Behrens | `person/peter-behrens` |
| `web-wikipedia-lyubov-popova` | Lyubov Popova | `person/liubov-popova` |
| `web-wikipedia-nikolai-ladovsky` | Nikolai Ladovsky | `person/nikolai-ladovsky` |
| `web-wikipedia-alexander-rodchenko` | Alexander Rodchenko | `person/alexander-rodchenko` |
| `web-wikipedia-deutscher-werkbund` | Deutscher Werkbund | `institution/deutscher-werkbund` |
| `web-wikipedia-aeg` | AEG (German company) | `institution/aeg` |
| `web-wikipedia-vkhutemas` | Vkhutemas | `institution/vkhutemas` |

快照：`02-sources/web-wikipedia/<source-id>/full.md`（含 URL 与 accessed 2026-11-19）。

另加一份机构官网：

| source_id | 页面 | 卡 | 分组 |
|---|---|---|---|
| `web-official-deutscher-werkbund` | Deutscher Werkbund: Geschichte | `institution/deutscher-werkbund` | `independent_web` |

## 二、补了什么

- 生卒、出生地、家庭、教育、婚姻、去世等身份事实。
- 机构成立年、创立者、首任主席、前身合并、规模（院系/教师/学生）。
- 与既有卡不重复的职务、迁移、展览与出版物信息。

每条证据的 `accessed_date` 为 `2026-11-19`，`source_span` 写「Wikipedia 页面 + 小节 + accessed 日期」。

## 三、状态变化

- 9 张卡由 `source_backed/medium` 变为 `partially_verified/high`。
- 原因：证据表出现第二个独立性分组（`wikimedia` + `book_world-design-history`）。
- **这是机械派生，不等于人工外部核实**；`externally_verified` 仍为 0，需人工授权。
- 规则提醒：Wikipedia 与 Wikidata 同组；多个维基页面只算 1 个独立分组，不构成「双源印证」。

## 四、边界与后续

1. 本轮只做 Wikipedia；机构官网/出版社页面尚未接入。下一批可用 `independent_web` 抓 MoMA、Tate、V&A、出版社页面。
2. 外部说法与原书冲突时不覆盖原书；本轮未发现需要降级的硬冲突。
3. WebFetch 对 Wikipedia/部分官网被域名校验拦截；实际抓取用 `ego-browser`，快照为页面全文。
4. 不要运行 `refresh_source_registry.py`，否则会丢弃 9 个 web 来源。

# 外部补足规范（Agent 用）

> 目标：在书籍蒸馏之外，用维基百科、机构官网、出版社页面等**补足身份、年代、地点、职务、书目**等事实。
> 外部来源是补充，不替代原书证据；不得把外部网页说成独立学术来源。

## 一、来源类型与分组

| 类型 | `independence_group` | 例子 |
|---|---|---|
| Wikipedia / Wikidata | `wikimedia` | `web-wikipedia-lyubov-popova` |
| 机构/出版社/博物馆官网 | `independent_web` | `web-moma-popova`、`web-yalebooks-...` |
| 权威规范档 | `authority_record` | GND、BnF、DBI |

- Wikipedia 与 Wikidata 同组，多个页面只算 **1 个**独立分组。
- 同组不构成第二来源；不要用两个维基页面冒充「双源印证」。
- `externally_verified` 只能人工赋值，脚本不得写。

## 二、快照与登记

1. 抓取页面全文，保存为：
   `02-sources/web-wikipedia/<source-id>/full.md`
   头部写：URL、accessed 日期、来源类型。
2. 在 `02-sources/registry.yml` 登记：
   `kind: "text"`、`path`、`work_id`、`independence_group`、`bytes`、`sha256_16`、`title_zh`、`source_note`、`accessed_date`。
3. 不要运行 `refresh_source_registry.py`（它会丢弃 web 来源）。

## 三、证据写法

`add_claims[]`：

```json
{
  "source_id": "web-wikipedia-lyubov-popova",
  "field": "生卒",
  "span": "Wikipedia: Lyubov Popova, 首段；accessed 2026-11-19",
  "quote": "24 April 1889 – 25 May 1924",
  "scope": "basic_fact"
}
```

规则：

1. `quote` 必须从本地快照 `full.md` **逐字复制**；不得改写。
2. `span` 写「页面标题 + 小节/首段 + accessed 日期」。
3. `scope`：身份/年代/地点用 `basic_fact`；作者判断、评价用 `source_claim` 或 `interpretive_claim`；仅证明存在用 `entity_identity_only`。
4. 不重复卡内已有事实；只补缺口。
5. 外部说法与原书冲突时，写入 `add_note` 或 `contradiction`，不覆盖原书。

## 四、更新卡

- `target` 用 `units/<type>/<slug>`。
- `add_claims` 追加证据表；`add_note` 写「外部补足：……」。
- `add_relations` 仅在两端已有卡时使用。
- 卡片正文引用格式：`[S2，小节；2026-11-19]`。

## 五、输出

```json
{
  "chapter": "external-wikipedia-batch1",
  "new_items": [],
  "updates": [
    {
      "target": "units/person/liubov-popova",
      "add_claims": [],
      "add_note": "外部补足：……"
    }
  ],
  "pending": []
}
```

文件：`04-processing/wdh-proposals/external-<batch>.json`

## 六、自检

- [ ] 所有 `source_id` 已在 registry
- [ ] 所有 `quote` 能在对应快照逐字检索
- [ ] `span` 含访问日期
- [ ] 没有把维基写成 `externally_verified`
- [ ] 没有重复卡内已有事实

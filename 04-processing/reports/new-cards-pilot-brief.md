# 新增知识元卡试跑作业规范（60 张）

> 目标：三路各补 20 张，验证候选筛选、逐字引文、关系与结构挂接。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用要求

1. 每条 item 至少 **2 条**逐字 claims；只有一句提及、图版说明、材料清单的不建。
2. `quote` 必须是源文 `full.md` 连续原文；`span` 写 `L<行号>`；不要改写、不要拼接、不要用省略号。
3. 建卡前先 `grep -ril "关键词" 03-knowledge/units/` 去重；已存在实体不新建。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须是已存在卡或本批 item。
5. 写完跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`，按 `dropped_claims` 修正。
6. 输出 proposal 结构：

```json
{
  "batch": "<batch-name>",
  "source_ids": ["..."],
  "items": [
    {
      "slug": "example-slug",
      "title_zh": "中文名",
      "name_en": "English name",
      "type": "person",
      "sub_type": "designer",
      "aliases": ["..."],
      "location": "",
      "description_zh": "2–4 句，只写来源支持的内容",
      "description_en": "",
      "body": [{"field": "身份", "value": "..."}],
      "context": "该条在来源中的语境",
      "controversy": "",
      "admission": {"role": "subject", "reason": "..."},
      "claims": [{"source_id": "ch29", "field": "身份", "span": "L123", "quote": "逐字原文", "scope": "basic_fact"}],
      "relations": [{"predicate": "created_by", "target": "person/xxx", "note": "..."}]
    }
  ]
}
```

`scope` 只能是：`entity_identity_only`、`basic_fact`、`bibliographic_fact`、`source_claim`、`interpretive_claim`。

## A1. 37 章：第29–30章 拉丁美洲（10 张）

- 候选文件：
  - `04-processing/catalog/candidates/第29章 拉丁美洲：古巴、墨西哥和巴西.jsonl`
  - `04-processing/catalog/candidates/第30章 拉丁美洲：智利、阿根廷.jsonl`
- 源文：
  - `02-sources/world-design-history/vol2/ch29/full.md`
  - `02-sources/world-design-history/vol2/ch30/full.md`
- 每章 5 张，共 10。
- 候选筛选：只取 `existing == []`；优先 `dotted_name`/`paren_en`/`book_title`/`caption`；`org_suffix` 只在上下文确为机构名时取；跳过“以及苏联成为了部”这类误抽。
- 重点：拉美现代主义、国家宣传机构、设计教育、期刊、工业产品、移民工匠。
- 输出：`04-processing/wdh-proposals/new-cards-wdh-a.json`。

## A2. 37 章：第33–34章 非洲/南亚（10 张）

- 候选文件：
  - `04-processing/catalog/candidates/第33章非洲.jsonl`
  - `04-processing/catalog/candidates/第34章 亚洲：印度、缅甸及其他地区.jsonl`
- 源文：
  - `02-sources/world-design-history/vol2/ch33/full.md`
  - `02-sources/world-design-history/vol2/ch34/full.md`
- 每章 5 张，共 10。
- 重点：殖民工艺机构、铁路/博览会、本土艺术办公室、斯瓦黛西、工艺教育、印刷、电影。
- 输出：`04-processing/wdh-proposals/new-cards-wdh-b.json`。

## B. Vkhutemas：pionery ch05–ch10（20 张）

- 源文（source_id 与路径）：
  - `pionery-sovetskogo-dizaina-1995-khan-magomedov-ch05` … `-ch10`
  - 路径前缀：`02-sources/vkhutemas/pionery-sovetskogo-dizaina-1995-khan-magomedov/pionery-sovetskogo-dizaina-1995-khan-magomedov-ch05/full.md`（ch06–ch10 同理）
- 重点：苏联设计先驱其余部分——人物、机构、出版物、教学法、产品/海报、展览。
- 先看 `02-sources/vkhutemas/INDEX.md` 与既有卡（Popova、Rodchenko、Lissitzky、Vkhutemas、INKhUK 等），避免重复。
- 输出：`04-processing/wdh-proposals/new-cards-vkhutemas-batch1.json`。

## C1. 四本新书：Global + Chinese（10 张）

- 源文：
  - `02-sources/global-design-history-2011/full.md`
  - `02-sources/chinese-arts-crafts-2006/full.md`
- 每本 5 张。
- Global：前五批未建的跨文化器物/贸易/展示对象；避开已建概念。
- Chinese：前五批跳过的较厚条目（徽州木雕、唐三彩、釉里红、泉州木偶等，若找到第二条实质陈述）。
- 输出：`04-processing/wdh-proposals/new-books-batch6-global-chinese.json`。

## C2. 四本新书：Japan + Craft（10 张）

- 源文：
  - `02-sources/designing-modern-japan-2022/full.md`
  - `02-sources/thinking-through-craft-2007/full.md`
- 每本 5 张。
- Japan：前五批未建的机构/事件/品牌；Spiral、Bunkamura、Japan Creative 已建，找其余。
- Craft：前五批未建的艺术家/作品/机构；Scarpa、felt Untitled、Addendum 已建，找其余。
- 输出：`04-processing/wdh-proposals/new-books-batch6-japan-craft.json`。

## 返回

items 数、按 type 计数、最关键 3–5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

# 新书蒸馏作业规范（2026-11-25）

> 适用：`global-design-history-2011`、`chinese-arts-crafts-2006`、`designing-modern-japan-2022`、`thinking-through-craft-2007` 四本。
> 产出：每本一份 proposal JSON，交 `05-scripts/build_from_proposals.py` 统一建卡。

## 一、必读

1. `01-rules/01-taxonomy.md`：15 类。
2. `01-rules/01-sub-types.md`：子类白名单。
3. `01-rules/02-fields.md`、`02-content-fields.md`、`03-content.md`：字段与内容五节。
4. `01-rules/04-relations.md`、`predicates.yml`：受控谓词与 domain/range。
5. `01-rules/admission.md`：准入四问。
6. 样例：`04-processing/vkhutemas-proposals/arvatov-gan.json`。

## 二、选什么

优先建“设计史可连边”的实体：

- `work`：器物、产品、家具、纺织品、陶瓷、平面作品、建筑（建筑另用 building）。
- `procedure`：工艺、制造、印刷、染色、木作、金工、教学法。
- `term`：材料名、器类名、技法名、风格名、分期名。
- `concept`：设计观念、工艺理论、政策理念。
- `institution`：作坊、公司、学校、博物馆、行会、政府部门、展览机构。
- `person`：设计师、工匠、理论家、教育家、企业家、赞助人。
- `place`：产区、城市、工场、展览地。
- `event`：博览会、战争、革命、出版、展览、运动。
- `publication`：期刊、专著、图录、宣言、教科书。

不建：纯帝王将相、纯政治事件、只出现一次且无实质陈述的人名、纯审美形容词。

每本目标 20–30 条；短书 25–35 条。宁少勿滥，但每条要有 2 条以上逐字证据。

## 三、卡片字段

```json
{
  "slug": "jingdezhen-porcelain",
  "title_zh": "景德镇瓷器",
  "name_en": "Jingdezhen porcelain",
  "type": "work",
  "sub_type": "ceramic",
  "aliases": ["景德镇窑"],
  "location": "景德镇",
  "description_zh": "中文描述，2–4 句，只写来源支持的内容。",
  "description_en": "",
  "body": [
    {"field": "产地", "value": "景德镇"},
    {"field": "年代", "value": "明清"}
  ],
  "context": "该条在本来源中的语境：哪一章、作者如何论述。",
  "controversy": "",
  "admission": {"role": "subject", "reason": "来源对其产地、年代、外销有实质陈述"},
  "claims": [
    {"source_id": "<book-slug>", "field": "产地", "span": "L123", "quote": "逐字原文", "scope": "basic_fact"}
  ],
  "relations": [
    {"predicate": "produced_in", "target": "place/jingdezhen", "note": "来源称其产自景德镇"}
  ]
}
```

- `scope` 只能是：`entity_identity_only`、`basic_fact`、`bibliographic_fact`、`source_claim`、`interpretive_claim`。
- `body` 的字段名用中文；值只写来源支持的。
- `description_en` 可留空，脚本会标“未核（蒸馏；待翻译）”。

## 四、逐字引文（硬要求）

1. `quote` 必须是 `full.md` 中**原样出现**的一段文字；脚本会做去空白比对。
2. 不要改写、不要拼接两段、不要加省略号。引文可跨行，但必须是连续原文。
3. `span` 写 `L<行号>`；用 `grep -n` 或带行号阅读定位。
4. 每条 item 至少 2 条 claims；关键实体 3–5 条。
5. 找不到逐字原文的陈述，不写；不要用“转述：”绕过（除非确实只能转述，且 scope 用 `interpretive_claim`）。

## 五、关系（硬要求）

1. 谓词必须在 `predicates.yml` 中，且 domain/range 匹配。
2. target 必须是 `type/slug`，且满足其一：
   - 已存在于 `03-knowledge/units/<type>/<slug>.md`；
   - 或在本 proposal 的 items 中。
3. 不确定的关系不写；脚本会把不匹配的丢进 pending。
4. 不要为连关系造实体。
5. 常用谓词：`created_by`、`creator_of`、`produced_in`、`part_of`、`has_part`、`member_of`、`founder_of`、`influenced_by`、`influenced`、`instantiates`、`uses_material`、`uses_technique`、`depicts`、`published_by`、`authored_by`、`occurred_at`、`participated_in`。

建 relations 前先 `grep` 现有卡：

```bash
ls 03-knowledge/units/<type>/
grep -ril "关键词" 03-knowledge/units/
```

## 六、输出

写一个 JSON 到：

```text
04-processing/wdh-proposals/<book-slug>-batch1.json
```

结构：

```json
{
  "batch": "<book-slug>-batch1",
  "source_ids": ["<book-slug>"],
  "items": [ ... ]
}
```

写完自检：

```bash
python3 -m json.tool <file> > /dev/null
python3 05-scripts/build_from_proposals.py --dry-run <file>
```

`--dry-run` 会报告 `dropped_claims`（引文对不上）与 `pending_relations`（关系不成立），按报告修正后再交。

## 七、边界

- 只写 proposal JSON；不要改 `registry.yml`、不要建卡、不要改现有卡。
- 不要改 `full.md`。
- 英文书用中文写描述；专名保留英文原文。
- 不要把参考书目、图片版权页、致谢当成正文实体。
- OCR 讹字照录；如影响理解，在 `controversy` 注明。

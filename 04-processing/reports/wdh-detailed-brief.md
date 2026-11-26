# 《世界设计史》二次深蒸馏规范（Agent 用）

> 目标：在既有 2,691 张迁移卡之上做**详细蒸馏**——补逐字引文、补遗漏知识元、补关系。
> 只输出提案 JSON；主进程统一校验、建卡、改卡。

## 一、先读

1. `AGENTS.md`
2. `01-rules/00-principles.md`
3. `01-rules/01-taxonomy.md`
4. `01-rules/01-boundary.md`
5. `01-rules/01-sub-types.md`
6. `01-rules/roles.md`
7. `01-rules/admission.md`
8. `01-rules/03-content.md`
9. `01-rules/05-evidence-record.md`
10. `01-rules/05-claim-scope.md`
11. `01-rules/predicates.yml`

## 二、两类产出

### A. `new_items`：旧卡没有覆盖的新知识元

格式与第一批 Vkhutemas 提案相同：

```json
{
  "slug": "henry-ford",
  "title_zh": "亨利·福特",
  "name_en": "Henry Ford",
  "type": "person",
  "sub_type": "industrialist",
  "aliases": ["Ford"],
  "location": "美国",
  "description_zh": "……",
  "description_en": "",
  "body": [{"field": "生卒", "value": "1863–1947"}],
  "context": "……",
  "controversy": "",
  "admission": {"role": "subject", "reason": "……"},
  "claims": [
    {"source_id": "ch17", "field": "生卒", "span": "L88", "quote": "亨利·福特（Henry Ford, 1863—1947）", "scope": "basic_fact"}
  ],
  "relations": [
    {"predicate": "member_of", "target": "institution/ford-motor-company", "note": "……"}
  ]
}
```

### B. `updates`：给既有卡补证据、补关系、补说明

先用 `grep -rl 'doc_id: "chNN"' 03-knowledge/units` 找出本章既有卡。每条 update：

```json
{
  "target": "units/person/henry-ford",
  "add_claims": [
    {"source_id": "ch17", "field": "流水线", "span": "L88–L90", "quote": "……逐字原文……", "scope": "basic_fact"}
  ],
  "add_relations": [
    {"predicate": "created_by", "target": "work/model-t", "note": "……"}
  ],
  "add_note": "ch17 补充：……（来源语境或评价，不是新事实堆砌）"
}
```

硬规则：

1. `add_claims[].quote` 必须在该章 `full.md` 中**逐字**出现；OCR/排版断词也照抄。
2. `add_claims[].field` 尽量用卡内已有字段名（生卒、年代、身份、职务、材料、尺寸、地点等）；没有合适字段时用具体的新字段名。
3. `add_relations` 两端必须已有卡或本批 `new_items`；谓词来自 `predicates.yml`；方向按 domain/range。
4. `add_note` 只写本章带来的语境、条件、异文，不重复卡内已有描述。
5. 既有卡已经充分覆盖的对象不要硬加 update；没有逐字引文就不要写。

## 三、查重

- 先读本章既有卡，再决定 `new_items` 与 `updates`。
- 同一对象已有卡：只写 `updates`，不要再建 `new_items`。
- 对象跨章出现：可以只补本章证据，不重复建卡。
- 名称歧义、无法确认是否同一对象：写入 `pending` 列表，不强行建卡。

## 四、数量

- 每章 `new_items` 15–35 个；`updates` 15–40 条。
- 宁少勿滥；每条 claim 建议 1–4 条。
- 不写「待补」「不详」「None」。

## 五、输出

```json
{
  "chapter": "ch17",
  "source_id": "ch17",
  "new_items": [],
  "updates": [],
  "pending": []
}
```

文件：`04-processing/wdh-proposals/wdh-ch17.json`

## 六、自检

- [ ] JSON 可解析
- [ ] 所有 `type/sub_type` 合法
- [ ] 所有 `quote` 能在该章 full.md 逐字检索到
- [ ] 所有 `target` 是 `units/<type>/<slug>`
- [ ] 没有把既有卡重复写进 `new_items`
- [ ] 没有编造数值、日期、书名

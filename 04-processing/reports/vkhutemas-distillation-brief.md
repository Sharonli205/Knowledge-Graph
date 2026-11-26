# Vkhutemas 蒸馏抽取规范（Agent 用）

> 本轮只做**抽取提案**，不直接写卡。主进程统一合并、去重、建卡、取证。
> 输出目录：`04-processing/vkhutemas-proposals/<batch>.json`

## 一、先读规则

按顺序读：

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

再读一张样卡：`03-knowledge/units/institution/vkhutemas.md` 与其证据表。

## 二、抽取目标

只抽取**来源作出实质陈述**的对象。优先级：

1. VKhutemas／Vkhutein 的创办、改革、院系、课程、教学法、关闭。
2. 与 VKhutemas 直接相关的人物（教师、学生、管理者、理论家）。
3. 教学法、课程、工作室、实验作业、出版物、展览、机构。
4. 与「艺术与生产」「构成主义」「理性主义」「空间课程」直接相关的概念与工序。
5. 来源明确给出的年代、名称变体、机构沿革、数量。

不抽取：仅提及的人名、书目作者、致谢、图片版权、纯图注（除非图注本身给出事实）。

## 三、准入四问

每个对象必须回答：

- Q1 断言问：来源是否有超出名字的具体陈述？
- Q2 端点问：是否是某条正式关系不可替代的端点？
- Q3 区分问：能否与既有卡区分？
- Q4 角色问：角色是否属于 `subject / actor / context / source_document`？

四问不过 → 不输出。角色为 `mention_only / subject_matter / apparatus` → 不输出。

## 四、类型与子类

`type` 只能是 15 类之一；`sub_type` 必须出自 `01-rules/01-sub-types.md`，不得自造。

常见判断：

- 学校、院系、研究所、出版社、杂志社 → `institution`
- 国家、政权 → `political_entity`
- 风格、运动、传统 → `culture`
- 主义、理论、教学原则 → `concept`
- 课程、教学法、工艺流程 → `procedure`
- 已刊书／文章／图录／杂志 → `publication`
- 未刊档案、手稿、会议记录 → `archive`
- 建筑 → `building`；可移动造物／作品 → `work`
- 城市／地点 → `place`
- 一次性事件（展览、创立、关闭、会议） → `event`
- 单个词／专业术语 → `term`
- 单个自然人 → `person`

## 五、既有卡查重

建卡前先查 `03-knowledge/units/` 是否已有同一对象。判断依据：`name_en`、`aliases`、中文名。

- 已有同一对象：**不要重复输出**。把它作为关系 `target` 使用即可；如来源提供了既有卡没有的实质事实，可在 `merge_notes` 里列一条（`target` + `fact` + `source_id` + `span` + `quote`），由主进程决定是否补写。
- 不能确定是否同一对象：输出时在 `admission.reason` 注明「待与既有卡合并」，不要强行造新 slug。

## 六、证据要求

每条 `claims[]`：

- `source_id`：必须精确等于来源 id。
- `span`：可回查定位。优先用 `p.<印刷页>`，其次 `L<行号>`，再次小节标题。例：`p.3 "The Basic division and Space"`。
- `quote`：从 `full.md` **逐字复制**的片段，10–60 字为宜；OCR 来源也照抄 OCR 文本，不改写。
- `scope`：`entity_identity_only / basic_fact / bibliographic_fact / source_claim / interpretive_claim` 之一。
- 不确定的推断不写；来源没有的数值不写。

## 七、关系要求

只提出满足以下条件的关系：

- 两端都已有卡，或都在本批次 `items` 中。
- 谓词必须来自 `01-rules/predicates.yml`。
- `target` 写成 `type/slug`，例：`institution/vkhutemas`、`person/nikolai-ladovsky`。
- `note` 一句话说明证据，不写空话。
- 方向按谓词定义：`person --member_of--> institution`，不要反着写。
- 不确定就省略；**禁止为连关系造卡**。

## 八、输出 JSON 格式

写入 `04-processing/vkhutemas-proposals/<batch>.json`，UTF-8，无 BOM。

```json
{
  "batch": "core-articles",
  "source_ids": ["teaching-space-vkhutemas-2025"],
  "items": [
    {
      "slug": "nikolai-ladovsky",
      "title_zh": "尼古拉·拉多夫斯基",
      "name_en": "Nikolai Ladovsky",
      "type": "person",
      "sub_type": "architect",
      "aliases": ["Н. А. Ладовский"],
      "location": "苏联",
      "description_zh": "……",
      "description_en": "……",
      "body": [
        {"field": "生卒", "value": "1881–1941"},
        {"field": "身份", "value": "建筑师、VKhutemas 教师，理性主义 group 成员"}
      ],
      "context": "本来源在论述空间课程时把他作为主要设计者。",
      "controversy": "",
      "admission": {"role": "subject", "reason": "来源有其生卒、职务与教学主张的实质陈述"},
      "claims": [
        {
          "source_id": "teaching-space-vkhutemas-2025",
          "field": "生卒",
          "span": "p.3",
          "quote": "Nikolai Ladovsky (1881–1941)",
          "scope": "basic_fact"
        }
      ],
      "relations": [
        {"predicate": "member_of", "target": "institution/vkhutemas", "note": "来源称其为 VKhutemas 教师"}
      ]
    }
  ],
  "merge_notes": [
    {"target": "institution/vkhutemas", "fact": "……", "source_id": "…", "span": "…", "quote": "…"}
  ]
}
```

## 九、数量与取舍

- 每批 20–40 个 item；宁少勿滥。
- 一个 item 至少 1 条 `claims`，建议 2–5 条。
- 描述与知识主体只写来源支持的内容；`description_en` 无法确认时留空字符串，由主进程标「未核（待翻译）」。
- 不写「待补」「不详」「None」。

## 十、完成后自检

- [ ] JSON 可解析
- [ ] 所有 `type/sub_type` 合法
- [ ] 所有 `source_id` 在 `02-sources/registry.yml` 中存在
- [ ] 所有 `quote` 能在对应 `full.md` 中逐字检索到
- [ ] 所有 `target` 形如 `type/slug`
- [ ] 没有重复 item

# 01 十五类知识元

> `type` 回答「这条知识是什么」，不回答「它属于哪个领域」。
> 相邻类型只用一个判定问题区分；判定顺序见 `01-boundary.md`。

| # | `type` | 中文 | 回答的问题 | 判定测试 |
|---|---|---|---|---|
| 1 | `person` | 人物 | X 是谁，做了什么？ | 可指认到单个自然人，且来源有实质陈述 |
| 2 | `family` | 家族 | 这个亲缘群体是谁？ | 成员资格由血缘／婚姻／收养决定 |
| 3 | `institution` | 机构 | 这个组织是什么？ | 成员资格由章程／职务／加入程序决定，不行使公共权力 |
| 4 | `political_entity` | 政治主体 | 这个统治实体如何统治？ | 可立法／征税／司法／外交／行政强制 |
| 5 | `civilization` | 文明 | 这个文明综合体是什么？ | 已进入国家阶段的最大社会文化单位 |
| 6 | `culture` | 文化 | 这种文化形态是什么？ | 弥散共享的实践／形态／传统／运动，无固定组织边界 |
| 7 | `place` | 地点 | 这个地理实体在哪？ | 可说「在……之内」 |
| 8 | `building` | 建筑 | 这栋建筑是什么？ | 被建造、不可移动、可进入 |
| 9 | `work` | 作品 | 这件东西是什么？ | 被制作、可移动、可观看／触摸 |
| 10 | `publication` | 出版物 | 这部出版物是什么？ | 经刊行、具书目身份 |
| 11 | `archive` | 档案 | 这份文献是什么？ | 未刊、文献形态 |
| 12 | `term` | 术语 | 这个词是什么意思？ | 可下定义，指向一个具体词 |
| 13 | `concept` | 观念 | 这个观念主张什么？ | 需一个以上术语才能说清的思想整体 |
| 14 | `event` | 事件 | 发生了什么？ | 一次性、有起止时间与参与者 |
| 15 | `procedure` | 工序 | 一般怎么做？ | 可重复、有角色与步骤 |

## 不在 15 类中的对象

- `claim`（断言）属于证据与陈述层，不是知识元。
- `topic` / `theme` / `dimension` / `domain` 属于知识结构，不是知识元。
- `mention`（仅提及）不建卡，记入 `04-processing/pools/mention.md`。
- `source` / `citation` 属于来源与证据层。

## 与旧 8 类的对应

| 旧类 | 新类 |
|---|---|
| person | person |
| institution | institution |
| place/polity | political_entity |
| place/cultural_region | civilization / culture（逐条审） |
| place/city/site | place |
| work/building | building |
| work 其余 | work |
| publication/manuscript | archive |
| publication 其余 | publication |
| term/style、term/movement | culture |
| term/concept、principle、theory | concept |
| term 其余 | term |
| event | event |
| procedure | procedure |
| — | family（新增，本轮 0 条） |

## 硬规则

1. 一个对象只能有一个 `type`；跨类型面向写入内容或关系，不复制卡片。
2. 未列入 `01-sub-types.md` 的子类一律非法。
3. 类型不确定时进入 `04-processing/pools/type-candidates.md`，不强行建卡。
4. 不得为连关系而造知识元。

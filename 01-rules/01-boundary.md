# 01 边界判定树

> 先判知识种类，再判对象种类。①②③④ 优先于 ⑤–⑩。

## 判定顺序

```text
① 一个词可下定义？                       → term
② 多个术语构成的思想整体？                 → concept
③ 可重复、有角色与步骤的操作？             → procedure
④ 一次性、有起止时间的发生？               → event
⑤ 是集体？
     a. 亲缘／婚姻／收养维系？             → family
     b. 章程／职务／加入程序维系？         → institution
     c. 行使公共权力？                     → political_entity
     d. 已进入国家阶段的最大社会文化单位？ → civilization
     e. 弥散共享的文化形态？               → culture
⑥ 地理实体？                             → place
⑦ 不可移动、可进入的建造物？               → building
⑧ 可移动、可观看／触摸的造物？             → work
⑨ 文本？已刊 → publication；未刊 → archive
⑩ 单个自然人？                           → person
```

## 相邻类型的判定问题

| 边界 | 判定问题 | 规则 |
|---|---|---|
| person / family | 是单个人，还是亲缘群体？ | 单个人 → person；成员资格由血缘/婚姻/收养决定 → family |
| family / institution | 成员靠血缘，还是靠章程/职务？ | 血缘/婚姻 → family；章程/职务 → institution |
| institution / political_entity | 是否行使公共权力？ | 可立法/征税/司法/外交/强制 → political_entity；否则 institution |
| political_entity / civilization | 是统治实体，还是最大社会文化单位？ | 政权 → political_entity；跨政权的文明综合体 → civilization |
| civilization / culture | 是否已进入国家阶段的最大单位？ | 是 → civilization；弥散共享、无固定组织边界 → culture |
| culture / term | 是弥散实践/运动，还是可定义词？ | 运动/风格/传统 → culture；可下定义的名词 → term |
| term / concept | 一个词能说清，还是需多个术语构成思想整体？ | 单词定义 → term；思想整体 → concept |
| place / building | 是地理实体，还是建造物？ | 可说「在……之内」→ place；被建造、不可移动、可进入 → building |
| building / work | 是否不可移动？ | 不可移动 → building；可移动 → work |
| work / publication | 是造物，还是刊行文本？ | 可观看/触摸的物件 → work；经刊行、有书目身份 → publication |
| publication / archive | 是否已刊行？ | 已刊 → publication；未刊文献 → archive |
| event / procedure | 是一次性发生，还是可重复操作？ | 有起止时间与参与者 → event；可重复、有步骤 → procedure |

## 角色不是类型

`subject / actor / context / source_document` 是认识论角色，不是 `type`。
同一对象在不同研究中可以有不同角色；角色不改变类型。

## 不确定时

1. 进入 `04-processing/pools/type-candidates.md`。
2. 记录两个候选类型、判定问题、缺什么证据。
3. 不建卡；等证据或规则变化后再判。

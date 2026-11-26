# 谓词候选池

> 来自 2026-11-18 世界设计史精读批次（ch01–ch05）。空缺谓词导致部分真实关系无法建边，按规则不硬造，记此待评估。
> 转正门槛：同类 ≥5 条，或跨 3 个来源。

| # | 需要的谓词 | domain → range | 实例（本次遇到） | 条数 | 跨来源 |
|---|---|---|---:|---:|---:|
| 1 | `term` 之间的层级（上下位／归属） | term → term | 手斧 part_of 阿舍利文化；细石器 part_of 石器技术模式；半坡所属的仰韶文化期段归属 | 6+ | 1 |
| 2 | 遗址／地点归属考古文化 | place → term / culture | 半坡 → 仰韶文化；哈拉帕 → 哈拉帕文化；卡马瑞斯洞穴 → 米诺斯文明 | 5+ | 1 |
| 3 | 政治主体的空间位置 | political_entity → place | 赫梯 → 安纳托利亚；吕底亚 → 安纳托利亚西部；墨洛温 → 法兰克 | 4 | 1 |
| 4 | 政治主体参与事件 | political_entity → event | 赫梯 → 卡迭石之战；周 → 战事 | 3 | 1 |
| 5 | 地点归属文明 | place → civilization | 迦太基 → 腓尼基；哈拉帕 → 印度河流域 | 3 | 1 |
| 6 | 工艺／技术与器类的「产出」双向 | procedure → work（已有 procedure_used_by 仅 work 被用） | 快轮制陶 → 乌鲁克陶碗；范铸法 → 青铜鼎 | 4 | 1 |

## 本次未采用但曾考虑的谓词

- `instantiates`：domain 仅 work/building/event/institution，无法覆盖政治主体、地点对术语／文化的关系，故秦朝→法家、半坡→仰韶 均未建边。
- `located_at`：domain 不含 political_entity，赫梯→安纳托利亚 未建边。

## 处理建议

若后续章节（ch06–ch37）继续出现同类空缺，条数将迅速超过门槛，建议在第 I 卷处理完毕后统一评估；转正需同步 `predicates.yml`、`validate.py` 与测试。

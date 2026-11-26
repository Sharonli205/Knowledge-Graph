# Vkhutemas 知识蒸馏 · 第一批报告

- 日期：2026-11-14
- 批次：`core-articles-a`、`core-cn-2025`、`khan-founding`、`arvatov-gan`、`lodder-inkhuk`
- 产出：127 张知识卡、498 条证据、238 条关系骨架
- 门禁：`validate.py` 0 错误 0 警告；`status.py --check` 通过；`check_pipeline.py --transcription` 通过

## 一、来源

| work_id | 使用范围 |
|---|---|
| `teaching-space-vkhutemas-2025` | 全文 |
| `vkhutemas-russian-laboratory-exhibition-catalog` | 全文 |
| `bookreview-bokov-avant-garde-as-method` | 全文 |
| `zw-06-01-ladovsky-space-course-2025` | 全文 |
| `zw-06-02-krinsky-geometry-space-2025` | 全文 |
| `vkhutemas-1995-khan-magomedov` | ch01：创办、两次改革、院系、预备教育、校长更替、设计学校形成 |
| `iskusstvo-i-proizvodstvo-1922-arvatov` | 7 个分段 |
| `konstruktivizm-1922-gan` | 4 个分段 |
| `lodder-russian-constructivism-1983` | ch02：INKhUK、构图—构成之辩、第一工人小组、生产艺术 |

## 二、卡片类型

| 类型 | 数量 |
|---|---:|
| person | 31 |
| institution | 20 |
| publication | 9 |
| event | 8 |
| concept | 30 |
| term | 9 |
| procedure | 8 |
| culture | 1 |
| work | 5 |
| building | 3 |
| archive | 3 |
| **合计** | **127** |

## 三、覆盖内容

- **教学法**：空间、图形、色彩、体量四门基础课；基础部；心理分析教学法；客观教学法；预科课程体系。
- **机构**：VKhUTEMAS／VKhUTEIN、INKhUK、ASNOVA、OBMAS、第一／第二自由国家艺术工作室、斯特罗加诺夫学校、莫斯科绘画雕塑建筑学校、第一工人小组、IZO 艺术生产分部、艺术工人系、木金加工系。
- **人物**：拉多夫斯基、克林斯基、多库恰耶夫、巴比切夫、塔拉布金、阿尔瓦托夫、甘、丘扎克、库什纳、韦斯宁、金兹堡、梅尔尼科夫、布罗夫、布鲁尼、拉文斯基、科罗廖夫、克卢齐斯、斯坦伯格兄弟等。
- **概念／术语**：空间作为建筑材料、空间感知、认知路径、构造—构图区分、构造学／材料质地／构成、智识-物质生产、生活建设、社会-技术一元论、生产技艺、架上主义、艺术劳动等。
- **文献／事件**：阿尔瓦托夫《艺术与生产》、甘《构成主义》1922、Lodder 所引《生产中的艺术》《物品》、5×5=25 展、构成主义者展、1920 年 VKhUTEMAS 创建、1918 与 1920 两次改革、列宁访问学生公社。

## 四、合并与去重

跨批同义对象按 `04-processing/vkhutemas-proposals/_dedupe-map.json` 合并，共 15 组，例如：

- `russian-rationalists` ← `soviet-rationalism`
- `space-course` ← `space-discipline`、`vkhutemas-space-course`
- `volume-course` ← `volume-discipline`
- `alexei-babichev` ← `aleksandr-babichev`
- `art-production-subdepartment` ← `art-and-production-subsection-of-izo`
- `concept/tektonika` ← `term/tektonika`（并合为概念）

合并后 163 个原始 item → 127 个唯一知识元。

## 五、质量边界

1. 全部为 `source_backed` 或 `partially_verified`，无 `externally_verified`。
2. 498 条 evidence 的 `original_quote` 均由脚本逐字回查源 `full.md`；0 条未命中。
3. 俄文 OCR 引文保留 OCR 原样（含讹字、断词），逐字引用前须核对原 PDF。
4. 关系只做方向规范化与端点检查，**全部为 `pending`**；`relations.json` 仍为空。
5. 英文描述多为来源原文摘要；未翻译的标「未核（蒸馏；待翻译）」。
6. 冲突保留在 `conflicts` / `评价与争议`，未裁决。例：VKhUTEMAS 设立日 1920-11-29 与 1920-12-19；第一工人小组成立日期 1920-12-13 与 1921-03-18。

## 六、下一步

- 第二批见 `04-processing/catalog/vkhutemas-core-queue.md`：Khan ch02/ch03、Pionery 1995、Popova 1990、Novyi Lef 1927、Pioneers 1996、Aynsley 2001。
- 关系审阅：`03-knowledge/evidence/_relation_reviews.jsonl` 中 `rel-vkh-*` 共 238 条，需逐条判 `supported / rejected`。
- 类型复核：`04-processing/migration/review-queue.jsonl` 仍有 306 条旧迁移类型待复核，与本次新卡分开处理。

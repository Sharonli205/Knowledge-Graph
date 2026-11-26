# Vkhutemas 蒸馏队列（核心优先）

> 2026-11-14 建。全部 163 个 source 已入库；本队列只管**语义蒸馏**顺序。
> 状态：`built` = 已建卡；`done` = 已产出候选；`building` = 候选合并中；`queued` = 待蒸馏；`skip` = 不蒸馏（乱码/书末/纯图片）。

## 第一批（本轮）

| 批次 | 来源 | 范围 | 状态 |
|---|---|---|---|
| `core-articles-a` | teaching-space-vkhutemas-2025；vkhutemas-russian-laboratory-exhibition-catalog；bookreview-bokov-avant-garde-as-method | 全文 | built |
| `core-cn-2025` | zw-06-01-ladovsky-space-course-2025；zw-06-02-krinsky-geometry-space-2025 | 全文 | built |
| `khan-founding` | vkhutemas-1995-khan-magomedov-ch01 | 创办、两次改革、院系、预备教育、校长更替、设计学校形成 | built |
| `arvatov-gan` | iskusstvo-i-proizvodstvo-1922-arvatov（7 部分）；konstruktivizm-1922-gan（4 部分） | 全文 | built |
| `lodder-inkhuk` | lodder-russian-constructivism-1983-ch02 | INKhUK、构图—构成之辩、第一工人小组、生产艺术、Tarabukin/Arvatov/LEF | built |

## 第二批（进行中）

| 批次 | 来源 | 范围 | 状态 |
|---|---|---|---|
| `batch2-khan-propaedeutics` | `vkhutemas-1995-khan-magomedov-ch02`；`-ch03` L1–L1120 | 前史、1918 改革、1920–23 预备教育（色彩/图形/体积/心理分析/建筑） | built |
| `batch2-khan-general` | `vkhutemas-1995-khan-magomedov-ch03` L1122–末 | 1923–30 共同课程、自治基础部、色彩/体积/空间 | built |
| `batch2-pionery-early` | `pionery-sovetskogo-dizaina-1995` ch01–ch02 | 设计史分期、三代先驱、环境与宣传装置 | built |
| `batch2-pionery-graphic` | `pionery-sovetskogo-dizaina-1995` ch03–ch04 | 未来主义书籍、海报、版画、印刷系、利西茨基 | built |
| `batch2-popova-teaching` | `popova-1990-sarabyanov` part08–11、13 | 波波娃教学、色彩课程、INKhUK、作品与展览 | built |
| `batch2-popova-late` | `popova-1990-sarabyanov` part16、19、20 | 晚期构成主义、生产艺术、舞台与织物 | built |

## 第三批（待做）

| 优先级 | 来源 | 说明 |
|---|---|---|
| 高 | `pionery-sovetskogo-dizaina-1995` ch05–ch10 | 苏联设计先驱其余部分 |
| 中 | `novyi-lef-1927-no6`（3 部分） | 新左翼艺术阵线刊物；生产艺术论争 |
| 中 | `iskusstvo-i-proizvodstvo-1922-arvatov` 未覆盖章节 | 若第一批只取核心章节 |
| 中 | `konstruktivizm-1922-gan` 未覆盖章节 | 同上 |
| 中 | `zw-01-pioneers-soviet-architecture-1996`（18 部分） | 苏联先锋建筑；建筑系语境 |
| 中 | `zw-03-aynsley-century-graphic-design-2001`（13 部分） | 平面设计通史；VKhutemas 相关章节 |
| 低 | `photographys-orientalism-2007-behdad`（12 部分） | 摄影东方主义；外围语境 |
| 低 | `da-01`–`da-06` | 档案线索、馆藏检索、CCA 照片、Getty 指南；以图为主，只取图注与馆录事实 |
| skip | `lodder-russian-constructivism-1983-back08`–`back21` | 书末资料 |
| skip | `arkhitektura-vkhutemas-1920-1927-ocr` | 乱码 OCR，不得作逐字引文 |
| skip | `zw-02-lodder-russian-constructivism-1983-scan` | 与 `lodder-russian-constructivism-1983` 重复；只作独立扫描本对照，不重复计证据 |

## 批次规则

1. 一批 1–5 个 source，或一个 source 的 1–3 个章节/分段。
2. 每批先查既有卡，再抽 20–45 个 KU。
3. 提案只写 JSON；主进程统一合并、验证引文、建卡、取证、连关系。
4. 每批完成后跑 `validate.py` / `status.py --fix` / `index.py` / `graph.py`。

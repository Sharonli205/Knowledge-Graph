# 覆盖审计总报告（2026-11-13）

> 范围：ch01–ch37，全部 37 章。
> 方式：**高显著度补卡**，每章 5–10 个核心缺口；不是逐段全量重审。

## 一、总量

| 项 | 数量 |
|---|---:|
| 基础迁移卡片 | 2,325 |
| 高显著度新增 | 366 |
| 当前卡片总数 | **2,691** |
| 证据表 | 2,691 |
| 来源 | 37 章 |

## 二、批次

| 批次 | 章节 | 新增 |
|---|---|---:|
| 1 | ch01–ch04 | 58 |
| 2 | ch05–ch07 | 28 |
| 3 | ch08–ch12 | 46 |
| 4 | ch13–ch17 | 43 |
| 5 | ch18–ch22 | 47 |
| 6 | ch23–ch27 | 47 |
| 7 | ch28–ch32 | 49 |
| 8 | ch33–ch37 | 48 |
| **合计** | **ch01–ch37** | **366** |

## 三、15 类分布

| 类型 | 数量 |
|---|---:|
| person | 834 |
| family | 1 |
| institution | 484 |
| political_entity | 81 |
| civilization | 26 |
| culture | 84 |
| place | 89 |
| building | 63 |
| work | 438 |
| publication | 199 |
| archive | 1 |
| term | 77 |
| concept | 96 |
| event | 124 |
| procedure | 94 |

## 四、门禁

| 检查 | 结果 |
|---|---|
| `validate.py` | 2,691 卡，0 error / 0 warning |
| `status.py --check` | 0 差异 |
| `index.py` / `graph.py` / `structure_build.py` | 已重建 |
| `check_pipeline.py` | 机械通过 |
| `check_pipeline --transcription` | 37 个来源路径全部存在 |
| 测试 | 10 / 10 通过 |
| Markdown 链接 | 0 断链（生成表与卡片） |

## 五、边界与未完成

1. **高显著度，不是逐段全覆盖**：每章补的是核心对象，未对每个提及建卡。
2. **306 条类型映射仍待复核**：`04-processing/migration/review-queue.jsonl`。
3. **462 claim / 1,666 relation 仍为 pending**：`relations.json` 暂无正式边。
4. **英文描述未翻译**：新增卡仍标「未核（迁移；待翻译）」。
5. **知识结构仍为空**：Topic/Theme/Dimension/Domain 尚未从 KU 涌现。
6. **旧 `My-Agent` 已移至废纸篓**：迁移账本与报告保留在本目录。

## 六、文件

- 类型账本：`04-processing/migration/type-map.jsonl`
- 复核队列：`04-processing/migration/review-queue.jsonl`
- 每章缺口：`04-processing/migration/coverage/chNN.missing.jsonl`
- 批次摘要：`coverage/batch1.md` … `batch8.md`
- 卡片索引：`03-knowledge/units/index.md`

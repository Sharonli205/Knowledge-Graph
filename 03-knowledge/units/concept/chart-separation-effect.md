---
title: "图表分离效应（Chart Separation Effect）"
name_en: "Chart Separation Effect"
type: "concept"
sub_type: "principle"
sources:
  - citation: "《A Comparison of Radial and Linear Charts for Visualizing Daily Patterns》，L248"
    location: "L248"
    doc_id: "radial-vs-linear-charts-daily-patterns"
created: 2026-12-05
updated:
  - date: 2026-12-05
    note: "测绘/可视化小批建卡（radial-vs-linear-charts-daily-patterns-batch1）"
aliases: ["chart separation", "separate charts", "12-hours vs 24-hours", "图表分离", "分离式图表"]
status: active
conflicts: []
evidence_status: "source_backed"
confidence: "medium"
links: []
---

# 图表分离效应（Chart Separation Effect）

## 描述

把一段 24 小时连续时间序列拆成两个 12 小时图表所带来的解释后果。实验发现，分离对完成时间的影响远小于布局，但会增加定位全局最大值的错误、使读者低估两图之间的数值差，并把注意力引向图表被分开的位置（如正午附近）；因此除非水平空间受限，连续条形图应优先于分离图表。

**English:** 未核（蒸馏；待翻译）

## 知识主体

| 字段 | 值 |
|---|---|
| 定义 | 将连续 24 小时序列拆为两个 12 小时图表的编码选择 |
| 对准确性的影响 | 增加定位最大值的错误，易低估两图间数值差 |
| 注意力效应 | 读者注意力被引向图表分离处，如正午附近 |
| 设计建议 | 优先连续条形图；空间受限时宁可分离线性图也不要改用单个玫瑰图 |

## 来源语境

第 4.3 节设置 2×12 与 1×24 两种编码基数，第 6.2 节集中讨论图表分离的影响，结论给出设计建议。

## 关系

**与publication**
- `has_subject`（入）：[《径向与线性图表可视化每日模式的比较》](../publication/comparison-radial-linear-charts-daily-patterns.md)。论文考察 2×12 小时与 1×24 小时图表分离的影响


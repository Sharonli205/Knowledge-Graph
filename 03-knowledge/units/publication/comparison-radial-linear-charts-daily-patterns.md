---
title: "《径向与线性图表可视化每日模式的比较》（A Comparison of Radial and Linear Charts for Visualizing Daily Patterns）"
name_en: "A Comparison of Radial and Linear Charts for Visualizing Daily Patterns"
type: "publication"
sub_type: "article"
sources:
  - citation: "《A Comparison of Radial and Linear Charts for Visualizing Daily Patterns》，L5"
    location: "L5"
    doc_id: "radial-vs-linear-charts-daily-patterns"
created: 2026-12-05
updated:
  - date: 2026-12-05
    note: "测绘/可视化小批建卡（radial-vs-linear-charts-daily-patterns-batch1）"
aliases: ["A Comparison of Radial and Linear Charts for Visualizing Daily Patterns", "Radial vs. Linear Charts"]
status: active
conflicts: []
evidence_status: "source_backed"
confidence: "medium"
links: []
---

# 《径向与线性图表可视化每日模式的比较》

## 描述

2019 年发表于 IEEE Transactions on Visualization and Computer Graphics 的用户研究论文。作者以 92 名非专家众包被试，比较径向与线性图表在日周期交通事故数据上的表现，系统对比 2×12 小时与 1×24 小时两种编码基数、四项低层任务和一项高层解释任务，结论是 24 小时线性条形图在准确性、效率与主观偏好上整体最佳。

**English:** 未核（蒸馏；待翻译）

## 知识主体

| 字段 | 值 |
|---|---|
| 作者 | Manuela Waldner、Alexandra Diehl、Denis Gračanin、Rainer Splechtna、Claudio Delrieux、Krešimir Matković |
| 发表载体 | IEEE Transactions on Visualization and Computer Graphics |
| 年份 | 2019 |
| 研究设计 | 众包被试内/被试间混合设计，四种图表条件，六项任务 |
| 主要结论 | 24 小时线性条形图整体最准确、最高效且最受偏好 |

## 来源语境

文章摘要与第 4 节说明研究问题、实验设计与主要发现。

## 关系

**与term**
- `has_subject`（出）：[径向图（Radial Chart）](../term/radial-chart.md)。论文以径向图表为主要比较对象之一
- `has_subject`（出）：[玫瑰图（Rose Chart）](../term/rose-chart.md)。论文研究玫瑰图作为径向日周期编码的代表
- `has_subject`（出）：[线性条形图（Linear Bar Chart）](../term/linear-bar-chart.md)。论文以线性条形图作为对照布局

**与concept**
- `has_subject`（出）：[日周期可视化的时钟隐喻](../concept/clock-metaphor-daily-patterns.md)。论文检验时钟隐喻能否帮助理解每日模式
- `has_subject`（出）：[图表分离效应（Chart Separation Effect）](../concept/chart-separation-effect.md)。论文考察 2×12 小时与 1×24 小时图表分离的影响
- `has_subject`（出）：[面向大众的可视化设计](../concept/visualization-for-the-masses.md)。论文面向大众传播提出可视化设计建议

**与procedure**
- `uses_procedure`（出）：[众包图形感知实验](../procedure/crowd-sourced-graphical-perception-experiment.md)。采用 Amazon Mechanical Turk 众包图形感知实验
- `uses_procedure`（出）：[开放编码（Open Coding）](../procedure/open-coding.md)。任务 1 的文本回答由三名编码员用开放编码分析


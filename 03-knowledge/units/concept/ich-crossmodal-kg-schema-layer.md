---
title: "非遗跨模态知识图谱模式层（Cross-modal Knowledge Graph Schema Layer for ICH）"
name_en: "Cross-modal Knowledge Graph Schema Layer for ICH"
type: "concept"
sub_type: "concept"
sources:
  - citation: "《基于图文数据的非遗跨模态知识图谱构建方法研究》，L55"
    location: "L55"
    doc_id: "xia-lixin-ich-crossmodal-knowledge-graph"
created: 2026-12-01
updated:
  - date: 2026-12-01
    note: "寒山/数字人文文献第三波建卡（xia-lixin-ich-crossmodal-knowledge-graph-batch1）"
aliases: ["非遗跨模态知识图谱模式层", "非遗跨模态知识图谱模式"]
status: active
conflicts: []
evidence_status: "source_backed"
confidence: "medium"
links: []
---

# 非遗跨模态知识图谱模式层

## 描述

非遗跨模态知识图谱的顶层模式设计。来源称其从非遗项目的内容与模态两个维度规范实体与关系：内容维度设项目、人物、素材、时间、空间五类实体；模态维度区分文本模态的内容实体、关键词实体与图像模态的整体视觉实体、目标视觉实体。来源认为该模式层使模态类型更多样、实体粒度更具体、图文关系更丰富。

**English:** 未核（蒸馏；待翻译）

## 知识主体

| 字段 | 值 |
|---|---|
| 内容维度实体 | 项目、人物、素材、时间、空间 |
| 模态维度实体 | 内容类实体、关键词实体、整体视觉实体、目标视觉实体 |
| 内容维度属性 | 项目属性、人物属性、素材属性、时空属性 |
| 模态维度属性 | 模态类型、文本及图像特征属性 |
| 作用 | 为「自上而下式」的非遗跨模态知识图谱构建奠定基础 |

## 来源语境

论文第 3.2 节，专门设计非遗跨模态知识图谱的模式层与实体关系参考表。

## 关系

**与concept**
- `part_of`（出）：[非遗跨模态知识图谱](../concept/ich-crossmodal-knowledge-graph.md)。模式层是来源所提非遗跨模态知识图谱构建方法的顶层设计部分


---
title: "楚剧跨模态知识图谱（Chu Opera Cross-modal Knowledge Graph）"
name_en: "Chu Opera Cross-modal Knowledge Graph"
type: "work"
sub_type: "system"
sources:
  - citation: "《基于图文数据的非遗跨模态知识图谱构建方法研究》，L136"
    location: "L136"
    doc_id: "xia-lixin-ich-crossmodal-knowledge-graph"
created: 2026-12-01
updated:
  - date: 2026-12-01
    note: "寒山/数字人文文献第三波建卡（xia-lixin-ich-crossmodal-knowledge-graph-batch1）"
aliases: ["楚剧跨模态知识图谱", "楚剧非遗项目跨模态知识图谱"]
status: active
conflicts: []
evidence_status: "source_backed"
confidence: "medium"
links: []
---

# 楚剧跨模态知识图谱

## 描述

以楚剧非遗项目为对象构建的跨模态知识图谱。来源称其分别抽取文本模态实体与关系、图像模态整体视觉与目标视觉实体，再以文档分析、BLIP 与 CLIP 等图文知识链接方法建立跨模态关系；图谱使用 Neo4j 存储与可视化，共含节点 5712 个、关系 27763 条，文本节点与图片节点共同呈现图文模态资源。

**English:** 未核（蒸馏；待翻译）

## 知识主体

| 字段 | 值 |
|---|---|
| 构建对象 | 楚剧非遗项目 |
| 构建方法 | 图文模态知识抽取 + 多场景图文知识链接 |
| 存储与可视化 | Neo4j 数据库 |
| 规模 | 节点 5712 个，关系 27763 条 |
| 节点类型 | 文本节点、图片节点 |

## 来源语境

论文第 4.2 至 4.3 节，描述楚剧跨模态知识图谱的构建流程、存储与可视化结果。

## 关系

**与procedure**
- `uses_procedure`（出）：[图文知识链接](../procedure/image-text-knowledge-linking.md)。图谱以图文知识链接方法建立文本实体与整体视觉实体的跨模态关系
- `uses_procedure`（出）：[非遗图像知识抽取](../procedure/ich-image-knowledge-extraction.md)。图谱以 YOLOv8n、Apriori 等方法抽取图像模态实体与关系

**与culture**
- `has_subject`（出）：[楚剧](../culture/chu-opera.md)。图谱以楚剧非遗项目为构建对象


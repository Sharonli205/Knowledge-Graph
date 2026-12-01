---
title: "非遗图像知识抽取（ICH Image Knowledge Extraction）"
name_en: "ICH Image Knowledge Extraction"
type: "procedure"
sub_type: "research_method"
sources:
  - citation: "《基于图文数据的非遗跨模态知识图谱构建方法研究》，L78"
    location: "L78"
    doc_id: "xia-lixin-ich-crossmodal-knowledge-graph"
created: 2026-12-01
updated:
  - date: 2026-12-01
    note: "寒山/数字人文文献第三波建卡（xia-lixin-ich-crossmodal-knowledge-graph-batch1）"
aliases: ["非遗图像知识抽取", "图像知识抽取", "非遗图像关系抽取"]
status: active
conflicts: []
evidence_status: "source_backed"
confidence: "medium"
links: []
---

# 非遗图像知识抽取

## 描述

面向非遗图像数字资源的细粒度知识抽取方法。来源称以目标检测识别图片中的子对象，形成整体视觉实体与目标视觉实体的包含关系，并以 Apriori 算法挖掘目标视觉实体间的共现关联；同时抽取 SIFT、LBP 与 RGB 颜色直方图作为图像属性。作者在楚剧数据上训练 YOLOv8n，报告最佳 mAP50 值为 0.769。

**English:** 未核（蒸馏；待翻译）

## 知识主体

| 字段 | 值 |
|---|---|
| 核心任务 | 目标视觉实体抽取、图像关系抽取、图像属性抽取 |
| 目标检测 | YOLOv8n，最佳 mAP50 值 0.769 |
| 关联规则 | Apriori 算法 |
| 图像关系 | 相似、共现、包含、位置、视觉语义 |
| 图像属性 | 尺度不变特征、局部二元模式算子、RGB 颜色直方图 |

## 来源语境

论文第 3.3.2 节与第 4.2 节实验部分，论述非遗图像知识抽取方案及楚剧数据上的模型效果。

## 关系

**与concept**
- `operationalizes`（出）：[非遗跨模态知识图谱](../concept/ich-crossmodal-knowledge-graph.md)。图像知识抽取是来源所提非遗跨模态知识图谱构建的模态抽取环节

**与work**
- `uses_procedure`（入）：[楚剧跨模态知识图谱](../work/chu-opera-crossmodal-knowledge-graph.md)。图谱以 YOLOv8n、Apriori 等方法抽取图像模态实体与关系


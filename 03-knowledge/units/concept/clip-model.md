---
title: "CLIP模型（CLIP (Contrastive Language-Image Pre-training)）"
name_en: "CLIP (Contrastive Language-Image Pre-training)"
type: "concept"
sub_type: "theory"
sources:
  - citation: "《基于图文数据的非遗跨模态知识图谱构建方法研究》，L114"
    location: "L114"
    doc_id: "xia-lixin-ich-crossmodal-knowledge-graph"
created: 2026-12-01
updated:
  - date: 2026-12-01
    note: "寒山/数字人文文献第三波建卡（xia-lixin-ich-crossmodal-knowledge-graph-batch1）"
aliases: ["CLIP", "CLIP模型", "基于对比的语言图像预训练模型"]
status: active
conflicts: []
evidence_status: "source_backed"
confidence: "medium"
links: []
---

# CLIP模型

## 描述

CLIP（Contrastive Language-Image Pre-training，基于对比的语言图像预训练模型）。来源称其为面向「图像-文本」对训练的图文双塔预训练模型，将图文特征映射至同一语义空间，以特征相似度完成跨模态语义对齐与图文匹配。作者在楚剧图谱构建中先用 ResNet50 对图片节点分类，再以 CLIP 生成预定义类标签描述，并建议以自建图文对微调提升准确率。

**English:** 未核（蒸馏；待翻译）

## 知识主体

| 字段 | 值 |
|---|---|
| 全称 | Contrastive Language-Image Pre-training |
| 中文名 | 基于对比的语言图像预训练模型 |
| 模型类型 | 图文双塔预训练模型 |
| 核心机制 | 图文特征映射至同一语义空间并计算相似度 |
| 图谱应用 | ResNet50 分类 + 预定义类标签描述生成 |
| 优化方式 | 自建图文数据对微调 |

## 来源语境

论文第 3.4.4 节，用于无额外信息的非遗图像资源图文匹配与跨模态语义对齐。

## 关系

**与procedure**
- `operationalizes`（入）：[图文知识链接](../procedure/image-text-knowledge-linking.md)。基于 CLIP 模型的路径完成图文匹配与跨模态语义对齐


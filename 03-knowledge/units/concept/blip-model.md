---
title: "BLIP模型（BLIP (Bootstrapping Language-Image Pre-training)）"
name_en: "BLIP (Bootstrapping Language-Image Pre-training)"
type: "concept"
sub_type: "theory"
sources:
  - citation: "《基于图文数据的非遗跨模态知识图谱构建方法研究》，L99"
    location: "L99"
    doc_id: "xia-lixin-ich-crossmodal-knowledge-graph"
created: 2026-12-01
updated:
  - date: 2026-12-01
    note: "寒山/数字人文文献第三波建卡（xia-lixin-ich-crossmodal-knowledge-graph-batch1）"
aliases: ["BLIP", "BLIP模型", "引导语言图像预训练模型"]
status: active
conflicts: []
evidence_status: "source_backed"
confidence: "medium"
links: []
---

# BLIP模型

## 描述

BLIP（Bootstrapping Language-Image Pre-training，引导语言图像预训练模型）。来源称其将孤立非遗图片的图文知识链接转换为视觉语言理解与生成任务，通过图像文本对比学习、图文匹配与语言建模三部分处理图像、文本及图文对。作者评价其成本低、速度快、无需额外知识，但语义理解程度有限、生成文本较为抽象笼统。

**English:** 未核（蒸馏；待翻译）

## 知识主体

| 字段 | 值 |
|---|---|
| 全称 | Bootstrapping Language-Image Pre-training |
| 中文名 | 引导语言图像预训练模型 |
| 三层结构 | 图像文本对比学习、图文匹配、语言建模 |
| 用途 | 为无背景信息的非遗图片生成描述文本 |
| 优点 | 成本低、速度快、无需额外知识 |
| 缺点 | 语义理解程度有限、生成文本较为抽象笼统 |

## 来源语境

论文第 3.4.2 节，用于解决孤立非遗图片的「由图到文」知识链接问题。

## 关系

**与procedure**
- `operationalizes`（入）：[图文知识链接](../procedure/image-text-knowledge-linking.md)。基于 BLIP 模型的路径将孤立图片转换为描述文本，实现「由图到文」链接


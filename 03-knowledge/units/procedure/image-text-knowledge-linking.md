---
title: "图文知识链接（Image-Text Knowledge Linking）"
name_en: "Image-Text Knowledge Linking"
type: "procedure"
sub_type: "research_method"
sources:
  - citation: "《基于图文数据的非遗跨模态知识图谱构建方法研究》，L91"
    location: "L91"
    doc_id: "xia-lixin-ich-crossmodal-knowledge-graph"
created: 2026-12-01
updated:
  - date: 2026-12-01
    note: "寒山/数字人文文献第三波建卡（xia-lixin-ich-crossmodal-knowledge-graph-batch1）"
aliases: ["图文知识链接", "图文跨模态知识链接", "跨模态知识链接"]
status: active
conflicts: []
evidence_status: "source_backed"
confidence: "medium"
links: []
---

# 图文知识链接

## 描述

面向非遗图文数字资源的多场景跨模态知识链接方法。来源按用户检索情境提出四条路径：以外部知识扩展图像实体、以 BLIP 模型为孤立图片生成描述文本、以文档版面分析拆解图文复合资源、以 CLIP 模型完成图文匹配。作者称这些方法可适应不同的跨模态检索场景，并丰富非遗图文跨模态关系。

**English:** 未核（蒸馏；待翻译）

## 知识主体

| 字段 | 值 |
|---|---|
| 目标 | 建立图文跨模态实体关联 |
| 场景一 | 已知非遗概念、检索图像资源：基于外部知识扩展图像实体 |
| 场景二 | 已有图像、检索相关知识：基于 BLIP 模型生成描述文本 |
| 场景三 | 图文复合模态资源：基于文档分析拆解与关联 |
| 场景四 | 无背景知识、探索式检索：基于 CLIP 模型完成图文匹配 |

## 来源语境

论文第 3.4 节，提出多场景驱动下的图文知识链接方法，并分四小节展开。

## 关系

**与concept**
- `operationalizes`（出）：[非遗跨模态知识图谱](../concept/ich-crossmodal-knowledge-graph.md)。图文知识链接是来源所提非遗跨模态知识图谱构建方法的核心环节
- `operationalizes`（出）：[BLIP模型](../concept/blip-model.md)。基于 BLIP 模型的路径将孤立图片转换为描述文本，实现「由图到文」链接
- `operationalizes`（出）：[CLIP模型](../concept/clip-model.md)。基于 CLIP 模型的路径完成图文匹配与跨模态语义对齐

**与work**
- `uses_procedure`（入）：[楚剧跨模态知识图谱](../work/chu-opera-crossmodal-knowledge-graph.md)。图谱以图文知识链接方法建立文本实体与整体视觉实体的跨模态关系


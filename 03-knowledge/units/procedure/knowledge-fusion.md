---
title: "知识融合（Knowledge Fusion）"
name_en: "Knowledge Fusion"
type: "procedure"
sub_type: "research_method"
sources:
  - citation: "《以藏品为核心的知识图谱设计与应用》，L55"
    location: "L55"
    doc_id: "liu-fang-collection-centric-knowledge-graph"
created: 2026-12-01
updated:
  - date: 2026-12-01
    note: "寒山/数字人文文献第三波建卡（liu-fang-collection-centric-knowledge-graph-batch1）"
aliases: ["knowledge fusion", "知识融合技术"]
status: active
conflicts: []
evidence_status: "source_backed"
confidence: "medium"
links: []
---

# 知识融合

## 描述

以藏品为核心的知识图谱构建环节之一，用于把不同来源的数据在同一知识图谱模型下重新整合。其核心问题是藏品名称的歧义与指代：同一实物可能因展览策划修改而与保管系统名称不一致。作者主张以词典、叙词表做相似度计算并辅以专家决策消歧，并以半监督学习、关系触发词和相似度匹配扩充三元组。

**English:** The step that reintegrates heterogeneous source data under one knowledge-graph model, centred on disambiguating collection names and references through dictionaries, thesauri, expert decisions and semi-supervised triple extraction.

## 知识主体

| 字段 | 值 |
|---|---|
| 环节 | 技术架构四环节之一 |
| 核心问题 | 藏品名称歧义、同一实物多名、指代错误 |
| 消歧手段 | 词典与叙词表、相似度计算、专家决策、唯一标识符 |
| 三元组抽取 | 半监督学习、关系触发词、相似度匹配 |
| 示例 | “藏品-保存-机构”抽取出“九年‘卫’鼎-保存-岐山县博物馆” |

## 来源语境

第3.2节“知识融合”以文物定名规则和展览改名现象说明消歧问题，继而说明词典/叙词表与半监督三元组抽取方法。

## 关系

**与institution**
- `procedure_used_by`（出）：[中国国家博物馆](../institution/national-museum-of-china.md)。该馆展览策划中的藏品改名是知识融合的消歧场景

**与concept**
- `operationalized_by`（入）：[以藏品为核心的知识图谱](../concept/collection-centric-knowledge-graph.md)。知识融合把不同来源数据在同一图谱模型下重新整合


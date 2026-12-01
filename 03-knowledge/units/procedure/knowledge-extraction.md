---
title: "知识抽取（Knowledge Extraction）"
name_en: "Knowledge Extraction"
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
aliases: ["knowledge extraction", "知识抽取技术"]
status: active
conflicts: []
evidence_status: "source_backed"
confidence: "medium"
links: []
---

# 知识抽取

## 描述

以藏品为核心的知识图谱构建环节之一，用于收集藏品相关数据。来源按数据结构把待抽取数据分为结构化、半结构化和非结构化三类：结构化数据来自馆内业务系统与第三方数据库，经映射或D2R工具转换并清洗；半结构化数据以研究文献、展览档案、藏品图录为主，需以文物为单元碎片化、标注，再借助封装器和自然语言处理解析。

**English:** The data-collection step of the collection-centric knowledge graph. It distinguishes structured, semi-structured and unstructured data and combines mapping/D2R conversion, manual fragmentation and NLP-based parsing.

## 知识主体

| 字段 | 值 |
|---|---|
| 环节 | 技术架构四环节之一 |
| 数据类型 | 结构化、半结构化、非结构化 |
| 结构化来源 | 藏品管理、影像管理、展览档案、考古发掘、科研项目、人力资源等系统及中国知网 |
| 半结构化对象 | 研究文献、展览档案、藏品图录 |
| 主要方法 | 映射/D2R、批量采集、碎片化与标注、NLP、封装器 |

## 来源语境

第3.1节“知识抽取”依次说明三类数据的来源与处理方式，并以“守望家园”展览中的九年“卫”鼎说明可抽取信息。

## 关系

**与institution**
- `procedure_used_by`（出）：[中国国家博物馆](../institution/national-museum-of-china.md)。论文以该馆各业务系统与第三方数据库为抽取来源

**与concept**
- `operationalized_by`（入）：[以藏品为核心的知识图谱](../concept/collection-centric-knowledge-graph.md)。知识抽取负责收集藏品相关数据，是图谱构建的前置环节


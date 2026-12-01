---
title: "以藏品为核心的知识图谱（Collection-Centric Knowledge Graph）"
name_en: "Collection-Centric Knowledge Graph"
type: "concept"
sub_type: "concept"
sources:
  - citation: "《以藏品为核心的知识图谱设计与应用》，L7"
    location: "L7"
    doc_id: "liu-fang-collection-centric-knowledge-graph"
created: 2026-12-01
updated:
  - date: 2026-12-01
    note: "寒山/数字人文文献第三波建卡（liu-fang-collection-centric-knowledge-graph-batch1）"
aliases: ["藏品知识图谱", "collection-centric knowledge graph", "以藏品为核心的知识图谱模型"]
status: active
conflicts: []
evidence_status: "source_backed"
confidence: "medium"
links: []
---

# 以藏品为核心的知识图谱

## 描述

刘芳、谢靖提出的博物馆知识图谱设计。它以藏品为中心，围绕多媒体、展览、机构、研究人员、项目和文献共7类实体组织藏品相关数字资源，用“实体-关系-实体”三元组表达，目的是把长期分离的藏品信息、多媒体资源、展览方案与研究文献结构化整合，支撑展览、保管、研究等业务。

**English:** A museum knowledge-graph design by Liu Fang and Xie Jing that centres on collections and organises related digital resources through seven entity types: collection, multimedia, exhibition, institution, researcher, project and document.

## 知识主体

| 字段 | 值 |
|---|---|
| 提出者 | 刘芳、谢靖 |
| 核心实体 | 藏品 |
| 实体类型 | 藏品、多媒体、展览、机构、研究人员、项目、文献（7类） |
| 基本结构 | “实体-关系-实体”三元组及属性值对 |
| 建模标准 | CIDOC CRM |

## 来源语境

第1节“知识图谱建模”说明以藏品为核心的理由、7类实体及其属性，并提出以业务需要为出发点控制模型规模。

## 关系

**与procedure**
- `operationalized_by`（出）：[知识抽取](../procedure/knowledge-extraction.md)。知识抽取负责收集藏品相关数据，是图谱构建的前置环节
- `operationalized_by`（出）：[知识融合](../procedure/knowledge-fusion.md)。知识融合把不同来源数据在同一图谱模型下重新整合

**与institution**
- `exemplified_by`（出）：[中国国家博物馆](../institution/national-museum-of-china.md)。论文以国家博物馆数据资源为案例设计该图谱


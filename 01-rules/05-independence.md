# 05 独立性分组

| 分组 | 成员 |
|---|---|
| `wikimedia` | Wikipedia、Wikidata（互相派生，不算独立） |
| `book_<doc_id>` | 某本原书（同书不同章节同组） |
| `authority_record` | 权威规范档（GND、DBI、BnF） |
| `scholarly_independent` | 独立学术著作 |
| `archive_original` | 档案原件 |
| `independent_web` | 独立非学术网页 |
| `self_published` | 自出版/机构自述 |

## 规则

1. 同组不算独立第二来源。
2. 分组不同也不自动证明独立；须 `independence_reviewed: true` + 具体依据。
3. 转引来源不算独立来源；须追溯原始出处。
4. `source_count` 从实际去重来源派生，不手填。
5. 同一来源被分入多个组 → 校验失败，必须统一。

## 审阅记录

```json
{
  "source_id": "...",
  "independence_group": "book_world-design-history-ch17",
  "independence_reviewed": true,
  "basis": "同一著作不同章节，共用 work_id"
}
```

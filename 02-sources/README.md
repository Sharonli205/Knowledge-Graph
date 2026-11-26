# 02-sources 来源层

> 来源只追加，不改写、不删除。

| 文件 | 作用 |
|---|---|
| `registry.yml` | 来源登记：路径、work_id、独立性组、字节数、SHA16 |
| `source-index.md` | 可读来源表 |
| `world-design-history/` | 已导入的《世界设计史》37 章解析结果 |
| `vkhutemas/` | 已导入的 Vkhutemas 解析成果：24 部文献、163 个 source-id |
| `web-wikipedia/` | 外部补足：维基百科全文快照（`wikimedia` 组，9 个来源） |
| `web-official/` | 外部补足：机构/出版社官网快照（`independent_web` 组） |
| `_inbox/` | 新文献投递区 |
| `<书名或来源>/` | 原文目录：PDF + full.md + 提取 JSON + images |

## 规则

1. 同一著作不同章节共用 `work_id` 与 `independence_group`。
2. `source_id` / `doc_id` 全库唯一。
3. 原始 PDF 只读；转写检查不通过不得进入提炼。
4. 独立性分组见 `01-rules/05-independence.md`。

# 新文献投递区

> 完整规则见 [`../../01-rules/09-source-intake.md`](../../01-rules/09-source-intake.md)。

把解析好的文献放进：

```text
02-sources/_inbox/<source-id>/
├── full.md                 # 必需：MinerU 解析后的全文
├── origin.pdf              # 建议保留：原始 PDF
├── content_list_v2.json    # 建议保留：MinerU 结构化结果
├── layout.json             # 可选
└── images/                 # 可选：图片
```

`<source-id>` 用稳定、小写、短横线命名，例如：

```text
02-sources/_inbox/world-design-history-ch38/
02-sources/_inbox/design-history-reader-2024/
```

## 放好之后

告诉我：

```text
摄入 02-sources/_inbox/<source-id>
```

我会做：

1. 检查 `full.md` 覆盖与图片引用；
2. 把来源登记到 `02-sources/registry.yml`；
3. 通读全文，按 15 类判定对象；
4. 过准入四问，建卡到 `03-knowledge/units/<type>/`；
5. 为每张卡生成 9 列证据表；
6. 跑 `validate.py` / `status.py` / `index.py` / `graph.py`；
7. 把未决项放进 `04-processing/pools/`。

## 登记字段

```yaml
sources:
  <source-id>:
    kind: text
    path: 02-sources/<source-id>/full.md
    original_path: 02-sources/<source-id>/origin.pdf
    work_id: <work-id>
    independence_group: book_<work-id>
```

同一本书的不同章节/文件共用一个 `work_id` 和 `independence_group`。

## 边界

- `02-sources/` 只追加，不改写、不删除原文。
- 不把网页摘要当原文；`original_quote` 必须逐字或标「转述」。
- 不确定的对象进 `04-processing/pools/pending.md`，不强行建卡。

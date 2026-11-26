# 世界设计史来源

从 `~/Desktop/世界设计史/世界设计史解析完的文件/` 主目录导入。

## 结构

```text
world-design-history/
├── INDEX.md
├── vol1/
│   ├── ch01 … ch19/
│   └── front-matter/   目录、序、总论、附记、译后记
└── vol2/
    └── ch20 … ch37/
```

每章目录包含：

- `full.md`：后处理版正文（正式阅读底本）
- `full_mineru_raw.md`：MinerU 原始输出
- `*_content_list.json` / `*_content_list_v2.json`
- `*_model.json`
- 部分章含 `*_origin.pdf`（ch24、ch25、ch28、ch31、ch32、ch37）

## 边界

- `_对照_pipeline/` 未导入；只作校对参考。
- 主目录没有 PDF/images 的章节，`registry.yml` 的 `original_path` 为 `—`。
- 同一本书共用 `work_id: world-design-history` 与 `independence_group: book_world-design-history`。
- `02-sources/` 只追加，不改写、不删除原文。

## 登记

完整字段见 `02-sources/registry.yml`；可读表见 `02-sources/source-index.md`。

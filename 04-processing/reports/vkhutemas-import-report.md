# Vkhutemas 解析成果导入报告

- 日期：2026-11-14
- 来源：`/Users/sharon/Desktop/Vkhutemas_解析成果/`
- 导入脚本：`05-scripts/import_vkhutemas.py`
- 目标：`02-sources/vkhutemas/<work_id>/<source_id>/`

## 规模

| 项 | 数量 |
|---|---:|
| 文献（work） | 24 |
| source-id | 163 |
| 复制目录 | 163 |
| 复制体积（不含 images） | 约 218 MB |
| tiny 索引 | `02-sources/vkhutemas/INDEX.md` |

## 登记

- 163 条全部追加进 `02-sources/registry.yml`，source-id 全库唯一。
- 每条含 `work_id`、`independence_group`、`bytes`、`sha256_16`、`chapter`、`source_note`。
- 路径校验：`python 05-scripts/check_pipeline.py --transcription` → `missing_sources: 0`。

## 已知质量边界

1. **俄文 OCR**：西里尔语言包 + 强制 OCR；逐字引用前核对原 PDF。
2. **解析分段**：`-partNN` 多为 MinerU 约 20 页解析块，不是章节边界。
3. **书末资料**：Lodder 1983 的 `back08`–`back21` 为非正文，蒸馏跳过。
4. **超大文件**：Khan-Magomedov 1995 ch01/ch03、Pionery 1995 ch01、Pioneers 1996 ch01 标了「超大文件」，需二次拆分。
5. **乱码 OCR**：`arkhitektura-vkhutemas-1920-1927-ocr` 不得作逐字引文。
6. **图片未导入**：`images/` 留在原解析目录；当前不做图像语义。
7. **重复扫描本**：`zw-02-lodder-russian-constructivism-1983-scan` 与 `lodder-russian-constructivism-1983` 是同一著作的扫描节本，`independence_group` 不同但内容重叠，蒸馏时按同一著作处理、不重复计独立证据。

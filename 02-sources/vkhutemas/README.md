# Vkhutemas 解析成果来源

从 `/Users/sharon/Desktop/Vkhutemas_解析成果/` 导入（2026-11-14）。

## 结构

```text
vkhutemas/
├── INDEX.md                       # 163 个 source 的可读索引
├── <work_id>/<source_id>/         # 一本书或一篇文献一个 work 目录
│   ├── full.md                    # 必需：阅读底本
│   ├── source.txt                 # 原始文件、页码范围、语言/OCR 参数
│   ├── content_list_v2.json       # 可选：MinerU 结构化结果
│   └── layout.json                # 可选：版面数据
```

## 边界

- 只复制 `full.md`、`source.txt` 与 JSON；`images/` 未复制，仍留在原解析目录。
- 无 PDF；`registry.yml` 的 `original_path` 为 `—`。
- 同一著作各章/各分段共用 `work_id` 与 `independence_group`。
- 拆分方式为「解析分段」的 `-partNN` **不是真实章节边界**，登记 `chapter` 前需人工核对。
- `lodder-russian-constructivism-1983-back08`–`back21` 为书末资料（非正文），蒸馏时应跳过或标 `backmatter`。
- `arkhitektura-vkhutemas-1920-1927-ocr` 为既有逐页乱码 OCR，不得作逐字引文。
- 俄文来源经西里尔语言包 + OCR；老印刷体、花体、竖排图注仍可能错认，逐字引用前须核对原 PDF。

## 登记与索引

- 机器源：`02-sources/registry.yml`
- 可读索引：`02-sources/vkhutemas/INDEX.md`
- 抽取规范：`04-processing/reports/vkhutemas-distillation-brief.md`

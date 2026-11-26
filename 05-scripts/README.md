# 05-scripts 脚本

> 脚本只做机械工作：校验、派生、索引、图谱、结构、门禁。
> 不判类型、不判关系方向、不判知识结构、不自动补写引文。

| 脚本 | 作用 |
|---|---|
| `migrate_types.py` | 旧 8 类 → 新 15 类映射账本 |
| `migrate_legacy.py` | 旧 JSONL → 卡片 + 9 列证据 + 审阅骨架 |
| `migrate_sources.py` | 旧来源索引 → `02-sources/registry.yml`（历史迁移） |
| `import_sources.py` | 把解析结果复制进 `02-sources/world-design-history/` |
| `refresh_source_registry.py` | 刷新内部路径、PDF 信息与 `source-index.md` |
| `coverage_index.py` | 现有卡片按章索引，供覆盖审计 |
| `validate.py` | 卡片、元数据、类型/子类、证据 9 列、谓词校验 |
| `status.py` | 证据 → 状态派生；默认只报告，`--fix` 回写 |
| `index.py` | `units/_index.json` + `units/index.md` |
| `graph.py` | 已放行关系 → `relations.json` / `graph.json` / `graph.html` |
| `structure_build.py` | `structure/_index.json` |
| `check_pipeline.py` | 统一只读门禁；支持 `--semantic` / `--transcription` |
| `tests/` | 6 个测试文件，10 个用例 |

## 常用命令

```bash
python 05-scripts/validate.py
python 05-scripts/status.py --check
python 05-scripts/index.py
python 05-scripts/graph.py
python 05-scripts/structure_build.py
python -m unittest discover -s 05-scripts/tests -q
python 05-scripts/check_pipeline.py
```

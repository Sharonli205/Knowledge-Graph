# 覆盖审计批次 3（ch08–ch12）

| 章 | 新增卡片 | 备注 |
|---|---:|---|
| ch08 | 10 | 含家族卡“迪多家族” |
| ch09 | 9 | 1 张与既有卡重名跳过 |
| ch10 | 8 | 2 张与既有卡重名跳过 |
| ch11 | 10 | 高显著度 |
| ch12 | 9 | 高显著度 |
| **合计** | **46** | 全库 2,457 张 |

## 门禁

- `validate.py`：2,457 卡，0 error / 0 warning
- `status.py --check`：0 差异
- `index.py` / `graph.py` / `structure_build.py`：已重建
- `check_pipeline.py`：机械通过

## 备注

- `family` 类型首次出现：迪多家族。
- `publication/newspaper` 非法，已改为 `publication/periodical`（《新闻》）。

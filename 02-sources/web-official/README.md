# 外部补足：机构/出版社官网快照

2026-11-19 起抓取。用于补足机构沿革、成立宗旨、出版物书目等。

## 结构

```text
web-official/
└── web-official-<slug>/
    ├── full.md       # 页面全文（含 URL / accessed 头）
    └── source.txt    # URL、访问日期、题名
```

## 登记

- `independence_group: independent_web`
- `accessed_date: 2026-11-19`
- `source_note` 写入 URL、抓取日期、来源性质
- **不要运行 `refresh_source_registry.py`**。

## 当前来源

| source_id | 页面 | 卡 |
|---|---|---|
| `web-official-deutscher-werkbund` | Deutscher Werkbund: Geschichte | `institution/deutscher-werkbund` |
| `web-official-general-motors` | GM Heritage: An Iconic Legacy | `institution/general-motors` |

## 边界

1. 官网属于机构自述；不是独立学术来源，也不与 Wikimedia 自动构成「双源印证」。
2. 外部引文照抄快照；不反译。
3. `externally_verified` 仍只能人工赋值。

# 外部补足：Wikipedia 全文快照

2026-11-19 抓取。用于补足书籍蒸馏中缺失的身份、年代、地点、职务与书目事实。

## 结构

```text
web-wikipedia/
└── web-wikipedia-<slug>/
    ├── full.md       # 页面全文（ego-browser 抓取，含 URL / accessed 头）
    └── source.txt    # URL、访问日期、题名
```

## 来源登记

- `independence_group: wikimedia`
- `accessed_date: 2026-11-19`
- `source_note` 写入 URL 与「wikimedia 组，不是独立学术来源」
- **不要运行 `refresh_source_registry.py`**，它会丢弃网页来源。

## 边界

1. Wikipedia 与 Wikidata 同组，多个页面只算 1 个独立分组。
2. 外部引文按需摘引；本地快照逐字校验，不反译。
3. `externally_verified` 只能人工赋值；脚本不写。
4. 外部说法与原书冲突时并列保留，不覆盖原书。

## 当前来源（33）

- 第一批 9：Ford、Muthesius、Behrens、Popova、Ladovsky、Rodchenko、Deutscher Werkbund、AEG、Vkhutemas。
- 第二批 12：GM、Cadillac、NCR、AIGA、Kettering、Hollerith、Olivetti、Bugatti、Meyerhold、Lissitzky、Tarabukin、Chuzhak。
- 第三批 12：Van Nelle、Bell Labs、Opel、Telefunken、Junkers、Piet Kramer、Bart van der Leck、Jan Wils、Kiesler、Taeuber-Arp、B-17、Hawker Hurricane。

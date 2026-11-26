# 《世界设计史》二次深蒸馏队列

> 2026-11-19 建。37 章 `full.md` 已与 `/Users/研究生/设计书籍/世界设计史/世界设计史解析完的文件` 哈希核对一致；本轮在既有迁移卡上补逐字引文、遗漏知识元与关系。
> 状态：`built` = 已建卡/补证；`building` = 候选合并中；`queued` = 待做。

## 已完成

| 章 | 内容 | 新知识元 | 既有卡补证 | 状态 |
|---|---|---:|---:|---|
| ch17 | 欧美现代设计 | 33 | 40 卡 / 113 条 | built |
| ch24a | 荷兰、比利时、瑞士 | 25 | 30 卡 | built |
| ch25 | 中欧和东欧 | 35 | 40 卡 / 149 条 | built |
| ch28 | 美国 | 35 | 34 卡 / 78 条 | built |
| ch37 | 二战时期 | 30 | 28 卡 / 64 条 | built |

## 第二批（剩余）

| 章 | 主题 | 字符 | 现有卡 | 字符/卡 | 状态 |
|---|---|---:|---:|---:|---|
| ch24b | 西班牙、希腊 | — | — | — | **blocked**：API 内容风控（内战段），待人工读 L571–652 / L685–748 |
| ch32 | 近东及中东 | 248182 | 101 | 2457 | built（33 新卡） |
| ch27a | 意大利（跳过法西斯主义/宣传小节） | — | — | — | built（22 新卡） |
| ch27b | 苏联、葡萄牙 | — | — | — | built（约 17 新卡） |
| ch06 | 欧洲文艺复兴与奥斯曼帝国 | 131870 | 64 | 2060 | built（35 新卡） |

## 第三批（其余）

ch01–ch05、ch07–ch16、ch18–ch23、ch26、ch29–ch31、ch33–ch36。每章一批，按 4–6 章并行。

## 外部补足

| 批次 | 内容 | 状态 |
|---|---|---|
| `external-wikipedia-batch1` | Henry Ford、Muthesius、Behrens、Popova、Ladovsky、Rodchenko、Deutscher Werkbund、AEG、Vkhutemas | built（9 卡 / 45 条） |
| `external-official-werkbund` | Deutscher Werkbund 官网历史页 | built（1 卡 / 2 条） |
| `external-official-gm` | GM Heritage 官方史料页 | built（1 卡 / 3 条） |
| `external-wikipedia-batch2` | General Motors、Cadillac、NCR、AIGA、Kettering、Hollerith、Olivetti、Bugatti、Meyerhold、Lissitzky、Tarabukin、Chuzhak | built（12 卡 / 60 条） |
| `external-wikipedia-batch3` | Van Nelle、Bell Labs、Opel、Telefunken、Junkers、Piet Kramer、Bart van der Leck、Jan Wils、Kiesler、Taeuber-Arp、B-17、Hurricane | built（12 卡 / 60 条） |

规则：`04-processing/reports/external-supplement-brief.md`；Wikipedia 快照在 `02-sources/web-wikipedia/`，分组 `wikimedia`；机构/企业官网在 `02-sources/web-official/`，分组 `independent_web`。不冒充独立学术来源。

## 批次规则

1. 每章 15–35 个 `new_items`、15–40 条 `updates`。
2. `quote` 必须逐字；旧卡「转述」不删除，只追加逐字证据。
3. 新卡/改卡由 `build_from_proposals.py` + `apply_enrichments.py` 统一执行。
4. 每批后跑 `validate.py` / `status.py --fix` / `index.py` / `graph.py` / `check_pipeline.py`。

# 《世界设计史》二次深蒸馏 · 第二批报告

- 日期：2026-11-19
- 章节：ch24a（荷兰/比利时/瑞士）、ch25（中欧和东欧）、ch28（美国）、ch37（二战时期）
- 产出：**125 张新卡**、约 **1,100 条**逐字证据与补注
- 门禁：`validate.py` 0 错误 0 警告；`status.py --check` 通过；`check_pipeline.py` 通过

## 一、分章

| 章 | 主题 | 新卡 | 补证卡 | 状态 |
|---|---|---:|---:|---|
| ch24a | 荷兰、比利时、瑞士 | 25 | 30 | built |
| ch24b | 西班牙、希腊 | — | — | **blocked**：API 内容风控（西班牙内战段） |
| ch25 | 中欧和东欧 | 35 | 40 | built |
| ch28 | 美国 | 35 | 34 | built |
| ch37 | 二战时期 | 30 | 28 | built |

## 二、覆盖重点

- **ch24a**：阿姆斯特丹学派、风格派、荷兰功能主义、De Opbouw、Van Nelle 工厂、飞利浦/福克、荷兰平面与字体（TFA、Werkman、Sandberg）、比利时 7 艺术与凡·德·威尔德、瑞士新版面与 ABC。
- **ch25**：布拉格应用艺术学院、Družstevní práce、Preissig、Teige《最小住宅》、Škoda；波兰扎科帕内风格、Praesens、a.r. 团体；奥地利 Haus & Garten；匈牙利 Mühely；南斯拉夫 Penkala；罗马尼亚 Contimporanul；Baltars。
- **ch28**：美国工业设计职业化、流线型、汽车与家电、家具、广告与零售、Loewy/Teague/Dreyfuss 等、机构与产品。
- **ch37**：军事设计、伪装与非常规装备、宣传、配给与替代材料、战时建筑/避难所、NDRC/OSS/贝尔实验室、V1/V2、B-17、虎王等。

## 三、质量边界

1. 所有新证据的 `quote` 逐字回查章节 `full.md`；0 条未命中。
2. 旧迁移卡的「转述」证据保留，新证据追加在表末。
3. 俄文/OCR 只出现在 Vkhutemas 批次；本章为中文译本，引文照抄。
4. 新卡 `evidence_status` 多为 `source_backed/medium`；与既有卡多源合并的为 `partially_verified`。
5. `externally_verified` 仍为 0。

## 四、阻塞与待办

- **ch24b（西班牙/希腊）**：两次分段尝试均触发 API 400 Content Risk，未产出。建议人工跳过「西班牙内战」段，只读 L571–L652 与 L685–L748。
- ch24a 的 7 条 pending、ch25 的 13 条 pending、ch37 的 7 条 pending 已保留在各自提案 JSON 的 `pending` 字段。
- 下一批建议：ch06、ch13、ch27、ch32、ch24b（人工）。

## 五、文件

- 提案：`04-processing/wdh-proposals/wdh-ch24a.json`、`wdh-ch25.json`、`wdh-ch28.json`、`wdh-ch37.json`
- 队列：`04-processing/catalog/wdh-detailed-queue.md`
- 规范：`04-processing/reports/wdh-detailed-brief.md`

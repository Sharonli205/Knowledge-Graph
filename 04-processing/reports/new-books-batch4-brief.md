# 新书第四批蒸馏作业规范（2026-11-26）

> 适用：四本新书 batch3 报告里仍未覆盖的段落。前三批共 309 卡，本批只补缺口。
> 产出：每本一份 proposal JSON，交 `05-scripts/build_from_proposals.py` 统一建卡。

## 必读

1. `04-processing/reports/new-books-distillation-brief.md`
2. `04-processing/reports/new-books-batch3-brief.md`
3. `01-rules/01-taxonomy.md`、`01-sub-types.md`、`02-fields.md`、`02-content-fields.md`、`03-content.md`、`04-relations.md`、`predicates.yml`、`admission.md`
4. 样例：`04-processing/vkhutemas-proposals/arvatov-gan.json`

## 硬性要求

1. **先 grep 去重**：`grep -ril "关键词" 03-knowledge/units/`；已存在实体不新建。
2. **只补 batch1–3 未覆盖段落**，不重复已建对象。
3. **逐字引文**：`quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；每条 2–5 条 claims。
4. **relations**：只用 `predicates.yml` 谓词，target 必须是已存在卡或本批 item。
5. 只写 proposal JSON；不改 registry、不建卡、不改现有卡。
6. 写完跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`，按 `dropped_claims` 修正。

## 输出

`04-processing/wdh-proposals/<book-slug>-batch4.json`

## 各书本批重点

### global-design-history-2011
- ch8：L1359–1361 Theodor Möller 与普鲁士工艺学校改革、「cheap and bad」；L1395《Das Grössere Deutschland》（1914）；L1397 穆特修斯/瑙曼 1914 两场演讲；L1463 波尔齐希 1919「Werkbund Tasks」与 1933 Kampfbund 合并；L1465 战后去帝国化史学。
- ch9：L1487 Havell 与 Madras/Calcutta 艺术学校；L1493 Madras School of Art 1898 铝器方案与制革厂；L1495–1497 TISCO 子公司；L1513《Modern Review》与 500+ 报刊统计；L1517–1519 Kali 海报与 Ravi Varma；L1527–1529 Fred Taylor 与铁路旅游海报；L1533 Baburao Painter《Kalyan Khajina》1924 海报；L1599 Navyug 与 Tilak；L1601–1607 Brijbasi 德累斯顿溴化银明信片；L1585–1595 Pinney 回应中的 Birdwood、Lockwood Kipling、Blake、Paisley。

### chinese-arts-crafts-2006
- 唐三彩（L573）、釉里红、泉州提线木偶、北京西派皮影、明代宣德炉。
- 累丝（仅方法清单）、纸玩具、三星堆金面罩/金杖、元代银槎、明牙雕人像、十二生肖牙雕、广州产区。
- 只建来源有实质陈述的对象；只有图版一句或过薄的不要硬建。

### designing-modern-japan-2022
- 第一章：岩仓使节团、兰学、精瓷会社（Seiji Gaisha）、辻（Tsuji）作坊。
- 第二章：1918 家政展览会、Morimoto Kōkichi/Bunka Seikatsu Kenkyūkai、Kogure Joichi。
- 第三章：「7.7」禁奢运动、Tsubame 金属产区、1946 iari 出口图录、Bunka Shuppansha、Toyoguchi Katsuhei。
- 第四章：战后 Sankōshi/IAI 改组、G-Mark/Good Design Selection、51-C/NDK 住宅、Yamamoto Matsuyo、1960 WoDeCo、Graphic 55。
- 第五章：íxí:z/D'Urban、an an、Kuramata Shirō/三宅一生、Sazaby、Ina Seitō、Gallery MA、Spiral、Bunkamura、Japan Creative、Kashiwagi Hiroshi、Awazu Kiyoshi、《Dezain no hakken》、性别专题。
- 尾声：d&department/Nagaoka Kenmei、Tsubame 产业—设计师配对计划。

### thinking-through-craft-2007
- 第一章：Brancusi 细节、Susanna Heron、Art Smith、Bakker Real Series。
- 第二章：Woffenden 个人、Robert Morris、Eva Hesse、Richard Serra 及 Box With the Sound of Its Own Making、felt Untitled、Catching Lead、Casting、Addendum。
- 第三章：Social Frontier/George Counts/Harold Rugg、The Language of Post-Modern Architecture、Thematic House、Carlo Scarpa、Tadao Ando、Josef Albers。
- 第四章：Allen Eaton《Handicrafts of the Southern Highlands》、Doris Ullman 摄影、Studio Potter。
- 第五章：Lucy Lippard、Womanspace、Faith Ringgold。
- 结论：American Craft Council/British Crafts Council、Turner Prize、work/practice/site 概念。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations、仍未覆盖段落。

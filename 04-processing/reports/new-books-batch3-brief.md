# 新书第三批蒸馏作业规范（2026-11-26）

> 适用：四本新书 batch2 报告里仍未覆盖的段落。第一批 109 卡、第二批 110 卡，本批只补缺口。
> 产出：每本一份 proposal JSON，交 `05-scripts/build_from_proposals.py` 统一建卡。

## 必读

1. `04-processing/reports/new-books-distillation-brief.md`：格式、引文、关系规则。
2. `04-processing/reports/new-books-batch2-brief.md`：去重与补缺原则。
3. `01-rules/01-taxonomy.md`、`01-sub-types.md`、`02-fields.md`、`02-content-fields.md`、`03-content.md`、`04-relations.md`、`predicates.yml`、`admission.md`。
4. 样例：`04-processing/vkhutemas-proposals/arvatov-gan.json`。

## 硬性要求

1. **先 grep 去重**：`grep -ril "关键词" 03-knowledge/units/`；已存在实体不新建。
2. **只补 batch1/batch2 未覆盖的段落**，不重复已建对象。
3. **逐字引文**：`quote` 必须是 `full.md` 连续原文；`span` 写 `L<行号>`；每条 2–5 条 claims。
4. **relations**：只用 `predicates.yml` 谓词，target 必须是已存在卡或本批 item。
5. 只写 proposal JSON；不改 registry、不建卡、不改现有卡。
6. 写完跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`，按 `dropped_claims` 修正。

## 输出

`04-processing/wdh-proposals/<book-slug>-batch3.json`

## 各书本批重点

### global-design-history-2011
- ch8 细节：L1367–1371 的 1914 论战史学、L1383 领事网络动员、L1391 Naumann《Die Hilfe》、L1393 柏林—巴格达铁路、L1395 Jäckh 其余出版物、L1399《Berliner Tageblatt》、L1463 Warenbuch 与东德 Amt der industriellen Formgestaltung。
- ch9 细节：L1489《The Indian Craftsman》、L1493 Salem Weaving Factory 与 chrome tanning、L1499–1507 汽车工厂委员会与 Mirza Ismail、L1511 字体设计、L1515《Illustrated Weekly of India》、L1521 Bata/Dunlop/Kodak 等外资、L1533 电影宣传、L1535 印度 Art Deco、L1597 Swadeshi Records（H. Bose）、L1599 Kesari/Navyug 与 Tilak。

### chinese-arts-crafts-2006
- 金银器细类（金珠、累丝、错金银等）、牙雕具体器物、包装中的密封食品罐、玩具其余类别（布玩具、纸玩具、节令玩具）、北京/南京/杭州/颜神镇等产区。
- 纳石失（gold-weaving 已有薄卡，补具体）、云锦纹样与组织、御窑厂（只有泛称则如实写“未点名”）。
- 只建来源有实质陈述的对象；无据的不要硬建。

### designing-modern-japan-2022
- 第一章 L157–265 近世制作：萨摩烧、Kōransha、Hyōchien、Eishinsha、柴田是真、铃木长吉、岩仓使节团、兰学。
- 第二章 L594–807 商业美术与生活改善：七人社/《Afiches》、滨田增治、meisen、生活改善同盟会、1918/1919 两展。
- 第三章 L960–1202 总体战与占领期：价格管制、禁奢、monpe、hyōjunfuku、Kon Wajirō/雪害调查所、Tsubame/Maruni 军需转产、占领期设计。
- 第四章 L1203–1624 战后增长：出口政策、产业与教育、电气化生活、东京 1964。
- 第五章 L1647–1990：学运/JAAC 解散、Haryū/Awazu 批判、性别、íxí:z、文化服装学院、an an、Kuramata/三宅、Maruni/Sazaby、Ina Seitō、JAGDA、Gallery MA、Spiral、Bunkamura、Japan Creative、Kashiwagi；尾声 21_21、Cool Japan、d&department、Tsubame、3.11。

### thinking-through-craft-2007
- 第一章/第二章细节：Brancusi、现代首饰、Pattern and Decoration、Bakker/Peteran；De Staebler、Ken Price、Yagi、1966–72 物化、Chihuly/Woffenden。
- 第三章 L506–523 进步主义教育（Felix Adler、Dewey、Smith-Hughes Act、Counts、Rugg/Social Frontier）；Jencks 的 double coding/The Language of Post-Modern Architecture/Thematic House；HfG Ulm、Maldonado、Critical Regionalism、Semper/Scarpa/Ando。
- 第四章 L700–755 阿巴拉契亚（Biltmore Estate Industries、Southern Highland Handicrafts Guild、craft demonstration、Eaton/Ullman 摄影）；韩国/民艺（Kizaemon 茶碗、柳宗悦文本、滨田、里奇 standard ware/art pieces；Studio Potter）。
- 第五章 L918–1011：Greenham Common、Janis Jefferies、Rozsika Parker《The Subversive Stitch》、Faith Ringgold、Lucy Lippard、Womanspace、Menstruation Bathroom；Kelley/Emin 具体作品（Craft Morphology Flow Chart、Everyone I Have Ever Slept With）。
- 结论 L1012–1041：work/practice/site、American Craft Museum→Museum of Arts and Design、American Craft Council/British Crafts Council、Turner Prize、Victor Burgin poststudio。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations、仍未覆盖段落。

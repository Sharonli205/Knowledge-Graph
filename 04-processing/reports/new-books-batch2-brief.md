# 新书第二批蒸馏作业规范（2026-11-25）

> 适用：四本新书的**未覆盖章节**。第一批已建 109 卡，本批只补缺口，不重复。
> 产出：每本一份 proposal JSON，交 `05-scripts/build_from_proposals.py` 统一建卡。

## 一、必读

1. `04-processing/reports/new-books-distillation-brief.md`（格式、引文、关系规则全按它）
2. `01-rules/01-taxonomy.md`、`01-sub-types.md`、`02-fields.md`、`02-content-fields.md`、`03-content.md`、`04-relations.md`、`predicates.yml`、`admission.md`
3. 样例：`04-processing/vkhutemas-proposals/arvatov-gan.json`

## 二、硬性要求

1. **先去重**：建 item 前 `grep -ril "关键词" 03-knowledge/units/`；已存在的实体不新建，只可在 relations 里引用。第一批已建的卡见 `03-knowledge/units/index.md`。
2. **只补未覆盖**：本批目标是第一批报告里列出的缺口；不要重复第一批已覆盖的对象。
3. **逐字引文**：`quote` 必须是 `full.md` 中连续原文；用 `grep -n` 定位，`span` 写 `L<行号>`。每条 2–5 条 claims。
4. **relations**：只用 `predicates.yml` 谓词，target 必须是已存在卡或本批 item；不确定就不写。
5. **只写 proposal JSON**：不改 registry、不建卡、不改现有卡、不改 `full.md`。
6. 写完必须跑：
   - `python3 -m json.tool <file> > /dev/null`
   - `python3 05-scripts/build_from_proposals.py --dry-run <file>`
   按 `dropped_claims` 修正引文；`pending_relations` 若因 target 不存在，删掉该关系或改用已存在 target。

## 三、输出

`04-processing/wdh-proposals/<book-slug>-batch2.json`

```json
{
  "batch": "<book-slug>-batch2",
  "source_ids": ["<book-slug>"],
  "items": [ ... ]
}
```

## 四、各书本批重点

### global-design-history-2011
- ch8《The globalization of the Deutscher Werkbund》（约 L1353 起）：Werkbund 的海外展览、政府动员、Weltpolitik、设计改革与工业政策。
- ch9《Where in the world is design? The case of India, 1900–1945》（grep `Where in the world` / `India`）：swadeshi、khadi、印度手工艺与工业设计、殖民展览、Tata、Visva-Bharati 等。
- 只建第一批未建的具体机构、人物、事件、出版物、概念；不要重复 `deutscher-werkbund`、`weltpolitik` 等已有卡。

### chinese-arts-crafts-2006
- 未覆盖工艺门类：玻璃器（L996 起）、包装（L1520 起）、玩具（L1287 起）、牙雕（L1105 起）、金银器细类（L960 起）、印染（夹缬等，L795 起）、年画木版印制（L1236 起）、丝织（唐锦/宋锦/纳石失/云锦，L831 起）、五大名窑与御窑厂/果园厂、苏州/扬州/福州/德化等产区。
- 优先 `procedure`（工序）与 `term`（器类/材料/技法）；具体器物可建 `work`。
- 不要重复第一批已建的 `cloisonne-enamel`、`underglaze-decoration`、`bodiless-lacquer`、`tenon-and-mortise`、`jade-grinding`、`simuwu-dafangding` 等。

### designing-modern-japan-2022
- 第三章殖民设计教育（L826 起）：台湾/朝鲜的工艺训练机构、殖民现代性、Greater East Asia Co-Prosperity Sphere 的设计动员。
- 第五章 1991 年后重组与尾声（L1991 起）：数字设计、Fukasawa/Hara Kenya/MUJI、DC 品牌、Seibu/Saison。
- 第一章早期明治制度（如桐生织物会社、东京美术学校、National Industrial Expositions）；第二章百货公司设计部（三越图案部）与女性设计教育。
- 不要重复第一批已建的 `seihin-gakari`、`design-policy`、`guddo-dezain`、`osaka-expo-70`、`kenmochi-isamu` 等。

### thinking-through-craft-2007
- 第四章 Pastoral（L651 起）：Cotswolds/Ashbee、Appalachia、Korea/mingei、Leider/Carpenter、Andre/Smithson、Richard Slee。
- 第五章女性主义（L918 起）：Womanhouse、The Dinner Party、Judy Chicago、Miriam Schapiro、Faith Wilding、Mike Kelley、Tracey Emin。
- 第三章 Albers/Black Mountain 教学、Jencks/Frampton 建筑论（L524–650）。
- 第六章结论（L1020 起）：Shedboatshed/Simon Starling、Grayson Perry、Turner Prize。
- 不要重复第一批已建的 `craft-as-process`、`supplement`、`skill`、`materiality-of-craft`、`pastoral`、`amateurism`、`abject-craft`、`workmanship-of-risk` 等。

## 五、返回

简短报告：items 数、按 type 计数、最关键的 5 条、dry-run 的 dropped_claims / pending_relations、仍未覆盖的段落。

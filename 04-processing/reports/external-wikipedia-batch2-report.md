# 外部补足 · Wikipedia 第二批报告

- 日期：2026-11-19
- 来源：12 份 Wikipedia 全文快照（其中 2 份俄文）＋ 1 份 GM Heritage 官方史料页
- 产出：12 张卡补 **60 条**维基证据；GM 另补 **3 条**官网证据
- 门禁：`validate.py` 0 错误 0 警告；`status.py --check` 通过

## 一、卡片与来源

| 卡 | source_id | 补了什么 |
|---|---|---|
| `institution/general-motors` | `web-wikipedia-general-motors` ＋ `web-official-general-motors` | 1908-09-16 成立、Durant/Chevrolet、Flint Road Cart 前身 |
| `institution/cadillac` | `web-wikipedia-cadillac` | 1902 成立、创始人、通用收购 |
| `institution/ncr` | `web-wikipedia-ncr` | 1884 成立、收银机、计算机制造 |
| `institution/aiga` | `web-wikipedia-aiga` | 1914 成立、专业组织沿革 |
| `person/charles-kettering` | `web-wikipedia-charles-kettering` | 生卒、Delco、GM 研究主管、电启动机 |
| `person/herman-hollerith` | `web-wikipedia-herman-hollerith` | 生卒、打孔卡制表机、IBM 前身 |
| `person/camillo-olivetti` | `web-wikipedia-camillo-olivetti` | 生卒、Olivetti 创立 |
| `person/ettore-bugatti` | `web-wikipedia-ettore-bugatti` | 生卒、Bugatti 品牌与车型 |
| `person/vsevolod-meyerhold` | `web-wikipedia-vsevolod-meyerhold` | 生卒、剧院、与波波娃合作 |
| `person/el-lissitzky` | `web-wikipedia-el-lissitzky` | 生卒、Vitebsk/UNOVIS、Proun、出版 |
| `person/nikolai-tarabukin` | `web-wikipedia-nikolai-tarabukin`（ru） | 生卒、INKhUK 学术秘书、GAKhN、VKhUTEMAS 授课 |
| `person/nikolai-chuzhak` | `web-wikipedia-nikolai-chuzhak`（ru） | 生卒、LEF、文学与生产艺术 |

## 二、累计外部补足

| 批次 | 卡 | 证据 |
|---|---:|---:|
| Wikipedia batch1 | 9 | 45 |
| 官网 Werkbund | 1 | 2 |
| Wikipedia batch2 | 12 | 60 |
| 官网 GM Heritage | 1 | 3 |
| **合计（去重卡）** | **21** | **110** |

## 三、边界

1. Wikipedia 与 Wikidata 同属 `wikimedia`；同一页面多次引用只算 1 个独立分组。
2. 机构/企业官网是自述，属 `independent_web`；不冒充独立学术来源。
3. `externally_verified` 仍为 0；外部证据只使部分卡机械派生为 `partially_verified`。
4. 俄文维基引文照抄俄文，不反译；逐字引用前可回快照核对。
5. 冲突写进 `add_note`，不覆盖原书；例如 GM 官方成立日与书内叙述的差异。

## 四、文件

- 提案：`04-processing/wdh-proposals/external-wikipedia-batch2.json`、`external-official-gm.json`
- 快照：`02-sources/web-wikipedia/`、`02-sources/web-official/`
- 规范：`04-processing/reports/external-supplement-brief.md`

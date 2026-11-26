# 09 文献投递与格式规范

> 本文件回答：**什么文献能投、放哪里、要什么格式、我会怎么处理、目前做不到什么。**
> 适用范围：`知识蒸馏系统/02-sources/` 下的新来源。

---

## 一、一句话规则

> **有 `full.md`、一章一个文件、UTF-8、能定位到段落，就可以做知识蒸馏。**  
> **只有 PDF、扫描件、乱码 OCR、整本书一个文件，需要先处理。**

---

## 二、投递位置

每份文献放一个独立文件夹：

```text
知识蒸馏系统/02-sources/_inbox/<source-id>/
├── full.md                 # 必需：解析后的正文
├── origin.pdf              # 可选：原始 PDF，仅作溯源
├── content_list_v2.json    # 可选：MinerU 结构化结果
├── layout.json             # 可选：版面数据
└── images/                 # 可选：插图
```

`<source-id>` 使用小写、短横线、稳定命名：

```text
world-design-history-ch38
design-history-reader-2024
article-2024-smith-bauhaus
```

---

## 三、必需与可选文件

| 文件 | 是否必需 | 作用 |
|---|---|---|
| `full.md` | **必需** | 正式阅读底本；Agent 逐段阅读、建卡、取证 |
| `origin.pdf` | 可选 | 溯源与人工核对；系统不直接解析 |
| `content_list_v2.json` | 可选 | 覆盖检查、版面核对 |
| `layout.json` | 可选 | 版面与阅读顺序核对 |
| `images/` | 可选 | 图注、图版核对；当前不做图像语义分类 |

没有 PDF 和图片也能做，只要 `full.md` 质量足够。

---

## 四、`full.md` 格式要求

| 要求 | 说明 |
|---|---|
| 编码 | UTF-8，建议无 BOM |
| 结构 | 一章或一篇一个文件，不要把整本书塞进一个 `full.md` |
| 标题 | 保留 `#` / `##` 层级，便于定位章节 |
| 段落 | 保留自然段落，不要压成一行 |
| 定位 | 最好保留行号或可回查的段落定位 |
| 语言 | 中文、英文均可；其他语言可读，但译名和分类质量会下降 |
| 引文 | 原文必须逐字；无法逐字时标「转述」，不得把摘要加引号当原文 |

---

## 五、来源登记

我会把新来源登记进 `02-sources/registry.yml`：

```yaml
sources:
  world-design-history-ch38:
    kind: text
    path: 02-sources/world-design-history/vol2/ch38/full.md
    original_path: —
    work_id: world-design-history
    independence_group: book_world-design-history
    title_zh: 第38章 …
    volume: II
    chapter: 38
    source_note: 仅 Markdown + JSON；无 PDF/images
```

规则：

- 同一本书不同章节共用一个 `work_id` 和 `independence_group`。
- `source-id` / `doc_id` 全库唯一。
- 没有 PDF 时 `original_path: —`。
- 现代网页来源的 `independence_group` 用 `independent_web` 或 `wikimedia`，不能冒充独立学术来源。

---

## 六、我会怎么处理

你把文件放好后，对我说：

```text
摄入 02-sources/_inbox/<source-id>
```

我按以下流程执行：

```text
1. 检查 full.md 覆盖、标题层级、图片引用
2. 登记 registry.yml
3. 逐段阅读：消歧 → 角色 → 类型 → 准入四问
4. 建卡：03-knowledge/units/<type>/<slug>.md
5. 取证：03-knowledge/evidence/<type>/<slug>.md（9 列）
6. 生成关系与审阅骨架
7. 跑 validate / status / index / graph / structure
8. 未决项进 04-processing/pools/
```

---

## 七、当前能做到什么

| 能 | 不能 |
|---|---|
| 读解析好的中文/英文 Markdown | 直接解析 PDF / 扫描件 |
| 按 15 类建卡 | 自动 OCR 图片文字 |
| 生成 9 列证据表 | 保证每句都有逐字引文 |
| 生成关系与审阅骨架 | 自动判定关系成立 |
| 校验类型、子类型、证据列 | 替代人工做最终语义裁决 |
| 按章增量处理 | 一键后台全自动跑完整本书 |

---

## 八、需要先预处理的情况

1. **只有 PDF/扫描件**：先用 MinerU 或其他工具转成 `full.md`。
2. **Word / EPUB / HTML**：先转 Markdown；保留标题层级。
3. **整本书一个文件**：按章拆分，一章一个 `source-id`。
4. **OCR 乱码/阅读顺序错乱**：先修复或标 `reopened_source_drift`，不能假装读全。
5. **图片为主的文献**：需要 OCR 与图像理解；当前只能依据图注和正文。
6. **非设计史领域**：15 类 taxonomy 是按设计史调的；换领域要先改 `01-rules/01-taxonomy.md` 与 `01-sub-types.md`。

---

## 九、质量边界

- 证据默认 `source_backed`，不是 `externally_verified`。
- 单一来源不自动提升 `confidence`。
- 原书来源必须逐字引文；无法逐字时标「转述」。
- 英文描述默认标「未核（迁移；待翻译）」，不冒充人工翻译。
- 不确定对象进 `04-processing/pools/pending.md`，不强行建卡。
- 机械校验通过 ≠ 知识正确。

---

## 十、验收清单

投递前自查：

- [ ] 有 `full.md`
- [ ] UTF-8，无 BOM
- [ ] 一章/一篇一个文件
- [ ] 标题层级可用
- [ ] 段落未被压成一行
- [ ] 有可回查的定位（行号/段落/小节）
- [ ] `source-id` 唯一、小写、短横线
- [ ] 同一本书共用 `work_id`
- [ ] 没有把参考书目、图片版权信息当正文

---

## 十一、最小示例

```text
02-sources/_inbox/world-design-history-ch38/
├── full.md
├── origin.pdf
└── content_list_v2.json
```

登记后：

```yaml
sources:
  world-design-history-ch38:
    kind: text
    path: 02-sources/world-design-history/vol2/ch38/full.md
    original_path: 02-sources/world-design-history/vol2/ch38/origin.pdf
    work_id: world-design-history
    independence_group: book_world-design-history
    title_zh: 第38章 …
    volume: II
    chapter: 38
```

然后：

```text
摄入 02-sources/_inbox/world-design-history-ch38
```

---

## 十二、版本

- 当前版本：v0.1.0（2026-11-14）
- 依据：KDS 手册来源层、`02-sources/README.md`、现有 2,691 张卡的实际迁移经验

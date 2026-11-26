# KDS Agent 总纲

> 本文件是 Agent 的入口。规则正文在 `01-rules/`；机械执行在 `05-scripts/`。
> 一条铁律：**Agent 做语义，脚本做机械。脚本不判类型、不判关系方向、不判知识结构。**

---

## 一、权威顺序

1. `01-rules/00-principles.md`
2. `01-rules/01-taxonomy.md`、`01-boundary.md`、`01-sub-types.md`
3. `01-rules/roles.md`、`admission.md`
4. `01-rules/02-fields.md`、`02-content-fields.md`、`03-content.md`
5. `01-rules/04-relations.md`、`predicates.yml`
6. `01-rules/05-*.md`
7. `01-rules/06-*.md`、`07-pipeline.md`、`08-quality.md`
8. 本文件与 `README.md`

## 二、五个语义任务

| 任务 | 触发 | 产出 |
|---|---|---|
| 阅读提炼 | 新来源 | 卡片、分类账、证据 |
| 补足 | 有缺口 | 补写内容 + 证据 |
| 验证 | 要核对/有冲突 | 判读结论、状态降级/升级 |
| 发现 | 攒够 20 KU | Topic/Theme/Dimension/Domain |
| 呈现 | 按需 | 查询、图谱、报告 |

## 三、建卡前四问

1. 断言问：来源是否作出了超出名字的陈述？
2. 端点问：是否是正式关系不可替代的端点？
3. 区分问：与既有知识元是否可明确区分？
4. 角色问：角色是否可建卡？

结果只有 `admit / pending / reject`；`pending` 不建卡。

## 四、写卡

- 元数据 14 项，类型专有信息写内容。
- 内容五节：描述、知识主体、来源语境、评价与争议、关系。
- 每个值带证据定位；无支撑的字段不出现。
- 关系只在卡末「## 关系」区，谓词受控，双向都写。

## 五、脚本

```bash
python 05-scripts/validate.py
python 05-scripts/status.py            # 只报告
python 05-scripts/status.py --fix      # 授权后回写
python 05-scripts/index.py
python 05-scripts/graph.py
python 05-scripts/structure_build.py
python -m unittest discover -s 05-scripts/tests -q
python 05-scripts/check_pipeline.py
```

## 六、禁止

1. 为连关系而造知识元。
2. 把 `pending` 当 `admit`。
3. 手填 `evidence_status` / `confidence`。
4. 删除冲突或陈述让门禁变绿。
5. 把摘要加引号当原文。
6. 用脚本裁决语义。
7. 把机械通过当知识正确。

## 七、当前迁移边界

- 2026-11-12 的旧数据是**结构迁移**，不是语义重审。
- 旧摘要为中文，英文描述标「未核（待翻译）」。
- 旧数据无逐字引文，证据表的 `original_quote` 为「转述」。
- 1,916 claim / 2,291 relation 全部为 `pending`；`relations.json` 当前为空。
- 306 条类型映射待复核；复核前不宣称 15 类语义已完成。

## 八、2026-11-14/19 Vkhutemas 批次

- 来源：`02-sources/vkhutemas/`，163 个 source-id 全量入库。
- 第一批 127 张卡 / 498 条证据 / 238 条关系；第二批 209 张卡 / 570 条证据 / 267 条关系。
- 全部 `pending`，未放行；跨批同义对象按 `04-processing/vkhutemas-proposals/_dedupe-map.json` 合并。
- 俄文 OCR 来源的引文为 OCR 原样，逐字引用前须核对原 PDF。
- 其余来源见 `04-processing/catalog/vkhutemas-core-queue.md`。

## 九、2026-11-19 《世界设计史》深蒸馏与外部补足

- 深蒸馏：在旧迁移卡上补逐字引文与遗漏知识元；ch17、ch24a、ch25、ch28、ch37 已完成，ch24 西班牙/希腊段待人工。
- 外部补足：Wikipedia 快照为 `wikimedia` 组，机构官网为 `independent_web` 组；`accessed_date` 必填。
- 外部证据可机械派生 `partially_verified`，但 `externally_verified` 仍只能人工赋值。
- 规范：`04-processing/reports/wdh-detailed-brief.md`、`external-supplement-brief.md`。

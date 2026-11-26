# 新增卡第二波：Vkhutemas 60 张

> 3 个 agent，每个 20 张。沿用 `new-cards-pilot-brief.md` 的 schema 与准入规则。
> 只写 proposal JSON；不建卡、不改 registry、不改现有卡。

## 通用规则

1. 每张卡 ≥2 条逐字 claims；单句提及、图版说明、材料清单不建。
2. `quote` 必须是源文 `full.md` 连续原文；`span` 写 `L<行号>`。
3. 建卡前 `grep -ril "关键词" 03-knowledge/units/` 去重；已存在实体不新建。
4. 类型/子类用 `01-rules/01-taxonomy.md`、`01-sub-types.md`；relations 只用 `predicates.yml`，target 必须已存在或本批 item。
5. proposal 结构与 `new-cards-pilot-brief.md` 相同；跑 `python3 -m json.tool` 与 `build_from_proposals.py --dry-run`。

## V1：pionery ch05–ch10（20 张）

- 源文前缀：`02-sources/vkhutemas/pionery-sovetskogo-dizaina-1995-khan-magomedov/pionery-sovetskogo-dizaina-1995-khan-magomedov-ch05/full.md`（ch06–ch10 同理）。
- source_id：`pionery-sovetskogo-dizaina-1995-khan-magomedov-ch05` … `-ch10`。
- **排除试跑已建的 20 张**：先读 `04-processing/wdh-proposals/new-cards-vkhutemas-batch1.json`，列出其 slug，不得重复。
- 重点：苏联设计先驱其余部分——人物、机构、出版物、教学法、产品/海报、展览。
- 输出：`04-processing/wdh-proposals/new-cards-vkhutemas-w2-v1.json`。

## V2：lodder ch01、ch03–ch07（20 张）

- 源文前缀：`02-sources/vkhutemas/lodder-russian-constructivism-1983/lodder-russian-constructivism-1983-chNN/full.md`。
- source_id：`lodder-russian-constructivism-1983-ch01`、`-ch03`…`-ch07`。
- 重点：构成主义形式语言、从工作室到街头、VKhUTEMAS 专章、物与微观环境、照相蒙太奇、有机构成、西方维度。
- 先看 `02-sources/vkhutemas/INDEX.md` 与既有 lodder 卡（ch02 已蒸）。
- 输出：`04-processing/wdh-proposals/new-cards-vkhutemas-w2-v2.json`。

## V3：popova 剩余 parts + novyi-lef（20 张）

- popova source_id：`popova-1990-sarabyanov-part01`…`-part07`、`-part09`、`-part12`、`-part14`、`-part15`、`-part17`、`-part18`。
- novyi-lef source_id：`novyi-lef-1927-no6-part01`…`-part03`。
- 路径前缀：`02-sources/vkhutemas/popova-1990-sarabyanov/.../full.md`、`02-sources/vkhutemas/novyi-lef-1927-no6/.../full.md`。
- 重点：波波娃早期、教学、舞台/织物；LEF 的生产艺术论争。
- 先看既有 popova 卡（part08/10/11/13/16/19/20 已蒸），避免重复。
- 输出：`04-processing/wdh-proposals/new-cards-vkhutemas-w2-v3.json`。

## 返回

items 数、按 type 计数、最关键 5 条、dry-run 的 dropped_claims / pending_relations / skipped_existing、跳过清单及原因。

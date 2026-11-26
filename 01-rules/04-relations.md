# 04 关系与谓词

> 关系不进内容，只在卡末「## 关系」区与关系层。
> 谓词以 `predicates.yml` 为唯一机器事实源；未列入的谓词不得使用。

## 关系区写法

```markdown
## 关系

**与人物**
- 创作者：`《圣马太蒙召》`（示例路径 `../work/calling-of-saint-matthew.md`）。1599–1600。[S1，p.22]

**与机构**
- 成员：`罗马圣路加学院`（示例路径 `../institution/accademia-di-san-luca.md`）。1593。[S1，p.30]
```

规则：

1. 每条一行，谓词受控，链接指向对方卡。
2. 双向都写；机器去重后只存一条边。
3. 关系必须有证据；证据不足保持 `pending`，不因带引注自动转正。
4. 不建 `related_to` / `associated_with` 等泛关联。
5. `domain/range` 不符的关系不建；先改谓词或改对象类型。

## 关系门禁

正式边必须经 `03-knowledge/evidence/_relation_reviews.jsonl` 显式判读放行：

```json
{
  "rel_id": "...",
  "verdict": "supported",
  "reviewed": true,
  "method": "LLM_semantic_reading",
  "reason": "原文明确描述成员关系",
  "fingerprint": "..."
}
```

- `supported` + `reviewed: true` 才能进入 `relations.json`。
- 断言指纹匹配；正文或来源变化后旧判读失效。
- 证据不足保持 `pending`，不因关系“看起来对”而放行。

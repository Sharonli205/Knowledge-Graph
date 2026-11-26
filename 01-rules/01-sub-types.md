# 01 受控子类

> 未列出的 `sub_type` 一律非法。子类决定内容字段模板；新增子类先入候选池，攒够同类再转正。

## 人物 `person`

```text
designer | architect | craftsman | artist | engineer | theorist | educator |
patron | official | entrepreneur | archaeologist | curator | conservator |
publisher | inventor | missionary | writer | filmmaker | photographer |
clergy | religious_leader | scholar | political_leader | theatre_director | other
```

## 家族 `family`

```text
kinship | lineage | dynasty | other
```

## 机构 `institution`

```text
school | university | academy | company | firm | workshop | studio |
association | society | guild | museum | gallery | archive | library |
government_agency | ministry | publisher | newspaper | journal_publisher |
exhibition_organizer | research_institute | foundation | political_party |
international_organization | religious_community | social_service |
design_team | performance_venue | media_unit | research_group | other
```

## 政治主体 `political_entity`

```text
empire | kingdom | city_state | republic | federation | colony |
protectorate | theocracy | other
```

## 文明 `civilization`

```text
ancient | classical | medieval | modern | other
```

## 文化 `culture`

```text
style | movement | tradition | religion | other
```

## 地点 `place`

```text
city | site | region | modern_anchor | other
```

## 建筑 `building`

```text
religious | civic | domestic | industrial | commercial |
educational | exhibition | transport | other
```

## 作品 `work`

```text
interior | furniture | product | graphic | poster | textile | ceramic |
metalwork | glass | jewelry | vehicle | artifact | exhibition_design |
typography | book_design | weapon | machine | sculpture | painting |
monument | calligraphy | system | shelter | other
```

## 出版物 `publication`

```text
monograph | book | journal | periodical | article | manifesto | catalog |
textbook | design_manual | pamphlet | religious_text | reference_work |
series | album | other
```

## 档案 `archive`

```text
manuscript | document | record | other
```

## 术语 `term`

```text
classification | period | object_type | role | material_term | technique_term |
script | typeface | calligraphic_style | typographic_term | other
```

## 观念 `concept`

```text
concept | principle | theory | ideology | other
```

## 事件 `event`

```text
exhibition | world_fair | war | revolution | founding | closure |
conference | competition | publication_event | political_event |
military_event | economic_event | natural_disaster | scientific_project |
social_movement | cultural_event | technological_event | other
```

## 工序 `procedure`

```text
craft_technique | manufacturing_process | design_method | construction_method |
teaching_method | printing_process | finishing_process | mechanical_process |
military_technique | propaganda_technique | retail_method | research_method |
photographic_process | food_process | logistics_process | script_reform | other
```

## 变更规则

1. 新子类先入 `04-processing/pools/sub-type-candidates.md`。
2. 同类至少 5 个对象，或跨 3 个来源，才评估转正。
3. 不得为单个案例新增子类。
4. 转正时同步 `01-sub-types.md`、`02-content-fields.md`、`05-scripts/validate.py` 与测试。

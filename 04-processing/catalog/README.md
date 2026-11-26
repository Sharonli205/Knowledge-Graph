# catalog 分类账

逐对象记录 `admit / pending / reject`。

迁移批次尚未重跑准入四问；当前 2,325 张卡来自旧库结构映射，`admission` 记录待补。

建议格式：

```json
{"name":"对象名","source":"ch01","span":"L1–L20","role":"subject","type":"person","sub_type":"designer","admission":"admit","reason":"来源有实质陈述"}
```

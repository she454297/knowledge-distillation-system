# 边界审查 · 2026-design-history-ch02-early-civilization

> 生成于 2026-12-03 21:28 ｜ `tools/boundary.py audit`
> 判据取自 `registry/boundary-rules.yaml`、`ku-types.yaml`、`ku-fields.yaml`、`relation-types.yaml`。
> **本报告不判断任何卡「应该属于哪一类」——只列出它与自己打架的地方。**
| 指标 | 值 |
|---|---|
| 审查卡数 | 72 |
| 字段越界 | 0 |
| 端点越界 | 0 |
| 同名跨类 | 0 组 |
| 边界空洞 | 0 |
| 休眠类型 | 0 |
| error / warn | 0 / 0 |

## 结论

本轮无矛盾。**这只说明卡片彼此不打架，不说明分类正确。**分类是否正确，只能由读过来源的人判断。

## 六、本轮没查什么

| 盲区 | 原因 | 由谁补 |
|---|---|---|
| 一张卡是不是真的属于它声明的类 | 需要读来源与对象本身 | 人 |
| 跨文档同名但类型相同的重复卡 | 已在 `flow.py verify` 的重复卡组里报 | 人合并 |
| 字段值是否史实正确 | 只查自洽性，不查真假 | `adapt.py check` + 人 |
| 类型体系是否够用 | 本报告只列矛盾；体系问题走 `discover` | `discover` + 人 |

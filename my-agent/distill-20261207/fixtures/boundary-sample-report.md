# 边界审查 · boundary-fixture

> 生成于 2026-12-03 17:35 ｜ `tools/boundary.py audit`
> 判据取自 `registry/boundary-rules.yaml`、`ku-types.yaml`、`ku-fields.yaml`、`relation-types.yaml`。
> **本报告不判断任何卡「应该属于哪一类」——只列出它与自己打架的地方。**
>
> ⚠ 本文档名表明这是**合成测试数据，非史实**，请勿当作真实审查结论引用。

| 指标 | 值 |
|---|---|
| 审查卡数 | 13 |
| 字段越界 | 1 |
| 端点越界 | 2 |
| 同名跨类 | 1 组 |
| 边界空洞 | 2 |
| 休眠类型 | 1 |
| error / warn | 6 / 1 |

## 一、字段越界（声明 T，却填了只在 U 登记的字段）

| 卡片 | 声明 | 越界字段 | 该字段属于 | 该字段要求 | 严重度 |
|---|---|---|---|---|---|
| `place-leak` | place（地点） | `building_type`（建筑类型） | building（建筑） | must | error |

三种解释，选一个写进 `research_boundary`，不要沉默：① 整卡建错类，改 `type`；② 该字段内容其实属于另一张卡，移过去；③ 确属本类，先在 `ku-fields.yaml` 登记该字段再建卡。

## 二、关系端点越界

| 卡片 | 谓词 | 出错的一侧 | 契约允许 | 实际 | 目标 |
|---|---|---|---|---|---|
| `work-badrel` | `organized_by` | subject | event | work | person/someone.md |
| `work-badrel` | `exhibited_at` | object | event | place | place/place-good.md |

端点类型不符，通常是两个对象被建成了相邻的类：例如把展馆建成 `place` 而非 `building`，`exhibited_at` 就会指向错的地方。

## 三、同名跨类（同名不是错，同名却不作区分才是）

| 名称 | 卡片 A | 卡片 B | 缺什么 |
|---|---|---|---|
| 包豪斯 | `culture-bauhaus`（文化） | `institution-bauhaus`（机构） | 标题消歧 或 `associated_with` 互连 |

设计史最常见的一处：机构与其同名风格（如某校与其风格）。两张卡各写各的，用关系连接，不许互相复制内容。

## 四、边界字段（该说「我不是什么」的地方）

| 卡片 | 字段 | 现值 | 问题 | 严重度 |
|---|---|---|---|---|
| `work-hollow` | `research_boundary` | 无 | 只写套话，等于没有边界 | error |
| `work-vague` | `research_boundary` | 范围见本文描述。 | 既没点到别的类型/子类，也没说清不含什么 | warn |

## 五、休眠类型

| 卡片 | 类型 | 状态 | 激活条件 |
|---|---|---|---|
| `polity-some` | polity（政治主体） | dormant | 设计史中出现以立法/征税/关税/专利制度本身为研究对象的统实体时激活。 |

休眠类型出现卡，说明它是绕过闸门建的（或类型被改过）。要么按 `active_if` 正式激活并留版本记录，要么改回活跃类型。

## 六、本轮没查什么

| 盲区 | 原因 | 由谁补 |
|---|---|---|
| 一张卡是不是真的属于它声明的类 | 需要读来源与对象本身 | 人 |
| 跨文档同名但类型相同的重复卡 | 已在 `flow.py verify` 的重复卡组里报 | 人合并 |
| 字段值是否史实正确 | 只查自洽性，不查真假 | `adapt.py check` + 人 |
| 类型体系是否够用 | 本报告只列矛盾；体系问题走 `discover` | `discover` + 人 |

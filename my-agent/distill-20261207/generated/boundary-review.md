# 边界审查与发现（第四步）

> 由 `tools/boundary.py policy` 生成，判据取自 `registry/boundary-rules.yaml`。改配置后重跑，不手改。

## 这一步补的是什么

前三步的前提是「这张卡被建成了正确的类型」。前提错了，字段、证据、关系都会在错的基础上自洽——
**它比编造更难发现，因为它看起来很规范**。第四步只做一件事：找出卡与自己打架的地方。

| 检查 | 判据 | 典型成因 |
|---|---|---|
| 字段越界 | 声明 T，填了只在 U 登记的字段（U 的必填字段 → error，其余 → warn） | 整卡建错类；或该拆成两张卡 |
| 端点越界 | 谓词的 subject/object 不含实际类型 | 把展馆建成 place，`exhibited_at` 就指错 |
| 同名跨类 | 同一名称属于两个不同类型，且标题未消歧、两卡未互连 | 机构与其同名风格（8 组已列） |
| 边界空洞 | `*_boundary` 字段写成「无／不适用／详见正文」，或既未点类型也未说不含什么 | 用套话顶替「我不是什么」 |
| 休眠类型 | 卡片用了 status 非 active 的类型 | 绕过闸门建卡，或类型被改过 |

## 它明确不做什么

- 报错必须指到具体字段、具体关系、具体标题；「建议再审一下」这类无着落的话不许输出。
- 不新增任何史实判断：所有判据来自 ku-types / ku-fields / relation-types，不来自模型常识。
- 发现（discovery）只写提案，绝不改类型体系；改 registry 必须人来做，并留版本记录。

## 类型体系怎么改

`discover` 只把被闸门拦下的记录聚类，写进 `registry/_discoveries.md`。阈值：新类型 5 个对象（取自 `ku-types.yaml` 的 upgrade_rules），新子类/字段/谓词各 3 次。

达到阈值也只意味着「可以提」，不意味着「应该加」——先看能不能用现有类型 + 子类 + 字段表达。

## 边界字段：两种合法写法

① 点到别的类型/子类：`与建筑、图纸、图录的界限`
② 说清不含什么：`本卡不含产量、价格与销售渠道`

第二种不是退让。真实卡片上「不含 X、Y、Z」比「与其他类型有界限」信息量大得多，只认第一种会把好卡判成空洞——这条判据改过一次，原因就在这里。

## 一处容易定错的判据：同类内部的界

`instance_boundary` 区分的是 `work` 内部的「型号 / 实物」，两者同属一类，要求它点到别的类型名就是错的要求。
这类字段在 `boundary-rules.yaml` 的 `boundary_fields.field_overrides` 里单独给词表，不用类型名去卡它——**判据要贴合它实际划的那条线。**

## 当前类型体系

| 类型 | 状态 | 子类数 | 必填字段数 |
|---|---|---:|---:|
| person（人物） | active | 10 | 4 |
| family（家族） | active | 3 | 4 |
| institution（机构） | active | 12 | 2 |
| polity（政治主体） | dormant | 4 | 4 |
| civilization（文明） | dormant | 1 | 4 |
| culture（文化） | active | 5 | 4 |
| place（地点） | active | 6 | 3 |
| building（建筑） | active | 8 | 3 |
| work（作品） | active | 16 | 4 |
| publication（出版物） | active | 8 | 4 |
| archive（档案） | active | 9 | 5 |
| term（术语） | active | 6 | 6 |
| idea（观念） | active | 5 | 2 |
| event（事件） | active | 9 | 4 |
| procedure（工序） | active | 8 | 6 |

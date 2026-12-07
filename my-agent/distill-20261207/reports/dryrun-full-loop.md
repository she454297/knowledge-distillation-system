# 完整跑一遍：从 raw.md 到 done

> 2026-12-03 20:20–20:40 ｜ 一次真实的零起点全链运行，不是复验、不是自测。
> 用的语料是第一章「最早的工具」原文切片（第 34–111 行，5,061 字，31 块），
> 放在 `sources-dryrun/` 而不是 `sources/`，因此这次跑出来的卡、报告、台账全部落在沙箱。

## 一、为什么用切片而不是整章

整章（62 块 / 35 卡）已在正式库，重跑只会得到 35 张同名卡，看不出流程。切片有两个好处：
批次够少（2 批）能跑完，又保留真实文本的全部噪声（断字、图注、书目、行内空格）。

代价是**必然与正式库重复**——这恰好让 `dup` 第一次在真实数据上抓到东西，见第四节。

## 二、九道工序的真实输出

| # | 工序 | 输出 |
|---|---|---|
| 1 | `ingest` | 31 块 / 5,061 字：heading 1、para 20、figure 5、credit 5 |
| 2 | `mine` | 实体候选 15（person 12、institution 2、term 1）、数值信号 5 |
| 3 | `prompt` | 2 批：batch-01（18 块，16,085 字）、batch-02（13 块，15,881 字） |
| 4 | 提取（人判） | batch-01 交 5 单元 + 5 mentions；batch-02 交 3 单元 + 5 mentions |
| 5 | `compose` | 8 卡落盘，**0 拒 0 冲突**，两批首次即全过 |
| 6 | `resolve` | 回填 1 条端点（奥杜韦文化 → 路易斯·利基），仍悬空 0 |
| 7 | `verify` | 卡 8，引文失效 0，悬空端点 0，重复卡组 0，书目不一致 0 |
| 8 | `audit` | 未覆盖 12/20 = 60%，引文 43，核验失败 0，未判定 0 |
| 9 | `boundary` | 五判据全 0，error 0 / warn 0 |

最终 `flow status`：两批 `composed（全部过闸）`，`run` 返回 `{"action":"done"}`。

产出的 8 张卡：

| 卡 | 类型·子类 | 与本段原文的关系 |
|---|---|---|
| `culture-oldowan-dryrun` | culture·archaeological_culture | 奥杜韦：原料、打制方式、命名、分布 |
| `person-louis-leakey-dryrun` | person·scholar | 最初发现者 |
| `culture-acheulean-dryrun` | culture·archaeological_culture | 阿舍利：170 万年前扩散、两面器、手斧三型 |
| `term-mode-designation-dryrun` | term·concept | Mode 1–5 标号的用法 |
| `term-biface-dryrun` | term·object_type | 两面器作为加工特征名 |
| `culture-jomon-dryrun` | culture·archaeological_culture | 绳文：前 12000–前 300 年、绳纹装饰 |
| `work-jomon-pot-dryrun` | work·ceramic | 绳文陶罐：材料、用途、设计意图 |
| `place-langdale-dryrun` | place·site | 兰代尔派克：绿岩产地与斧头工场 |

## 三、这次跑出来的两个 bug（同一类，两处）

**问题**：`--sources` 指向沙箱时，卡区会跟着走，**报告不会**。

| 位置 | 现象 | 后果 |
|---|---|---|
| `pipeline.py` `compose` | 卡写进了正式 `cards/`，5 张 dryrun 卡混进 106 张 | 正式库被演练污染，`adapt check` 数字会变 |
| `flow.py` / `pipeline.py` 报告 | `verify`/`boundary`/`coverage` 报告全部写进正式 `reports/` | 正式目录里留下一句「某沙箱文档已核验」，查的人会当真 |

第二处比第一处更隐蔽：卡片至少会在 `adapt check` 里露头，报告不会。
一份写着「引文失效 0」的报告躺在正式目录里，没人知道它说的是沙箱里那 8 张卡。

**修法**：
- `pipeline.py` 新增 `cards_root(args)`：`--out` 优先；来源不在默认 `sources/` 下时，卡区落到来源旁边。`compose` 与 `audit` 都改用它。
- `flow.py` 的 `set_cards` 同时设定 `REPORTS`：来源在沙箱时，报告落到 `<sources>/reports`。
- `audit_doc` 的覆盖率报告路径同样按 `sroot` 推导。

**新增断言（防回归）**：

```
pipeline selftest  8 → 11 项
  + 未指定 --out 时卡区跟着来源走
  + 覆盖率报告也落在来源旁边，不进正式 reports/
  + 未覆盖块缺判定记录时会被报出来
flow selftest      43 → 44 项
  + 沙箱报告区未污染正式 reports/
```

三类文件现在都跟随来源：**卡区、报告、台账**。这一条此前只做到了卡区和台账。

## 四、`dup` 第一次抓到东西，而且抓到一个真问题

把正式 106 张与沙箱 8 张放进同一个卡区跑 `dup`（只读副本，未改任何卡）：

```
[dup] 可疑组 7（跨文档同类型 2，跨文档异类型 4）
```

同类型 2 组是演练必然（绳文文化、路易斯·利基在正式库已有卡）。

**异类型里有一组不是演练造成的**：

| 卡 | 类型 | 来源 |
|---|---|---|
| `term-oldowan-ch01` | **term**·concept | 第一章 |
| `culture-oldowan-dryrun` | **culture**·archaeological_culture | 本次演练 |

同一个对象，第一章判为「术语」，第二章的同类对象判为「考古学文化」。

查全库确认这不是孤例：

| 章 | 判为 term.concept 的考古学文化 | 判为 culture.archaeological_culture 的 |
|---|---|---|
| 第一章 | 奥杜韦、阿舍利、奥瑞纳、莫斯特（4 张） | 0 |
| 第二章 | 0 | 奥贝德、乌鲁克、哈拉帕、绳文、瓮棺、仰韶、大汶口、龙山、二里头、二里岗、欧洲青铜、克里特、奥尔梅克（13 张） |

**成因**：`archaeological_culture` 是注册表 0.3.0 才加的子类，加的时候只把第二章的 10 个对象按新口径建了卡，
**第一章那 4 张旧卡没有回迁**。

**为什么四道闸都查不出来**：`term` 和 `culture` 都是合法类型，字段各自合规，引文逐字对应，
`boundary` 的同名跨类判据要求「同一名称属于两个不同类型**且两卡未互连**」——这两张卡标题不同
（「奥杜韦文化」vs 同类），也不在同一文档，所以连边界审查也看不见。

这是 `_type-proposals.md` 里记过的那类漏洞的第二次现身：**「勉强归入」不会被闸门拦下，因为它是合法的**。

**没有动手改**：把 4 张卡从 `term` 迁到 `culture` 会改类型、改字段组（term 的 6 个必填变 culture 的 4 个），
属于改判据，需要你确认。候选方案写在第六节。

## 五、顺手补上的一个盲区：未覆盖块有没有被判定过

`audit` 原来只报「哪些块没被引用」，不检查「这些块有没有人逐条看过」。
第一章和第二章的 manifest 都写了 `coverage_notes`，但**没有任何代码读它**——写不写都一样。

现在 `audit` 会解析 `coverage_notes` 的 `block` 字段（支持 `S0057` 与 `S0001–S0018` 两种写法），
与未覆盖块求差：

```
未改前  [audit] 未覆盖 12/20 = 60%；…；未判定 12
补判定后 [audit] 未覆盖 12/20 = 60%；…；未判定 0
```

报告新增一节「未覆盖块是否逐条判定过」。这样「逐条判定」从一句纪律变成了一个可查的数字。

本次 12 条判定：5 块是图注或一般论述（不建卡），7 块是演练未展开的段落（正式库均有对应卡）。

## 六、留给你决定的一件事

第一章那 4 张 `term.concept` 要不要迁成 `culture.archaeological_culture`？

| 方案 | 做法 | 代价 |
|---|---|---|
| A 迁类型 | 4 张卡改 `type: culture` + `sub_type: archaeological_culture`，按 culture 契约重排字段（`term_zh`→`culture_type` 一类映射） | 需要逐卡手改；改完 `adapt check` 会重新校验必填集 |
| B 保持现状 + 写清边界 | 不动类型，在 4 张卡的 `research_boundary` 里写明「本书把它作为技术标号而非文化实体处理」 | 成本低，但库内同类对象仍有两套判法 |
| C 等第三章 | 第三章「古典时期」还会有考古学文化（迈锡尼、几何风格期等），等它进来一并处理 | 推迟，但能一次定口径 |

我倾向 A，理由：第二章已经用新口径建了 13 张，库内一致性比单卡成本重要。
但这是改判定口径，不擅自做。

## 七、复跑命令

```bash
cd C:/Users/PC/WorkBuddy/2026-12-03-16-59-12/my-agent

# 从头再跑一遍（沙箱，不碰正式库）
python tools/pipeline.py ingest --doc 2026-dryrun-ch01-earliest-tools --sources sources-dryrun
python tools/pipeline.py mine   --doc 2026-dryrun-ch01-earliest-tools --sources sources-dryrun
python tools/pipeline.py prompt --doc 2026-dryrun-ch01-earliest-tools --sources sources-dryrun
python tools/flow.py run        --doc 2026-dryrun-ch01-earliest-tools --sources sources-dryrun
python tools/flow.py status     --doc 2026-dryrun-ch01-earliest-tools --sources sources-dryrun

# 查重（需要两个卡区合看时，先复制到一个临时目录再跑，dup 只接一个 --cards）
python tools/flow.py dup --cards sources-dryrun/cards
```

判定标准：`status` 显示两批 `composed`、`run` 返回 `done`、`verify` 四项全 0、
`audit` 的「未判定」为 0。

## 八、复验数字（正式库未受影响）

```
adapt check   106 张卡片，0 错误 0 提示
boundary      卡 106 ｜ 五判据全 0 ｜ error 0 / warn 0
verify        ch01 35 卡 ｜ ch02 71 卡 ｜ 四项全 0
dup           可疑组 0
reports/      无 dryrun 残留（0 个文件）
selftest      flow 44 项 ｜ boundary 19 项 ｜ pipeline 11 项   全 PASS
```

## 补记（20:32）：verify 自己也没跟上来源，同一类 bug 的第三次

沙箱跑通之后回头核验，用 `flow.py verify --doc 2026-dryrun-ch01-earliest-tools --sources sources-dryrun`
一跑，得到的是：

```
[verify] 卡 0，引文失效 0，悬空端点 0，重复卡组 0，书目不一致 0
         报告 -> reports/verify-2026-dryrun-ch01-earliest-tools.md
```

两个错叠在一行里。**卡 0** 是因为 `main()` 分发 `verify` 与 `dup` 时没有调 `set_cards`，
全局 `CARDS` 还停在正式 `cards/`，于是拿正式卡区查沙箱文档——查不到任何 `doc_id` 对得上的卡。
**报告落进正式 `reports/`** 是同一原因：`REPORTS` 也没跟着来源走。

危险之处不在数字错，在于**长相对**：五项全 0 排得整整齐齐，标题写着「一致性核验 · 某文档」，
文件放在正式报告目录里。任何人看到它都会认为那个文档核验通过。上一节记的「空结果不能长得像合格」，
在 `cmd_verify` 内部（不传 `--doc` 时逐文档跑）做到了，在分发层又漏了。

修法与前面一致，但这次把「错路径」也变成硬错：

| 情形 | 现在的行为 |
|---|---|
| `--sources` 指向沙箱 | 卡区取 `sources-dryrun/cards`，报告取 `sources-dryrun/reports/` |
| `--cards` 指向不存在的目录 | 直接 `sys.exit`，不产出任何报告 |
| 卡区存在但该文档 0 张卡 | 仍出报告，但正文第二行是「**本报告无效**：本次没有核验任何东西」，屏幕也打一行警告 |
| `dup --cards <沙箱卡区>` 且不给 `--out` | 报告落 `<卡区父目录>/reports/dup-cards.md` |

最后一条是顺带补的：`dup` 原本把报告固定写在正式 `reports/dup-cards.md`，
拿它查沙箱合并卡区时，正式目录里就会多一份描述沙箱的查重结果。

### 新增三条断言，都指向「全局状态」这个根因

自测一直是绿的，因为这个 bug 只能从**命令行起手**触发——自测里 `CARDS` 早在开头就被设成沙箱路径，
`verify` 内部拿到的永远是对的。所以新断言先把全局复位成正式位置，再模拟一次命令行调用：

1. `verify 自己按 --sources 定卡区，不拿正式卡区查沙箱`（报告中卡数不得为 0）
2. `沙箱 verify 的报告不写进正式 reports/`
3. `卡区路径不存在时报错退出（不产出全 0 报告）`

第三条还顺手暴露了自测自身的一个陷阱：`set_cards` 会在 `sys.exit` 之前就把全局改成错路径，
所以恢复时必须用事先存下的好路径，否则后面 9/10 的边界审查会去找不存在的旁车文件。
第一次写这段时正是这么挂的（`boundary-flowtest-doc.json` 找不到），已在代码里写明原因。

flow 自测 44 → 47 项。

# 第一章「考古学文化」四张卡：类型迁移记录

日期：2026-12-03　｜　范围：`cards/term/` → `cards/culture/`　｜　影响：4 卡（3 迁 1 留）

---

## 一句话

第一章有 4 张按 `term` 建档的旧石器文化卡，第二章同类 14 张按 `culture.archaeological_culture` 建档，同一类对象两种口径。本轮按 `registry/ku-types.yaml` 的四条判据逐卡重判：**3 张迁入 `culture.archaeological_culture`，1 张（莫斯特）留在 `term(object_type)`**，留的理由写进卡内。全库卡数不变（106），边界审查仍是五项 0——但这次 0 的依据从「两边各自合法」变成了「逐卡比过判据」。

---

## 1 判据表（判定依据，不是印象）

`ku-types.yaml` 对 `archaeological_culture` 的硬条件：**命名（多依首次发现地）、年代区间、分布范围、以器物组合界定，四条必须同时成立；缺一条就不要用子类。**

| 卡 | 命名 | 年代区间 | 分布范围 | 器物组合 | 成立 | 处置 |
|---|---|---|---|---|---|---|
| 奥杜韦 Oldowan | 奥杜韦峡谷（S0019）✓ | 仅 170 万年前一端（S0021）**△** | 东非→南非、南亚、西南亚、欧洲（S0020）✓ | 岩心—鳞片石—砍砸器（S0020）✓ | 3.5/4 | **迁** |
| 阿舍利 Acheulean | 法国亚眠圣阿舍利（S0021）✓ | 170 万年前起传播（S0021）✓ | 非洲起源，遍及非亚欧（S0021）✓ | 手斧＋切肉刀＋刮刀（S0021、S0022）✓ | 4/4 | **迁** |
| 奥瑞纳 Aurignacian | 法国南部奥瑞纳克村（S0034）✓ | 47,000–41,000 年前（S0034）✓ | 欧洲与西南亚（S0034）✓ | 长火石刀＋骨角器＋身体装饰（S0034）✓ | 4/4 | **迁** |
| 莫斯特 Mousterian | 本章未给 ✗ | 未给 ✗ | 未给 ✗ | 勒瓦卢瓦工序与类型定位（S0033）✓ | 1/4 | **留 `term(object_type)`** |

两处需要说清：

- 奥杜韦的年代只有一端。原卡自己写着「年代测定不在本卡范围内」，所以我没替它补一端出来：`period_range` 写「170 万年前仍在制造，此后逐步衰落；起始年代本章未给」，值状态 `stated`（这一端是原文说的），字里保留缺口的说明。
- 莫斯特全章只出现一次（S0033），一句话给完「Mode 3 → 由阿舍利演变 → 勒瓦卢瓦技术 → 与穴居人有关」。命名来源、年代、分布三项一个字没有。

---

## 2 迁移前后对照

| 原 id / 路径 | 新 id / 路径 | 变化 |
|---|---|---|
| `term-oldowan-ch01`（`cards/term/`） | `culture-oldowan-ch01`（`cards/culture/`） | `term`/`concept` → `culture`/`archaeological_culture`；字段 10 → 11（整组替换） |
| `term-acheulean-ch01`（`cards/term/`） | `culture-acheulean-ch01`（`cards/culture/`） | 同上；字段 10 → 10（整组替换） |
| `term-aurignacian-ch01`（`cards/term/`） | `culture-aurignacian-ch01`（`cards/culture/`） | 同上；字段 8 → 10（整组替换） |
| `term-mousterian-ch01`（`cards/term/`） | 不迁移 | `sub_type` `concept` → `object_type`；`term_type` 字段同改；`research_boundary` 与「比较与研究问题」补入不迁理由 |

原件未删，留档在 `.workbench/type-migration-backup/cards/term/`，可随时回滚比对。

**2026-12-03 21:40 补记**：上面这次迁移起初只改了卡片文件，`extract/*.json` 里仍是 `term` 版——下次任何人跑 `compose`，流水线会把 term 版重新写出来，等于复活旧卡。已把这 3 个单元按新卡字段回写进 JSON，并让卡片由 JSON 重生成（字句逐行相同，差异只有 `location` 的块区间写法与两处证据列旁注）。现在这次迁移是可复现的：删掉卡、重跑 `compose`，出来的还是 culture 版。细节见 `citation-filled.md` 第八节 3。`generated.jsonl` 台账已同步：删 3 条旧行，写入 3 条新行（保留各自原批次 batch-02/03/04 与 doc_id，sha1 按新文件重算）。

---

## 3 字段映射（term → culture）

不是改个 `type:` 就算迁完——两套字段组几乎不重叠，逐条映射如下：

| term 字段 | 去向 | 处理 |
|---|---|---|
| `term_original`、`term_zh`、`translations`、`first_attested` | `naming_history` | 合并为「学名＋原词＋得名地＋异名」一段 |
| `definition` | `defining_traits` | 定义句拆成可观察特征，逐条挂证据 |
| `scope_note` | `period_range` + `geographic_scope` + `defining_traits` | 一句里混着的年代、分布、器类拆三处，各自引证 |
| `term_type`（concept） | `culture_type`（考古学文化） | 由「词义类别」改为「形态类别」，与 `sub_type` 一致 |
| `usage_examples` | `key_objects` / `defining_traits` | 单件器物进 `key_objects`，器类清单进 `defining_traits` |
| `broader_terms`、`distinctions` | `relation_to_prior` | 「与奥杜韦的区别」改为「与先前形态的关系」 |
| `research_boundary` | `research_boundary` | 保留，补写与同批工序卡、器物卡的分工 |
| （无） | `transformation`、`contested_boundaries` | 新增：奥杜韦/阿舍利/奥瑞纳各写衰落或缺失；术语「文化」与「工具」两义并用的争议单列 |

---

## 4 迁移时抓到的两处旧错

**（1）阿舍利的原词被批次边界挡在卡外。** 原卡 `term_original` 写「（无值）not_found」，理由是「本批块 S0021–S0030 未附原语言词形」。但 **S0020 明明写着「阿舍利（Acheulean）石器“Mode 2”」**——只是那一块属于上一批，没进这张卡的引用范围。迁为 culture 后这个字段本就不存在了，原词改挂 `naming_history`，并补引 S0020。教训：卡按批切，词不按批存在；一个词只要在本章出现过，就不该记「无值」。

**（2）奥杜韦的衰落一句话被数字闸拦下。** 第一次写 `transformation` 时引文只截到「也就是奥杜韦工具制造逐渐衰落的时期」，值里却有「170 万年」，`adapt check` 立刻报「数字 170 未出现在所引原文中」。把引文扩到含 170 的整句后通过。这是本轮唯一一次闸门真的拦住我。

---

## 5 为什么莫斯特不迁（不是偷懒，是判据不够）

四条判据只成立一条。硬迁的后果是可预见的：`period_range`、`geographic_scope`、`naming_history` 三行只能写 `not_found`，一张卡 4 个必填里 1 个有据、3 个空——正是我在 `reports/other-model-audit.md` 里批评另一份产物的「假锚」：字段挂在那里，看着像填过，其实没证据。

所以留在 `term(object_type)`，并在卡内两处写明：
- `research_boundary`：四条判据逐条对照、本章缺哪三条、为什么按 term 建档；
- 「比较与研究问题」：三项一旦由后续章节补出，按同一判据重判，**不因为「同属 Mode 序列」就默认归 culture**。

有一条要提醒：现在第一章 3 张 culture、1 张 term，看上去仍不齐整。区别在于，这次的「不齐整」是**判据的结果**，写得出理由、查得到出处；之前那个是**批次先后造成的偶然**。

---

## 6 改完的量化结果

| 指标 | 改前 | 改后 |
|---|---|---|
| 全库卡数 | 106 | 106（3 迁 1 改子类，无增删） |
| ch01 卡数 | 35 | 35 |
| 全库逐字引文 | 895 | **901**（三卡 35 条 → 41 条，净 +6） |
| `audit` 未覆盖 | 6/131 = 5% | 6/131 = 5%（不因换类型而变） |
| `audit` 核验失败／未判定／前言不符 | 0 / 0 / 0 | 0 / 0 / 0 |
| `verify` 引文失效／悬空端点／重复卡组／书目不一致 | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| `boundary --strict` 五项 | 0 / 0 / 0 / 0 / 0，exit 0 | 0 / 0 / 0 / 0 / 0，exit 0 |
| `adapt check` | 106 卡 0 错 | 106 卡 0 错 |
| `dup` | 0 组 | 0 组 |
| 三套自测 | pipeline / flow(52) / boundary(19) PASS | 同 |

`registry/ku-types.yaml` 的 0.3.0 changelog 下加了 `migration_note_20261203`，写明这 4 张卡的处置与留档位置。**未升版本号**：不涉及任何 key 增删改。

---

## 7 boundary 的 0，改动前后不是同一个 0

- **改前**：`term` 与 `culture` 两边各自合法，`boundary` 报 0。它看不见「同一类对象两种口径」，因为两边都没违规。
- **改后**：0 是「按四条判据逐卡比过、三迁一留都有出处」的 0。

这正是上一轮的结论：**boundary 保证「卡没写错」，保证不了「卡分对了」。** 这次补的判据表，就是把「分对了」这件事从工具盲区里挪到纸面上。

---

## 8 遗留（三条，都不是脚本能修）

1. **提示词没重生成。** ch01 的 7 份、ch02 的 9 份 `prompts/batch-*.md` 都生成于 0.3.0 之前，子类清单里没有 `archaeological_culture`。卡的 `sub_type` 由 compose 按注册表校验，所以卡是对的；但拿旧提示词重跑，模型不会被提示这个子类。**下次重跑任一批之前，先 `python tools/pipeline.py prompt --doc <doc>` 重生成。**
2. **第 2 卷仍未摄入。** 现有 106 卡只是两章；整卷 982 页 ≈ 7,300 块 ≈ 3,500 卡 ≈ 410 批。
3. **奥杜韦的起始年代、莫斯特的三项判据**：都在等后续章节，不补外部知识。

---

## 9 复现

```bash
cd my-agent
python tools/adapt.py check                 # 106 卡 0 错
python tools/pipeline.py audit              # 未覆盖 6/131，核验失败 0
python tools/flow.py verify                 # 两文档四项全 0
python tools/boundary.py audit --strict     # 五项 0，exit 0
python tools/flow.py dup                    # 0 组
python tools/pipeline.py selftest && python tools/flow.py selftest && python tools/boundary.py selftest
```

回滚：把 `.workbench/type-migration-backup/cards/term/*.md` 拷回 `cards/term/`，删掉 `cards/culture/culture-{oldowan,acheulean,aurignacian}-ch01.md`，再从台账删除 3 条新行即可（台账旧行需要一并恢复）。

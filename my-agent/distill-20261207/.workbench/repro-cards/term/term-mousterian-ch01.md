---
id: term-mousterian-ch01
title: "莫斯特类型（Mousterian）"
type: term
sub_type: object_type
role: subject
sources:
  - doc_id: 2026-design-history-ch01-prehistory
    citation: "维克多·马格林. 《世界设计史》第 1 卷：史前时代至一战. 王树良等译. 南京: 江苏凤凰美术出版社, 2020: 031–040."
    location: "块 S0033（第 75 行）"
    original_quote: "“Mode 3”，亦即莫斯特（Mousterian）类型"
evidence_status: partially_verified
confidence: low
created: "2026-12-03"
updated: "2026-12-03"
---

## 描述

阿舍利石器演变而来的“Mode 3”工具类型，以勒瓦卢瓦技术制作的复杂工序为特点。卡片只记录本章给出的类型定位与关联人种。

## 核心内容

| 字段 | 值 | 值状态 | 证据 |
|---|---|---|---|
| `term_original` | Mousterian | stated | [S0033]「“Mode 3”，亦即莫斯特（Mousterian）类型」 |
| `term_zh` | 莫斯特类型 | stated | [S0033]「亦即莫斯特（Mousterian）类型，由阿舍利石器演变而来」 |
| `definition` | “Mode 3”工具类型，由阿舍利石器演变而来，其特点是由勒瓦卢瓦技术这一复杂工序制作而成。 | stated | [S0033]「其特点是由一种被称为勒瓦卢瓦技术（Levallois technique）的复杂工序制作而成」 |
| `scope_note` | 该类型技术与穴居人有关；本章把它与奥杜韦（Mode 1）、阿舍利（Mode 2）并列为石器时代工具制造技术之一。 | stated | [S0033]「这种技术与穴居人有关」 |
| `term_type` | object_type | inferred | basis: 该词指一类石器工业／器物类型（「Mode 3」类型），是器物类型名而非一般概念；[S0033]「亦即莫斯特（Mousterian）类型」 |
| `distinctions` | 与阿舍利石器的关系是演变而来，而非并列；其识别特征是勒瓦卢瓦技术这一复杂工序。 | stated | [S0033]「由阿舍利石器演变而来」 |
| `research_boundary` | 本卡只记录本章给出的类型定位、工序特征与关联人种；莫斯特工业的分期、地理分布与石器组合细节不在本卡范围内。**为什么不与同章的奥杜韦、阿舍利、奥瑞纳一起迁入 `culture.archaeological_culture`**：`registry/ku-types.yaml` 要求命名（依首次发现地）、年代区间、分布范围、器物组合四条同时成立，本章对莫斯特只给「Mode 3」类型定位与勒瓦卢瓦工序，命名来源、年代区间、分布范围三条均无，故按 `term(object_type)` 建档；判据逐条比对见 `reports/type-migration-ch01.md`。 | inferred | basis: 本批块 S0033 只给类型定位与工序名称；[S0033]「奥杜韦和阿舍利工具都是在石器时代制造的」 |

## 外部补足

本批次无外部补足：卡内一切陈述均来自所引块，未引入块外知识。

## 历史意义

来源用它把工具技术从奥杜韦、阿舍利推进到以预制石核为特征的一步。

## 比较与研究问题

来源未说明莫斯特类型的年代区间，也未给其地理分布范围，更未交代「莫斯特」一名从何而来（本章全文只在 S0033 出现一次）。这三项一旦由后续章节补出，应按与奥杜韦、阿舍利、奥瑞纳相同的四条判据重判类型，而不是因为「同属 Mode 序列」就默认归 culture。

## 关系

| 谓词 | 目标 | 语境 | 证据 |
|---|---|---|---|

## 验证状态

- 证据状态：partially_verified（由 must 字段派生，非自评）
- 引用块：块 S0033（第 75 行）；逐字引文 7 条，均通过块内比对
- 必填落实：4/6（仅计 verified/stated，推定不计）
- 未解决：无
- 核对范围：仅本批次所引块内文字；未做外部核对，未核对外部数据库

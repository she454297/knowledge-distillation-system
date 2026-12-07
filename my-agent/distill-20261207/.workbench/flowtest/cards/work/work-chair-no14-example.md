---
id: work-chair-no14-example
title: "14 号椅"
type: work
sub_type: furniture
role: subject
sources:
  - doc_id: flowtest-doc
    citation: "my-agent 自测语料（合成，非史实），2026"
    location: "块 S0005–S0012（第 9–23 行）"
    original_quote: "14 号椅以弯曲木与藤编为主要材料"
evidence_status: source_backed
confidence: low
created: "2026-12-06"
updated: "2026-12-06"
---

## 描述

示例弯木工场 1861 年产品目录中列出的椅类型号。本卡描述型号，不描述任何具体实物。

## 核心内容

| 字段 | 值 | 值状态 | 证据 |
|---|---|---|---|
| `object_type` | 椅 | stated | [S0006]「14 号椅以弯曲木与藤编为主要材料」 |
| `design_date` | 1861 年（产品目录首次列出） | stated | [S0005]「他在 1861 年的一份产品目录中首次列出 14 号椅」 |
| `materials` | 弯曲木（主要材料）；藤编（主要材料） | stated | [S0006]「14 号椅以弯曲木与藤编为主要材料」 |
| `structure_joint` | 螺钉连接：六根弯曲木构件与十枚螺钉 | stated | [S0006]「整件由六根弯曲木构件与十枚螺钉连接」 |
| `mass` | 约 3 公斤 | stated | [S0006]「整件由六根弯曲木构件与十枚螺钉连接，重约 3 公斤」 |
| `model_number` | 14 号 | stated | [S0005]「首次列出 14 号椅」 |
| `instance_boundary` | 本卡只描述 14 号椅这一型号，不含任何具体存世实物 | inferred | basis: 来源只陈述型号、材料与结构，未提及任何馆藏、编号或单件实物；[S0006]「14 号椅以弯曲木与藤编为主要材料，整件由六根弯曲木构件与十枚螺钉连接」 |
| `research_boundary` | 本卡不含产量、价格与销售渠道 | inferred | basis: 来源未给出产量、价格或流通记录，仅说明此后未见新的产品目录；[S0012]「工场此后未见新的产品目录记录。」 |

## 外部补足

本批次无外部补足：卡内一切陈述均来自所引块，未引入块外知识。

## 历史意义

来源未作评价；本卡不补写研究者判断。

## 比较与研究问题

目录「首次列出」是否等于设计完成时间，来源无法区分。

## 关系

| 谓词 | 目标 | 语境 | 证据 |
|---|---|---|---|
| `designed_by` | person/person-august-example.md | 1861 年前后（来源未明言设计者） | [S0005]「他在 1861 年的一份产品目录中首次列出 14 号椅」 |
| `exhibited_at` | event/event-example-industrial-fair-1867.md | 1867 年 | [S0009]「14 号椅在博览会上展出并获得铜奖」 |

## 验证状态

- 证据状态：source_backed（由 must 字段派生，非自评）
- 引用块：块 S0005–S0012（第 9–23 行）；逐字引文 8 条，均通过块内比对
- 必填落实：2/4（仅计 verified/stated，推定不计）
- 未解决：无
- 核对范围：仅本批次所引块内文字；未做外部核对，未核对外部数据库

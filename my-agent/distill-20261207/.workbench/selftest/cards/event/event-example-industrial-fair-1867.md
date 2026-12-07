---
id: event-example-industrial-fair-1867
title: "示例城工业博览会"
type: event
sub_type: fair
role: context
sources:
  - doc_id: selftest-doc
    citation: "my-agent 自测语料（合成，非史实），2026"
    location: "块 S0009（第 17 行）"
    original_quote: "示例城工业博览会在北郊展馆举办"
evidence_status: partially_verified
confidence: low
created: "2026-12-06"
updated: "2026-12-06"
---

## 描述

1867 年在示例城北郊展馆举办的工业博览会。本卡只覆盖举办、参展与获奖三项。

## 核心内容

| 字段 | 值 | 值状态 | 证据 |
|---|---|---|---|
| `event_type` | 博览会 | stated | [S0009]「示例城工业博览会在北郊展馆举办」 |
| `date_range` | 1867 年 | stated | [S0009]「1867 年，示例城工业博览会在北郊展馆举办」 |
| `location` | 示例城北郊展馆 | stated | [S0009]「在北郊展馆举办」 |
| `process` | 1867 年举办；14 号椅参展并获铜奖 | stated | [S0009]「1867 年，示例城工业博览会在北郊展馆举办」；[S0009]「14 号椅在博览会上展出并获得铜奖」 |
| `outputs` | 铜奖（授予 14 号椅） | stated | [S0009]「14 号椅在博览会上展出并获得铜奖」 |
| `research_boundary` | 本卡不含组织方、规模与展期细节 | inferred | basis: 来源只记举办、地点、参展与获奖，未涉及主办与规模；[S0009]「1867 年，示例城工业博览会在北郊展馆举办」 |

## 外部补足

本批次无外部补足：卡内一切陈述均来自所引块，未引入块外知识。

## 历史意义

来源未作评价；本卡不补写研究者判断。

## 比较与研究问题

铜奖的评审范围与参评类别，来源未说明。

## 关系

| 谓词 | 目标 | 语境 | 证据 |
|---|---|---|---|

## 验证状态

- 证据状态：partially_verified（由 must 字段派生，非自评）
- 引用块：块 S0009（第 17 行）；逐字引文 7 条，均通过块内比对
- 必填落实：3/4（仅计 verified/stated，推定不计）
- 未解决：无
- 核对范围：仅本批次所引块内文字；未做外部核对，未核对外部数据库

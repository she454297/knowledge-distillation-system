---
name: enrich
kind: leaf
triggers:
  - enrich
  - 补足
  - 补充来源
description: 从来源外（Wikipedia/Wikidata/权威档）补缺口，逐行阅读后写入，标 origin: external。
---

# enrich（补足）

## 目标

从独立来源补充知识元缺口，突破单源上限（`source_backed` → `partially_verified` 需 ≥2 独立分组）。

## 步骤

1. 识别缺口字段/陈述。
2. 从外部来源逐行阅读，只写来源明确陈述的内容。
3. 每条带证据 + claim_scope + independence_group（≠ book_design-history）+ accessed_date。
4. 标 `origin: external`，与原书来源分开。

## 硬约束

- 外部网页不自动冒充独立来源；Wikipedia 与 Wikidata 同属 wikimedia。
- 不把摘要加引号当原文；无法确认写「未核」。

## 参考

- `01-rules/知识元提炼流程.md`（提示词 10 补足）

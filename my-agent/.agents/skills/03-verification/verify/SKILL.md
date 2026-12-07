---
name: verify
kind: leaf
triggers:
  - verify
  - 验证
  - 核对事实
description: 核对事实、裁决冲突。collect → evidence JSONL → 语义裁决 → dry-run → atomic apply。
---

# verify（验证）

## 目标

核对知识元的事实陈述，登记证据（9 列），语义判读，派生状态。

## 步骤

1. **登记证据**：为每条陈述登记 9 列证据（`evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date`）。
2. **语义判读**：生成 `_review.yml`（证据行级）、`_claim_reviews.jsonl`（陈述句级）、`_support_bundles.yml`（组合级）。
3. **状态派生**：`python 05-scripts/status.py`（先报告，授权后 `--fix`）。

## 硬约束

- 单源封顶 `source_backed`，不越级；≥2 独立分组才 `partially_verified`。
- 审阅完成 ≠ 支持成立。
- Wikipedia 与 Wikidata 同属 wikimedia，不互证。

## 参考

- `01-rules/知识元完整结构.md` 第 4 节（证据层）
- `01-rules/知识元提炼流程.md`（提示词 4/5/6）

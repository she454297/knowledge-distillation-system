---
name: audit-confidence
kind: leaf
triggers: [audit-confidence, 置信度审计]
description: 审计 confidence/consensus/evidence_status 是否与证据链一致，防止「字段填满自动晋级」。
---

# audit-confidence（置信度审计）

检查 confidence/consensus/evidence_status 是否由证据链支撑。单源封顶 `source_backed`/`medium`；数量、QID、脚本分数不授权晋升。见 `01-rules/知识元完整结构.md` 第 1.4/4.4 节。

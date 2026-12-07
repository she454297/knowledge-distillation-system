---
name: system-upgrade
kind: leaf
triggers: [system-upgrade, 系统升级, 规则调整]
description: 调整系统规则（类型/字段/谓词/流程）时，先更新最近权威落点，再同步入口，保留历史记录。
---

# system-upgrade（系统升级）

系统规则变化时：先改契约文件（`01-rules/`），再同步分类账/脚本/结构。类型/字段/谓词新增走候选池（`04-processing/pools/`），攒够同类再转正。见 `01-rules/工作流契约.md` 第 8 节。

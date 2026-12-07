---
name: synthesize
kind: leaf
triggers:
  - synthesize
  - 知识发现
  - 涌现
description: 从 KU 纯语义涌现 Topic→Theme→Dimension→Domain。多对多网状，不写死。
---

# synthesize（知识发现）

## 目标

从知识元 + 关系中纯语义推理出结构层级（KU → Topic → Theme → Dimension → Domain）。

## 步骤

1. 攒够 ≥20 个新 KU 触发增量发现。
2. 找围绕同一「可研究问题」的 KU → Topic（≥2 KU）。
3. Topic 反复共现 → Theme；Theme 共享分析轴 → Dimension；Dimension 围绕总问题域 → Domain。
4. 写 `03-knowledge/structure/` 节点文件 + `_index.md`。
5. 只重推理受影响节点，不重算全局。

## 硬约束

- 纯语义推理，不用聚类算法。
- 多对多网状，一个 KU 可属多个 Topic。
- 不预设；失去支撑的进休眠池，不删除。

## 参考

- `01-rules/知识元提炼流程.md`（提示词 8）
- `01-rules/工作流契约.md` 第 2/8 节

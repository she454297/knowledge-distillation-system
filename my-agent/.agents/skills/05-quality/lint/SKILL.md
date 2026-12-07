---
name: lint
kind: leaf
triggers:
  - lint
  - 检查
  - 门禁
description: 机械门禁：卡片格式、证据、状态、关系的机械检查。非零退出 = 有机械错误需处理。
---

# lint（机械门禁）

## 目标

跑机械检查，确保卡片格式、枚举、状态、审阅覆盖无误。只做机械，不判语义。

## 步骤

```powershell
python 05-scripts/validate.py            # 枚举/字段校验
python 05-scripts/check_pipeline.py      # type/目录/状态一致
python 05-scripts/semantic_review.py     # 审阅覆盖
python 05-scripts/status.py --check      # 状态派生一致性
```

## 硬约束

- 机械通过只报「机械通过」，不等于语义正确。
- 非零退出必须处理，不得删除陈述制造「通过」。

## 参考

- `01-rules/工作流契约.md` 第 7 节（门禁）

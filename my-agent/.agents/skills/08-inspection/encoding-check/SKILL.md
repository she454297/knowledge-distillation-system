---
name: encoding-check
kind: leaf
triggers: [encoding-check, 编码检查]
description: 检查文件编码（UTF-8）与换行规范。
---

# encoding-check（编码检查）

检查知识元/来源/脚本文件为 UTF-8 无 BOM、LF 换行。脚本用 `python -X utf8` 运行以规避 Windows 编码问题。

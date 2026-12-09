## 1. 顶层结构
- `cards/`：存在
- `sources/`：存在
- `registry/`：存在
- `tools/`：存在
- `reports/`：存在
- `graph/`：存在
- `templates/`：存在
- `fixtures/`：存在
- `generated/`：存在
- `sources-dryrun/`：存在
- `README.md`：存在

## 2. 章节源文件
- 章节目录数：**37**（ch01–ch37 预期 37）
- 必需文件缺失：**0**
- 缺 `generated.jsonl`：**0**
- 缺 `extract/`：**0**

## 3. 卡片
- 卡片文件：**6043**；id 唯一数：**6043**；重复 id：**0**
- frontmatter 解析失败：**0**
- 卡片涉及章节：**37**；无 doc_id 卡片：**0**
- 卡片引用了不存在的章节：**0**

## 4. 单元 / 块 / 批次
- 块总数：**11425**
- `generated.jsonl` 单元：**6043** 行 / **6043** 个唯一 id
- `extract/batch-*.json`：**456** 批 / **6045** 单元
- 卡片 ↔ 生成单元：卡片 6043，生成单元 6043，差 **0**（账本另计）
- 有卡无生成单元：**0**
- 有生成单元无卡：**0**

## 4b. generated.jsonl 账本
- 账本记录：**6043**；卡片：**6043**
- 有卡无账本：**0**
- 有账本无卡：**0**

## 5. coverage_notes 判定
- 判定总数：**1340**；缺 block：**0**；缺 decision：**0**
- 分布：不建卡 937、建卡 397、不按知识元建卡 4、并入 1、并入既有卡 1

## 6. 解析与空文件
- JSON / JSONL 解析错误：**0**
- YAML 解析错误：**0**
- 零字节文件：**30**（rejects.jsonl 与 .gitkeep 属正常）
  - .gitkeep、rejects.jsonl、rejects.jsonl、rejects.jsonl、rejects.jsonl、rejects.jsonl、rejects.jsonl、REQUESTED、rejects.jsonl、rejects.jsonl、rejects.jsonl、rejects.jsonl

## 7. 报告
- `reports/` 文件：**61**

## 8. 结论
- 结构性问题合计：**0**
- 结论：知识蒸馏文件结构完整，章节、卡片、单元、判定与解析均无缺失。

# 返工 · flowtest-doc · batch-01 · 第 2 次

> 由 `tools/flow.py repair` 生成。上一轮有 3 个单元未通过闸门，原文与错误如下。

## 0 这次只做一件事

修好下面列出的错误，然后输出**完整的** `batch-01.json`（包含该批全部单元：已通过的逐字照抄，未通过的改好）。

**允许的修复方式只有三种**：补一条真的在原文里的引文、把值改小到原文能支撑的范围、或者把它降级为 `not_found` / mentions。**不允许**换一句话凑——把一条过不了的引文改写成另一条过不了的引文，是这套系统里最坏的失败方式。

## 1 未通过的原因（程序原文照录，未作解释）

### 1. 示例折叠凳（引文造假测试）（work）

- `structure_joint` [S0006] 引文未在块内出现（疑似改写或编造）：该凳采用铸铁框架与皮革坐面…

### 2. 示例贸易公司（数字造假测试）（institution）

- `founded` 值中的数字 1897 未出现在所引原文中

### 3. 示例城工业博览会（字段越界测试）（event）

- 字段 `visitor_count` 未在 `event` 契约中登记

## 2 这些单元的原始产出（JSON，供你原地修改）

```json
{
  "admission": {
    "a1": true,
    "a2": true,
    "a3": true,
    "a4": true
  },
  "type": "work",
  "sub_type": "furniture",
  "role": "subject",
  "id": "work-stool-bad-quote",
  "title": "示例折叠凳（引文造假测试）",
  "description": "故意构造的坏单元：引文在原文中不存在，用来验证引文闸是否生效。",
  "fields": [
    {
      "key": "object_type",
      "value": "凳",
      "state": "stated",
      "evidence": [
        {
          "block": "S0006",
          "quote": "14 号椅以弯曲木与藤编为主要材料"
        }
      ]
    },
    {
      "key": "materials",
      "value": "弯曲木",
      "state": "stated",
      "evidence": [
        {
          "block": "S0006",
          "quote": "以弯曲木与藤编为主要材料"
        }
      ]
    },
    {
      "key": "structure_joint",
      "value": "铸铁框架与皮革坐面",
      "state": "stated",
      "evidence": [
        {
          "block": "S0006",
          "quote": "该凳采用铸铁框架与皮革坐面"
        }
      ]
    },
    {
      "key": "instance_boundary",
      "value": "本卡只描述型号",
      "state": "inferred",
      "basis": "来源未给实物信息",
      "evidence": [
        {
          "block": "S0006",
          "quote": "整件由六根弯曲木构件与十枚螺钉连接"
        }
      ]
    },
    {
      "key": "research_boundary",
      "value": "本卡不含产量与价格",
      "state": "inferred",
      "basis": "来源未给产量与价格",
      "evidence": [
        {
          "block": "S0012",
          "quote": "工场此后未见新的产品目录记录。"
        }
      ]
    }
  ],
  "relations": [],
  "significance": "",
  "questions": ""
}
{
  "admission": {
    "a1": true,
    "a2": true,
    "a3": true,
    "a4": true
  },
  "type": "institution",
  "sub_type": "firm",
  "role": "subject",
  "id": "institution-bad-number",
  "title": "示例贸易公司（数字造假测试）",
  "description": "故意构造的坏单元：成立年份在原文中不存在，用来验证数字闸是否生效。",
  "fields": [
    {
      "key": "official_name",
      "value": "示例贸易公司",
      "state": "stated",
      "evidence": [
        {
          "block": "S0004",
          "quote": "示例弯木工场于 1859 年在示例城北郊设立"
        }
      ]
    },
    {
      "key": "founded",
      "value": "1897 年",
      "state": "stated",
      "evidence": [
        {
          "block": "S0004",
          "quote": "示例弯木工场于 1859 年在示例城北郊设立"
        }
      ]
    },
    {
      "key": "research_boundary",
      "value": "本卡不含其经营内容",
      "state": "inferred",
      "basis": "来源未提该公司",
      "evidence": [
        {
          "block": "S0004",
          "quote": "在示例城北郊设立"
        }
      ]
    }
  ],
  "relations": [],
  "significance": "",
  "questions": ""
}
{
  "admission": {
    "a1": true,
    "a2": true,
    "a3": true,
    "a4": true
  },
  "type": "event",
  "sub_type": "fair",
  "role": "context",
  "id": "event-bad-field",
  "title": "示例城工业博览会（字段越界测试）",
  "description": "故意构造的坏单元：使用了未登记字段，用来验证字段闸是否生效。",
  "fields": [
    {
      "key": "event_type",
      "value": "博览会",
      "state": "stated",
      "evidence": [
        {
          "block": "S0009",
          "quote": "示例城工业博览会在北郊展馆举办"
        }
      ]
    },
    {
      "key": "date_range",
      "value": "1867 年",
      "state": "stated",
      "evidence": [
        {
          "block": "S0009",
          "quote": "1867 年，示例城工业博览会在北郊展馆举办"
        }
      ]
    },
    {
      "key": "process",
      "value": "举办并颁奖",
      "state": "stated",
      "evidence": [
        {
          "block": "S0009",
          "quote": "14 号椅在博览会上展出并获得铜奖"
        }
      ]
    },
    {
      "key": "visitor_count",
      "value": "约三万人",
      "state": "stated",
      "evidence": [
        {
          "block": "S0009",
          "quote": "1867 年，示例城工业博览会在北郊展馆举办"
        }
      ]
    },
    {
      "key": "research_boundary",
      "value": "本卡不含组织方",
      "state": "inferred",
      "basis": "来源未提组织方",
      "evidence": [
        {
          "block": "S0009",
          "quote": "在北郊展馆举办"
        }
      ]
    }
  ],
  "relations": [],
  "significance": "",
  "questions": ""
}
```

## 3 本轮会被逐条核对的规则

- 每个 `quote` 必须是所引块原文的连续子串，长度 ≥6 字，不含省略号。
- 值中每一个三位以上数字，必须出现在引文里。
- 字段、子类、谓词必须在契约内；必填字段一行不缺。
- 修不动的，降级为 `not_found` + `scope`，或从 `units` 移到 `mentions` 并写理由。

## 4 交付前自检

- [ ] 我改的每一条引文，都在对应块里一字不差地存在（含标点）。
- [ ] 我没有为了让数字通过而删掉原文里的限定词。
- [ ] 我保留了这个批次原有的全部单元，没有借返工新增对象。


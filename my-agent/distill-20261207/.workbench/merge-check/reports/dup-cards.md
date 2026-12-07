# 跨文档查重（只报不改）

> 生成于 2026-12-03 20:32 ｜ `tools/flow.py dup`
> 本报告只给候选组与建议归属。合并会改动已过闸的卡片，必须人工决定。

| 指标 | 值 |
|---|---:|
| 卡片 | 114 |
| 可疑组 | 7 |
| 其中跨文档且同类型（优先处理） | 2 |
| 其中跨文档但类型不同（同名跨类，不要合并） | 4 |

## 跨文档 · 同类型（同一概念建了两张卡）

### `绳文文化`

| 卡 | 类型 | 来源文档 |
|---|---|---|
| `culture-jomon-ch02`（绳文文化） | culture | 2026-design-history-ch02-early-civilization |
| `culture-jomon-dryrun`（绳文文化（Jomon）） | culture | 2026-dryrun-ch01-earliest-tools |

建议：保留来源最早的一张作为正卡，把另一张的字段与证据并进它的 `sources` 与对应字段；并卡后删掉重复卡，不要用 `associated_with` 把两张卡缝起来——那只会让以后更难合并。

### `路易斯利基`

| 卡 | 类型 | 来源文档 |
|---|---|---|
| `person-louis-leakey-ch01`（路易斯·利基（Louis Leakey）） | person | 2026-design-history-ch01-prehistory |
| `person-louis-leakey-dryrun`（路易斯·利基（Louis Leakey）） | person | 2026-dryrun-ch01-earliest-tools |

建议：保留来源最早的一张作为正卡，把另一张的字段与证据并进它的 `sources` 与对应字段；并卡后删掉重复卡，不要用 `associated_with` 把两张卡缝起来——那只会让以后更难合并。

## 跨文档 · 类型不同（同名跨类）

### `mode1`

| 卡 | 类型 | 来源文档 |
|---|---|---|
| `term-oldowan-ch01`（奥杜韦文化（Oldowan）） | term | 2026-design-history-ch01-prehistory |
| `culture-oldowan-dryrun`（奥杜韦文化（Oldowan）） | culture | 2026-dryrun-ch01-earliest-tools |
| `term-mode-designation-dryrun`（Mode 标号（石器技术分期）） | term | 2026-dryrun-ch01-earliest-tools |

建议：这不是重复，是两类对象同名。按 `boundary-rules.yaml` 的同名消歧规则保留两张，各自在描述里写清「本卡只处理哪一面」，并用 `associated_with` 连接。

### `两面器`

| 卡 | 类型 | 来源文档 |
|---|---|---|
| `work-acheulean-handaxe-ch01`（阿舍利手斧） | work | 2026-design-history-ch01-prehistory |
| `term-biface-dryrun`（两面器（biface）） | term | 2026-dryrun-ch01-earliest-tools |

建议：这不是重复，是两类对象同名。按 `boundary-rules.yaml` 的同名消歧规则保留两张，各自在描述里写清「本卡只处理哪一面」，并用 `associated_with` 连接。

### `奥杜韦文化`

| 卡 | 类型 | 来源文档 |
|---|---|---|
| `term-oldowan-ch01`（奥杜韦文化（Oldowan）） | term | 2026-design-history-ch01-prehistory |
| `culture-oldowan-dryrun`（奥杜韦文化（Oldowan）） | culture | 2026-dryrun-ch01-earliest-tools |

建议：这不是重复，是两类对象同名。按 `boundary-rules.yaml` 的同名消歧规则保留两张，各自在描述里写清「本卡只处理哪一面」，并用 `associated_with` 连接。

### `阿舍利工具`

| 卡 | 类型 | 来源文档 |
|---|---|---|
| `term-acheulean-ch01`（阿舍利工具） | term | 2026-design-history-ch01-prehistory |
| `culture-acheulean-dryrun`（阿舍利文化（Acheulean）） | culture | 2026-dryrun-ch01-earliest-tools |

建议：这不是重复，是两类对象同名。按 `boundary-rules.yaml` 的同名消歧规则保留两张，各自在描述里写清「本卡只处理哪一面」，并用 `associated_with` 连接。

## 同文档 · 同类型

### `mode2`

| 卡 | 类型 | 来源文档 |
|---|---|---|
| `culture-acheulean-dryrun`（阿舍利文化（Acheulean）） | culture | 2026-dryrun-ch01-earliest-tools |
| `term-mode-designation-dryrun`（Mode 标号（石器技术分期）） | term | 2026-dryrun-ch01-earliest-tools |

建议：同一章内建了两张同名卡，通常是分批提取时前后批没通气。合并成一张。

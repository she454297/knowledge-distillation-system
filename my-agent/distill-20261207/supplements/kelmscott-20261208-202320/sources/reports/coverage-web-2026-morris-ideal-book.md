# 源文覆盖报告 · web-2026-morris-ideal-book

> 生成于 2026-12-08 20:25 ｜ 由 `tools/pipeline.py audit` 生成

**这张表回答的问题不是「做了多少张卡」，而是「原文有多少内容被卡片承接了」。**

| 指标 | 值 |
|---|---|
| 块总数 | 30 |
| 其中图版载体块（图片引用/版权署名，不计入分母） | 0 |
| 其中书目块（参考文献列表，不计入分母） | 21 |
| 计入覆盖率的块（≥20 字，且非图版） | 3 |
| 被至少一张卡引用的块 | 0 |
| 未覆盖块 | 3 |
| 未覆盖率 | 100% |
| 未覆盖块中无判定记录 | 0 |
| 卡片数 | 8 |
| 逐字引文总数 | 24 |
| 引文核验失败 | 0 |
| 前言证据（location + original_quote） | 核对 8 条，不在标注块内 0 条 |
| 以本文档为第二来源的并卡 | 0 张 |

> ⚠️ 未覆盖率 100% 超过阈值 25%：有相当篇幅的内容没有进入任何卡片。
> 这不一定是错误（可能是叙述性过渡段落），但必须逐条看过再决定，不能默认无关。

## 各卡引用情况

| 卡片 | 类型 | 引文数 | 引用块数 | 证据状态 |
|---|---|---:|---:|---|
| `idea-morris-ideal-book-contrast` | idea | 3 | 1 | source_backed |
| `idea-morris-ideal-book-edition` | idea | 3 | 1 | source_backed |
| `idea-morris-ideal-book-margins` | idea | 3 | 1 | source_backed |
| `idea-morris-ideal-book-opening` | idea | 3 | 1 | source_backed |
| `idea-morris-ideal-book-ornament` | idea | 3 | 1 | source_backed |
| `idea-morris-ideal-book-paper` | idea | 3 | 1 | source_backed |
| `idea-morris-ideal-book-spacing` | idea | 3 | 1 | source_backed |
| `idea-morris-ideal-book-unornamented` | idea | 3 | 1 | source_backed |

## 未被引用的块（前 40，按字数降序）

这些块要么是过渡叙述/图表说明，要么是被漏掉的知识元。**逐条判定，不许整段默认无关。**

| 块 | 行 | 字数 | 章节 | 开头 |
|---|---|---:|---|---|
| S0028 | 63–63 | 57 | Bibliographical Note > Delivery | 1. 19th June 1893, at the Bibliographica |
| S0030 | 67–67 | 52 | Bibliographical Note > Publication | 1. Transactions of the Bibliographical S |
| S0024 | 55–55 | 23 | Bibliographical Note | ## Bibliographical Note |

## 前言证据与正文引文是两条通道

核对 8 条（每条卡的 `sources[].location` 指向的块范围内，是否真有 `original_quote` 那句话），全部相符。

## 未覆盖块是否逐条判定过

全部 3 个未覆盖块都有判定记录（`manifest.coverage_notes`），结论可回查。


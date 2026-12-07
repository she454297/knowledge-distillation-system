# 源文覆盖报告 · 2026-design-history-ch19-wwi

> 生成于 2026-12-07 20:27 ｜ 由 `tools/pipeline.py audit` 生成

**这张表回答的问题不是「做了多少张卡」，而是「原文有多少内容被卡片承接了」。**

| 指标 | 值 |
|---|---|
| 块总数 | 65 |
| 其中图版载体块（图片引用/版权署名，不计入分母） | 12 |
| 其中书目块（参考文献列表，不计入分母） | 10 |
| 计入覆盖率的块（≥20 字，且非图版） | 30 |
| 被至少一张卡引用的块 | 28 |
| 未覆盖块 | 2 |
| 未覆盖率 | 7% |
| 未覆盖块中无判定记录 | 0 |
| 卡片数 | 45 |
| 逐字引文总数 | 326 |
| 引文核验失败 | 0 |
| 前言证据（location + original_quote） | 核对 45 条，不在标注块内 0 条 |
| 以本文档为第二来源的并卡 | 0 张 |

## 各卡引用情况

| 卡片 | 类型 | 引文数 | 引用块数 | 证据状态 |
|---|---|---:|---:|---|
| `event-wwi-1914-1918-ch19` | event | 13 | 2 | partially_verified |
| `idea-propaganda-two-fronts-ch19` | idea | 10 | 1 | source_backed |
| `work-flagg-i-want-you-ch19` | work | 10 | 3 | source_backed |
| `work-bernhard-war-loan-poster-ch19` | work | 9 | 1 | source_backed |
| `work-christy-navy-poster-ch19` | work | 9 | 1 | source_backed |
| `work-dh4-ch19` | work | 9 | 2 | source_backed |
| `work-holwein-ludendorf-poster-ch19` | work | 9 | 3 | source_backed |
| `work-kitchener-poster-ch19` | work | 9 | 1 | source_backed |
| `work-mark-i-tank-ch19` | work | 9 | 2 | source_backed |
| `work-vickers-machine-gun-ch19` | work | 9 | 1 | source_backed |
| `work-breguet-14-ch19` | work | 8 | 1 | source_backed |
| `work-erdt-u-boat-poster-ch19` | work | 8 | 1 | source_backed |
| `work-junkers-j1-ch19` | work | 8 | 2 | source_backed |
| `work-long-max-ch19` | work | 8 | 2 | source_backed |
| `work-lumley-daddy-ch19` | work | 8 | 1 | source_backed |
| `work-nieuport-11-ch19` | work | 8 | 1 | source_backed |
| `work-r80-airship-ch19` | work | 8 | 1 | source_backed |
| `work-ua-submarine-ch19` | work | 8 | 1 | source_backed |
| `work-zeppelin-ch19` | work | 8 | 2 | source_backed |
| `idea-submarine-warfare-ch19` | idea | 7 | 1 | source_backed |
| `institution-british-propaganda-ch19` | institution | 7 | 1 | source_backed |
| `person-breguet-ch19` | person | 7 | 2 | partially_verified |
| `person-creel-ch19` | person | 7 | 1 | partially_verified |
| `person-de-havilland-ch19` | person | 7 | 2 | partially_verified |
| `person-gibson-charles-ch19` | person | 7 | 1 | source_backed |
| `person-masterman-ch19` | person | 7 | 1 | source_backed |
| `person-wallis-ch19` | person | 7 | 1 | partially_verified |
| `term-propaganda-ch19` | term | 7 | 1 | partially_verified |
| `work-big-bertha-ch19` | work | 7 | 1 | source_backed |
| `idea-german-blackletter-ch19` | idea | 6 | 1 | source_backed |
| `idea-hate-imagery-ch19` | idea | 6 | 1 | source_backed |
| `idea-interrupter-gear-ch19` | idea | 6 | 2 | source_backed |
| `idea-tank-usability-ch19` | idea | 6 | 1 | source_backed |
| `institution-cpi-ch19` | institution | 6 | 1 | source_backed |
| `institution-fokker-ch19` | institution | 6 | 2 | source_backed |
| `institution-krupp-ch19` | institution | 6 | 1 | source_backed |
| `institution-vickers-ch19` | institution | 6 | 2 | source_backed |
| `person-zeppelin-ch19` | person | 6 | 1 | partially_verified |
| `idea-mechanized-war-ch19` | idea | 5 | 2 | source_backed |
| `idea-posters-apart-from-avantgarde-ch19` | idea | 5 | 1 | source_backed |
| `idea-trench-warfare-ch19` | idea | 5 | 1 | source_backed |
| `institution-recruiting-committee-ch19` | institution | 5 | 1 | source_backed |
| `person-biro-ch19` | person | 5 | 1 | source_backed |
| `person-remarque-ch19` | person | 5 | 1 | partially_verified |
| `idea-air-war-shift-ch19` | idea | 4 | 2 | source_backed |

## 未被引用的块（前 40，按字数降序）

这些块要么是过渡叙述/图表说明，要么是被漏掉的知识元。**逐条判定，不许整段默认无关。**

| 块 | 行 | 字数 | 章节 | 开头 |
|---|---|---:|---|---|
| S0052 | 110–110 | 562 | 文献综述 | 目前有大量关于第一次世界大战的宣传海报。在这些文献中，关于海报的有莫里斯·里卡兹 |
| S0051 | 108–108 | 412 | 文献综述 | 有关第一次世界大战武器的资料来源众多。例如，有多家网站致力于关注第一次世界大战的 |

## 前言证据与正文引文是两条通道

核对 45 条（每条卡的 `sources[].location` 指向的块范围内，是否真有 `original_quote` 那句话），全部相符。

## 未覆盖块是否逐条判定过

全部 2 个未覆盖块都有判定记录（`manifest.coverage_notes`），结论可回查。


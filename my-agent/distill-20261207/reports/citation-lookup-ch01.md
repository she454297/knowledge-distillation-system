# 书目补全外派提示词（第一章 史前时代）

> **已作废（2026-12-03 19:40）**：书目已由随书 PDF 目录页与作者序认定，见 `reports/citation-filled.md`。
> 本文件保留作为当时的推理记录，不再发送给外部模型。真正需要外部核实的只剩「整卷译者名单与出版月份」，
> 那份短提示词在 `citation-filled.md` 第七节。

用途：把这段文字整段复制给另一个可联网的大模型，收回 JSON 后填进
`sources/2026-design-history-ch01-prehistory/manifest.json` 的 `citation` / `citation_status`，
再 `python tools/pipeline.py compose --doc 2026-design-history-ch01-prehistory --batch <NN> --update` 逐批重跑。

以下为提示词正文（分隔线之间）。

---

你是一名书目考据助手。下面是一本设计史著作某一章的中文正文片段，但书名、作者、译者、出版社、版次、年份、页码全部缺失。请查证并补全这些书目信息。

## 一、已知线索（全部摘自原文，未做任何改写）

章节标题：第 1 章 史前时代

小节标题（按出现顺序）：简介 / 语言的发端 / 石器时代的迁徙 / 最早的工具 / 洞穴和岩石绘画 / 参考文献 / 文献综述

正文规模：中文约 9,600 字，切分为 62 个段落与图注块。

插图编号：图 1.01 至图 1.05（每幅图下另有一行「版权信息：」署名）。图 1.04 的图注在本稿中断页丢失，属载体缺损，不是原书没有。

- 图 1.01：玛卡龚杜雷（Melka Kunrure）出土的奥杜韦文化砍斫器，埃塞俄比亚。
- 图 1.02：阿舍利手斧，公元前 500,000 至公元前 300,000 年间。
- 图 1.03：奥瑞纳 Mode4 工具，公元前 37,000 至公元前 28,000 年间。
- 图 1.05：陶制炊具，早期绳文文化时期，约公元前 5000 年。

图版署名（能反映图源，常与特定版本或图库授权对应）：

- Didier Descouens/Wikimedia Commons（出现 3 次）
- Portable Antiquities Scheme, Foreman
- The Trustees of the British Museum

本章末尾的「参考文献 / 文献综述」只列 4 种外文著作，说明本书正文的史前部分主要依据通史与艺术史，而不是专门的设计史专著：

- Honour, Hugh and John Fleming. The Visual Arts: A History, 4th ed. Englewood Cliffs, NJ: Prentice-Hall, 1995.
- Ponting, Clive. World History: A New Perspective. London: Chatto & Windus, 2000.
- Roberts, J. M. History of the World. New York: Oxford University Press, 1993.
- Stokstad, Marilyn. Art History. New York: Harry N. Abrams, 1995.

文中被引述（属作者引述，非本书）：刘易斯·芒福德《人类进化过程》（The Transformations of Man）。

可用于版本比对的三段原文，请拿去与你找到的版本逐字核对：

A. 我们现今已知的悠久的设计历程源于第一个工具制造者，他是我们人类的祖先，被称为“能人”（Homo habilis），这一物种生存在260万年到170万年前的旧石器时代早期。

B. 如同我们将工具制造视作最初的设计活动形式一样，我们也可以将最早的音标符号置入相同的思考模式，不仅将其视作后来出现的符号系统的先驱，亦作为创造公共交流工具的初始尝试。

C. 笔者拥护后者的理论，所以开始用一个章节展开以新石器时期定居生活为起点的史前史叙述。

另外两个体例特征：作者以「笔者」自称行文；每章末尾固定分设「参考文献」与「文献综述」两节。

## 二、判定规则（务必遵守）

1. 不得编造。宁可写 null，也不要给一个「看起来合理」的书名、译者或页码。
2. 每个非 null 字段都要有可核查来源：ISBN、出版社或书店页面、WorldCat、国家图书馆 OPAC、豆瓣读书、Google Books 等，并给出链接或可检索的出处。
3. 分清「确认」与「推测」。推测值只能放在 candidates 里，不许填进 book 的正式字段。
4. 必须做版本比对。用 A、B、C 三段核对：若找到的版本没有这三句、或措辞明显不同，说明可能是另一译本、节选本或改写版，请在 version_check 里写出差异，并把 confidence 降一级。
5. 页码必须是「第一章在本版中的起止页」。查不到就 null，不要按章节字数估算。
6. 若无法确定是哪本书，identification.status 填 ambiguous，列 2–3 个候选，分别说明与本稿吻合处与不合处。不要为了交差硬选一个。
7. 若你无法联网检索，请在 reasoning 里明说，并把所有需要外部核实的字段置 null。

## 三、输出格式

只输出一个 JSON 对象，不要任何解释性前言或结语，不要用 Markdown 代码块包裹。

{
  "identification": {
    "status": "confirmed | probable | ambiguous | not_found",
    "confidence": "high | medium | low",
    "reasoning": "两三句话说明判定依据"
  },
  "book": {
    "title_zh": null,
    "title_original": null,
    "author": [{"name_zh": null, "name_original": null, "role": "author"}],
    "translator": [{"name_zh": null, "name_original": null}],
    "publisher_zh": null,
    "publisher_original": null,
    "place": null,
    "edition": null,
    "year": null,
    "original_year": null,
    "isbn": null,
    "chapter": "第一章 史前时代",
    "chapter_pages": "起页–止页",
    "total_pages": null,
    "series": null
  },
  "citation_chicago_zh": null,
  "version_check": {
    "matched": "all | partial | none | not_checked",
    "A": "找到的版本中的对应句，逐字抄录；没有就写 null",
    "B": "同上",
    "C": "同上",
    "note": "与原稿的差异：措辞、删节、图号编排、小节标题"
  },
  "evidence": [
    {"field": "title_zh", "value": "填的值", "source": "URL 或可检索出处", "quote": "该页面上能看到的原文"}
  ],
  "unverified": ["isbn", "chapter_pages"],
  "candidates": [
    {"title": null, "author": null, "why": "与本稿吻合处", "against": "不合处"}
  ],
  "notes": null
}

citation_chicago_zh 按下面这一种格式拼接，不要另创格式（本知识库统一用它回访原书）：

作者. 《书名》. 译者译. 出版地: 出版社, 出版年: 起页–止页.

若某一段确实不存在（例如中文原创著作没有译者），该段整段省略，不要写「无」或「佚名」。

## 四、最后一句

这份书目要用来给几百条逐字引文做可回访的落脚点。一条编造的书名会让所有这些引文失去可核查性，比「查不到」糟糕得多。查不到，就写 null，并把字段名放进 unverified。

---

## 收回后怎么用（我自己看的，不用发出去）

1. 取 `book` 与 `citation_chicago_zh` 填进 manifest 的 `citation`，删掉 `citation_missing`，`citation_status` 改 `complete`。
2. 若 `version_check.matched` 不是 `all`，manifest 加一条 `defects`，注明「本稿与所标版本存在措辞差异」，卡片 `confidence` 不升。
3. 逐批重跑 compose（`--update`），再 `adapt.py check` / `flow.py run` / `pipeline.py audit` 复验。

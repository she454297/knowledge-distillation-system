# 来源区（只读）

第三步的设计史章节放这里，每个来源一个目录：

```text
sources/<doc-id>/
  raw.md            原文，utf-8，不改写、不删节、不改标点
  manifest.json     书目（citation 必填）、原文 hash、块数
  blocks.jsonl      切块结果：块号 / 行号 / 字符数 / 哈希 / 原文
  candidates.jsonl  正则候选（只提供线索）
  prompts/          batch-NN.md（自足提示词）+ index.json + schema.json
  extract/          batch-NN.json（模型产出，须符合 schema）
  rejects.jsonl     被闸门拦下的单元与逐条原因
```

`doc-id` 形如 `2026-某书-slug`；网页捕获用 `web-YYYY-keyword`。
本目录只追加，不改写、不删除。

## 三条不变式

1. **`raw.md` 一旦摄入就不再改。** 块号是按原文顺序生成的，改一个字，历史卡片的引文就会全部失效。
   原文确需修订时，换一个新 `doc-id` 重新摄入，旧 doc 保留。
2. **`manifest.json` 的 `citation` 必填。** 没有书目的卡片无法回访，`compose` 会拒绝生成。
3. **`extract/` 里的 JSON 是模型产出，不是事实。** 它必须过 `compose` 的四道闸才算数；
   被拒的单元留在 `rejects.jsonl` 里不删——那些是「模型在这里编了」的现场记录，
   比通过的卡更有诊断价值。

## 一条提醒

`sources/` 是证据层，`cards/` 是结论层。不要在 `raw.md` 里做任何标注、加粗、批注，
或用「（重点）」这类记号——原文一旦被动过，引文比对就不再是独立校验，而变成自证。

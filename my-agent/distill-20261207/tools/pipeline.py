#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
my-agent / pipeline.py —— 第二步：把原文自动适配成具体的知识元

五道工序，每道都落盘、都可单独重跑、都不依赖上一道的内存状态：

    raw.md ──ingest──> blocks.jsonl      按段切块，块号 + 行号 + 哈希
           ──mine────> candidates.jsonl  机械候选：只提供线索，不作判定
           ──prompt──> prompts/batch-NN.md + schema.json  自足的提取提示词
           ──compose─> cards/<type>/<id>.md + rejects.jsonl  过闸才落卡
           ──audit───> reports/coverage-<doc>.md  源文覆盖与证据核验

铁律（与第一步一致，但在这里落地为可执行判定）
    脚本不判断「这是什么」「这重要不重要」，那是语义裁决，永远留给读原文的人。
    脚本只判断三件机械的事：
      1. 这个值有没有指回某个块的逐字引文？引文真在该块里吗？
      2. 值里的数字在引文里有没有？
      3. 类型、子类、字段、谓词、端点是否都在注册表里？
    任一条过不去，这张卡不写盘——不是打标记，是不生成。

用法
    python tools/pipeline.py ingest   --doc <doc-id>
    python tools/pipeline.py mine     --doc <doc-id>
    python tools/pipeline.py prompt   --doc <doc-id>
    python tools/pipeline.py compose  --doc <doc-id> [--out cards]
    python tools/pipeline.py audit    --doc <doc-id> [--out cards]
    python tools/pipeline.py protocol                 # 生成提取协议文档
    python tools/pipeline.py selftest                 # 全链路自测（合成语料，非史实）
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("需要 PyYAML：python -m pip install pyyaml")

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import adapt  # noqa: E402  复用注册表加载与卡片解析，避免两套实现漂移

for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

REG = ROOT / "registry"
GEN = ROOT / "generated"
REPORTS = ROOT / "reports"
FIXTURES = ROOT / "fixtures"
BOOKS = REG / "books.yaml"


# ── 书目表：章页只写一次，各章按需生成 ────────────────────────
def load_books() -> dict:
    if not BOOKS.exists():
        sys.exit(f"缺少书目登记表：{BOOKS}")
    d = yaml.safe_load(BOOKS.read_text(encoding="utf-8")) or {}
    return {b["book_id"]: b for b in (d.get("books") or []) if b.get("book_id")}


def citation_for(book_id: str, vol: int, chapter=None) -> dict:
    """按书目表拼出某一章的书目串。章页取自纸质书目录，不由字数估算。

    这样做是为了防一件事：同一本书被写进 18 个章 manifest，手抄 18 遍就有 18 个可能打错的版本，
    而「第 3 章从 061 起」这种事实会散在各处、无人对账。
    """
    books = load_books()
    b = books.get(book_id)
    if not b:
        sys.exit(f"书目表里没有 {book_id}；现有：{'、'.join(sorted(books)) or '（空）'}")
    v = next((x for x in (b.get("volumes") or []) if x.get("vol") == vol), None)
    if not v:
        sys.exit(f"{book_id} 没有第 {vol} 卷；现有："
                 f"{'、'.join(str(x.get('vol')) for x in (b.get('volumes') or []))}")
    ctx = {
        "authors": "、".join(a["name_zh"] for a in (b.get("authors") or []) if a.get("name_zh")),
        "title": b.get("title_zh") or "",
        "vol": vol,
        "vol_title": v.get("title_suffix") or "",
        "translators": "、".join(b.get("translators") or []),
        "place": b.get("place") or "",
        "publisher": b.get("publisher_zh") or "",
        "year": b.get("year") or "",
    }
    rows = []
    for c in (v.get("chapters") or []):
        if chapter is not None and c.get("chapter") != chapter:
            continue
        pages = f"{c['start']:03d}–{c['end']:03d}"
        rows.append({"no": c.get("chapter"), "title": c.get("title"), "pages": pages,
                     "pdf_pages": c.get("pdf_pages"), "gap": c.get("gap", 0),
                     "doc_id": c.get("doc_id"), "status": c.get("status"),
                     "citation": b["citation_template"].format(pages=pages, **ctx)})
    if chapter is not None and not rows:
        sys.exit(f"第 {vol} 卷没有第 {chapter} 章")
    return {"book": b, "vol": v, "rows": rows}


# ── 基础工具 ──────────────────────────────────────────────────
def sources_root(args=None) -> Path:
    if args is not None and getattr(args, "sources", None):
        return Path(args.sources)
    return ROOT / "sources"


def blocks_in_note(s: str) -> set:
    """从 coverage_notes 的 block 字段里取块号，支持 S0057 与 S0001–S0018 两种写法。"""
    out = set()
    for m in re.finditer(r"S(\d{4})(?:\s*[–\-]\s*S?(\d{4}))?", s or ""):
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        for i in range(a, b + 1):
            out.add(f"S{i:04d}")
    return out


def mentions_file(sroot: Path) -> Path:
    """mentions 台账也跟着来源走。

    这是同一个越界问题的第四个出口（前三个是卡区、报告、提示词）：沙箱里跑 compose，
    「为什么这件事不建卡」的决定却写进了正式 mentions.csv。2026-12-03 对账发现，
    正式台账 35 行里有 10 行来自 sources-dryrun 那次演练——只因为这一行默认写死了 ROOT。
    正式库仍用根目录的全局台账（两章共用一份，便于横向看哪些实体被反复放弃），
    非默认来源则落到它自己旁边，与 cards_root 同一条规则。
    """
    if sroot.resolve() != (ROOT / "sources").resolve():
        return sroot / "mentions.csv"
    return ROOT / "mentions.csv"


def cards_root(args=None) -> Path:
    """卡区跟着来源走。

    起因是一次真实的越界：用 --sources sources-dryrun 在沙箱里跑 compose，
    卡片却写进了正式 cards/，因为这里原先只认 ROOT/"cards"。
    规则与 flow.py 的 set_cards 一致：--out 优先；来源不在默认 sources/ 下时，
    卡区放到它旁边——「在哪儿做实验」与「成果存哪儿」不能脱钩。
    """
    if args is not None and getattr(args, "out", None):
        return Path(args.out)
    s = sources_root(args)
    if s.resolve() != (ROOT / "sources").resolve():
        return s / "cards"
    return ROOT / "cards"


def read_jsonl(path: Path) -> list:
    if not path.exists():
        return []
    out = []
    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def write_jsonl(path: Path, rows: list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def sha1(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()


_TRANS = str.maketrans({
    "“": '"', "”": '"', "„": '"', "‟": '"',
    "‘": "'", "’": "'", "‚": "'",
    "—": "-", "–": "-", "－": "-", "―": "-",
})


def norm_text(s: str) -> str:
    """引文比对用的归一：全半角、空白、引号、破折号都不该造成假失败。"""
    if not s:
        return ""
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("\u3000", "")
    s = re.sub(r"\s+", "", s)
    return s.translate(_TRANS)


def load_grammar() -> dict:
    p = REG / "evidence-grammar.yaml"
    return yaml.safe_load(p.read_text(encoding="utf-8")) if p.exists() else {}


def cite_regex(g: dict) -> re.Pattern:
    pat = (g.get("cite") or {}).get("regex") or r"\[(?:([A-Za-z0-9_\-]+)#)?(S\d{4})\]\s*[「『]([^」』]{1,400})[」』]"
    return re.compile(pat)


def block_file(sroot: Path, doc_id: str) -> Path:
    return sroot / doc_id / "blocks.jsonl"


def load_blocks(sroot: Path, doc_id: str) -> dict:
    return {b["id"]: b for b in read_jsonl(block_file(sroot, doc_id))}


# ── 1. ingest：切块 ──────────────────────────────────────────
HEAD_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
TABLE_RE = re.compile(r"^\s*\|")
LIST_RE = re.compile(r"^\s*(?:[-*+]\s|\d+[.)]\s)")
# 图版载体行：图片引用与版权署名。它们不是文字证据，单独成块并从覆盖率分母剔除，
# 否则每张插图都会变成一个占了字数却永远无法被引用的「未覆盖块」。
FIG_RE = re.compile(r"^!\[[^\]]*\]\([^)]*\)\s*$")
CREDIT_RE = re.compile(r"^版权信息\s*[：:]")
# 书目区：只用来给块贴标签（不作出卡证据），不参与覆盖率分母。
# 三条机械特征任一命中即算，再用「几乎不含中文正文」兜一道，避免误伤正文里提到的书名。
BIB_RE = re.compile(
    r"^(?:著作|参考文献|参考书目|书目|Bibliography|References)\b"
    r"|^[A-Z][A-Za-z’'\-]+,\s+[A-Z][a-z]*\.?"    # 西文书目「姓, 名.」
    r"|(?:Press|Publishers|Prentice|Publishing|Publications)[^\n]{0,60}?(?:1[5-9]\d{2}|20\d{2})"
)
CJK_RE = re.compile(r"[\u4e00-\u9fff]")


def is_bibliography(section: list, line: str) -> bool:
    if len(CJK_RE.findall(line)) >= 20:      # 有实打实的中文正文，就不是书目行
        return False
    # 整块一个汉字都没有、又有成串拉丁字母：这是 OCR 把书目条目断页切开后掉了队的那半截。
    # 只用「节名含参考文献」判不够——同级的「著作」「论文」「网络资料」会把节名顶掉，
    # 断页后半段就落在「论文」节下，认不出来。中文正文段落不可能整段没有一个汉字，
    # 所以这条不会误伤「文献综述」那种夹着大量英文书名的中文段落。
    if not CJK_RE.search(line) and len(line) >= 20 and re.search(r"[A-Za-z]{3}", line):
        return True
    if any(("参考文献" in t) or ("书目" in t) or ("Bibliography" in t) for _, t in section):
        return True
    return bool(BIB_RE.search(line))


def chunk_text(text: str, max_chars: int) -> list:
    if len(text) <= max_chars:
        return [text]
    parts, buf = [], ""
    for seg in re.split(r"(?<=[。！？；!?;])", text):
        if not seg:
            continue
        if len(buf) + len(seg) <= max_chars:
            buf += seg
            continue
        if buf:
            parts.append(buf)
            buf = ""
        while len(seg) > max_chars:
            parts.append(seg[:max_chars])
            seg = seg[max_chars:]
        buf = seg
    if buf:
        parts.append(buf)
    return [p.strip() for p in parts if p.strip()]


def table_chunks(texts: list, max_chars: int) -> list:
    body = "\n".join(texts)
    if len(body) <= max_chars:
        return [body]
    header, rows = texts[:2], texts[2:]
    if not rows:
        return chunk_text(body, max_chars)
    out, buf, cur = [], [], len("\n".join(header))
    for r in rows:
        if buf and cur + len(r) > max_chars:
            out.append("\n".join(header + buf))
            buf, cur = [], len("\n".join(header))
        buf.append(r)
        cur += len(r) + 1
    if buf:
        out.append("\n".join(header + buf))
    return out or [body]


def split_blocks(text: str, doc_id: str, max_chars: int = 1200) -> list:
    lines = text.splitlines()
    blocks, section = [], []
    cur = None
    counter = 0

    def emit(kind, texts, l0, l1):
        nonlocal counter
        body = "\n".join(texts).strip()
        if not body:
            return
        pieces = table_chunks(texts, max_chars) if kind == "table" else chunk_text(body, max_chars)
        for piece in pieces:
            counter += 1
            blocks.append({
                "id": f"S{counter:04d}",
                "doc_id": doc_id,
                "kind": kind,
                "section": " > ".join(t for _, t in section),
                "lines": [l0, l1],
                "chars": len(piece),
                "sha1": sha1(piece)[:12],
                "text": piece,
            })

    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            if cur:
                emit(cur["kind"], cur["texts"], cur["l0"], i)
                cur = None
            i += 1
            continue
        m = HEAD_RE.match(stripped)
        if m:
            if cur:
                emit(cur["kind"], cur["texts"], cur["l0"], i)
                cur = None
            level, title = len(m.group(1)), m.group(2)
            # 这本书的节标题印成「· 美索不达米亚」，项目符号混在标题文字里。
            # 不剥掉的话，报告与卡片的 section 会一路带着「· 」。
            title = re.sub(r"^[·•]\s*", "", title).strip() or title
            # 标题栈存 (层级, 标题)：先弹掉同级与更深的旧标题，再压入自己。
            # 只按个数修剪会在缺少 h1 的文档里把每个 h2 都挂到上一个 h2 底下。
            # H1 不进栈：这本书的 h1 只有章题（「# 第 4 章 中世纪欧洲和伊斯兰世界」），
            # 压进栈会让每个小节都变成「第 4 章 … > 中世纪欧洲」，主题名一路带着章题；
            # 扫描件里还常有装饰性的 h1（第 4 章开头就有一段阿拉伯文被识别成 h1），
            # 它会把后面的小节整片改挂到自己名下。h1 仍然成块，只是不参与分节。
            if level > 1:
                section = [(lv, t) for (lv, t) in section if lv < level] + [(level, title)]
            emit("heading", [stripped], i + 1, i + 1)
            i += 1
            continue
        # 图版载体行：先收掉正在累积的段落，再让它单独成块
        fk = "figure" if FIG_RE.match(stripped) else ("credit" if CREDIT_RE.match(stripped) else "")
        if fk:
            if cur:
                emit(cur["kind"], cur["texts"], cur["l0"], i)
                cur = None
            emit(fk, [stripped], i + 1, i + 1)
            i += 1
            continue
        kind = ("table" if TABLE_RE.match(line)
                else "list" if LIST_RE.match(line)
                else "bibliography" if is_bibliography(section, stripped)
                else "para")
        if cur and cur["kind"] == kind:
            cur["texts"].append(line)
            i += 1
            continue
        if cur:
            emit(cur["kind"], cur["texts"], cur["l0"], i)
        cur = {"kind": kind, "texts": [line], "l0": i + 1}
        i += 1
    if cur:
        emit(cur["kind"], cur["texts"], cur["l0"], len(lines))
    return blocks


def ingest_doc(doc: str, sroot: Path, max_chars: int = 1200, force: bool = False) -> dict:
    d = sroot / doc
    raw = d / "raw.md"
    if not raw.exists():
        sys.exit(f"找不到原文：{raw}\n请把章节文本存为 utf-8 的 raw.md，不改写、不删节。")
    text = raw.read_text(encoding="utf-8")

    # 原文一动，块号就整体位移，所有历史引文会静默指向别处——这比报错危险得多。
    mp0 = d / "manifest.json"
    if mp0.exists() and (d / "blocks.jsonl").exists() and not force:
        old = json.loads(mp0.read_text(encoding="utf-8")).get("raw_sha1")
        if old and old != sha1(text)[:12]:
            sys.exit(
                f"{doc} 的 raw.md 已改动（{old} → {sha1(text)[:12]}），但已有 blocks.jsonl。\n"
                f"重切会重排块号，使所有已落盘卡片的引文静默失效。\n"
                f"正确处理：换新 doc_id 重新摄入，把改动当作一次新的来源版本；\n"
                f"确需原地重切请加 --force，并接受历史引文需全部重核。"
            )

    blocks = split_blocks(text, doc, max_chars)
    for b in blocks:
        b["doc_sha1"] = sha1(text)[:12]
    write_jsonl(d / "blocks.jsonl", blocks)

    manifest = {}
    mp = d / "manifest.json"
    if mp.exists():
        manifest = json.loads(mp.read_text(encoding="utf-8"))
    manifest.setdefault("doc_id", doc)
    manifest.setdefault("citation", "")
    manifest.update({
        "raw_sha1": sha1(text)[:12],
        "chars": len(text),
        "blocks": len(blocks),
        "ingested": dt.date.today().isoformat(),
    })
    write_json(mp, manifest)

    kinds = {}
    for b in blocks:
        kinds[b["kind"]] = kinds.get(b["kind"], 0) + 1
    return {"blocks": len(blocks), "chars": len(text), "kinds": kinds, "sections": sorted({b["section"] for b in blocks if b["section"]})}


# ── 2. mine：机械候选 ────────────────────────────────────────
def load_patterns() -> list:
    p = REG / "mention-patterns.yaml"
    if not p.exists():
        return []
    return yaml.safe_load(p.read_text(encoding="utf-8")).get("patterns", [])


def mine_doc(doc: str, sroot: Path) -> dict:
    blocks = read_jsonl(block_file(sroot, doc))
    if not blocks:
        sys.exit(f"{doc} 还没有 blocks.jsonl，先跑 ingest。")
    patterns = load_patterns()
    compiled = [(p, re.compile(p["regex"])) for p in patterns]

    hits = {}
    for b in blocks:
        for p, rx in compiled:
            for m in rx.finditer(b["text"]):
                surface = m.group(0).strip()
                key = (p["kind"], p["hint"], surface)
                rec = hits.setdefault(key, {
                    "surface": surface, "kind": p["kind"], "hint_type": p["hint"],
                    "patterns": [], "count": 0, "blocks": [],
                })
                rec["count"] += 1
                if p["key"] not in rec["patterns"]:
                    rec["patterns"].append(p["key"])
                if b["id"] not in rec["blocks"]:
                    rec["blocks"].append(b["id"])

    rows = sorted(hits.values(), key=lambda r: (r["kind"] != "entity", r["hint_type"] or "", -r["count"], r["surface"]))
    for r in rows:
        r["note"] = "hint 仅为线索，类型须按判定顺序判定"
    write_jsonl(sroot / doc / "candidates.jsonl", rows)

    per_hint = {}
    for r in rows:
        if r["kind"] == "entity":
            per_hint[r["hint_type"] or "?"] = per_hint.get(r["hint_type"] or "?", 0) + 1
    return {
        "entities": sum(1 for r in rows if r["kind"] == "entity"),
        "signals": sum(1 for r in rows if r["kind"] == "signal"),
        "per_hint": per_hint,
    }


# ── 3. prompt：自足的提取提示词 ──────────────────────────────
def decision_digest(reg: dict) -> str:
    lines = []
    for s in reg["types"]["decision_order"]:
        if "then" in s:
            lines.append(f"{s['step']}. {s['ask']}  →  {s['then']}")
        else:
            parts = []
            for b in s["branches"]:
                if isinstance(b, dict):
                    label, tgt = next(iter(b.items()))
                    parts.append(f"{label} → {tgt}")
                else:
                    parts.append(str(b))
            lines.append(f"{s['step']}. {s['ask']}")
            lines.append("   " + "；".join(parts))
    return "\n".join(lines)


def admission_digest(reg: dict) -> str:
    lines = [f"- {q['key']} {q['zh']}：{q['ask']}" for q in reg["types"]["admission"]["questions"]]
    lines.append("四问全真才建卡；任一为假 → 只写进 mentions，不建卡。")
    lines.append("注意：" + "；".join(reg["types"]["admission"]["cautions"]) + "。")
    return "\n".join(lines)


def field_digest(reg: dict) -> str:
    out = []
    for k, t in adapt.type_index(reg).items():
        if t.get("status") != "active":
            continue
        fm = adapt.field_map(reg, k)
        must = [f for f in fm.values() if f["req"] == "must"]
        cond = [f for f in fm.values() if f["req"] == "cond"]
        out.append(f"### {k}（{t['zh']}） 判定：{t['test']}")
        out.append("子类：" + "、".join(s["key"] for s in t["sub_types"]))
        out.append("必填（缺一不可，无值也要写行）：")
        for f in must:
            out.append(f"  - {f['key']}（{f['zh']}）：{f['def']}")
        if cond:
            out.append("条件（来源有则填，不适用写 not_applicable + reason）：")
            out.append("  " + "；".join(f"{f['key']}（{f['zh']}）" for f in cond))
        out.append("")
    dormant = [t["zh"] for t in adapt.type_index(reg).values() if t.get("status") != "active"]
    if dormant:
        out.append(f"休眠类型（本批不得使用，除来源确实以其为研究对象）：{'、'.join(dormant)}")
    return "\n".join(out)


def predicate_digest(reg: dict) -> str:
    lines = []
    for p in reg["rels"]["predicates"]:
        lines.append(f"- {p['key']}（{p['zh']}）：{'+'.join(p['subject'])} → {'+'.join(p['object'])}")
    return "\n".join(lines)


def state_digest(reg: dict) -> str:
    vw = reg["states"].get("value_when_empty", {})
    lines = []
    for s in reg["states"]["states"]:
        empty = vw.get(s["key"])
        token = s.get("token")
        req = f"证据须含 `{token}: …`" if token else "证据须含逐字引文"
        tail = f"；无值时写 {empty}" if empty else "；必须有实值"
        lines.append(f"- {s['key']}（{s['zh']}）：{s['meaning']} {req}{tail}；禁止：{s['forbid']}")
    return "\n".join(lines)


def build_schema(reg: dict) -> dict:
    ti = adapt.type_index(reg)
    return {
        "$schema": "http://json-schema.org/draft-07/schema#",
        "title": "my-agent 知识元提取批次",
        "type": "object",
        "required": ["doc_id", "batch", "units"],
        "properties": {
            "doc_id": {"type": "string"},
            "batch": {"type": "string"},
            "units": {"type": "array", "items": {"$ref": "#/definitions/unit"}},
            "mentions": {"type": "array", "items": {"$ref": "#/definitions/mention"}},
        },
        "definitions": {
            "unit": {
                "type": "object",
                "required": ["admission", "type", "sub_type", "role", "title", "description", "fields", "relations"],
                "properties": {
                    "admission": {
                        "type": "object",
                        "required": ["a1", "a2", "a3", "a4"],
                        "properties": {k: {"type": "boolean"} for k in ("a1", "a2", "a3", "a4")},
                    },
                    "type": {"type": "string", "enum": [k for k, t in ti.items() if t.get("status") == "active"]},
                    "sub_type": {"type": "string"},
                    "role": {"type": "string", "enum": [r["key"] for r in reg["types"]["roles"]["admittable"]]},
                    "id": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]{2,60}$"},
                    "title": {"type": "string", "minLength": 1},
                    "aliases": {"type": "array", "items": {"type": "string"}},
                    "description": {"type": "string", "minLength": 10},
                    "fields": {"type": "array", "items": {"$ref": "#/definitions/field"}},
                    "relations": {"type": "array", "items": {"$ref": "#/definitions/relation"}},
                    "significance": {"type": "string"},
                    "questions": {"type": "string"},
                    "verification": {"type": "string"},
                    "anchor_quote": {"type": "string"},
                },
                # sub_type 原来只写 type: string，等于把「受控子类」这句话交给模型自觉。
                # adapt 落卡时会拒（`子类 x 不在 y 的受控表内`），但那是整批打回之后才知道。
                # 这里按类型把枚举写进 schema，模型自己就能在提交前发现写错。
                "allOf": [
                    {
                        "if": {"properties": {"type": {"const": k}}, "required": ["type"]},
                        "then": {"properties": {"sub_type": {
                            "enum": [s["key"] for s in t["sub_types"]]}}},
                    }
                    for k, t in ti.items()
                    if t.get("status") == "active" and t.get("sub_types")
                ],
            },
            "field": {
                "type": "object",
                "required": ["key", "state"],
                "properties": {
                    "key": {"type": "string"},
                    "value": {"type": "string"},
                    "state": {"type": "string", "enum": [s["key"] for s in reg["states"]["states"]]},
                    "evidence": {"type": "array", "items": {"$ref": "#/definitions/cite"}},
                    "basis": {"type": "string"},
                    "conflict": {"type": "string"},
                    "scope": {"type": "string"},
                    "reason": {"type": "string"},
                    "trigger": {"type": "string"},
                    "note": {"type": "string"},
                },
            },
            "cite": {
                "type": "object",
                "required": ["block", "quote"],
                "properties": {
                    "block": {"type": "string", "pattern": "^S\\d{4}$"},
                    "quote": {"type": "string", "minLength": 6},
                },
            },
            "relation": {
                "type": "object",
                "required": ["predicate", "scope", "evidence"],
                "properties": {
                    "predicate": {"type": "string"},
                    "target": {"type": "string"},
                    "target_title": {"type": "string"},
                    "scope": {"type": "string"},
                    "evidence": {"type": "array", "items": {"$ref": "#/definitions/cite"}},
                },
            },
            "mention": {
                "type": "object",
                "required": ["surface", "block", "reason"],
                "properties": {
                    "surface": {"type": "string"},
                    "block": {"type": "string"},
                    "reason": {"type": "string"},
                },
            },
        },
    }


# 提示词正文里出现哪些类型、子类、必填字段、谓词、值状态，全部由这四份注册表决定。
# 改其中任何一份，已生成的提示词就过时了；而过时的提示词从外观看不出任何区别。
REGISTRY_PROMPT_FILES = ("ku-types.yaml", "ku-fields.yaml", "relation-types.yaml", "value-states.yaml")


def registry_fingerprint() -> dict:
    """注册表版本 + 指纹。

    为什么要指纹：2026-12-03 发现 ch01 的 7 份提示词是 0.1.0 时代生成的（person 还没有
    scholar 子类），ch02 的 9 份是 0.2.0（有 scholar、没有 archaeological_culture）——
    两份提示词差了整整一代，文件本身却看不出任何差别。光记版本号也不够：手改 yaml 不升版本，
    提示词照样过期。所以按文件内容算指纹，写进抬头。
    """
    h = hashlib.sha1()
    for name in REGISTRY_PROMPT_FILES:
        p = REG / name
        h.update(name.encode("utf-8"))
        h.update(p.read_bytes() if p.exists() else b"")
    ver = "?"
    tp = REG / "ku-types.yaml"
    if tp.exists():
        m = re.search(r"^# 版本：(\S+)", tp.read_text(encoding="utf-8"), re.M)
        if m:
            ver = m.group(1)
    return {"version": ver, "digest": h.hexdigest()[:12]}


def prompt_fingerprints(doc: str, sroot: Path) -> dict:
    """每份提示词抬头里写着的注册表指纹。旧格式没有这一行 → None（不是「一致」）。"""
    outdir = sroot / doc / "prompts"
    out = {}
    if not outdir.exists():
        return out
    for p in sorted(outdir.glob("batch-*.md")):
        head = p.read_text(encoding="utf-8")[:800]
        m = re.search(r"digest ([0-9a-f]{12})", head)
        out[p.stem] = m.group(1) if m else None
    return out


def stale_prompts(doc: str, sroot: Path) -> dict:
    """分三类：与当前注册表一致、指纹对不上（真过时）、无指纹（旧格式，判不了）。

    「判不了」不能算「没问题」——这正是空结果不许长得像合格的同一条规矩。
    """
    fp = prompt_fingerprints(doc, sroot)
    cur = registry_fingerprint()
    ok = [b for b, d in fp.items() if d == cur["digest"]]
    stale = [b for b, d in fp.items() if d and d != cur["digest"]]
    unknown = [b for b, d in fp.items() if not d]
    return {"total": len(fp), "ok": ok, "stale": stale, "unknown": unknown,
            "version": cur["version"], "digest": cur["digest"]}


PROMPT_BODY = """# 知识元提取 · {doc} · {batch}

> 本文由 `tools/pipeline.py prompt` 生成，输入块已内嵌，可直接整篇使用。
> 输出只允许一个 JSON 对象，符合 `schema.json`。
> 生成依据：{registry}

## 0 你被允许做什么、禁止做什么

你只被允许说**这些块里写了什么**。块外的一切——你的常识、你对这个人/这件东西已知的其他知识、
别的书上的说法——一律不准进卡，哪怕你确信它是对的。

三条硬约束，违反即整张卡作废（不是提示，是程序会拒绝落盘）：
1. 每条证据必须写成 `[块号]「引文」`，引文从块内**逐字复制**，含原有标点。不许改写、不许拼接两段、不许翻译、不许用省略号跳过中间。
2. 值里出现的**每一个三位以上数字**，都必须在你给的引文里出现过。原文写 1859，你就不能写 1859 年创立于 1860。
3. 来源没直说的，用 `inferred` 并在 `basis` 写推断依据；不要用 `verified`/`stated` 包装你的推测。

## 1 输入块（块号即定位，块内文字即全部事实）

{blocks}

## 1b 本文件的破损点（引文不得跨越）

{defects}

## 2 机械候选（只是线索，不是判定）

下面这些提法是正则从块里捞出来的，用来防止漏读。它们**没有类型判断力**：
「××博物馆」可能该建 building 也可能该建 institution，也可能只是 mention。

{candidates}

## 3 判定顺序（先判知识种类，再判对象种类）

{decision}

## 4 准入四问（建卡前逐条回答；任一为假就不建卡）

{admission}

## 5 字段清单

{fields}

## 6 关系谓词（只能用这些，不许自造）

{predicates}

## 7 值状态（每个值必须带且只带一个）

{states}

## 8 输出格式

```json
{{
  "doc_id": "{doc}",
  "batch": "{batch}",
  "units": [
    {{
      "admission": {{"a1": true, "a2": true, "a3": true, "a4": true}},
      "type": "work",
      "sub_type": "<第 5 节该类型子类之一>",
      "role": "subject",
      "id": "<小写 ASCII，短横线分隔，全库唯一>",
      "title": "<中文名（原文名）>",
      "aliases": [],
      "description": "<两句话：是什么、范围限定>",
      "fields": [
        {{"key": "object_type", "value": "椅", "state": "stated",
          "evidence": [{{"block": "S0007", "quote": "从块内逐字复制的一句话"}}]}},
        {{"key": "design_date", "value": "1859 年", "state": "stated",
          "evidence": [{{"block": "S0007", "quote": "……1859 年……"}}]}},
        {{"key": "mass", "value": "", "state": "not_found",
          "evidence": [], "scope": "本批次全部块（S0001–S00xx）"}},
        {{"key": "structure_joint", "value": "……", "state": "inferred",
          "basis": "由块内所述构件数与连接件推出", "evidence": [{{"block": "S0008", "quote": "……"}}]}}
      ],
      "relations": [
        {{"predicate": "designed_by", "target_title": "某人", "scope": "1859 年前后",
          "evidence": [{{"block": "S0007", "quote": "……"}}]}}
      ],
      "significance": "<来源说了什么作用；来源没说就留空字符串>",
      "questions": "<可追问但未证实的点>"
    }}
  ],
  "mentions": [
    {{"surface": "只被提到一次的名字", "block": "S0012", "reason": "a1 为假：来源只提名字，无实质陈述"}}
  ]
}}
```

字段写法补充：
- 多值字段（multi）写成一个字符串，各项用 `；` 分隔。
- 必填字段必须出现。真的没有，就写 `state: "not_found"` 并在 `scope` 说明查了哪些块。
- `relations` 里 `target` 只填**已存在的卡 id**；本批新出现的对象填 `target_title`，程序会挂成待建端点。

## 9 交付前自检（逐条打勾，任何一条不过就回去改）

- [ ] 每个 `quote` 我都能在对应块里一字不差地找到（含标点）。
- [ ] 没有任何一个数字是我推算或补充的。
- [ ] 必填字段一行不缺。
- [ ] 每张卡我都能用一句话说清「它为什么不是别的类型」。
- [ ] 我没把「很重要」「影响深远」当成断言。
- [ ] mentions 里放的是我明确决定**不**建卡的提法，且写了理由。
"""


def prompt_doc(doc: str, sroot: Path, max_blocks: int = 10, max_chars: int = 6000) -> dict:
    reg = adapt.load_all()
    blocks = read_jsonl(block_file(sroot, doc))
    if not blocks:
        sys.exit(f"{doc} 还没有 blocks.jsonl，先跑 ingest。")
    cands = read_jsonl(sroot / doc / "candidates.jsonl")

    groups, cur, size = [], [], 0
    for b in blocks:
        if cur and (len(cur) >= max_blocks or size + b["chars"] > max_chars):
            groups.append(cur)
            cur, size = [], 0
        cur.append(b)
        size += b["chars"]
    if cur:
        groups.append(cur)

    outdir = sroot / doc / "prompts"
    outdir.mkdir(parents=True, exist_ok=True)
    for old in outdir.glob("batch-*.md"):
        old.unlink()

    by_block = {}
    for c in cands:
        if c["kind"] != "entity":
            continue
        for bid in c["blocks"]:
            by_block.setdefault(bid, []).append(f"{c['surface']}（线索:{c['hint_type']}）")

    # 扫描件/转录件一定有断页。把破损点写进提示词，模型才不会把断口两侧拼成一句引文。
    defects_txt = "（本文件未登记破损点。）"
    mp = sroot / doc / "manifest.json"
    if mp.exists():
        try:
            defects = json.loads(mp.read_text(encoding="utf-8")).get("defects") or []
        except json.JSONDecodeError:
            defects = []
        if defects:
            dl = ["本文本在扫描或转录时存在下列破损。**引文不得跨越这些断点，也不得把断点两侧的字拼成一句。**", ""]
            for x in defects:
                l0, l1 = (x.get("lines") or [0, 0])[:2]
                dl.append(f"- 第 {l0}–{l1} 行（{x.get('kind', '未知')}）：{x.get('note', '')}")
            dl.append("")
            dl.append("落在断口上的半句（例如只剩「……它们是根」）宁可整句不引，也不要补字。")
            defects_txt = "\n".join(dl)

    written = []
    fp = registry_fingerprint()
    fp_txt = (f"ku-types {fp['version']}｜digest {fp['digest']}"
              f"（ku-types／ku-fields／relation-types／value-states 四份注册表算一次指纹；"
              f"其中任何一份改过，本提示词里的类型、子类、必填字段清单就可能已过期，须重跑 prompt）")
    for idx, grp in enumerate(groups, 1):
        batch = f"batch-{idx:02d}"
        blk_txt = []
        for b in grp:
            blk_txt.append(f"### {b['id']} · 第 {b['lines'][0]}–{b['lines'][1]} 行 · {b['section'] or '（无标题）'}")
            blk_txt.append("")
            if b.get("kind") in ("figure", "credit"):
                blk_txt.append("> 图版载体行（图片引用或版权署名），不是文字证据，不得作为引文来源，也不要为它建卡。")
                blk_txt.append("")
            elif b.get("kind") == "bibliography":
                blk_txt.append("> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。")
                blk_txt.append("")
            blk_txt.append(b["text"])
            blk_txt.append("")
        cand_txt = []
        for b in grp:
            hits = by_block.get(b["id"])
            if hits:
                cand_txt.append(f"- {b['id']}：" + "、".join(dict.fromkeys(hits)))
        body = PROMPT_BODY.format(
            doc=doc, batch=batch,
            registry=fp_txt,
            blocks="\n".join(blk_txt) or "（本批无块）",
            defects=defects_txt,
            candidates="\n".join(cand_txt) or "（本批未捞到机械候选；仍须逐块通读）",
            decision=decision_digest(reg),
            admission=admission_digest(reg),
            fields=field_digest(reg),
            predicates=predicate_digest(reg),
            states=state_digest(reg),
        )
        p = outdir / f"{batch}.md"
        p.write_text(body, encoding="utf-8")
        written.append({"batch": batch, "blocks": [b["id"] for b in grp], "chars": len(body)})

    write_json(sroot / doc / "schema.json", build_schema(reg))
    write_json(sroot / doc / "prompts" / "index.json",
               {"doc_id": doc, "registry": fp, "batches": written})
    return {"batches": len(written), "detail": written, "registry": fp}


# ── 4. compose：过闸落卡 ─────────────────────────────────────
def id_pattern() -> re.Pattern:
    return re.compile(r"^[a-z0-9][a-z0-9-]{2,60}$")


def pick_value(f: dict, state: str, vw: dict) -> str:
    v = (f.get("value") or "").strip()
    if v:
        return v
    return vw.get(state) or ""


def ev_cell(f: dict, token: str | None) -> str:
    parts = []
    if token:
        txt = (f.get(token) or f.get("note") or "").strip()
        parts.append(f"{token}: {txt}" if txt else f"{token}: （未写明）")
    for c in f.get("evidence") or []:
        parts.append(f"[{c.get('block')}]「{(c.get('quote') or '').strip()}」")
    return "；".join(parts)


def verify_cites(f, blocks: dict, g: dict, doc_id: str, ignore: bool = False) -> tuple:
    """返回 (错误列表, 引文拼接文本, 最高严重度提示)。这是整套系统的闸门。"""
    errs, quotes = [], []
    cites = f.get("evidence") or []
    min_chars = (g.get("cite") or {}).get("min_chars", 6)
    forbids = (g.get("cite") or {}).get("forbid_in_quote", [])
    for c in cites:
        bid = (c.get("block") or "").strip()
        quote = (c.get("quote") or "").strip()
        b = blocks.get(bid)
        if b is None:
            errs.append(f"所引块 {bid} 不存在")
            continue
        if not quote:
            errs.append(f"[{bid}] 引文为空")
            continue
        if len(norm_text(quote)) < min_chars:
            errs.append(f"[{bid}] 引文过短（<{min_chars} 字），无法作为证据")
        for bad in forbids:
            if bad in quote:
                errs.append(f"[{bid}] 引文含省略标记「{bad}」，等于没引")
        if norm_text(quote) not in norm_text(b["text"]):
            errs.append(f"[{bid}] 引文未在块内出现（疑似改写或编造）：{quote[:40]}…")
            continue
        quotes.append(quote)
    return errs, norm_text("".join(quotes))


def numeric_problems(value: str, quoted_norm: str, g: dict) -> list:
    nd = (g.get("numeric") or {}).get("min_digits", 3)
    out = []
    for num in re.findall(rf"\d{{{nd},}}", value or ""):
        if num not in quoted_norm:
            out.append(num)
    return out


def validate_unit(u: dict, ctx: dict) -> tuple:
    reg, blocks, g = ctx["reg"], ctx["blocks"], ctx["grammar"]
    ti = adapt.type_index(reg)
    vw = reg["states"].get("value_when_empty", {})
    state_tokens = {s["key"]: s.get("token") for s in reg["states"]["states"]}
    state_keys = set(state_tokens)
    errs, warns = [], []

    adm = u.get("admission") or {}
    if not all(bool(adm.get(k)) for k in ("a1", "a2", "a3", "a4")):
        return None, [], [], "mention"

    tkey = u.get("type")
    if tkey not in ti:
        return None, [f"类型 `{tkey}` 未登记"], [], "reject"
    t = ti[tkey]
    if t.get("status") != "active":
        return None, [f"类型 `{tkey}`（{t['zh']}）处于 {t.get('status')}，须先按 active_if 激活：{t.get('active_if')}"], [], "reject"
    subs = [s["key"] for s in t.get("sub_types", [])]
    if u.get("sub_type") not in subs:
        errs.append(f"子类 `{u.get('sub_type')}` 不在 `{tkey}` 受控表内：{subs}")
    roles = [r["key"] for r in reg["types"]["roles"]["admittable"]]
    if u.get("role") not in roles:
        errs.append(f"角色 `{u.get('role')}` 不可建卡，可选 {roles}")

    title = (u.get("title") or "").strip()
    if not title:
        errs.append("缺 title")
    desc = (u.get("description") or "").strip()
    if len(desc) < 10:
        errs.append("描述过短或缺失（须两句话内说清对象与范围）")

    fid = (u.get("id") or "").strip()
    if fid and not id_pattern().match(fid):
        errs.append(f"id `{fid}` 不合规（小写 ASCII + 短横线）")
    if fid and fid in ctx["existing_ids"]:
        errs.append(f"id `{fid}` 已存在，不允许覆盖")

    fm_fields = adapt.field_map(reg, tkey)
    given = {}
    for f in u.get("fields") or []:
        k = (f.get("key") or "").strip()
        if k in given:
            errs.append(f"字段 `{k}` 重复出现（多值请用 ； 合并到一行）")
            continue
        given[k] = f
        if k not in fm_fields:
            errs.append(f"字段 `{k}` 未在 `{tkey}` 契约中登记")
            continue
        st = (f.get("state") or "").strip()
        if st not in state_keys:
            errs.append(f"`{k}` 值状态 `{st}` 非法")
            continue
        value = pick_value(f, st, vw)
        if not value:
            errs.append(f"`{k}` 状态 {st} 必须有实值（无值请改用 not_found/not_applicable/pending）")
        token = state_tokens.get(st)
        if token and not (f.get(token) or f.get("note")):
            errs.append(f"`{k}` 状态 {st} 须写明 `{token}: …`")
        ce, quoted = verify_cites(f, blocks, g, ctx["doc_id"])
        errs.extend([f"`{k}` {e}" for e in ce])
        need = (g.get("min_cites") or {}).get(st, 0)
        if len(f.get("evidence") or []) < need:
            errs.append(f"`{k}` 状态 {st} 至少需要 {need} 条 [块号]「引文」，当前 {len(f.get('evidence') or [])} 条")
        for num in numeric_problems(value, quoted, g):
            errs.append(f"`{k}` 值中的数字 {num} 未出现在所引原文中")

    for k, fdef in fm_fields.items():
        if fdef["req"] == "must" and k not in given:
            errs.append(f"缺必填字段 `{k}`（{fdef['zh']}）——没有值时也要写一行标 not_found/pending")

    preds = {p["key"]: p for p in reg["rels"]["predicates"]}
    rels = []
    for r in u.get("relations") or []:
        pkey = (r.get("predicate") or "").strip()
        p = preds.get(pkey)
        if not p:
            errs.append(f"谓词 `{pkey}` 未登记")
            continue
        if tkey not in p["subject"]:
            errs.append(f"谓词 `{pkey}` 的主语不允许 `{tkey}`（允许 {p['subject']}）")
        tgt = (r.get("target") or "").strip()
        ttitle = (r.get("target_title") or "").strip()
        if tgt:
            otype = ctx["id_types"].get(tgt)
            if otype and otype not in p["object"]:
                errs.append(f"谓词 `{pkey}` 的宾语不允许 `{otype}`（允许 {p['object']}）")
            if not otype:
                errs.append(f"关系目标 `{tgt}` 找不到对应卡片；未建卡请改用 target_title")
        elif not ttitle:
            errs.append(f"关系 `{pkey}` 既无 target 也无 target_title")
        ce, _ = verify_cites(r, blocks, g, ctx["doc_id"])
        errs.extend([f"关系 `{pkey}` {e}" for e in ce])
        if not (r.get("scope") or "").strip():
            errs.append(f"关系 `{pkey}` 缺语境（时间/角色/部位）")
        rels.append((pkey, tgt, ttitle, r))

    if not (u.get("significance") or "").strip():
        warns.append("历史意义为空——若来源未作评价，这是正确的；若来源有评价，请补上")

    return {"unit": u, "tkey": tkey, "given": given, "rels": rels, "title": title}, errs, warns, "admit"


def derive_evidence_status(must_states: list, must_total: int) -> str:
    """严格照 registry 的口径派生，不给自己抬档。

    decided 只数 must 字段里 verified/stated 的个数（推定不算落实）。
    externally_verified 需要两个以上独立性分组，单文档永不给——那是自欺。
    """
    decided = sum(1 for s in must_states if s in ("verified", "stated"))
    if decided == 0:
        return "unverified"
    if must_total and decided / must_total > 0.5:
        return "partially_verified"
    return "source_backed"


def render_card(ok: dict, ctx: dict) -> str:
    u, tkey, given = ok["unit"], ok["tkey"], ok["given"]
    reg, blocks = ctx["reg"], ctx["blocks"]
    vw = reg["states"].get("value_when_empty", {})
    state_tokens = {s["key"]: s.get("token") for s in reg["states"]["states"]}
    fm_fields = adapt.field_map(reg, tkey)

    cid = (u.get("id") or "").strip() or ctx["fallback_id"](tkey, ok["title"])
    today = dt.date.today().isoformat()

    cited = []
    for f in given.values():
        for c in f.get("evidence") or []:
            cited.append(c["block"])
    cited = sorted(set(b for b in cited if b in blocks))
    if cited:
        l0 = min(blocks[b]["lines"][0] for b in cited)
        l1 = max(blocks[b]["lines"][1] for b in cited)
        span = f"块 {cited[0]}–{cited[-1]}（第 {l0}–{l1} 行）" if len(cited) > 1 else f"块 {cited[0]}（第 {l0} 行）"
    else:
        span = "（本卡无块级引用）"

    anchor = (u.get("anchor_quote") or "").strip()
    if not anchor:
        for f in given.values():
            for c in f.get("evidence") or []:
                q = (c.get("quote") or "").strip()
                if 6 <= len(norm_text(q)) <= 160:
                    anchor = q
                    break
            if anchor:
                break

    states = [(f.get("state") or "") for f in given.values()]
    must_keys = [k for k, f in fm_fields.items() if f["req"] == "must"]
    must_total = len(must_keys)
    must_states = [(given[k].get("state") or "") for k in must_keys if k in given]
    es = derive_evidence_status(must_states, must_total)
    verified_n = states.count("verified")
    confidence = "medium" if verified_n >= 2 else "low"

    L = ["---"]
    L.append(f"id: {cid}")
    L.append(f"title: {json.dumps(ok['title'], ensure_ascii=False)}")
    L.append(f"type: {tkey}")
    L.append(f"sub_type: {u.get('sub_type')}")
    L.append(f"role: {u.get('role')}")
    if u.get("aliases"):
        L.append("aliases:")
        for a in u["aliases"]:
            L.append(f"  - {json.dumps(a, ensure_ascii=False)}")
    L.append("sources:")
    L.append(f"  - doc_id: {ctx['doc_id']}")
    L.append(f"    citation: {json.dumps(ctx['citation'], ensure_ascii=False)}")
    L.append(f"    location: {json.dumps(span, ensure_ascii=False)}")
    if anchor:
        L.append(f"    original_quote: {json.dumps(anchor, ensure_ascii=False)}")
    L.append(f"evidence_status: {es}")
    L.append(f"confidence: {confidence}")
    L.append(f"created: \"{today}\"")
    L.append(f"updated: \"{today}\"")
    L.append("---")
    L.append("")
    L.append("## 描述")
    L.append("")
    L.append((u.get("description") or "").strip())
    L.append("")
    L.append("## 核心内容")
    L.append("")
    L.append("| 字段 | 值 | 值状态 | 证据 |")
    L.append("|---|---|---|---|")
    for fk, fdef in fm_fields.items():
        f = given.get(fk)
        if not f:
            continue
        st = f.get("state")
        val = pick_value(f, st, vw).replace("|", "\\|").replace("\n", " ")
        L.append(f"| `{fk}` | {val} | {st} | {ev_cell(f, state_tokens.get(st))} |")
    L.append("")
    L.append("## 外部补足")
    L.append("")
    L.append("本批次无外部补足：卡内一切陈述均来自所引块，未引入块外知识。")
    L.append("")
    L.append("## 历史意义")
    L.append("")
    sig = (u.get("significance") or "").strip()
    L.append(sig if sig else "来源未作评价；本卡不补写研究者判断。")
    L.append("")
    L.append("## 比较与研究问题")
    L.append("")
    qs = (u.get("questions") or "").strip()
    L.append(qs if qs else "本批次暂无可比较对象；待后续章节同主题卡建立后再问。")
    L.append("")
    L.append("## 关系")
    L.append("")
    L.append("| 谓词 | 目标 | 语境 | 证据 |")
    L.append("|---|---|---|---|")
    for pkey, tgt, ttitle, r in ok["rels"]:
        if tgt:
            otype = ctx["id_types"].get(tgt) or ""
            target = f"{otype}/{tgt}.md" if otype else tgt
        else:
            target = f"{ttitle}（未建卡，端点待补）"
        sc = (r.get("scope") or "").replace("|", "\\|")
        L.append(f"| `{pkey}` | {target} | {sc} | {ev_cell(r, None)} |")
    L.append("")
    L.append("## 验证状态")
    L.append("")
    L.append(f"- 证据状态：{es}（由 must 字段派生，非自评）")
    L.append(f"- 引用块：{span}；逐字引文 {sum(len(f.get('evidence') or []) for f in given.values())} 条，均通过块内比对")
    pending = [k for k, f in given.items() if f.get("state") in ("pending", "not_found", "not_applicable", "disputed")]
    decided = sum(1 for s in must_states if s in ("verified", "stated"))
    L.append(f"- 必填落实：{decided}/{must_total}（仅计 verified/stated，推定不计）")
    L.append(f"- 未解决：{'、'.join(pending) if pending else '无'}")
    L.append("- 核对范围：仅本批次所引块内文字；未做外部核对，未核对外部数据库")
    return "\n".join(L) + "\n"


def rel_key(p: Path) -> str:
    try:
        return str(p.resolve().relative_to(ROOT)).replace("\\", "/")
    except Exception:
        return str(p.resolve()).replace("\\", "/")


def load_ledger(d: Path) -> dict:
    return {r["card"]: r for r in read_jsonl(d / "generated.jsonl") if r.get("card")}


def save_ledger(d: Path, ledger: dict) -> None:
    write_jsonl(d / "generated.jsonl", sorted(ledger.values(), key=lambda r: r["card"]))


def compose_doc(doc: str, sroot: Path, out: Path, citation_override: str = "",
                mentions_path: Path | None = None, only_batch: str | None = None,
                update: bool = False) -> dict:
    reg = adapt.load_all()
    g = load_grammar()
    d = sroot / doc
    blocks = load_blocks(sroot, doc)
    if not blocks:
        sys.exit(f"{doc} 还没有 blocks.jsonl，先跑 ingest。")
    manifest = {}
    if (d / "manifest.json").exists():
        manifest = json.loads((d / "manifest.json").read_text(encoding="utf-8"))
    citation = (citation_override or manifest.get("citation") or "").strip()
    if not citation:
        sys.exit(f"{doc} 未登记书目：请在 {d / 'manifest.json'} 填 citation（Chicago 17 简化式）。\n"
                 "没有书目的卡片无法回访，程序拒绝生成。")

    files = sorted((d / "extract").glob("*.json"))
    if only_batch:
        files = [f for f in files if f.stem == only_batch]
        if not files:
            sys.exit(f"{d / 'extract'} 里没有 {only_batch}.json")
    if not files:
        sys.exit(f"没有找到 {d / 'extract'}/*.json。\n"
                 "把模型按 prompts/batch-NN.md 产出的 JSON 存成 extract/batch-NN.json 再来。")

    ledger = load_ledger(d)
    id_types, existing = {}, set()
    for p in out.rglob("*.md") if out.exists() else []:
        if p.name.startswith("_"):
            continue
        try:
            fm, _ = adapt.parse_card(p)
        except Exception:
            continue
        if not fm.get("id"):
            continue
        id_types[fm["id"]] = fm.get("type")
        rec = ledger.get(rel_key(p))
        writable = update and rec and rec.get("sha1") == sha1(p.read_text(encoding="utf-8"))
        if not writable:          # 可被本次覆盖的卡，不算「已占用 id」
            existing.add(fm["id"])

    units, mentions = [], []
    for fp in files:
        data = json.loads(fp.read_text(encoding="utf-8"))
        for u in data.get("units") or []:
            units.append((fp.name, u))
        mentions.extend(data.get("mentions") or [])

    for _, u in units:
        if u.get("id") and all(bool((u.get("admission") or {}).get(k)) for k in ("a1", "a2", "a3", "a4")):
            id_types.setdefault(u["id"], u.get("type"))

    ctx = {"reg": reg, "blocks": blocks, "grammar": g, "doc_id": doc,
           "citation": citation, "id_types": id_types, "existing_ids": existing,
           "fallback_id": lambda t, title: f"{t}-{sha1(title)[:8]}"}

    stats = {"units": len(units), "cards": 0, "rejects": 0, "mentions": len(mentions),
             "warns": 0, "conflicts": 0, "by_batch": {}}
    rejects, accepted, conflicts = [], [], []
    for fname, u in units:
        bname = Path(fname).stem
        bs = stats["by_batch"].setdefault(bname, {"units": 0, "cards": 0, "rejects": 0,
                                                 "mentions": 0, "conflicts": 0, "errors": []})
        bs["units"] += 1

        # id 撞上一张「非本流水线生成或已被人工改动」的卡：这不是模型的错，返工也修不好。
        # 单列成 conflict，交人合并；混进 rejects 会让返工清单永远消不掉。
        uid = (u.get("id") or "").strip()
        if uid and uid in existing:
            conflicts.append({"batch": bname, "title": u.get("title"), "type": u.get("type"),
                              "errors": [f"id `{uid}` 对应卡片已存在且不可覆盖（人工改动或非本流水线生成），需人工合并"],
                              "decided": "conflict"})
            bs["conflicts"] += 1
            stats["conflicts"] += 1
            print(f"  HOLD   {uid}: 已存在且不可覆盖，需人工合并")
            continue

        ok, errs, warns, kind = validate_unit(u, ctx)
        stats["warns"] += len(warns)
        for w in warns:
            print(f"  WARN  {(u.get('title') or u.get('type'))}: {w}")
        if kind == "mention" or errs:
            reason = "准入未过" if kind == "mention" else "；".join(errs)
            rejects.append({"batch": Path(fname).stem, "title": u.get("title"), "type": u.get("type"),
                            "admission": u.get("admission"), "errors": errs if errs else ["准入四问未全真"],
                            "decided": kind})
            stats["rejects"] += 1
            for e in (errs or ["准入四问未全真，转为 mention"]):
                print(f"  REJECT {u.get('title') or u.get('type')}: {e}")
            if kind == "mention":
                bs["mentions"] += 1
                mentions.append({"surface": u.get("title") or "", "block": "",
                                 "reason": reason})
            else:
                bs["rejects"] += 1
                bs["errors"].extend(errs[:4])
            continue
        accepted.append(ok)

    for ok in accepted:
        text = render_card(ok, ctx)
        tkey = ok["tkey"]
        cid = (ok["unit"].get("id") or "").strip() or ctx["fallback_id"](tkey, ok["title"])
        dest = out / tkey / f"{cid}.md"
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists():
            key = rel_key(dest)
            rec = ledger.get(key)
            cur = sha1(dest.read_text(encoding="utf-8"))
            if update and rec and rec.get("sha1") == cur:
                dest.write_text(text, encoding="utf-8")
                ledger[key] = {"card": key, "id": cid, "type": tkey, "batch": Path(fname).stem,
                               "sha1": sha1(text), "at": dt.date.today().isoformat(), "doc_id": doc}
                stats["cards"] += 1
                stats["by_batch"].setdefault(Path(fname).stem, {"units": 0, "cards": 0,
                    "rejects": 0, "mentions": 0, "conflicts": 0, "errors": []})["cards"] += 1
                print(f"  REDO   {dest.relative_to(out.parent)}")
                continue
            reason = ("此卡已被人工改动（与生成台账不符），拒绝覆盖；如需重生成请先比对差异"
                      if rec else "此卡不是本流水线生成，拒绝覆盖")
            print(f"  SKIP   {cid}: {reason}")
            rejects.append({"batch": Path(fname).stem, "title": ok["title"], "type": tkey,
                            "errors": [reason], "decided": "skip"})
            stats["rejects"] += 1
            continue
        dest.write_text(text, encoding="utf-8")
        key = rel_key(dest)
        ledger[key] = {"card": key, "id": cid, "type": tkey, "batch": Path(fname).stem,
                       "sha1": sha1(text), "at": dt.date.today().isoformat(), "doc_id": doc}
        stats["cards"] += 1
        stats["by_batch"].setdefault(Path(fname).stem, {"units": 0, "cards": 0,
            "rejects": 0, "mentions": 0, "conflicts": 0, "errors": []})["cards"] += 1
        print(f"  CARD   {dest.relative_to(out.parent)}")

    save_ledger(d, ledger)
    write_jsonl(d / "rejects.jsonl", rejects + conflicts)

    if mentions:
        # 同一批反复 compose 会重复登记同一件事。按「对象 + 理由」去重：
        # 这不改变任何判断，只是不让同一个决定在台账里刷屏。
        import csv
        mp = mentions_path or mentions_file(sroot)
        mp.parent.mkdir(parents=True, exist_ok=True)
        seen = set()
        if mp.exists():
            with mp.open("r", encoding="utf-8-sig", newline="") as fh:
                for row in csv.DictReader(fh):
                    seen.add(((row.get("id") or "").strip(), (row.get("note") or "").strip()))
        new = not mp.exists()
        rows = []
        for m in mentions:
            key = ((m.get("surface") or "").strip(), (m.get("reason") or "").strip())
            if key in seen:
                continue
            seen.add(key)
            rows.append(key)
        if rows:
            with mp.open("a", encoding="utf-8-sig", newline="") as fh:
                w = csv.writer(fh)
                if new:
                    w.writerow(["date", "id", "type", "a1_assertion", "a2_endpoint",
                                "a3_distinct", "a4_role", "outcome", "note"])
                for surface, reason in rows:
                    w.writerow([dt.date.today().isoformat(), surface, "?", 0, 0, 0, 0,
                                "reject", reason])
        stats["mentions_written"] = len(rows)
        stats["mentions_skipped"] = len(mentions) - len(rows)
        stats["mentions_path"] = str(mp)
    return stats


# ── 5. audit：覆盖与核验 ────────────────────────────────────
def audit_doc(doc: str, sroot: Path, out: Path) -> dict:
    g = load_grammar()
    rx = cite_regex(g)
    blocks = read_jsonl(block_file(sroot, doc))
    min_chars = (g.get("coverage") or {}).get("min_block_chars", 20)
    warns_at = (g.get("coverage") or {}).get("warn_uncited_ratio", 0.25)
    top_n = (g.get("coverage") or {}).get("report_top_uncited", 40)
    block_map = {b["id"]: b for b in blocks}

    usage, cards = {}, []
    bad_quotes = 0
    for p in sorted(out.rglob("*.md")) if out.exists() else []:
        if p.name.startswith("_"):
            continue
        try:
            fm, _ = adapt.parse_card(p)
        except Exception:
            continue
        if (fm.get("sources") or [{}])[0].get("doc_id") != doc:
            continue
        text = p.read_text(encoding="utf-8")
        cites = rx.findall(text)
        cards.append({"id": fm.get("id"), "type": fm.get("type"), "path": str(p.relative_to(out)),
                      "cites": len(cites), "blocks": sorted({c[1] for c in cites}),
                      "evidence_status": fm.get("evidence_status")})
        for docid, bid, quote in cites:
            b = block_map.get(bid)
            if b is None or norm_text(quote) not in norm_text(b["text"]):
                bad_quotes += 1
        for _, bid, _ in cites:
            usage.setdefault(bid, set()).add(fm.get("id"))

    # 前言证据（sources[].location + original_quote）此前没有任何工具读回来过。
    # 它由 compose 从过闸的数据抄进去，所以默认是对的；但手改过的卡就没人管了
    # （term-civilization-ch01 就被手改过）。它和正文引文是两条独立证据通道，
    # 只查一条等于给另一条开了后门。
    fm_checked = fm_bad = merged = 0
    fm_issues = []
    for p in (sorted(out.rglob("*.md")) if out.exists() else []):
        if p.name.startswith("_"):
            continue
        try:
            fm, _ = adapt.parse_card(p)
        except Exception:
            continue
        srcs = [x for x in (fm.get("sources") or []) if isinstance(x, dict)]
        ids = [x.get("doc_id") for x in srcs]
        if doc not in ids:
            continue
        if ids and ids[0] != doc:
            # 并卡：本文档是第二来源。该卡的正文只能引用主文档的块（块号按文档独立编号），
            # 所以本文档被它承接的那部分在覆盖率里必然显示为未覆盖——这是结构造成的，不是漏建。
            merged += 1
            # 不 continue：并卡里属于本文档的那条前言证据恰恰最需要查——
            # 它是唯一一张手改过的卡，而手改正是绕开 compose 的唯一途径。
        for x in srcs:
            if x.get("doc_id") != doc:
                continue
            q = (x.get("original_quote") or "").strip()
            if not q:
                continue
            scope = blocks_in_note(str(x.get("location") or ""))
            fm_checked += 1
            if scope:
                pool = [block_map[i] for i in scope if i in block_map]
                hit = any(norm_text(q) in norm_text(b["text"]) for b in pool)
            else:
                hit = any(norm_text(q) in norm_text(b["text"]) for b in blocks)
            if not hit:
                fm_bad += 1
                fm_issues.append((fm.get("id"), str(x.get("location") or ""), q[:36]))

    NOISE = ("figure", "credit", "bibliography")
    denom = [b for b in blocks
             if b["chars"] >= min_chars and b.get("kind") not in NOISE]
    uncited = [b for b in denom if b["id"] not in usage]

    # 覆盖率只报「哪些块没被引用」，不判断这些块有没有被人看过。
    # manifest 的 coverage_notes 就是那份逐条判定记录——这里核对它是否覆盖了全部未覆盖块。
    decided = set()
    mpath = sroot / doc / "manifest.json"
    if mpath.exists():
        try:
            mj = json.loads(mpath.read_text(encoding="utf-8"))
            for n in (mj.get("coverage_notes") or []):
                if isinstance(n, dict):
                    decided |= blocks_in_note(str(n.get("block") or ""))
        except Exception:
            pass
    undecided = [b for b in uncited if b["id"] not in decided]
    ratio = (len(uncited) / len(denom)) if denom else 0.0
    fig_blocks = [b for b in blocks if b.get("kind") in ("figure", "credit")]
    bib_blocks = [b for b in blocks if b.get("kind") == "bibliography"]

    # 报告跟着来源走：沙箱跑出来的覆盖率报告不该落在正式 reports/ 里
    rep_dir = REPORTS if sroot.resolve() == (ROOT / "sources").resolve() else sroot / "reports"
    rep_dir.mkdir(parents=True, exist_ok=True)
    rep = rep_dir / f"coverage-{doc}.md"
    L = [f"# 源文覆盖报告 · {doc}", ""]
    L.append(f"> 生成于 {dt.datetime.now().strftime('%Y-%m-%d %H:%M')} ｜ 由 `tools/pipeline.py audit` 生成")
    L.append("")
    L.append("**这张表回答的问题不是「做了多少张卡」，而是「原文有多少内容被卡片承接了」。**")
    L.append("")
    L.append("| 指标 | 值 |")
    L.append("|---|---|")
    L.append(f"| 块总数 | {len(blocks)} |")
    L.append(f"| 其中图版载体块（图片引用/版权署名，不计入分母） | {len(fig_blocks)} |")
    L.append(f"| 其中书目块（参考文献列表，不计入分母） | {len(bib_blocks)} |")
    L.append(f"| 计入覆盖率的块（≥{min_chars} 字，且非图版） | {len(denom)} |")
    L.append(f"| 被至少一张卡引用的块 | {len(denom) - len(uncited)} |")
    L.append(f"| 未覆盖块 | {len(uncited)} |")
    L.append(f"| 未覆盖率 | {ratio:.0%} |")
    L.append(f"| 未覆盖块中无判定记录 | {len(undecided)} |")
    L.append(f"| 卡片数 | {len(cards)} |")
    L.append(f"| 逐字引文总数 | {sum(c['cites'] for c in cards)} |")
    L.append(f"| 引文核验失败 | {bad_quotes} |")
    L.append(f"| 前言证据（location + original_quote） | 核对 {fm_checked} 条，不在标注块内 {fm_bad} 条 |")
    L.append(f"| 以本文档为第二来源的并卡 | {merged} 张 |")
    L.append("")
    if ratio > warns_at:
        L.append(f"> ⚠️ 未覆盖率 {ratio:.0%} 超过阈值 {warns_at:.0%}：有相当篇幅的内容没有进入任何卡片。")
        L.append("> 这不一定是错误（可能是叙述性过渡段落），但必须逐条看过再决定，不能默认无关。")
        L.append("")
    L.append("## 各卡引用情况")
    L.append("")
    L.append("| 卡片 | 类型 | 引文数 | 引用块数 | 证据状态 |")
    L.append("|---|---|---:|---:|---|")
    for c in sorted(cards, key=lambda x: -x["cites"]):
        L.append(f"| `{c['id']}` | {c['type']} | {c['cites']} | {len(c['blocks'])} | {c['evidence_status']} |")
    L.append("")
    L.append(f"## 未被引用的块（前 {top_n}，按字数降序）")
    L.append("")
    L.append("这些块要么是过渡叙述/图表说明，要么是被漏掉的知识元。**逐条判定，不许整段默认无关。**")
    L.append("")
    L.append("| 块 | 行 | 字数 | 章节 | 开头 |")
    L.append("|---|---|---:|---|---|")
    for b in sorted(uncited, key=lambda x: -x["chars"])[:top_n]:
        head = b["text"].replace("\n", " ")[:40].replace("|", "\\|")
        L.append(f"| {b['id']} | {b['lines'][0]}–{b['lines'][1]} | {b['chars']} | {b['section'] or '—'} | {head} |")
    L.append("")
    L.append("## 前言证据与正文引文是两条通道")
    L.append("")
    if fm_issues:
        L.append(f"**{fm_bad} 条前言证据不在它标注的块内**：读者按 `location` 回访会查不到这句话。")
        L.append("")
        for cid, loc, q in fm_issues:
            L.append(f"- `{cid}`：`{loc}` ｜ 「{q}」")
    else:
        L.append(f"核对 {fm_checked} 条（每条卡的 `sources[].location` 指向的块范围内，"
                 f"是否真有 `original_quote` 那句话），全部相符。")
    L.append("")
    if merged:
        L.append(f"另有 {merged} 张卡以本文档为**第二来源**。这些卡的正文只能引用主文档的块"
                 "（块号按文档独立编号，正文的 `[S0006]` 不含文档信息），"
                 "所以本文档被它们承接的内容在覆盖率里必然显示为未覆盖——属结构限制，不是漏建。")
        L.append("")
    L.append("## 未覆盖块是否逐条判定过")
    L.append("")
    if undecided:
        L.append(f"**{len(undecided)} 个未覆盖块在 manifest 的 `coverage_notes` 里没有判定记录。**")
        L.append("未判定不等于无关：这些块可能是漏掉的知识元。")
        L.append("")
        for b in undecided:
            L.append(f"- `{b['id']}`（第 {b['lines'][0]}–{b['lines'][1]} 行）")
    else:
        L.append(f"全部 {len(uncited)} 个未覆盖块都有判定记录（`manifest.coverage_notes`），结论可回查。")
    L.append("")
    rep.write_text("\n".join(L) + "\n", encoding="utf-8")

    return {"blocks": len(blocks), "denom": len(denom), "uncited": len(uncited),
            "ratio": ratio, "cards": len(cards), "cites": sum(c["cites"] for c in cards),
            "bad_quotes": bad_quotes, "fig_blocks": len(fig_blocks),
            "undecided": len(undecided), "fm_checked": fm_checked, "fm_bad": fm_bad,
            "merged": merged, "report": str(rep)}


# ── 6. protocol：把规则写成可查的一页 ────────────────────────
def cmd_protocol() -> int:
    reg = adapt.load_all()
    g = load_grammar()
    L = ["# 具体知识元提取协议", ""]
    L.append(f"> 由 `tools/pipeline.py protocol` 生成，来源：`registry/*.yaml`。改配置后重跑，不手改本文件。")
    L.append("")
    L.append("## 一、为什么要有这一层")
    L.append("")
    L.append("第一步解决「一张卡长什么样」，第二步解决「这一章的文字怎么变成那样的卡」。")
    L.append("难点不在抽得多，而在抽出来的每个字都能指回原文的某一句。")
    L.append("所以本协议只增加一样东西：**证据必须可被机器回查**。")
    L.append("")
    L.append("## 二、块（block）")
    L.append("")
    blk = g.get("block") or {}
    L.append(f"- 块号格式：`{blk.get('id_pattern')}`，从 S0001 起按出现顺序编号。")
    L.append(f"- 切分单位：标题、段落、列表、表格各成块；单块上限默认 {blk.get('default_max_chars', 1200)} 字，超长按句切。")
    L.append(f"- {blk.get('id_note', '')}")
    L.append("- 块一旦生成不再改动；原文修订须换新 doc_id，否则历史卡片的引文会失效。")
    L.append("")
    L.append("## 三、证据语法")
    L.append("")
    cite = g.get("cite") or {}
    L.append("```")
    L.append("[块号]「逐字引文」")
    L.append("```")
    L.append("")
    L.append("| 规则 | 内容 |")
    L.append("|---|---|")
    L.append(f"| 引文长度 | {cite.get('min_chars', 6)}–{cite.get('max_chars', 200)} 字（归一后） |")
    L.append(f"| 多条分隔 | `{cite.get('separator', '；')}` |")
    L.append(f"| 禁止出现 | {'、'.join(cite.get('forbid_in_quote', []))} |")
    L.append(f"| 比对方式 | {' + '.join((g.get('match') or {}).get('normalize', []))} 后做子串判定 |")
    L.append("")
    L.append("引文不在块内 → 直接判该卡不通过。这不是「建议修改」，是「不生成」。")
    L.append("")
    L.append("## 四、数字一致性")
    L.append("")
    num = g.get("numeric") or {}
    L.append(f"值中 ≥{num.get('min_digits', 3)} 位的数字，必须出现在所引原文中。")
    L.append("历史写作里最常被凭空生成的正是年份、尺寸、产量、价格——这条规则专治它。")
    L.append("")
    L.append("## 五、各状态最少引文")
    L.append("")
    L.append("| 状态 | 最少引文 |")
    L.append("|---|---:|")
    for k, v in (g.get("min_cites") or {}).items():
        L.append(f"| `{k}` | {v} |")
    L.append("")
    L.append("`inferred` 也要引文：推定的「依据」本身必须是原文里的一句话，否则推定就没有落点。")
    L.append("`disputed` 要两条：冲突的两边都得有出处，否则不算争议，只算记错。")
    L.append("")
    L.append("## 六、四道闸")
    L.append("")
    L.append("| 闸 | 拦截什么 | 不拦什么 |")
    L.append("|---|---|---|")
    L.append("| 判定闸 | 类型/子类/角色/字段/谓词不在注册表 | 不判断类型选得对不对——那是语义判断 |")
    L.append("| 引文闸 | 引文不在所引块内、过短、含省略 | 不判断这段引文是否足以支撑该值 |")
    L.append("| 数字闸 | 值里的数字原文没有 | 不判断数字的统计口径 |")
    L.append("| 完备闸 | 缺必填字段行 | 不判断字段值是否充实 |")
    L.append("")
    L.append("四道闸之外，全部交给人。**机器只保证「没有无出处的字」，不保证「有出处的字用对了」。**")
    L.append("")
    L.append("## 七、工序与命令")
    L.append("")
    for line in [
        ("ingest", "raw.md → blocks.jsonl（块号、行号、哈希）"),
        ("mine", "blocks.jsonl → candidates.jsonl（正则候选，仅供防漏）"),
        ("prompt", "生成自足提示词与 JSON Schema，一块不漏地喂给模型"),
        ("compose", "校验模型产出，过闸才写 cards/，不过闸写 rejects.jsonl"),
        ("audit", "算覆盖率：哪些块没有任何卡承接，逐条要人判；另核前言证据与并卡来源"),
    ]:
        L.append(f"- **{line[0]}**：{line[1]}")
    L.append("")
    L.append("```bash")
    L.append("python tools/pipeline.py ingest  --doc <doc-id>")
    L.append("python tools/pipeline.py mine    --doc <doc-id>")
    L.append("python tools/pipeline.py prompt  --doc <doc-id>")
    L.append("#   … 按 prompts/batch-NN.md 产出 extract/batch-NN.json …")
    L.append("python tools/pipeline.py compose --doc <doc-id>")
    L.append("python tools/pipeline.py audit        # 不给 --doc 则逐文档跑，并给合计行")
    L.append("python tools/adapt.py check")
    L.append("```")
    L.append("")
    L.append("## 八、指标口径")
    L.append("")
    L.append("| 指标 | 定义 | 不能用来证明什么 |")
    L.append("|---|---|---|")
    L.append("| 卡片数 | 过闸落盘的卡 | 不能证明覆盖了原文 |")
    L.append("| 未覆盖率 | 没有任何卡引用的块 / 计入统计的块 | 低不等于做得好，可能只是切得碎 |")
    L.append("| 必填落实率 | must 字段中 verified/stated 的比例 | 不等于准确率 |")
    L.append("| 引文核验失败 | 引文与原文不符的条数 | 应为 0；非 0 说明模型在改写或编造 |")
    L.append("")
    GEN.mkdir(parents=True, exist_ok=True)
    out = GEN / "extraction-protocol.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"[protocol] -> {out.relative_to(ROOT)}  ({out.stat().st_size:,} bytes)")
    return 0


# ── CLI ─────────────────────────────────────────────────────
def cmd_ingest(args) -> int:
    s = ingest_doc(args.doc, sources_root(args), args.max_chars, getattr(args, "force", False))
    print(f"[ingest] {args.doc}: {s['blocks']} 块 / {s['chars']:,} 字 {s['kinds']}")
    for sec in s["sections"][:12]:
        print(f"         · {sec}")
    return 0


def cmd_mine(args) -> int:
    s = mine_doc(args.doc, sources_root(args))
    print(f"[mine] 实体候选 {s['entities']} 个，数值信号 {s['signals']} 个")
    for k, v in sorted(s["per_hint"].items(), key=lambda x: -x[1]):
        print(f"       {k}: {v}")
    print("       注意：候选只是线索，类型必须按判定顺序判定。")
    return 0


def cmd_prompt(args) -> int:
    s = prompt_doc(args.doc, sources_root(args), args.max_blocks, args.max_chars)
    print(f"[prompt] {s['batches']} 个批次 -> {(sources_root(args) / args.doc / 'prompts')}")
    print(f"         生成依据：ku-types {s['registry']['version']}｜digest {s['registry']['digest']}")
    for b in s["detail"]:
        print(f"         {b['batch']}: {len(b['blocks'])} 块，提示词 {b['chars']:,} 字")
    return 0


def cmd_compose(args) -> int:
    out = cards_root(args)
    s = compose_doc(args.doc, sources_root(args), out, args.citation,
                    only_batch=(args.batch or None), update=args.update)
    print(f"[compose] 单元 {s['units']} → 落卡 {s['cards']}，拒绝 {s['rejects']}，"
          f"冲突 {s['conflicts']}，mention {s['mentions']}")
    if s.get("mentions_path"):
        print(f"          mention 台账 -> {s['mentions_path']}")
    for b, st in sorted(s["by_batch"].items()):
        print(f"          {b}: 单元 {st['units']}，落卡 {st['cards']}，拒 {st['rejects']}，"
              f"冲突 {st['conflicts']}，mention {st['mentions']}")
    if s["rejects"]:
        print("         拒绝明细见 extract/../rejects.jsonl")
    return 0


def all_docs_p(sroot: Path) -> list:
    """列出所有可审计的文档目录（有 raw.md 的）。"""
    if not sroot.exists():
        return []
    return sorted(x.name for x in sroot.iterdir()
                  if x.is_dir() and (x / "raw.md").exists())


def cmd_audit(args) -> int:
    sroot = sources_root(args)
    out = cards_root(args)
    doc = (getattr(args, "doc", "") or "").strip()
    if not doc:
        # 不给 --doc 就逐文档跑。旧行为是拿空串查一遍，产出 coverage-.md：
        # 「块 0，未覆盖 0/0 = 0%」，五项全 0，看着像全过。空结果不能长得像合格。
        docs = all_docs_p(sroot)
        if not docs:
            sys.exit("没有找到任何文档目录（sources/ 下需要有 raw.md）")
    else:
        docs = [doc]

    rows = []
    for d in docs:
        r = audit_doc(d, sroot, out)
        rows.append(r)
        print(f"[audit] {d}")
        print(f"        块 {r['blocks']}，未覆盖 {r['uncited']}/{r['denom']} = {r['ratio']:.0%}；"
              f"卡片 {r['cards']}，引文 {r['cites']}，核验失败 {r['bad_quotes']}，"
              f"未判定 {r['undecided']}，前言证据不符 {r['fm_bad']}，并卡来源 {r['merged']}")
        print(f"        报告 -> {r['report']}")

    if not doc:
        # 单章百分比会被「这章没建卡」或「这章本来就短」扭曲，合计行才是能对外说的数
        tb = sum(r["blocks"] for r in rows)
        tu = sum(r["uncited"] for r in rows)
        td = sum(r["denom"] for r in rows)
        print(f"[audit] 合计 {len(rows)} 文档｜块 {tb}｜计入分母 {td}｜"
              f"未覆盖 {tu}/{td} = {(tu / td if td else 0):.0%}｜"
              f"卡片 {sum(r['cards'] for r in rows)}｜引文 {sum(r['cites'] for r in rows)}｜"
              f"核验失败 {sum(r['bad_quotes'] for r in rows)}｜"
              f"未判定 {sum(r['undecided'] for r in rows)}")

    if not doc:
        # 合计也得落成文件：屏幕上的数字过后没人能复核，报告能。
        rep_dir = REPORTS if sroot.resolve() == (ROOT / "sources").resolve() else sroot / "reports"
        rep_dir.mkdir(parents=True, exist_ok=True)
        rp = rep_dir / "coverage-all.md"
        A = ["# 全库覆盖合计", "",
             f"> 生成于 {dt.datetime.now().strftime('%Y-%m-%d %H:%M')} ｜ `tools/pipeline.py audit`（无 `--doc`）", "",
             "| 文档 | 块 | 计入分母 | 未覆盖 | 未覆盖率 | 卡片 | 引文 | 核验失败 | 未判定 | 前言不符 |",
             "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for d, r in zip(docs, rows):
            A.append(f"| {d} | {r['blocks']} | {r['denom']} | {r['uncited']} | {r['ratio']:.0%} | "
                     f"{r['cards']} | {r['cites']} | {r['bad_quotes']} | {r['undecided']} | {r['fm_bad']} |")
        A.append("")
        A.append("单章百分比会被「这章本来就短」或「这章还没建卡」扭曲，合计行才是能对外说的数。")
        A.append("")
        rp.write_text("\n".join(A), encoding="utf-8")
        print(f"[audit] 合计报告 -> {rp}")

    bad = sum(r["bad_quotes"] + r["undecided"] + r["fm_bad"] for r in rows)
    return 1 if bad else 0


def cmd_selftest(args) -> int:
    ws = ROOT / ".workbench" / "selftest"
    if ws.exists():
        shutil.rmtree(ws)
    src = FIXTURES / "selftest"
    if not src.exists():
        sys.exit(f"缺少自测语料：{src}")
    doc = "selftest-doc"
    dst = ws / doc
    dst.mkdir(parents=True)
    shutil.copy(src / "raw.md", dst / "raw.md")
    shutil.copy(src / "manifest.json", dst / "manifest.json")
    shutil.copytree(src / "extract", dst / "extract")

    ns = argparse.Namespace(doc=doc, sources=str(ws), max_chars=1200, max_blocks=10,
                            out=str(ws / "cards"), citation="")

    print("── 1/5 ingest ─────────────────────────────")
    s1 = ingest_doc(doc, ws, 1200)
    print(f"   {s1['blocks']} 块 {s1['kinds']}")
    print("── 2/5 mine ───────────────────────────────")
    s2 = mine_doc(doc, ws)
    print(f"   实体 {s2['entities']}，信号 {s2['signals']}")
    print("── 3/5 prompt ─────────────────────────────")
    s3 = prompt_doc(doc, ws, ns.max_blocks, 6000)
    print(f"   {s3['batches']} 个批次")
    print("── 4/5 compose ────────────────────────────")
    s4 = compose_doc(doc, ws, Path(ns.out), "", mentions_path=ws / "mentions.csv")
    print("── 4.5/5 audit（沙箱路径）─────────────────")
    sa = audit_doc(doc, ws, Path(ns.out))
    print(f"   未覆盖 {sa['uncited']}/{sa['denom']}，未判定 {sa['undecided']}，"
          f"前言证据 {sa['fm_checked']} 条 / 不符 {sa['fm_bad']}")

    # 前言证据（sources[].location + original_quote）是正文引文之外的第二条证据通道。
    # 它此前只写不读：改错块号、换掉引文，四道闸与 verify 全都不会响。
    def _fm_probe(mutate, label):
        cand = None
        for q in Path(ns.out).rglob("*.md"):
            if q.name.startswith("_"):
                continue
            t = q.read_text(encoding="utf-8")
            if "original_quote:" in t:
                cand = (q, t)
                break
        if not cand:
            return
        q, t = cand
        q.write_text(mutate(t), encoding="utf-8")
        r = audit_doc(doc, ws, Path(ns.out))
        _probe[label] = (r["fm_bad"], r["fm_checked"])
        q.write_text(t, encoding="utf-8")

    _probe = {}
    import re as _re
    _fm_probe(lambda t: _re.sub(r'location: "块 S\d{4}', 'location: "块 S0096', t, count=1),
              "块号指错")
    _fm_probe(lambda t: _re.sub(r'original_quote: ".*?"',
                                'original_quote: "这是一句原文里没有的话，用来试探前言证据通道"',
                                t, count=1), "引文被换")
    sa2 = audit_doc(doc, ws, Path(ns.out))

    # schema.json 与注册表同源才算自洽：sub_type 的枚举若漏了新子类，模型写出来的东西
    # 会被 adapt 在落卡时整批打回，白跑一轮。
    _sch = json.loads((ws / doc / "schema.json").read_text(encoding="utf-8"))
    _allof = _sch["definitions"]["unit"].get("allOf") or []
    _sub_enum = {}
    for br in _allof:
        k = br["if"]["properties"]["type"]["const"]
        _sub_enum[k] = br["then"]["properties"]["sub_type"]["enum"]
    _sub_match = all(
        _sub_enum.get(k) == [s["key"] for s in t["sub_types"]]
        for k, t in adapt.type_index(adapt.load_all()).items()
        if t.get("status") == "active" and t.get("sub_types")
    )

    # 提示词抬头必须写明「由哪版注册表生成」。没有这一行，就得靠人记住哪批是什么时候跑的——
    # 2026-12-03 的 16 份提示词横跨 0.1.0 与 0.2.0 两代，外观完全一样。
    _pv0 = stale_prompts(doc, ws)
    _p1 = ws / doc / "prompts" / "batch-01.md"
    _p1_txt = _p1.read_text(encoding="utf-8")
    _p1.write_text(_p1_txt.replace(registry_fingerprint()["digest"], "0" * 12, 1),
                   encoding="utf-8")
    _pv1 = stale_prompts(doc, ws)
    _p1.write_text(_p1_txt, encoding="utf-8")
    _pv2 = stale_prompts(doc, ws)
    # 不给 --doc 的旧行为是拿空串查一遍：块 0、未覆盖 0/0 = 0%，产出 coverage-.md，
    # 与 verify 的 verify-.md 是同一个毛病，只是没被一起修
    import contextlib, io as _io
    _buf = _io.StringIO()
    with contextlib.redirect_stdout(_buf):
        _rc_all = cmd_audit(argparse.Namespace(doc="", sources=str(ws), out=str(ns.out)))
    _all_txt = _buf.getvalue()
    print("── 5/5 check ──────────────────────────────")
    rc = adapt.cmd_check(adapt.load_all(), Path(ns.out), False, sources_dir=ws)

    cards = list(Path(ns.out).rglob("*.md"))
    rejects = read_jsonl(dst / "rejects.jsonl")
    ok = True
    # 书目表：一本书多卷多章，章页只写一次。这些断言防的是「18 个章抄出 18 个版本」
    try:
        _bk = load_books()
        c20 = citation_for("wdh-zh", 2, 20)["rows"][0]
        c11 = citation_for("wdh-zh", 1, 1)["rows"][0]
        # 只核对「章页已核」的章：第 4 章起的第一卷各章 start/end 记 null（目录页未取），
        # 拿 None 做减法会抛 TypeError，把整组书目断言一起带成 FAIL，看着像书目坏了
        gap_ok = all((c["end"] - c["start"] + 1 - c["pdf_pages"]) == c["gap"]
                     for b in _bk.values() for v in b.get("volumes") or [] for c in v["chapters"]
                     if c.get("start") is not None and c.get("end") is not None
                     and c.get("pdf_pages") is not None)
        isbn_diff = len({v["isbn"] for v in _bk["wdh-zh"]["volumes"]}) == len(_bk["wdh-zh"]["volumes"])
    except Exception as exc:  # 书目表缺失或被改坏时，自测要报出来而不是崩掉
        print(f"   ! 书目表读取失败：{exc}")
        c20 = c11 = {"citation": ""}
        gap_ok = isbn_diff = False
    print("")
    print("── 判定 ───────────────────────────────────")
    checks = [
        ("生成 5 张卡", len(cards) == 5, f"实际 {len(cards)}"),
        ("拒绝 3 个坏单元", len(rejects) == 3, f"实际 {len(rejects)}"),
        ("校验器通过", rc == 0, f"exit {rc}"),
        ("引文闸拦住编造引文", any("未在块内出现" in e for r in rejects for e in r["errors"]), ""),
        ("数字闸拦住凭空年份", any("未出现在所引原文中" in e for r in rejects for e in r["errors"]), ""),
        ("未指定 --out 时卡区跟着来源走",
         cards_root(argparse.Namespace(doc=doc, sources=str(ws), out="")) == ws / "cards", ""),
        ("覆盖率报告也落在来源旁边，不进正式 reports/",
         str(sa["report"]).startswith(str(ws)), sa["report"]),
        ("未覆盖块缺判定记录时会被报出来", sa["undecided"] == sa["uncited"], f"未判定 {sa['undecided']}/{sa['uncited']}"),
        ("前言证据全部落在标注块内（基线）", sa["fm_bad"] == 0 and sa["fm_checked"] > 0,
         f"{sa['fm_bad']}/{sa['fm_checked']}"),
        ("块号指错会被报出（前言证据不是只写不读）",
         _probe.get("块号指错", (0, 0))[0] == 1, str(_probe.get("块号指错"))),
        ("前言引文被换掉会被报出", _probe.get("引文被换", (0, 0))[0] == 1,
         str(_probe.get("引文被换"))),
        ("恢复后前言核对归零", sa2["fm_bad"] == 0, str(sa2["fm_bad"])),
        ("audit 不给 --doc 时逐文档跑，不产出 coverage-.md",
         not (ws / "reports" / "coverage-.md").exists() and doc in _all_txt, ""),
        ("audit 全库模式给出合计行", "合计" in _all_txt, ""),
        ("沙箱 compose 不往正式 mentions.csv 写",
         mentions_file(ws) == ws / "mentions.csv"
         and mentions_file(ROOT / "sources") == ROOT / "mentions.csv"
         and (ws / "mentions.csv").exists(), str(mentions_file(ws))),
        ("提示词抬头写明注册表指纹", f"digest {_pv0['digest']}" in _p1_txt
         and not _pv0["unknown"] and not _pv0["stale"], f"未知 {len(_pv0['unknown'])}"),
        ("指纹对不上即判为过时提示词，改回后归零",
         _pv1["stale"] == ["batch-01"] and not _pv2["stale"],
         f"改后 {_pv1['stale']}／复原后 {_pv2['stale']}"),
        ("schema 的 sub_type 枚举与注册表逐类型一致（含新子类）", _sub_match,
         f"{len(_sub_enum)} 个类型"),
        ("书目表章页与缺页自洽", gap_ok, ""),
        ("cite 按章生成书目（第 2 卷第 20 章）", c20["citation"].endswith("2020: 019–052."), ""),
        ("不同卷不共用页码与 ISBN",
         c11["citation"].endswith("2020: 031–040.") and "第 1 卷" in c11["citation"] and isbn_diff, ""),
    ]
    for name, passed, extra in checks:
        print(f"   {'PASS' if passed else 'FAIL'}  {name} {extra}")
        ok = ok and passed
    print("")
    print("SELFTEST", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def cmd_cite(args) -> int:
    r = citation_for(args.book, args.vol, args.chapter)
    for x in r["rows"]:
        print(f"[cite] {x['citation']}")
        if x.get("pdf_pages"):
            tail = (f"｜PDF {x['pdf_pages']} 页，比目录章页少 {x['gap']} 页（缺页未标注）"
                    if x["gap"] else f"｜PDF {x['pdf_pages']} 页，与目录章页相合")
            print(f"       第 {x['no']} 章 {x['title']} ｜ 页 {x['pages']}{tail}")
        if x.get("doc_id"):
            print(f"       doc_id: {x['doc_id']}（{x.get('status') or '—'}）")
    if len(r["rows"]) == 1:
        print("       粘进 manifest："
              + json.dumps({"citation": r["rows"][0]["citation"], "citation_status": "complete"},
                           ensure_ascii=False))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="具体知识元提取流水线")
    sub = ap.add_subparsers(dest="cmd", required=True)

    for name, helptext in [
        ("ingest", "切块"),
        ("mine", "机械候选"),
        ("prompt", "生成提示词与 schema"),
        ("compose", "校验并落卡"),
    ]:
        p = sub.add_parser(name, help=helptext)
        p.add_argument("--doc", required=True)
        p.add_argument("--sources", default="")
        if name == "ingest":
            p.add_argument("--max-chars", type=int, default=1200)
            p.add_argument("--force", action="store_true", help="原文改动后仍原地重切（会使历史引文失效）")
        if name == "prompt":
            p.add_argument("--max-blocks", type=int, default=10)
            p.add_argument("--max-chars", type=int, default=6000)
        if name == "compose":
            p.add_argument("--out", default="")
        if name == "compose":
            p.add_argument("--citation", default="")
            p.add_argument("--batch", default="", help="只处理某一批次，如 batch-01")
            p.add_argument("--update", action="store_true", help="仅覆盖未被人工改动过的卡")

    # audit 的 --doc 不是必填：verify 早就能不带 --doc 全库跑，audit 却只能一次一章。
    # 后果很具体——新加一章后没人会记得给它单独跑一次，而「没跑」和「跑过没问题」在磁盘上长得一样。
    p_au = sub.add_parser("audit", help="覆盖与核验报告（不给 --doc 则逐文档跑）")
    p_au.add_argument("--doc", default="")
    p_au.add_argument("--sources", default="")
    p_au.add_argument("--out", default="")

    sub.add_parser("protocol", help="生成提取协议文档")
    p_ct = sub.add_parser("cite", help="按书目表生成某章的书目串")
    p_ct.add_argument("--book", default="wdh-zh")
    p_ct.add_argument("--vol", type=int, required=True)
    p_ct.add_argument("--chapter", type=int, default=None, help="不给则列出该卷全部章")
    p_st = sub.add_parser("selftest", help="全链路自测（合成语料）")
    p_st.add_argument("--sources", default="")

    args = ap.parse_args()
    if args.cmd == "ingest":
        return cmd_ingest(args)
    if args.cmd == "mine":
        return cmd_mine(args)
    if args.cmd == "prompt":
        return cmd_prompt(args)
    if args.cmd == "compose":
        return cmd_compose(args)
    if args.cmd == "audit":
        return cmd_audit(args)
    if args.cmd == "protocol":
        return cmd_protocol()
    if args.cmd == "cite":
        return cmd_cite(args)
    if args.cmd == "selftest":
        return cmd_selftest(args)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

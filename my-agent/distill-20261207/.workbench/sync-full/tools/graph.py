#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""知识图谱构建：从磁盘上的卡片与块分节生成 graph.json 与可交互 HTML。

设计约束（与全系统一致）：
1. 不编造。节点只来自 cards/*/*.md；主题只来自 blocks.jsonl 的 section 字段；
   边只来自三类可机械复核的事实：卡片引用块落在哪一节（归属）、卡内明示的「与 X 分工」、
   两张卡共引同一块（共引）。正式关系（relation-types.yaml 登记的谓词）只读卡片「关系」表，
   表空就是 0 条，不用共引冒名顶替。
2. 归属是「证据所在节」，不是编辑判定的主题归属。图与报告都按这个口径写。
3. 主题按章内小节立项；参考文献/文献综述/著作/论文/网络资料不立主题，若有卡片只引这些块则计入未挂载。

用法：
    python tools/graph.py            # 生成 graph/graph.json 与 graph/knowledge-graph.html
    python tools/graph.py --check    # 只做一致性检查，不写文件
    python tools/graph.py --selftest # 自测
"""
from __future__ import annotations

import argparse
import copy
import html
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARDS = ROOT / "cards"
SOURCES = ROOT / "sources"
OUT_DIR = ROOT / "graph"
TPL = ROOT / "templates" / "graph.html.tpl"

# 不立主题的小节（书目与综述）
SKIP_SECTIONS = {"参考文献", "文献综述", "著作", "论文", "网络资料", "索引", "致谢"}

BOOKS = ROOT / "registry" / "books.yaml"

TYPE_ZH = {
    "term": "术语",
    "idea": "观念",
    "culture": "文化",
    "work": "作品",
    "procedure": "工序",
    "person": "人物",
    "institution": "机构",
    "publication": "出版物",
    "event": "事件",
    "place": "地点",
    "building": "建筑",
    "archive": "档案",
}


def load_chapters() -> dict[str, dict]:
    """doc_id → {no, name}，章号章名只从 registry/books.yaml 读。

    为什么不在这里再写一份章题：章数会从 2 涨到 19，写死两章的结果是第 3 章被
    当成第 2 章、章名还标成「第 2 章 早期文明」——图不报错，但它说谎。
    书目表已经登记过 chapter/title/doc_id，图只是消费者。
    """
    try:
        import yaml
    except ImportError:
        return {}
    if not BOOKS.exists():
        return {}
    d = yaml.safe_load(BOOKS.read_text(encoding="utf-8")) or {}
    out: dict[str, dict] = {}
    for b in d.get("books") or []:
        for v in b.get("volumes") or []:
            for c in v.get("chapters") or []:
                doc = c.get("doc_id")
                if not doc or c.get("chapter") is None:
                    continue
                no = int(c["chapter"])
                title = (c.get("title") or "").strip()
                out[doc] = {
                    "no": no,
                    "name": f"第 {no} 章 {title}".strip(),
                    "vol": v.get("vol"),
                    "vol_suffix": (v.get("title_suffix") or "").strip(),
                    "book_title": (b.get("title_zh") or "").strip(),
                }
    return out


def inferred_chapter(doc: str) -> dict:
    """未登记进书目表的来源：章号取目录名里的 -chNN-，章名取 manifest.title。

    这样即使忘了登记，图也不会把新章标成旧章；但会在 meta.inferred_chapters 里
    点名，让人看得见「这章的名字是推的，不是登记的」。
    """
    m = re.search(r"-ch(\d+)-", doc)
    no = int(m.group(1)) if m else 0
    title = ""
    mf = SOURCES / doc / "manifest.json"
    if mf.exists():
        try:
            title = json.loads(mf.read_text(encoding="utf-8")).get("title") or ""
        except Exception:
            title = ""
    # manifest 里的标题常写成「第 3 章 中世纪」（数字两侧带空格），不认这种写法就会
    # 拼出「第 3 章 第 3 章 中世纪」——章名重复一遍，图上还当真的用
    title = re.sub(r"^第\s*[一二三四五六七八九十百零〇\d]+\s*章[\s:：、.．]*", "", title)
    title = re.sub(r"[（(].*?[）)]$", "", title).strip()
    return {"no": no, "name": (f"第 {no} 章 {title}".strip() if no else doc), "inferred": True}


def parse_front(text: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    if not m:
        return {}
    body = m.group(1)
    out, key, buf = {}, None, []
    for line in body.splitlines():
        if re.match(r"^[a-z_]+:", line):
            if key:
                out[key] = "\n".join(buf).strip()
            key, buf = line.split(":", 1)[0], [line.split(":", 1)[1]]
        elif key:
            buf.append(line)
    if key:
        out[key] = "\n".join(buf).strip()
    return out


def clean_label(s: str) -> str:
    s = s.strip().lstrip("·").strip()
    return re.sub(r"\s+", " ", s)


def load_sections(doc_id: str) -> list[dict]:
    """按块顺序切出小节：[{label, start, end, ids:[...]}]，跳过无 section 的前置块。"""
    path = SOURCES / doc_id / "blocks.jsonl"
    if not path.exists():
        return []
    secs: list[dict] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        b = json.loads(line)
        s = b.get("section") or ""
        if not s:
            continue
        label = clean_label(s)
        if not secs or secs[-1]["raw"] != s:
            secs.append({"raw": s, "label": label, "start": b["id"], "end": b["id"], "ids": [b["id"]]})
        else:
            secs[-1]["ids"].append(b["id"])
            secs[-1]["end"] = b["id"]
    return [s for s in secs if s["label"] not in SKIP_SECTIONS]


def load_cards() -> list[dict]:
    cards = []
    for p in sorted(CARDS.glob("*/*.md")):
        text = p.read_text(encoding="utf-8")
        fm = parse_front(text)
        cid = (fm.get("id") or "").strip()
        if not cid:
            continue
        src = re.search(r"doc_id:\s*(\S+)", text)
        doc = src.group(1) if src else ""
        blocks = sorted({("S" + m.group(1)) for m in re.finditer(r"\[S(\d{4})\]", text)})
        desc_m = re.search(r"## 描述\n+(.*?)(?=\n## |\Z)", text, re.S)
        desc = ""
        if desc_m:
            desc = re.sub(r"\s+", " ", desc_m.group(1)).strip()
        fields_m = re.search(r"## 核心内容\n(.*?)(?=\n## |\Z)", text, re.S)
        field_rows = 0
        if fields_m:
            field_rows = len([l for l in fields_m.group(1).splitlines() if l.strip().startswith("| `")])
        aliases = []
        al_m = re.search(r"^aliases:\n((?:\s+- .*\n)+)", text, re.M)
        if al_m:
            aliases = [re.sub(r'^\s+- "?|"?\s*$', "", l) for l in al_m.group(1).splitlines() if l.strip()]
        cards.append({
            "id": cid,
            "title": (fm.get("title") or cid).strip().strip('"'),
            "type": (fm.get("type") or "").strip(),
            "sub_type": (fm.get("sub_type") or "").strip(),
            "role": (fm.get("role") or "").strip(),
            "doc": doc,
            "blocks": blocks,
            "desc": desc,
            "evidence_status": (fm.get("evidence_status") or "").strip(),
            "confidence": (fm.get("confidence") or "").strip(),
            "fields": field_rows,
            "aliases": aliases,
            "text": text,
            "path": str(p.relative_to(ROOT)).replace("\\", "/"),
        })
    return cards


def division_edges(cards: list[dict]) -> list[dict]:
    """卡内明示的「与 `x` 分工：……」——只认这个句式，别的一律不算。"""
    ids = {c["id"] for c in cards}
    out = []
    pat = re.compile(r"与\s*`([a-z0-9\-]+)`\s*（?[^`]{0,40}?）?\s*分工[：:]\s*([^|；;\n]{1,60})")
    for c in cards:
        for m in pat.finditer(c["text"]):
            tgt = m.group(1)
            if tgt in ids and tgt != c["id"]:
                out.append({"source": c["id"], "target": tgt, "kind": "division",
                            "note": m.group(2).strip("；;。 ")})
    return out


def build() -> dict:
    cards = load_cards()
    by_doc = defaultdict(list)
    for c in cards:
        by_doc[c["doc"]].append(c)

    sections = {}
    for doc in by_doc:
        for s in load_sections(doc):
            sections[(doc, s["label"])] = s

    block_section = {}
    for (doc, _label), s in sections.items():
        for bid in s["ids"]:
            block_section[(doc, bid)] = s["label"]

    # 归属：引用块落在哪一节，按块数计；主归属=块数最多的一节，辅助=其余有引用的小节
    for c in cards:
        cnt = Counter()
        for b in c["blocks"]:
            lab = block_section.get((c["doc"], b))
            if lab:
                cnt[lab] += 1
        ordered = cnt.most_common()
        c["section_counts"] = dict(ordered)
        c["primary"] = ordered[0][0] if ordered else None
        c["aux"] = [lab for lab, n in ordered[1:]] if len(ordered) > 1 else []

    # 共引：同章内两张卡共引 >=2 块，权重=共引块数。跨章不连（块号各自编号，不可比）
    cocite = []
    for doc, group in by_doc.items():
        for i in range(len(group)):
            for j in range(i + 1, len(group)):
                a, b = group[i], group[j]
                n = len(set(a["blocks"]) & set(b["blocks"]))
                if n >= 2:
                    cocite.append({"source": a["id"], "target": b["id"], "kind": "cocite", "weight": n})
    cocite.sort(key=lambda e: (-e["weight"], e["source"], e["target"]))

    division = division_edges(cards)

    # 章节：章号章名从书目表读，按章号排；未登记的按目录名推并点名
    reg = load_chapters()
    docs = sorted(by_doc, key=lambda d: (reg.get(d, {}).get("no") or 10_000, d))
    chap: dict[str, dict] = {}
    inferred: list[dict] = []
    for d in docs:
        info = reg.get(d)
        if not info:
            info = inferred_chapter(d)
            inferred.append({"doc": d, "name": info["name"], "why": "书目表未登记该 doc_id"})
        m = re.search(r"-ch(\d+)", d)
        info["code"] = f'ch{info["no"]:02d}' if info.get("no") else (f"ch{m.group(1)}" if m else "ch00")
        chap[d] = info

    # 主题节点：有卡片归属的小节
    topic_defs = []
    for doc in docs:
        ch, ch_name = chap[doc]["code"], chap[doc]["name"]
        # 序号按「该小节在全章中的位置」编，不是按「第几个有卡的小节」编。
        # 后者一旦给原本 0 卡的小节补上一张卡，同一章后面所有主题 id 都会 +1，
        # 报告里写的 topic-ch02-06 就指到别的题上去了——图看着没变，引用全错位。
        for idx, s in enumerate(load_sections(doc), start=1):
            members = [c for c in cards if c["doc"] == doc and c["primary"] == s["label"]]
            aux_members = [c for c in cards if c["doc"] == doc and s["label"] in c["aux"]]
            if not members:
                continue
            topic_defs.append({
                "id": f"topic-{ch}-{idx:02d}",
                "kind": "topic",
                "label": s["label"],
                "chapter": ch,
                "chapter_no": chap[doc]["no"],
                "chapter_name": ch_name,
                "range": f'{s["start"]}–{s["end"]}',
                "doc": doc,
                "primary_count": len(members),
                "aux_count": len(aux_members),
                "types": dict(Counter(c["type"] for c in members)),
            })

    topic_of = {}
    for t in topic_defs:
        for c in cards:
            if c["doc"] == t["doc"] and c["primary"] == t["label"]:
                topic_of[c["id"]] = t["id"]

    # 未挂载：没有任何可立主题小节被引用
    unmounted = [c["id"] for c in cards if c["id"] not in topic_of]

    # 正式关系：只读卡片「关系」表
    formal = []
    for c in cards:
        m = re.search(r"## 关系\n(.*?)(?=\n## |\Z)", c["text"], re.S)
        if not m:
            continue
        for line in m.group(1).splitlines():
            cells = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(cells) >= 2 and cells[0] and cells[0] != "谓词" and not set(cells[0]) <= set("-: "):
                formal.append({"source": c["id"], "target": cells[1], "kind": "formal", "predicate": cells[0]})

    # 纲领副标题也读书目表：写死「第 1 卷 · 史前至一战」的话，接入第 2 卷就标错了
    vols = sorted({chap[d]["vol"] for d in docs if chap[d].get("vol")})
    book_title = next((chap[d]["book_title"] for d in docs if chap[d].get("book_title")), "")
    if book_title and vols:
        span = f"{vols[0]}" if len(vols) == 1 else f"{vols[0]}–{vols[-1]}"
        tail = next((chap[d]["vol_suffix"] for d in docs
                     if chap[d].get("vol") == vols[-1] and chap[d].get("vol_suffix")), "")
        sub_label = f"《{book_title}》第 {span} 卷" + (f" · {tail}" if tail else "")
    else:
        sub_label = f"{len(docs)} 章 · {len(cards)} 个知识元"
    nodes = [{
        "id": "program-root",        # 不把卷号写进 id：第 2 卷进来后仍是同一个纲领节点
        "kind": "program",
        "label": "设计史知识体系",
        "sub_label": sub_label,
        "count": len(cards),
    }]
    nodes += topic_defs
    for c in cards:
        nodes.append({
            "id": c["id"],
            "kind": "ku",
            "label": c["title"],
            "type": c["type"],
            "type_zh": TYPE_ZH.get(c["type"], c["type"]),
            "sub_type": c["sub_type"],
            "chapter": chap[c["doc"]]["code"],
            "chapter_no": chap[c["doc"]]["no"],
            "chapter_name": chap[c["doc"]]["name"],
            "primary": topic_of.get(c["id"]),
            "primary_label": c["primary"],
            "aux": [t["id"] for t in topic_defs if t["doc"] == c["doc"] and t["label"] in c["aux"]],
            "aux_labels": c["aux"],
            "blocks": c["blocks"],
            "desc": c["desc"],
            "evidence_status": c["evidence_status"],
            "confidence": c["confidence"],
            "fields": c["fields"],
            "aliases": c["aliases"],
            "path": c["path"],
            "section_counts": c["section_counts"],
            "mounted": c["id"] in topic_of,
        })

    links = [{"source": "program-root", "target": t["id"], "kind": "program"} for t in topic_defs]
    for c in cards:
        if topic_of.get(c["id"]):
            links.append({"source": c["id"], "target": topic_of[c["id"]], "kind": "primary"})
    for c in cards:
        for tid in [t["id"] for t in topic_defs if t["doc"] == c["doc"] and t["label"] in c["aux"]]:
            links.append({"source": c["id"], "target": tid, "kind": "aux"})
    links += [{"source": e["source"], "target": e["target"], "kind": "division", "note": e["note"]} for e in division]
    links += [{"source": e["source"], "target": e["target"], "kind": "cocite", "weight": e["weight"]} for e in cocite]
    links += [{"source": e["source"], "target": e["target"], "kind": "formal", "predicate": e["predicate"]} for e in formal]

    data = {
        "meta": {
            "generated": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "cards": len(cards),
            "topics": len(topic_defs),
            "programs": 1,
            "formal": len(formal),
            "primary": sum(1 for l in links if l["kind"] == "primary"),
            "aux": sum(1 for l in links if l["kind"] == "aux"),
            "division": len(division),
            "cocite": len(cocite),
            "unmounted": len(unmounted),
            "types": dict(Counter(c["type"] for c in cards)),
            "docs": {d: len(v) for d, v in by_doc.items()},
            "chapters": [{
                "no": chap[d]["no"], "code": chap[d]["code"], "name": chap[d]["name"], "doc": d,
                "cards": len(by_doc[d]),
                "topics": sum(1 for t in topic_defs if t["doc"] == d),
            } for d in docs],
            "inferred_chapters": inferred,
            "cards_without_doc": sorted(c["id"] for c in cards if not c["doc"]),
        },
        "nodes": nodes,
        "links": links,
        "unmounted": unmounted,
        "rules": {
            "topic": "blocks.jsonl 的 section 字段；参考文献、文献综述、著作、论文、网络资料不立主题。",
            "primary": "卡片所引块出现最多的那一节，按块计；同票取块序在前的一节。",
            "aux": "除主归属外仍被引用的节，各至少 1 块。",
            "formal": f"只读卡片「关系」表中登记谓词的行；{len(cards)} 张卡共登记 {len(formal)} 条，"
                      f"目标不是本图谱卡片 id 的按悬空边报错，不静默丢弃。",
            "division": "卡片正文写明「与 X 分工：……」的句子，只认这一句式。",
            "cocite": "同章两张卡共引同一块 ≥2 块；只表示证据重叠，不表示语义关系。",
            "unmounted": "所引块全部落在不立主题的小节。",
        },
    }
    return data


def check(data: dict) -> list[str]:
    errs = []
    ids = [n["id"] for n in data["nodes"]]
    if len(ids) != len(set(ids)):
        errs.append("节点 id 重复")
    idset = set(ids)
    for l in data["links"]:
        for end in ("source", "target"):
            if l[end] not in idset:
                errs.append(f"悬空边：{l['source']} -> {l['target']}（{l['kind']}）")
                break
    for n in data["nodes"]:
        if n["kind"] == "ku" and n["mounted"]:
            got = [l for l in data["links"] if l["kind"] == "primary" and l["source"] == n["id"]]
            if len(got) != 1:
                errs.append(f"{n['id']} 主归属边数 {len(got)} != 1")
    if data["meta"]["cards"] != len([n for n in data["nodes"] if n["kind"] == "ku"]):
        errs.append("meta.cards 与知识元节点数不符")
    if data["meta"]["primary"] != data["meta"]["cards"] - data["meta"]["unmounted"]:
        errs.append("主归属数 != 卡片数 - 未挂载数")
    # 没有 doc_id 的卡会挂到一个空章节上：章名空、章带空，图上像凭空多一章
    if data["meta"].get("cards_without_doc"):
        errs.append(f'卡片缺 doc_id（会挂到空章节）：{data["meta"]["cards_without_doc"][:5]}')
    # 章节码必须一章一码：两章共用一个码会被画进同一条章带，图上看着像一「章」其实两章
    codes = [c["code"] for c in data["meta"]["chapters"]]
    if len(codes) != len(set(codes)):
        dup = sorted({c for c in codes if codes.count(c) > 1})
        errs.append(f"章节码重复：{dup} —— 检查 registry/books.yaml 或目录名里的 chNN")
    # 每个节点都得落在一个已声明章节里，否则前端的章带与筛选会漏掉它
    known = set(codes)
    for n in data["nodes"]:
        if n["kind"] in ("ku", "topic") and n.get("chapter") not in known:
            errs.append(f"{n['id']} 的章节 {n.get('chapter')!r} 不在 meta.chapters 内")
            break
    # 章有卡却没有主题：正文 blocks.jsonl 没进来。此时卡片全掉进未挂载环、图上多一条空章带，
    # 数字上看不出错（卡还是 106+2），所以必须报错——后期只传卡片不传正文就会撞上这条。
    for c in data["meta"]["chapters"]:
        if c["cards"] and not c["topics"]:
            errs.append(f'第 {c["no"]} 章 {c["doc"]} 有 {c["cards"]} 张卡但 0 个主题 —— 该章正文（blocks.jsonl）未摄入？')
    return errs


def render(data: dict) -> str:
    tpl = TPL.read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    payload = payload.replace("</", "<\\/")
    return tpl.replace("__GRAPH_DATA__", payload)


def selftest() -> int:
    ok = 0
    data = build()
    errs = check(data)
    assert not errs, errs
    ok += 1
    # 主题必为章节小节，且不含书目小节
    assert all(n["kind"] != "topic" or n["label"] not in SKIP_SECTIONS for n in data["nodes"])
    ok += 1
    # 每张卡恰有一个主归属或未挂载
    ku = [n for n in data["nodes"] if n["kind"] == "ku"]
    assert all((n["primary"] is not None) == n["mounted"] for n in ku)
    ok += 1
    # 未挂载的卡不得有 primary 边
    for l in data["links"]:
        if l["kind"] == "primary":
            assert l["source"] not in data["unmounted"]
    ok += 1
    # 正式关系只能来自卡片关系表；当前必为 0
    assert data["meta"]["formal"] == 0
    ok += 1
    # 共引必须同章
    ch = {n["id"]: n.get("chapter") for n in data["nodes"]}
    for l in data["links"]:
        if l["kind"] == "cocite":
            assert ch[l["source"]] == ch[l["target"]]
    ok += 1
    # HTML 不含未替换占位符
    html_text = render(data)
    assert "__GRAPH_DATA__" not in html_text and '"nodes"' in html_text
    ok += 1
    # 模板契约：两套布局与力导向函数都得在，别哪天改坏只剩网格
    tpl = TPL.read_text(encoding="utf-8")
    for key in ('data-layout="force"', 'data-layout="group"', "function physics(",
                "function deoverlap(", "function wrapText(", "const CHARGE = {"):
        assert key in tpl, f"模板缺少 {key}"
    ok += 1
    # 章节必须与来源一一对应、码唯一，且章名与书目表逐字相同（图不许自己拟章名）
    chapters = data["meta"]["chapters"]
    assert len({c["code"] for c in chapters}) == len(chapters)
    reg = load_chapters()
    for c in chapters:
        if c["doc"] in reg:
            assert c["name"] == reg[c["doc"]]["name"], (c["doc"], c["name"], reg[c["doc"]]["name"])
            assert c["no"] == reg[c["doc"]]["no"]
    ok += 1
    # 模板不得再写死章号：写死两章时，第 3 章会被画成第 2 章且不报错
    for bad in ('["ch01","ch02"]', "byRow = {ch01", 'n.chapter==="ch01"?'):
        assert bad not in tpl, f"模板又写死了章节：{bad}"
    ok += 1
    # 空章必须报错：只传卡片不传正文时，不许静默多出一条 0 主题的章带、把卡全塞进未挂载
    bad = copy.deepcopy(data)
    bad["meta"]["chapters"].append({"no": 99, "code": "ch99", "name": "第 99 章 空", "doc": "x",
                                    "cards": 2, "topics": 0})
    assert any("0 个主题" in e for e in check(bad)), "空章没有被 check 拦住"
    ok += 1
    print(f"graph selftest: {ok}/11 PASS")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        return selftest()
    data = build()
    errs = check(data)
    if errs:
        print("\n".join(errs))
        return 1
    if args.check:
        m = data["meta"]
        print(f'卡片 {m["cards"]}｜章 {len(m["chapters"])}｜主题 {m["topics"]}｜主归属 {m["primary"]}｜'
              f'辅助 {m["aux"]}｜正式 {m["formal"]}｜分工 {m["division"]}｜共引 {m["cocite"]}｜'
              f'未挂载 {m["unmounted"]}')
        for c in m["chapters"]:
            print(f'  第 {c["no"]} 章 {c["doc"]}：{c["cards"]} 张 / {c["topics"]} 题')
        if m["inferred_chapters"]:
            print("  注意：以下来源未登记进 registry/books.yaml，章号章名是推的")
            for i in m["inferred_chapters"]:
                print(f'    {i["doc"]} → {i["name"]}')
        return 0
    OUT_DIR.mkdir(exist_ok=True)
    (OUT_DIR / "graph.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT_DIR / "knowledge-graph.html").write_text(render(data), encoding="utf-8")
    m = data["meta"]
    print(f'卡片 {m["cards"]}｜主题 {m["topics"]}｜主归属 {m["primary"]}｜辅助 {m["aux"]}｜'
          f'正式 {m["formal"]}｜分工 {m["division"]}｜共引 {m["cocite"]}｜未挂载 {m["unmounted"]}')
    print(f"写入 {OUT_DIR/'graph.json'} 与 {OUT_DIR/'knowledge-graph.html'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

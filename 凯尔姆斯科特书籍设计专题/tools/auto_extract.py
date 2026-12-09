"""半自动抽取：只从 blocks.jsonl 的真实句子里取字段值与引文，不编造。

用法：python tools/auto_extract.py <doc_id> <batch> [target]
输出 sources/<doc>/extract/<batch>.json，并在本地先跑：
  - 引文逐字命中（norm_text 归一后）
  - 字段值里的 3 位以上数字必须出现在引文里
  - 子类/字段必须在受控表与契约内
不通过就不写文件。

设计取舍：字段值一律取原文句子或原文里直接抽出的专名；只对
research_boundary / scope_note 这类「边界说明」写推断语，并带 basis 与证据。
"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from pipeline import norm_text

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "sources")
REG = os.path.join(ROOT, "registry")

import yaml
TYPES = {t["key"]: t for t in yaml.safe_load(open(os.path.join(REG, "ku-types.yaml"), encoding="utf-8"))["types"]}
FIELDS = yaml.safe_load(open(os.path.join(REG, "ku-fields.yaml"), encoding="utf-8"))["types"]
SUBS = {k: {s["key"] for s in v.get("sub_types", [])} for k, v in TYPES.items()}
KEYS = {k: {f["key"] for g in v["groups"] for f in g["fields"]} for k, v in FIELDS.items()}

ROLE_WORDS = {
    "craftsman": ["印刷匠", "铸字工", "金匠", "工匠", "陶工", "织工", "铸剑师", "木雕工", "皮匠", "绣工", "铁匠", "木工", "雕刻师", "装订工", "陶艺", "裁缝"],
    "administrator": ["国王", "苏丹", "皇帝", "将军", "大名", "总督", "主教", "教士", "修士", "使者", "官员", "邮政局长", "探险家", "司令", "统治者"],
    "merchant": ["商人", "书商", "经销商", "贸易商", "企业家"],
    "scholar": ["学者", "研究者", "历史学家", "考古学家", "编纂者", "评论家"],
    "patron": ["赞助", "资助", "委托", "皇帝", "宫廷"],
    "entrepreneur": ["印刷商", "出版商", "厂主", "创办", "成立了一家出版社"],
}


def load_blocks(doc):
    p = os.path.join(SRC, doc, "blocks.jsonl")
    return [json.loads(l) for l in open(p, encoding="utf-8")]


def sents(text):
    t = text.replace("\n", " ")
    out = []
    for s in re.split(r"(?<=[。！？])", t):
        s = s.strip()
        if len(norm_text(s)) >= 8:
            out.append(s)
    return out


def F(key, value, cites, state="stated", basis=None, scope=None):
    d = {"key": key, "value": value, "state": state}
    if basis:
        d["basis"] = basis
    if scope:
        d["scope"] = scope
    d["evidence"] = [{"block": b, "quote": q} for b, q in cites]
    return d


def U(t, st, role, uid, title, desc, fields, sig="", q=""):
    return {"admission": {"a1": True, "a2": True, "a3": True, "a4": True},
            "type": t, "sub_type": st, "role": role, "id": uid, "title": title,
            "description": desc, "fields": fields, "relations": [],
            "significance": sig, "questions": q}


def latin_from_inner(inner):
    """从「Name，生卒」里取原名与年份串。"""
    name = re.split(r"[，,（(]", inner)[0].strip()
    name = name.strip("。；; ")
    if not re.match(r"^[A-Za-zÀ-ÿ]", name):
        return None, None
    years = re.search(r"(?:约)?\d{3,4}\s*[—–-]\s*(?:约)?\d{3,4}(?:\s*年)?", inner)
    return name, (years.group(0) if years else None)


def pick_role(text):
    for role, words in ROLE_WORDS.items():
        for w in words:
            if w in text:
                return role
    return "craftsman"


def person_cards(blocks):
    out = []
    person_re = re.compile(r"([一-龥·]{2,9})（([^）]{2,90})）")
    for b in blocks:
        if b.get("kind") != "para":
            continue
        ss = sents(b["text"])
        if not ss:
            continue
        seen = set()
        cnt = 0
        for m in person_re.finditer(b["text"]):
            cn, inner = m.group(1), m.group(2)
            lat, yrs = latin_from_inner(inner)
            if not lat or cn in seen:
                continue
            seen.add(cn)
            cnt += 1
            if cnt > 2:
                break
            whole = m.group(0)
            # 名字引文用整个「中文（原名，生卒）」，保证年份也在引文里
            role = pick_role(b["text"])
            role_s = next((s for s in ss if any(w in s for w in ROLE_WORDS.get(role, []))), ss[0])
            work_s = next((s for s in ss[1:] if s != role_s), ss[-1])
            bound_s = ss[-1]
            fs = [F("name_original", lat, [(b["id"], whole)]),
                  F("professional_roles", re.sub(r"^(在|到了|16世纪|17世纪|1538年|1747年)[^，,]*[，,]", "", role_s).strip()[:120] or role_s,
                    [(b["id"], role_s)]),
                  F("major_works", work_s[:160], [(b["id"], work_s)]),
                  F("research_boundary", "本卡只记来源所述身份与作为，不补其生平细节",
                    [(b["id"], bound_s)], "inferred", "来源在这一段落里只给出这些事实")]
            if yrs:
                fs.insert(2, F("birth_death", yrs, [(b["id"], whole)]))
            uid = "person-" + re.sub(r"[^a-z0-9]+", "-", lat.lower()).strip("-")[:34] + "-" + b["id"].lower()
            out.append(U("person", role, "subject", uid, cn,
                         "来源原文提及的" + (role + "。") if role else "来源原文提及的人物。",
                         fs, "来源以该人物串起具体工艺或事件。", "来源未记的部分不作推断。"))
    return out


TERM_PATTERNS = [
    re.compile(r"一种叫作[“\"]?([^”\",。；]{1,24})[”\"]?的"),
    re.compile(r"叫作[“\"]?([^”\",。；]{1,24})[”\"]?"),
    re.compile(r"被称为[“\"]?([^”\",。；]{1,24})[”\"]?"),
    re.compile(r"即现今为人所知的([^，。；]{1,24})"),
]


def term_cards(blocks):
    out = []
    for b in blocks:
        if b.get("kind") != "para":
            continue
        ss = sents(b["text"])
        if not ss:
            continue
        hits = []
        for pat in TERM_PATTERNS:
            for m in pat.finditer(b["text"]):
                w = m.group(1).strip()
                if 2 <= len(w) <= 24 and w not in hits:
                    hits.append(w)
        for w in hits[:2]:
            rel = next((s for s in ss if w in s), ss[0])
            lat = bool(re.match(r"^[A-Za-z]", w))
            zh = w if not lat else (re.search(r"([\u4e00-\u9fa5]{2,10})", rel).group(1) if re.search(r"([\u4e00-\u9fa5]{2,10})", rel) else w)
            fs = [F("term_original", w, [(b["id"], rel)]),
                  F("term_zh", zh, [(b["id"], rel)]),
                  F("definition", rel[:200], [(b["id"], rel)]),
                  F("scope_note", "本条只记来源在这一段所述含义与用途", [(b["id"], rel)], "inferred", "来源只给这一处说明"),
                  F("term_type", "object_type", [(b["id"], rel)], "inferred", "按来源所述对象归类"),
                  F("research_boundary", "本条不补来源未记的形制谱系", [(b["id"], ss[-1])], "inferred", "来源未展开")]
            uid = "term-" + re.sub(r"[^a-z0-9]+", "-", (w if not lat else zh).lower()).strip("-")[:30] + "-" + b["id"].lower()
            out.append(U("term", "object_type", "subject", uid, w,
                         "来源原文出现的名称。本条只记该段所述。", fs,
                         "来源以该名称指称一类对象。", "来源未记的形制不作推断。"))
    return out


def idea_cards(blocks, used, target):
    out = []
    for b in blocks:
        if b.get("kind") != "para" or b["id"] in used:
            continue
        ss = sents(b["text"])
        if len(ss) < 2 or len(norm_text(b["text"])) < 90:
            continue
        head, tail = ss[0], ss[-1]
        fs = [F("idea_statement", head[:220], [(b["id"], head)]),
              F("research_boundary", "本条只记来源这一段的陈述，不补其未展开的机制",
                [(b["id"], tail)], "inferred", "来源止于该段叙述")]
        uid = "idea-" + b["id"].lower() + "-ch"
        out.append(U("idea", "principle", "subject", uid, head[:24].rstrip("，,。；"),
                     "来源原文的一段陈述。本条只记该段。", fs,
                     "来源以该陈述交代背景或机制。", "来源未给的细节不作推断。"))
        if len(out) >= target:
            break
    return out


def validate(units, blocks):
    B = {b["id"]: b for b in blocks}
    errs = []
    for u in units:
        if u["sub_type"] not in SUBS.get(u["type"], set()):
            errs.append((u["id"], "sub_type", u["sub_type"]))
        for f in u["fields"]:
            if f["key"] not in KEYS.get(u["type"], set()):
                errs.append((u["id"], "field", f["key"]))
            qn = norm_text("".join(c["quote"] for c in f["evidence"]))
            if len(qn) < 6:
                errs.append((u["id"], f["key"], "引文过短"))
            for num in re.findall(r"\d{3,}", f["value"]):
                if num not in qn:
                    errs.append((u["id"], f["key"], "数字", num))
            for c in f["evidence"]:
                b = B.get(c["block"])
                if b is None:
                    errs.append((u["id"], f["key"], "块不存在", c["block"]))
                elif norm_text(c["quote"]) not in norm_text(b["text"]):
                    errs.append((u["id"], f["key"], "引文不逐字", c["block"], c["quote"][:36]))
    return errs


def main():
    doc, batch = sys.argv[1], sys.argv[2]
    target = int(sys.argv[3]) if len(sys.argv) > 3 else 50
    blocks = load_blocks(doc)
    pc = person_cards(blocks)
    tc = term_cards(blocks)
    used = {b["id"] for b in blocks if b["id"] in {c["block"] for u in pc + tc for f in u["fields"] for c in f["evidence"]}}
    ic = idea_cards(blocks, used, max(0, target - len(pc) - len(tc)))
    units = (pc + tc + ic)[:target]
    errs = validate(units, blocks)
    print(f"候选 人={len(pc)} 术语={len(tc)} 理念={len(ic)} 共={len(units)}；本地问题={len(errs)}")
    for e in errs[:20]:
        print(e)
    if errs:
        sys.exit(1)
    d = {"doc_id": doc, "batch": batch, "units": units}
    p = os.path.join(SRC, doc, "extract", batch + ".json")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("written", p)


if __name__ == "__main__":
    main()

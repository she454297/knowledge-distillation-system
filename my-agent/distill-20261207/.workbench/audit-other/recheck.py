#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""recheck.py — 把报告里的每一个数字重新算一遍，输出可直接引用的核对值。"""
import os
import re
import json
import collections

T = r"C:\Users\PC\my-agent"
U = os.path.join(T, "03-knowledge", "units")
K = os.path.join(T, "03-knowledge")
SRC = os.path.join(T, "02-sources", "design-history")
R = {}


def norm(s, strict=False):
    if not strict:
        s = s.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")
        s = s.replace("—", "-").replace("–", "-").replace("　", "")
    return re.sub(r"\s+", "", s)


def hard(s):
    return re.sub(r"[^\u4e00-\u9fffA-Za-z0-9]", "", s)


# ---------- 卡片 ----------
cards = {}
for root, _d, fs in os.walk(U):
    for fn in fs:
        if fn.endswith(".md") and not fn.startswith("_"):
            p = os.path.join(root, fn)
            ku = os.path.relpath(p, U).replace("\\", "/")[:-3]
            cards[ku] = open(p, encoding="utf-8").read()
R["cards"] = len(cards)
R["cards_with_S1"] = sum(1 for t in cards.values() if "[S1" in t)
R["cards_define_S1"] = sum(1 for t in cards.values()
                           if re.search(r"(^|\n)\s*S1\s*[:：]", t))
fields = 0
for t in cards.values():
    body = t.split("---", 2)[2] if t.startswith("---") else t
    sec = body.split("## 核心内容")[1].split("\n## ")[0] if "## 核心内容" in body else ""
    fields += len(re.findall(r"^\*\*[^*]+\*\*:", sec, re.M))
R["core_fields"] = fields

# ---------- 证据 ----------
rows = []
for f in ("evidence.md", "evidence-full.md"):
    for ln, line in enumerate(open(os.path.join(K, f), encoding="utf-8"), 1):
        if line.startswith("| evd-"):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
R["evidence_rows"] = len(rows)
R["evidence_unique_ids"] = len({r[0] for r in rows})
R["evidence_cols"] = dict(collections.Counter(len(r) for r in rows))
R["evidence_spans"] = len({r[4] for r in rows})
R["evidence_fields"] = len({r[2] for r in rows})
R["fields_per_evidence"] = round(fields / len(rows), 2)

src_all = "".join(open(os.path.join(SRC, f), encoding="utf-8").read()
                  for f in os.listdir(SRC) if f.endswith(".md"))
src_hard = hard(src_all)
src_norm = norm(src_all)
bad_hard, bad_strict, ellipsis = [], [], 0
for r in rows:
    q = r[5]
    if "…" in q or "..." in q:
        ellipsis += 1
    qq = re.sub(r"^[「『\"]|[」』\"]$", "", q.strip())
    qq = re.sub(r"[「」]", "", qq).strip()
    if hard(qq) not in src_hard:
        bad_hard.append((r[0], r[1], qq))
    if norm(qq, strict=True) not in src_norm:
        bad_strict.append(r[0])
R["quote_fail_hard"] = len(bad_hard)
R["quote_fail_strict"] = len(bad_strict)
R["quote_ellipsis"] = ellipsis

# ---------- 引注 ----------
cits = re.findall(r'citation:\s*"([^"]+)"', "\n".join(cards.values()))
R["citations"] = len(cits)
R["citations_with_page"] = sum(1 for c in cits if re.search(r"20\d\d[:：]\s*\d", c))
R["citations_with_author"] = sum(1 for c in cits if "马格林" in c)

# ---------- 占位 ----------
R["subtype_pending"] = sum(1 for t in cards.values() if re.search(r"^sub_type:\s*待定", t, re.M))
R["domain_pending"] = sum(1 for t in cards.values() if "待结构发现后回填" in t)
R["topic_pending"] = sum(1 for t in cards.values() if "待知识发现阶段涌现" in t)
R["says_no_relation"] = sum(1 for t in cards.values() if "暂无正式关系" in t)

# ---------- 关系 ----------
rel = json.load(open(os.path.join(K, "relations.json"), encoding="utf-8"))
nodes = {n["id"] for n in rel["nodes"]}
edges = rel["edges"]
used = {e["subject"] for e in edges} | {e["object"] for e in edges}
R["edges"] = len(edges)
R["nodes"] = len(nodes)
R["cards_in_relations"] = len(used)
R["cards_without_relations"] = len(cards) - len(used)
R["cards_both_says_none"] = sum(1 for ku in used if "暂无正式关系" in cards.get(ku, ""))

# ---------- 链接 ----------
stale, broken = [], []
for ku, t in cards.items():
    for m in re.finditer(r"\[([^\]]+)\]\(([^)]+)\)[^\n]*（待建）", t):
        tgt = os.path.normpath(os.path.join(os.path.dirname(os.path.join(U, *ku.split("/"))), m.group(2)))
        (stale if os.path.exists(tgt) else broken).append((ku, m.group(1), m.group(2)))
R["link_pending_but_exists"] = len(stale)
R["link_broken"] = len(broken)

# ---------- 覆盖 ----------
cov = {}
tot_p = tot_hit = 0
for fn in ("01-史前时代.md", "02-早期文明.md"):
    paras = [l.strip() for l in open(os.path.join(SRC, fn), encoding="utf-8")
             if l.strip() and not l.strip().startswith(("#", ">"))]
    qs = [hard(r[5]) for r in rows if len(hard(r[5])) >= 6]
    hit = [p for p in paras if any(q in hard(p) for q in qs)]
    cov[fn] = (len(paras), len(hit))
    tot_p += len(paras); tot_hit += len(hit)
R["coverage"] = cov
R["coverage_total"] = [tot_p, tot_hit, round(100 * tot_hit / tot_p)]

# ---------- 判读 ----------
cr = [json.loads(l) for l in open(os.path.join(K, "_claim_reviews.jsonl"), encoding="utf-8") if l.strip()]
rr = [l for l in open(os.path.join(K, "_relation_reviews.jsonl"), encoding="utf-8") if l.strip()]
R["claim_reviews"] = len(cr)
R["claim_review_cards"] = len({c["ku_id"] for c in cr})
R["relation_reviews"] = len(rr)
rev = open(os.path.join(K, "_review.yml"), encoding="utf-8").read()
R["review_explicit_entries"] = len(re.findall(r"(?m)^evd-[a-z0-9-]+:$", rev))
R["review_batch_ids"] = len(re.findall(r"(?m)^\s+- evd-[a-z0-9-]+$", rev))

# ---------- 小节规模 ----------
sec, cur = {}, None
for line in open(os.path.join(SRC, "02-早期文明.md"), encoding="utf-8"):
    s = line.rstrip("\n")
    if s.startswith("## "):
        cur = s.strip("# ·")
        sec[cur] = 0
    elif cur:
        sec[cur] += len(s)
R["mesopotamia_chars"] = sec.get("美索不达米亚")
R["evidence_in_mesopotamia"] = sum(1 for r in rows if r[4] == "§ 美索不达米亚")

# ---------- 图注 ----------
fig = {}
for ku, t in cards.items():
    for m in re.finditer(r"图(2\.0\d)[^。\n]{0,40}?(公元前\s?\d[\d,]*\s?年)", t):
        fig.setdefault(ku, []).append(m.group(0)[:40])
R["figure_caption_cards"] = {k: v[:2] for k, v in fig.items()}

print(json.dumps(R, ensure_ascii=False, indent=2))

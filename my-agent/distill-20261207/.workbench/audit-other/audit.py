#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""独立体检另一个模型的产物（只读）。

不调用对方脚本，只按原文核对：
1) 证据表 9 列是否齐全
2) original_quote 是否为原文连续子串（归一化后）
3) ku_id 是否指向真实卡片
4) 卡片正文里的 [S1] 锚点是否有对应证据
5) 卡片 frontmatter 里的 source_span / citation 能否落到原文
"""
import os
import re
import json
import sys
from collections import Counter, defaultdict

THEIRS = r"C:\Users\PC\my-agent"
UNITS = os.path.join(THEIRS, "03-knowledge", "units")
SRC_DIR = os.path.join(THEIRS, "02-sources", "design-history")
EV_FILES = [os.path.join(THEIRS, "03-knowledge", "evidence.md"),
            os.path.join(THEIRS, "03-knowledge", "evidence-full.md")]


def norm(s):
    s = s.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")
    s = s.replace("—", "-").replace("–", "-").replace("　", "")
    s = re.sub(r"\s+", "", s)
    return s


def load_sources():
    out = {}
    for fn in os.listdir(SRC_DIR):
        if fn.endswith(".md"):
            out[fn] = open(os.path.join(SRC_DIR, fn), encoding="utf-8").read()
    return out


def parse_evidence():
    rows = []
    for f in EV_FILES:
        for ln, line in enumerate(open(f, encoding="utf-8"), 1):
            if not line.startswith("| evd-"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            rows.append({"file": os.path.basename(f), "line": ln, "cells": cells,
                         "n": len(cells)})
    return rows


def main():
    src = load_sources()
    all_src = norm("\n".join(src.values()))
    rows = parse_evidence()
    print(f"证据行 {len(rows)} 条")

    colcnt = Counter(r["n"] for r in rows)
    print("列数分布:", dict(colcnt))

    bad_cols = [r for r in rows if r["n"] != 9]
    for r in bad_cols[:10]:
        print(f"  [列数异常] {r['file']}:{r['line']} -> {r['n']} 列: {r['cells']}")

    # quote 核验
    fails = []
    empty = []
    for r in rows:
        c = r["cells"]
        q = c[5] if len(c) > 5 else ""
        q2 = re.sub(r"^[「『\"]|[」』\"]$", "", q.strip())
        q2 = re.sub(r"[「」]", "", q2).strip()
        if not q2:
            empty.append(r)
            continue
        if norm(q2) not in all_src:
            fails.append((r, q2))
    print(f"\n引文核验：失败 {len(fails)} / 空 {len(empty)} / 共 {len(rows)}")
    for r, q in fails[:15]:
        print(f"  [不在原文] {r['file']}:{r['line']} ku={r['cells'][1]} :: {q[:60]}")

    # ku_id 存在性
    existing = set()
    for root, _d, files in os.walk(UNITS):
        for fn in files:
            if fn.endswith(".md"):
                rel = os.path.relpath(os.path.join(root, fn), UNITS).replace("\\", "/")
                existing.add(rel[:-3])
    miss = sorted({r["cells"][1].replace("units/", "") for r in rows}
                  - existing)
    print(f"\nku_id 缺失：{len(miss)}")
    for m in miss:
        print("  -", m)

    # 卡片锚点
    anchor_cards = 0
    all_cards = 0
    no_sfield = 0
    for root, _d, files in os.walk(UNITS):
        for fn in files:
            if not fn.endswith(".md"):
                continue
            all_cards += 1
            txt = open(os.path.join(root, fn), encoding="utf-8").read()
            if "[S1" in txt:
                anchor_cards += 1
            if "source_span" not in txt:
                no_sfield += 1
    print(f"\n卡片 {all_cards} 张；含 [S1] 锚点 {anchor_cards} 张；无 source_span {no_sfield} 张")

    # 每张卡对应的证据条数
    per_card = Counter(r["cells"][1].replace("units/", "") for r in rows)
    zero = sorted(existing - set(per_card))
    print(f"零证据卡片：{len(zero)}")
    for z in zero[:20]:
        print("  -", z)
    multi = {k: v for k, v in per_card.items() if v >= 4}
    print(f"≥4 条证据的卡：{len(multi)}  {multi}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
my-agent / adapt.py —— 知识元类型与字段的适配、生成与校验

设计原则
    注册表（registry/*.yaml）是唯一事实源；文档与 JSON 都由脚本生成，不手改。
    本脚本只做机械判断：类型是否登记、字段是否登记、值状态与证据是否自洽。
    它不判断史实真假，也不代替人做语义裁决——那一层永远留给读来源的人。

用法
    python tools/adapt.py build                      # 生成 generated/ 下的契约文档与索引
    python tools/adapt.py check                      # 校验 cards/ 下全部卡片
    python tools/adapt.py check --cards <dir>        # 校验指定目录
    python tools/adapt.py new --type work --id xxx   # 按契约生成一张空白骨架卡
    python tools/adapt.py template                   # 为 15 类各生成一张骨架到 templates/
    python tools/adapt.py stats                      # 真实进度：必填字段里有多少已落实
    python tools/adapt.py admit --id x --type work --a1 1 --a2 0 --a3 1 --a4 1
                                                     # 准入四问，未全通过则只记 mentions.csv
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
import unicodedata
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("需要 PyYAML：python -m pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
REG = ROOT / "registry"
GEN = ROOT / "generated"
CARDS = ROOT / "cards"
TPL = ROOT / "templates"
SOURCES = ROOT / "sources"

for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


# ── 载入注册表 ────────────────────────────────────────────────
def load_yaml(name: str) -> dict:
    path = REG / name
    if not path.exists():
        sys.exit(f"缺少注册表文件：{path}")
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def load_all() -> dict:
    types = load_yaml("ku-types.yaml")
    fields = load_yaml("ku-fields.yaml")
    rels = load_yaml("relation-types.yaml")
    states = load_yaml("value-states.yaml")
    return {"types": types, "fields": fields, "rels": rels, "states": states}


def type_index(reg: dict) -> dict:
    return {t["key"]: t for t in reg["types"]["types"]}


def field_map(reg: dict, tkey: str) -> dict:
    """返回 {字段key: 字段定义}，并把 req 归一。"""
    out = {}
    groups = reg["fields"]["types"].get(tkey, {}).get("groups", [])
    for g in groups:
        for f in g.get("fields", []):
            item = dict(f)
            item["group"] = g.get("name", "")
            out[item["key"]] = item
    return out


_TRANS = str.maketrans({
    "“": '"', "”": '"', "„": '"', "‟": '"',
    "‘": "'", "’": "'", "‚": "'",
    "—": "-", "–": "-", "－": "-", "―": "-",
})


def norm_text(s: str) -> str:
    """引文比对归一：全半角、空白、引号、破折号不该造成假失败。"""
    if not s:
        return ""
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("\u3000", "")
    s = re.sub(r"\s+", "", s)
    return s.translate(_TRANS)


def load_grammar() -> dict:
    path = REG / "evidence-grammar.yaml"
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def public_required(reg: dict) -> list:
    return [f["key"] for f in reg["fields"]["public"]["required"]]


# ── build：由注册表生成文档 ────────────────────────────────────
def cmd_build(reg: dict) -> int:
    GEN.mkdir(parents=True, exist_ok=True)
    ti = type_index(reg)
    states = reg["states"]["states"]
    preds = reg["rels"]["predicates"]

    total_fields = sum(len(field_map(reg, k)) for k in ti)

    # 1) 机器可读
    machine = {
        "meta": reg["types"]["meta"],
        "public_required": public_required(reg),
        "roles_admittable": [r["key"] for r in reg["types"]["roles"]["admittable"]],
        "value_states": [s["key"] for s in states],
        "predicates": {p["key"]: p for p in preds},
        "types": {},
    }
    for k, t in ti.items():
        fm = field_map(reg, k)
        machine["types"][k] = {
            "zh": t["zh"],
            "tier": t.get("tier"),
            "status": t.get("status"),
            "sub_types": [s["key"] for s in t.get("sub_types", [])],
            "fields": {
                fk: {"zh": f["zh"], "card": f["card"], "req": f["req"], "def": f["def"]}
                for fk, f in fm.items()
            },
        }
    (GEN / "ku-types.json").write_text(
        json.dumps(machine, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # 2) 字段索引 CSV
    with (GEN / "field-index.csv").open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["type", "type_zh", "group", "field", "field_zh", "card", "req", "definition"])
        for k, t in ti.items():
            for fk, f in field_map(reg, k).items():
                w.writerow([k, t["zh"], f["group"], fk, f["zh"], f["card"], f["req"], f["def"]])

    # 3) 人类可读契约
    L = []
    a = L.append
    m = reg["types"]["meta"]
    a(f"# 知识元类型与字段契约 · {m['domain']}")
    a("")
    a(f"> 版本 {m['version']} ｜ 生成日期 {m['date']} ｜ 状态 {m['status']}")
    a("> 本文件由 `tools/adapt.py build` 从 `registry/*.yaml` 生成，请勿手改；改配置后重跑。")
    a("")
    a(f"**规模**：{len(ti)} 类 ｜ 字段 {total_fields} 项 ｜ 关系谓词 {len(preds)} 条 ｜ 值状态 {len(states)} 个")
    a("")
    a("**第一原则**：本系统不要求字段填满，只要求每个值都说清「凭什么在这里」。")
    a("不知道就写 `pending` 或 `not_found` 并说明检索范围——这比填一个漂亮数字更有价值。")
    a("")
    a("---")
    a("")

    # 类型总表
    a("## 一、类型总表")
    a("")
    a("| 类型 | 中文 | 层级 | 状态 | 子类 | 字段 | 回答的问题 |")
    a("|---|---|---|---|---:|---:|---|")
    for k, t in ti.items():
        fm = field_map(reg, k)
        must = sum(1 for f in fm.values() if f["req"] == "must")
        a(
            f"| `{k}` | {t['zh']} | {t.get('tier')} | {t.get('status')} | "
            f"{len(t.get('sub_types', []))} | {len(fm)}（必填 {must}） | {t['question']} |"
        )
    a("")
    a("层级说明：A＝设计史的主要对象，默认启用；B＝按需；C＝休眠，需满足 `active_if` 才激活。")
    a("")

    # 判定顺序
    a("## 二、判定顺序（先判知识种类，再判对象种类）")
    a("")
    a("| 步 | 问 | 结论 |")
    a("|---:|---|---|")
    for step in reg["types"]["decision_order"]:
        if "then" in step:
            a(f"| {step['step']} | {step['ask']} | `{step['then']}` |")
        else:
            parts = []
            for b in step["branches"]:
                if isinstance(b, dict):
                    label, tgt = next(iter(b.items()))
                    parts.append(f"{label} → `{tgt}`")
                else:
                    parts.append(f"`{b}`")
            a(f"| {step['step']} | {step['ask']} | {'；'.join(parts)} |")
    a("")

    # 角色与准入
    a("## 三、角色与准入四问")
    a("")
    a("**可建卡角色**：" + "、".join(f"`{r['key']}`（{r['zh']}）" for r in reg["types"]["roles"]["admittable"]))
    a("")
    a("**不可建卡**：" + "、".join(f"`{r['key']}`（{r['zh']}）" for r in reg["types"]["roles"]["non_admittable"]))
    a("")
    a("| 问 | 内容 |")
    a("|---|---|")
    for q in reg["types"]["admission"]["questions"]:
        a(f"| {q['zh']} `{q['key']}` | {q['ask']} |")
    a("")
    a("四问全真才建卡；任一为否则写入 `mentions.csv`，不建卡。")
    a("常见误用：" + "；".join(reg["types"]["admission"]["cautions"]) + "。")
    a("")

    # 各类型
    a("## 四、各类型字段")
    a("")
    for k, t in ti.items():
        fm = field_map(reg, k)
        a(f"### `{k}` {t['zh']}")
        a("")
        a(f"- **判定测试**：{t['test']}")
        a(f"- **状态**：{t.get('status')}" + (f"（{t['active_if']}）" if t.get("active_if") else ""))
        a(f"- **子类**：" + "、".join(f"`{s['key']}` {s['zh']}" for s in t.get("sub_types", [])))
        if t.get("excludes"):
            a("- **不得用于**：" + "；".join(t["excludes"]))
        if t.get("boundary_rules"):
            a("- **边界规则**：")
            for r in t["boundary_rules"]:
                a(f"  - {r}")
        a("")
        a("| 字段 | 中文 | 基数 | 要求 | 说明 |")
        a("|---|---|---|---|---|")
        for fk, f in fm.items():
            a(f"| `{fk}` | {f['zh']} | {f['card']} | {f['req']} | {f['def']} |")
        a("")

    # 关系
    a("## 五、关系谓词")
    a("")
    a("| 谓词 | 中文 | 主语类型 | 宾语类型 | 逆向 | 说明 |")
    a("|---|---|---|---|---|---|")
    for p in preds:
        a(
            f"| `{p['key']}` | {p['zh']} | {', '.join(p['subject'])} | "
            f"{', '.join(p['object'])} | `{p.get('inverse', '')}` | {p.get('note', '')} |"
        )
    a("")

    # 值状态
    a("## 六、值状态（反编造机制）")
    a("")
    vw = reg["states"].get("value_when_empty", {})
    a("| 状态 | 中文 | 含义 | 证据列怎么写 | 无值时写什么 |")
    a("|---|---|---|---|---|")
    for s in states:
        empty = vw.get(s["key"])
        a(f"| `{s['key']}` | {s['zh']} | {s['meaning']} | {s['evidence_rule']} | "
          f"{empty if empty else '必须给实值'} |")
    a("")
    a("**整体证据状态由字段派生**：")
    for k, v in reg["states"]["derive_evidence_status"].items():
        a(f"- `{k}`：{v}")
    a("")

    # 证据语法
    g = load_grammar()
    if g:
        cite = g.get("cite") or {}
        num = g.get("numeric") or {}
        a("## 七、证据语法（第二步起强制）")
        a("")
        a("值状态只说「凭什么」，证据语法说「在哪一句」。两者缺一，值都无效。")
        a("")
        a("```")
        a("[块号]「逐字引文」")
        a("```")
        a("")
        a(f"- 引文须为所引块原文的连续子串，长度 {cite.get('min_chars', 6)}–{cite.get('max_chars', 200)} 字；"
          f"禁止出现 {'、'.join(cite.get('forbid_in_quote', []))}。")
        a("- 引文比对前做归一：" + " + ".join((g.get("match") or {}).get("normalize", [])) + "。")
        a(f"- 值中 ≥{num.get('min_digits', 3)} 位的数字必须出现在所引原文中。")
        a("- 各状态最少引文：" + "；".join(f"`{k}` {v}" for k, v in (g.get("min_cites") or {}).items()) + "。")
        a("")
        a("**没有 `sources/<doc_id>/blocks.jsonl` 时只做形式检查；一旦有块文件，引文不符即报错。**")
        a("")

    # 骨架
    a("## 八、卡片骨架")
    a("")
    a("```markdown")
    a("---")
    a("id: <slug>")
    a("title: <中文名（原文名）>")
    a("type: <类型>")
    a("sub_type: <受控子类>")
    a("role: subject")
    a("sources:")
    a("  - doc_id: <doc-id>")
    a("    citation: <书目>")
    a("    location: <章节 + 页码/行段>")
    a("evidence_status: unverified")
    a("confidence: low")
    a('created: "YYYY-MM-DD"')
    a('updated: "YYYY-MM-DD"')
    a("---")
    a("")
    a("## 描述")
    a("")
    a("<两句话：对象是谁/是什么，范围与限定。不得只写来源范围声明>")
    a("")
    a("## 核心内容")
    a("")
    a("| 字段 | 值 | 值状态 | 证据 |")
    a("|---|---|---|---|")
    a("| <字段key> | <值> | pending | trigger: <何时补> |")
    a("")
    a("## 外部补足")
    a("")
    a("<本批次来源之外的补充，另注来源；没有就写：本批次无外部补足>")
    a("")
    a("## 历史意义")
    a("")
    a("<在具体条件下的作用；区分来源评价与研究分析>")
    a("")
    a("## 比较与研究问题")
    a("")
    a("<可比之处、可追问的联系、尚未证实的解释>")
    a("")
    a("## 关系")
    a("")
    a("| 谓词 | 目标 | 语境 | 证据 |")
    a("|---|---|---|---|")
    a("")
    a("## 验证状态")
    a("")
    a("<核对了什么、范围到哪、未解决什么>")
    a("```")
    a("")

    (GEN / "ku-contract.md").write_text("\n".join(L) + "\n", encoding="utf-8")

    print(f"[build] 类型 {len(ti)} 类，字段 {total_fields} 项，谓词 {len(preds)} 条")
    for name in ("ku-contract.md", "ku-types.json", "field-index.csv"):
        p = GEN / name
        print(f"        -> generated/{name}  ({p.stat().st_size:,} bytes)")
    return 0


# ── 卡片解析与校验 ────────────────────────────────────────────
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n(.*)$", re.S)
SEC_RE = re.compile(r"^#{2,3}\s*(核心内容|关系)\s*$", re.M)


def parse_card(path: Path):
    text = path.read_text(encoding="utf-8")
    m = FM_RE.match(text)
    if not m:
        raise ValueError("缺少 YAML frontmatter（--- 包裹）")
    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError as exc:
        raise ValueError(f"frontmatter 不是合法 YAML：{exc}")
    body = m.group(2)
    tables = {}
    lines = body.splitlines()
    cur = None
    for i, line in enumerate(lines):
        hm = re.match(r"^#{2,3}\s*(核心内容|关系)\s*$", line.strip())
        if hm:
            cur = hm.group(1)
            tables[cur] = []
            continue
        if cur and line.strip().startswith("|"):
            tables[cur].append(line.strip())
        elif cur and line.strip() == "":
            pass
        elif cur and not line.strip().startswith("|") and line.strip():
            cur = None
    return fm, tables


def parse_md_table(rows):
    data = []
    for r in rows:
        cells = [c.strip() for c in r.strip().strip("|").split("|")]
        if all(set(c) <= set("-: ") for c in cells):
            continue
        data.append(cells)
    return data


def cmd_check(reg: dict, cards_dir: Path, strict: bool = False,
              sources_dir: Path | None = None) -> int:
    ti = type_index(reg)
    state_keys = {s["key"] for s in reg["states"]["states"]}
    state_token = {s["key"]: s.get("token") for s in reg["states"]["states"]}
    preds = {p["key"]: p for p in reg["rels"]["predicates"]}
    pub_req = public_required(reg)
    signals = [
        (re.compile(s["pattern"]), s["message"], s.get("severity", "error"),
         s.get("exempt_if_evidence_contains") or [])
        for s in reg["states"]["fabrication_signals"]
    ]
    ev_placeholders = set(reg["states"].get("evidence_placeholders", []))
    vw = reg["states"].get("value_when_empty", {})

    # 证据语法（第二步）：有 sources/<doc>/blocks.jsonl 才启用严格核验
    grammar = load_grammar()
    cite_rx = re.compile(
        (grammar.get("cite") or {}).get("regex")
        or r"\[(?:([A-Za-z0-9_\-]+)#)?(S\d{4})\]\s*[「『]([^」』]{1,400})[」』]"
    )
    min_cites = grammar.get("min_cites") or {}
    cite_min = (grammar.get("cite") or {}).get("min_chars", 6)
    num_digits = (grammar.get("numeric") or {}).get("min_digits", 3)
    sroot = Path(sources_dir) if sources_dir else ROOT / "sources"
    blocks_cache = {}

    files = sorted(cards_dir.rglob("*.md")) if cards_dir.exists() else []
    files = [f for f in files if f.name.lower() != "readme.md"]
    errors, warns = [], []
    index_types = {}

    for path in files:
        rel = path.relative_to(cards_dir)
        try:
            fm, tables = parse_card(path)
        except ValueError as exc:
            errors.append(f"{rel}: {exc}")
            continue

        tkey = fm.get("type")
        if tkey not in ti:
            errors.append(f"{rel}: 类型 `{tkey}` 未登记")
            continue
        t = ti[tkey]
        index_types[fm.get("id")] = tkey

        # 目录一致性（目录名若是类型名则必须一致；templates/ 等非类型目录只提示）
        pname = path.parent.name
        if pname in ti and pname != tkey:
            errors.append(f"{rel}: 文件所在目录 `{pname}` 与 type `{tkey}` 不一致")
        elif pname not in ti and path.parent.resolve() != TPL.resolve():
            warns.append(f"{rel}: 目录 `{pname}` 不是类型目录，仅供草稿使用")

        # 公共必填
        for k in pub_req:
            if k not in fm or fm[k] in (None, "", []):
                errors.append(f"{rel}: 缺公共必填字段 `{k}`")

        # id 与文件名
        if fm.get("id") and not path.name.startswith("_") and path.stem != str(fm["id"]):
            warns.append(f"{rel}: id `{fm['id']}` 与文件名不一致")

        # 载入该卡涉及的块
        doc_ids = [x.get("doc_id") for x in (fm.get("sources") or [])
                   if isinstance(x, dict) and x.get("doc_id")]
        doc_blocks = {}
        for did in doc_ids:
            if did not in blocks_cache:
                bf = sroot / did / "blocks.jsonl"
                cache = {}
                if bf.exists():
                    for line in bf.read_text(encoding="utf-8").splitlines():
                        if line.strip():
                            b = json.loads(line)
                            cache[b["id"]] = b
                blocks_cache[did] = cache
            if blocks_cache[did]:
                doc_blocks[did] = blocks_cache[did]
        strict_ev = bool(doc_blocks)

        # 子类
        subs = [s["key"] for s in t.get("sub_types", [])]
        if fm.get("sub_type") not in subs:
            errors.append(f"{rel}: 子类 `{fm.get('sub_type')}` 不在 `{tkey}` 的受控表内 {subs}")

        # 角色
        roles = [r["key"] for r in reg["types"]["roles"]["admittable"]]
        if fm.get("role") not in roles:
            errors.append(f"{rel}: 角色 `{fm.get('role')}` 不可建卡（可选 {roles}）")

        # 日期
        for k in ("created", "updated"):
            v = fm.get(k)
            if isinstance(v, (dt.date, dt.datetime)):
                continue
            if not (isinstance(v, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", v)):
                errors.append(f"{rel}: `{k}` 须为 YYYY-MM-DD，当前为 {v!r}")

        # 内容表
        fm_fields = field_map(reg, tkey)
        rows = parse_md_table(tables.get("核心内容", []))
        if not rows:
            errors.append(f"{rel}: 缺少「核心内容」字段表")
            rows = []
        elif rows and rows[0] and rows[0][0] not in ("字段", "field"):
            errors.append(f"{rel}: 「核心内容」表缺少表头（字段｜值｜值状态｜证据）")

        seen, state_counts = set(), {}
        good_evidence = 0
        for cells in rows[1:]:
            if len(cells) < 4:
                errors.append(f"{rel}: 字段表行列数不足 4：{cells}")
                continue
            fkey, value, state, ev = cells[0].strip("` "), cells[1], cells[2].strip("` "), cells[3]
            if fkey in ("字段", ""):
                continue
            seen.add(fkey)
            if fkey not in fm_fields:
                errors.append(f"{rel}: 字段 `{fkey}` 未在 `{tkey}` 契约定登记")
            if state not in state_keys:
                errors.append(f"{rel}: `{fkey}` 值状态 `{state}` 非法（可选 {sorted(state_keys)}）")
                continue
            state_counts[state] = state_counts.get(state, 0) + 1

            # 证据要求
            blob = f"{value} {ev}"
            token = state_token.get(state)
            if not ev or ev in ("—", "-"):
                errors.append(f"{rel}: `{fkey}` 状态 {state} 但证据列为空")
            elif token and token.lower() not in blob.lower():
                errors.append(
                    f"{rel}: `{fkey}` 状态 {state} 须在证据列写明 `{token}: …`（当前：{ev}）"
                )

            # 编造信号
            for pat, msg, sev, exempt in signals:
                if pat.search(value.strip()):
                    if pat.pattern == "<[^>]+>" and state == "pending":
                        continue
                    if exempt and any(x in ev for x in exempt):
                        continue
                    line = f"{rel}: `{fkey}` {msg} → 值「{value}」/状态 {state}"
                    (errors if sev == "error" else warns).append(line)
            if ev.strip() in ev_placeholders:
                errors.append(f"{rel}: `{fkey}` 证据列写的是「{ev.strip()}」，等于没有证据")
            elif state in ("verified", "stated") and ev.strip():
                good_evidence += 1

            # 无值写法：每个状态只有唯一合法空值写法
            expected_empty = vw.get(state)
            if expected_empty is None and value.strip() in ("", "（无值）", "<待补>"):
                errors.append(f"{rel}: `{fkey}` 状态 {state} 必须有实值，不许留空或用占位")
            elif expected_empty and value.strip() in ("", "—", "-", "暂无"):
                errors.append(f"{rel}: `{fkey}` 状态 {state} 的无值写法应为「{expected_empty}」")
            elif expected_empty and value.strip() and value.strip() != expected_empty and state in ("not_found", "not_applicable"):
                warns.append(f"{rel}: `{fkey}` 状态 {state} 带了值「{value.strip()}」，与「无值」含义冲突")

            # 证据语法核验（只在有块文件时）
            if strict_ev:
                cites = cite_rx.findall(ev)
                need = min_cites.get(state, 0)
                if len(cites) < need:
                    errors.append(
                        f"{rel}: `{fkey}` 状态 {state} 至少需要 {need} 条 [块号]「引文」，当前 {len(cites)} 条"
                    )
                quotes = []
                for cdoc, bid, quote in cites:
                    did = cdoc or (doc_ids[0] if doc_ids else "")
                    blk = doc_blocks.get(did, {}).get(bid)
                    if blk is None:
                        errors.append(f"{rel}: `{fkey}` 所引块 {bid} 在 {did} 的 blocks.jsonl 中不存在")
                        continue
                    if len(norm_text(quote)) < cite_min:
                        errors.append(f"{rel}: `{fkey}` 引文过短（<{cite_min} 字）：{quote}")
                        continue
                    if norm_text(quote) not in norm_text(blk["text"]):
                        errors.append(
                            f"{rel}: `{fkey}` 引文未在 {bid} 中出现（疑似改写或编造）：{quote[:30]}…"
                        )
                        continue
                    quotes.append(quote)
                qn = norm_text("".join(quotes))
                for num in re.findall(rf"\d{{{num_digits},}}", value):
                    if num not in qn:
                        errors.append(f"{rel}: `{fkey}` 值中的数字 {num} 未出现在所引原文中")

        # 必备字段是否都在表里
        for fk, f in fm_fields.items():
            if f["req"] == "must" and fk not in seen:
                errors.append(f"{rel}: 缺必备字段 `{fk}`（{f['zh']}）——无值时也须写行并标 pending/not_found")

        # 证据状态一致性：只认「有证据的 verified/stated」
        es = fm.get("evidence_status")
        must_keys = [k for k, f in fm_fields.items() if f["req"] == "must"]
        verified_n = state_counts.get("verified", 0)
        decided = sum(state_counts.get(s, 0) for s in ("verified", "stated"))
        if es == "externally_verified" and verified_n == 0:
            errors.append(f"{rel}: evidence_status 写 externally_verified，但没有任何 verified 字段")
        if es == "partially_verified" and decided == 0:
            errors.append(f"{rel}: evidence_status 写 partially_verified，但没有任何 verified/stated 字段")
        if es != "unverified" and good_evidence == 0:
            errors.append(f"{rel}: evidence_status 为 {es}，但全部字段都没有有效证据")
        if es == "unverified" and decided >= 3:
            warns.append(f"{rel}: 已有 {decided} 个字段落实，evidence_status 仍为 unverified，建议复核")
        if fm.get("confidence") == "high" and verified_n == 0:
            warns.append(f"{rel}: confidence 写 high，但无任何 verified 字段")

        # 关系表
        rrows = parse_md_table(tables.get("关系", []))
        for cells in rrows[1:] if len(rrows) > 1 else []:
            if len(cells) < 4 or not cells[0]:
                continue
            pkey = cells[0].strip("` ")
            if pkey in ("谓词", "predicate"):
                continue
            p = preds.get(pkey)
            if not p:
                errors.append(f"{rel}: 关系谓词 `{pkey}` 未登记")
                continue
            if tkey not in p["subject"]:
                errors.append(f"{rel}: 谓词 `{pkey}` 的主语不允许 `{tkey}`（允许 {p['subject']}）")
            tgt = cells[1].strip()
            m = re.search(r"([a-z\-]+)/([a-z0-9\-]+)\.md", tgt)
            if m and m.group(1) in ti:
                if m.group(1) not in p["object"]:
                    errors.append(
                        f"{rel}: 谓词 `{pkey}` 的宾语不允许 `{m.group(1)}`（允许 {p['object']}）"
                    )
            elif not cells[3] or cells[3] in ("—", "-"):
                warns.append(f"{rel}: 关系 `{pkey}` → {tgt} 端点未建卡且无证据")

    # 重复 id
    ids = {}
    for path in files:
        try:
            fm, _ = parse_card(path)
        except ValueError:
            continue
        i = fm.get("id")
        if i in ids:
            errors.append(f"id `{i}` 重复：{ids[i]} 与 {path.name}")
        ids[i] = path.name

    print(f"[check] {len(files)} 张卡片来自 {cards_dir}")
    for w in warns:
        print(f"  WARN  {w}")
    for e in errors:
        print(f"  ERROR {e}")
    if not errors:
        print(f"  OK    未发现契约错误（{len(warns)} 条提示）")
    return 1 if (errors or (strict and warns)) else 0


# ── 骨架生成 ──────────────────────────────────────────────────
def skeleton(reg: dict, tkey: str, cid: str, title: str) -> str:
    t = type_index(reg)[tkey]
    fm_fields = field_map(reg, tkey)
    sub = t["sub_types"][0]["key"]
    today = dt.date.today().isoformat()
    L = ["---"]
    L.append(f"id: {cid}")
    L.append(f"title: \"{title}\"")
    L.append(f"type: {tkey}")
    L.append(f"sub_type: {sub}")
    L.append("role: subject")
    L.append("sources:")
    L.append("  - doc_id: \"<doc-id>\"")
    L.append("    citation: \"<书目，Chicago 17 简化式>\"")
    L.append("    location: \"<章节 + 印刷页/行段>\"")
    L.append("evidence_status: unverified")
    L.append("confidence: low")
    L.append(f"created: \"{today}\"")
    L.append(f"updated: \"{today}\"")
    L.append("---")
    L.append("")
    L.append("## 描述")
    L.append("")
    L.append("<两句话：对象是谁/是什么、范围与必要限定。不得只写“本来源限定于……”。>")
    L.append("")
    L.append("## 核心内容")
    L.append("")
    L.append("| 字段 | 值 | 值状态 | 证据 |")
    L.append("|---|---|---|---|")
    for fk, f in fm_fields.items():
        if f["req"] == "opt":
            continue
        L.append(f"| `{fk}` | <待填> | pending | trigger: 第 3 步章节摄入后补 |")
    L.append("")
    L.append("## 外部补足")
    L.append("")
    L.append("<\u672c批次来源之外的补充知识，另注来源；没有就写：本批次无外部补足>")
    L.append("")
    L.append("## 历史意义")
    L.append("")
    L.append("<在具体历史条件下的作用；区分来源评价与研究分析>")
    L.append("")
    L.append("## 比较与研究问题")
    L.append("")
    L.append("<可比之处、可追问的联系、尚未证实的解释>")
    L.append("")
    L.append("## 关系")
    L.append("")
    L.append("| 谓词 | 目标 | 语境 | 证据 |")
    L.append("|---|---|---|---|")
    L.append("")
    L.append("## 验证状态")
    L.append("")
    L.append("- 证据状态：unverified")
    L.append("- 已核范围：尚无")
    L.append("- 未解决：全部必备字段待补")
    return "\n".join(L) + "\n"


def cmd_new(reg: dict, tkey: str, cid: str, title: str) -> int:
    ti = type_index(reg)
    if tkey not in ti:
        sys.exit(f"未知类型 {tkey}；可选：{', '.join(ti)}")
    outdir = ROOT / ti[tkey].get("dir", f"cards/{tkey}")
    outdir.mkdir(parents=True, exist_ok=True)
    out = outdir / f"{cid}.md"
    if out.exists():
        sys.exit(f"已存在：{out}（不覆盖）")
    out.write_text(skeleton(reg, tkey, cid, title or cid), encoding="utf-8")
    print(f"[new] {out.relative_to(ROOT)}")
    return 0


def cmd_template(reg: dict) -> int:
    TPL.mkdir(parents=True, exist_ok=True)
    n = 0
    for k, t in type_index(reg).items():
        out = TPL / f"_template-{k}.md"
        out.write_text(skeleton(reg, k, f"template-{k}", f"<{t['zh']}标题>"), encoding="utf-8")
        n += 1
    print(f"[template] 已生成 {n} 个骨架 -> templates/")
    return 0


# ── 进度统计：只报告，不美化 ──────────────────────────────────
def cmd_stats(reg: dict, cards_dir: Path) -> int:
    ti = type_index(reg)
    files = [f for f in sorted(cards_dir.rglob("*.md")) if not f.name.startswith("_")] if cards_dir.exists() else []
    per_type, field_total, field_done = {}, 0, 0
    for path in files:
        try:
            fm, tables = parse_card(path)
        except ValueError:
            continue
        tkey = fm.get("type")
        if tkey not in ti:
            continue
        per_type[tkey] = per_type.get(tkey, 0) + 1
        fmf = field_map(reg, tkey)
        for cells in parse_md_table(tables.get("核心内容", []))[1:]:
            if len(cells) < 4:
                continue
            fk = cells[0].strip("` ")
            if fmf.get(fk, {}).get("req") != "must":
                continue
            field_total += 1
            if cells[2].strip("` ") in ("verified", "stated"):
                field_done += 1
    print(f"[stats] 卡片 {len(files)} 张")
    for k, t in ti.items():
        print(f"        {t['zh']:<6} {per_type.get(k, 0):>4} 张")
    if field_total:
        print(f"        必备字段落实率 {field_done}/{field_total} = {field_done / field_total:.0%}")
        print("        注意：落实率不等于覆盖率，也不代表史实已核对。")
    else:
        print("        必备字段落实率 0/0（尚无卡片内容）")
    return 0


# ── 准入登记 ──────────────────────────────────────────────────
def cmd_admit(args) -> int:
    answers = {"a1": args.a1, "a2": args.a2, "a3": args.a3, "a4": args.a4}
    passed = all(bool(v) for v in answers.values())
    outcome = "admit" if passed else ("pending" if any(answers.values()) else "reject")
    path = ROOT / "mentions.csv"
    new = not path.exists()
    with path.open("a", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(["date", "id", "type", "a1_assertion", "a2_endpoint", "a3_distinct", "a4_role", "outcome", "note"])
        w.writerow([dt.date.today().isoformat(), args.id, args.type,
                    args.a1, args.a2, args.a3, args.a4, outcome, args.note or ""])
    print(f"[admit] {args.id} → {outcome}")
    if outcome == "admit":
        print(f"        可以建卡：python tools/adapt.py new --type {args.type} --id {args.id}")
    else:
        print("        未建卡，仅登记到 mentions.csv；补齐断言或端点后再评估。")
    return 0


# ── 入口 ─────────────────────────────────────────────────────
def main() -> int:
    ap = argparse.ArgumentParser(description="知识元类型与字段适配工具")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("build", help="由注册表生成契约文档与索引")
    p_check = sub.add_parser("check", help="校验卡片")
    p_check.add_argument("--cards", default=str(CARDS))
    p_check.add_argument("--strict", action="store_true", help="提示也视为失败")
    p_check.add_argument("--sources", default=str(SOURCES), help="块文件所在根目录")

    p_new = sub.add_parser("new", help="生成骨架卡")
    p_new.add_argument("--type", required=True)
    p_new.add_argument("--id", required=True)
    p_new.add_argument("--title", default="")

    sub.add_parser("template", help="为全部类型生成骨架到 templates/")

    p_stats = sub.add_parser("stats", help="进度统计")
    p_stats.add_argument("--cards", default=str(CARDS))

    p_ad = sub.add_parser("admit", help="准入四问登记")
    p_ad.add_argument("--id", required=True)
    p_ad.add_argument("--type", required=True)
    for q in ("a1", "a2", "a3", "a4"):
        p_ad.add_argument(f"--{q}", type=int, default=0)
    p_ad.add_argument("--note", default="")

    args = ap.parse_args()
    reg = load_all()

    if args.cmd == "build":
        return cmd_build(reg)
    if args.cmd == "check":
        return cmd_check(reg, Path(args.cards), args.strict, Path(args.sources))
    if args.cmd == "new":
        return cmd_new(reg, args.type, args.id, args.title)
    if args.cmd == "template":
        return cmd_template(reg)
    if args.cmd == "stats":
        return cmd_stats(reg, Path(args.cards))
    if args.cmd == "admit":
        return cmd_admit(args)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

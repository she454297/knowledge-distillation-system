#!/usr/bin/env python3
"""边界审查与发现（第四步）。

前三步回答「有没有出处」「能不能过闸」「现在该跑哪一步」。
本步回答一个更早的问题：**这张卡为什么是这一类，而不是相邻那一类？**

两件事，都只做机械判定：

  audit    边界审查 —— 找出「类型声明与卡自己的内容/关系/同名对象互相打架」的卡。
           不判断它到底属于哪一类；只报「这里有一处必须由人解释的矛盾」。

  discover 边界发现 —— 把真实的建模失败（未登记子类/字段/谓词、休眠类型被调用）
           聚类成「类型体系不够用」的证据，写进 registry/_discoveries.md。
           **只写提案，绝不改类型体系。**

用法：
  python tools/boundary.py audit  [--doc X] [--cards DIR] [--strict]
  python tools/boundary.py discover [--sources DIR]
  python tools/boundary.py usage
  python tools/boundary.py policy      # 生成 generated/boundary-review.md
  python tools/boundary.py selftest
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

import adapt
import pipeline

ROOT = Path(__file__).resolve().parent.parent
REG, GEN, REPORTS = ROOT / "registry", ROOT / "generated", ROOT / "reports"
CARDS, SOURCES = ROOT / "cards", ROOT / "sources"

SEV_ORDER = {"error": 2, "warn": 1}


# ── 载入 ──────────────────────────────────────────────────────
def load_rules() -> dict:
    p = REG / "boundary-rules.yaml"
    if not p.exists():
        sys.exit(f"缺少边界规则：{p}")
    return adapt.load_yaml("boundary-rules.yaml")


def field_owners(reg: dict) -> dict:
    """字段 → {所属类型: 该类型里的定义}。只有专属字段才有判别力。"""
    owners: dict = {}
    for tkey in reg["fields"]["types"]:
        for k, f in adapt.field_map(reg, tkey).items():
            owners.setdefault(k, {})[tkey] = f
    return owners


def cards_of(cards_root: Path, doc: str = "") -> list:
    cards = []
    for p in sorted(cards_root.rglob("*.md")):
        if p.name.startswith("_") or p.name.lower() == "readme.md":
            continue
        try:
            fm, tables = adapt.parse_card(p)
        except Exception:
            continue
        if not fm.get("type"):
            continue
        doc_ids = [x.get("doc_id") for x in (fm.get("sources") or [])
                   if isinstance(x, dict) and x.get("doc_id")]
        if doc and doc not in doc_ids:
            continue
        cards.append({
            "path": p,
            "id": str(fm.get("id") or p.stem),
            "title": str(fm.get("title") or ""),
            "aliases": [str(a) for a in (fm.get("aliases") or [])],
            "type": fm.get("type"),
            "sub_type": fm.get("sub_type"),
            "doc_ids": doc_ids,
            "fields": rows_of(tables.get("核心内容")),
            "rels": rels_of(tables.get("关系")),
        })
    return cards


def _cells(row: list) -> list:
    return [c.strip() for c in row]


def rows_of(rows) -> dict:
    """表格 → {第一列(去反引号): [其余列]}。表头与分隔行跳过。"""
    out = {}
    if not rows:
        return out
    data = adapt.parse_md_table(rows)
    for r in data[1:] if data else []:
        if len(r) < 2:
            continue
        key = r[0].strip().strip("`").strip()
        if not key or key in ("字段", "谓词"):
            continue
        out.setdefault(key, r[1:])
    return out


def rels_of(rows) -> list:
    out = []
    if not rows:
        return out
    data = adapt.parse_md_table(rows)
    for r in data[1:] if data else []:
        if len(r) < 2:
            continue
        pred = r[0].strip().strip("`").strip()
        if not pred or pred == "谓词":
            continue
        out.append({"predicate": pred, "target": r[1].strip(),
                    "scope": r[2] if len(r) > 2 else "",
                    "evidence": r[3] if len(r) > 3 else ""})
    return out


# ── 判定工具 ──────────────────────────────────────────────────
TARGET_RX = re.compile(r"^([a-z_]+)/([A-Za-z0-9_\-\.]+?)\.md$")
DANGLING_NOTE = re.compile(r"[（(]未建卡[^）)]*[）)]")


def norm(s: str) -> str:
    return adapt.norm_text(s or "")


def exclusion_vocab(reg: dict, rules: dict) -> dict:
    """「别的类型」的名字集合：类型名、子类名、补充同义词。

    子类的中文名常写成「图纸／制图」「专著／图录」这种合称，直接整串比对会漏，
    因此按 ／ 、 / 拆成单名。这不改变判据，只是让「图录」能被认出来。
    """
    vocab = {}

    def add(s, owner):
        for part in re.split(r"[／/、,，]", str(s)):
            part = part.strip()
            if len(part) >= 2:
                vocab.setdefault(part, owner)

    for key, t in adapt.type_index(reg).items():
        add(t["zh"], key)
        for s in t.get("sub_types") or []:
            add(s["zh"], key)
    for w in (rules.get("boundary_fields") or {}).get("exclusion_synonyms") or []:
        add(w, "")
    return vocab


def has_exclusion_term(text: str, self_type: str, vocab: dict, reg: dict,
                       extra: tuple = ()) -> bool:
    """边界里是否点到了「不是什么东西」。只认注册表词汇，不认模型常识。

    extra 用于 instance_boundary 这类「同类内部划界」的字段：
    它要排除的是实物而非别的类型，词表由 boundary-rules 单独给。
    """
    ti = adapt.type_index(reg)
    own = set()
    if self_type in ti:
        for s in [ti[self_type]["zh"]] + [x["zh"] for x in (ti[self_type].get("sub_types") or [])]:
            own |= {p.strip() for p in re.split(r"[／/、,，]", s) if p.strip()}
    for term in list(vocab) + list(extra):
        if term in own or not term or len(term) < 2:
            continue
        if term in text:
            return True
    return False


def has_boundary_signal(text: str, self_type: str, vocab: dict, reg: dict,
                        bf_cfg: dict, fkey: str) -> bool:
    """边界是否真的划了一条线。

    两种合法写法：点到别的类型/子类，或用「不含／只记／除外」说清排除了什么。
    后者不是退让——「本卡不含产量、价格与销售渠道」比「与作品、机构有界限」信息量更大。
    """
    if has_exclusion_term(text, self_type, vocab, reg,
                          tuple(((bf_cfg.get("field_overrides") or {}).get(fkey) or {})
                                .get("allow_terms") or ())):
        return True
    return any(m in text for m in bf_cfg.get("exclusion_markers") or [])


def is_hollow(value: str, hollow: list) -> bool:
    v = value.strip().strip("。．.；;，,、 ")
    if not v:
        return True
    for h in hollow:
        if v == h:
            return True
        if len(h) >= 4 and h in v:
            return True
    return False


def resolve_target(card_rel: dict, by_id: dict, by_title: dict):
    """关系目标 → (类型, id)。未建卡的标题也尽量解析，因为同名跨类要它。"""
    t = DANGLING_NOTE.sub("", card_rel["target"]).strip()
    m = TARGET_RX.match(t)
    if m:
        otype, oid = m.group(1), m.group(2)
        hit = by_id.get(oid)
        return (hit["type"] if hit else otype), oid
    hit = by_title.get(norm(t)) or []
    if len(hit) == 1:
        return hit[0]["type"], hit[0]["id"]
    return None, None


# ── 审查 ──────────────────────────────────────────────────────
def audit(cards: list, reg: dict, rules: dict) -> dict:
    ti = adapt.type_index(reg)
    preds = {p["key"]: p for p in reg["rels"]["predicates"]}
    owners = field_owners(reg)
    leak_cfg = rules.get("field_leakage") or {}
    nd_cfg = rules.get("relation_endpoint") or {}
    sn_cfg = rules.get("same_name") or {}
    bf_cfg = rules.get("boundary_fields") or {}
    du_cfg = rules.get("dormant_use") or {}
    ignore = set(leak_cfg.get("ignore") or [])
    vocab = exclusion_vocab(reg, rules)
    bf_rx = re.compile(bf_cfg.get("match") or r"(_boundary|boundary_note)$")

    F = {"leak": [], "endpoint": [], "same_name": [], "boundary": [], "dormant": []}
    by_id = {c["id"]: c for c in cards}
    by_title: dict = {}
    for c in cards:
        for k in [c["title"]] + c["aliases"]:
            if k:
                by_title.setdefault(norm(k), []).append(c)

    # A 字段越界
    for c in cards:
        mine = adapt.field_map(reg, c["type"])
        for fkey, row in c["fields"].items():
            if fkey in ignore or fkey in mine:
                continue
            others = {t: f for t, f in (owners.get(fkey) or {}).items() if t != c["type"]}
            if not others:
                continue
            owner = sorted(others)[0]
            req = (others[owner] or {}).get("req")
            sev = (leak_cfg.get("severity_when_target_must") or "error") if req == "must" \
                else (leak_cfg.get("severity_otherwise") or "warn")
            F["leak"].append({
                "card": c["id"], "type": c["type"], "type_zh": ti[c["type"]]["zh"],
                "field": fkey, "field_zh": (others[owner] or {}).get("zh", ""),
                "owner": owner, "owner_zh": ti[owner]["zh"], "owner_req": req,
                "state": row[1] if len(row) > 1 else "", "severity": sev,
            })

    # B 关系端点越界
    for c in cards:
        for r in c["rels"]:
            p = preds.get(r["predicate"])
            if not p:
                continue
            if nd_cfg.get("check_subject", True) and c["type"] not in p["subject"]:
                F["endpoint"].append({
                    "card": c["id"], "type": c["type"], "predicate": r["predicate"],
                    "side": "subject", "expect": p["subject"],
                    "actual": c["type"], "target": r["target"],
                    "severity": nd_cfg.get("severity") or "error",
                })
                continue
            otype, oid = resolve_target(r, by_id, by_title)
            if otype and otype not in p["object"]:
                F["endpoint"].append({
                    "card": c["id"], "type": c["type"], "predicate": r["predicate"],
                    "side": "object", "expect": p["object"], "actual": otype,
                    "target": r["target"], "target_id": oid,
                    "severity": nd_cfg.get("severity") or "error",
                })

    # C 同名跨类
    pairs = {tuple(sorted(p)) for p in (sn_cfg.get("pairs") or [])}
    marks = sn_cfg.get("disambiguation_marks") or []
    links = set(sn_cfg.get("link_predicates") or [])

    def disambiguated(c):
        t = c["title"]
        return any(m in t for m in marks)

    def linked(a, b):
        for x, y in ((a, b), (b, a)):
            for r in x["rels"]:
                if r["predicate"] not in links:
                    continue
                otype, oid = resolve_target(r, by_id, by_title)
                if oid == y["id"] or norm(DANGLING_NOTE.sub("", r["target"])) == norm(y["title"]):
                    return True
        return False

    seen_pairs = set()
    for key, lst in by_title.items():
        if len(lst) < 2:
            continue
        for i in range(len(lst)):
            for j in range(i + 1, len(lst)):
                a, b = lst[i], lst[j]
                if a["id"] == b["id"] or a["type"] == b["type"]:
                    continue
                if tuple(sorted((a["type"], b["type"]))) not in pairs:
                    continue
                sig = tuple(sorted((a["id"], b["id"])))
                if sig in seen_pairs:
                    continue
                seen_pairs.add(sig)
                if disambiguated(a) or disambiguated(b) or linked(a, b):
                    continue
                F["same_name"].append({
                    "a": a["id"], "a_type": a["type"], "a_zh": ti[a["type"]]["zh"],
                    "b": b["id"], "b_type": b["type"], "b_zh": ti[b["type"]]["zh"],
                    "title": a["title"], "severity": sn_cfg.get("severity") or "error",
                })

    # D 边界字段
    for c in cards:
        for fkey, row in c["fields"].items():
            if not bf_rx.search(fkey):
                continue
            value = row[0] if row else ""
            state = row[1] if len(row) > 1 else ""
            if state in ("not_found", "not_applicable", "pending"):
                continue        # 显式声明没查到/不适用，是合法写法
            if is_hollow(value, bf_cfg.get("hollow") or []):
                F["boundary"].append({
                    "card": c["id"], "type": c["type"], "field": fkey, "value": value,
                    "why": "只写套话，等于没有边界",
                    "severity": bf_cfg.get("severity_empty") or "error",
                })
            elif bf_cfg.get("require_exclusion_term", True) and not has_boundary_signal(
                    value, c["type"], vocab, reg, bf_cfg, fkey):
                F["boundary"].append({
                    "card": c["id"], "type": c["type"], "field": fkey, "value": value,
                    "why": "既没点到别的类型/子类，也没说清不含什么",
                    "severity": bf_cfg.get("severity_vague") or "warn",
                })

    # E 休眠类型
    for c in cards:
        t = ti.get(c["type"]) or {}
        if t.get("status") and t["status"] != "active":
            F["dormant"].append({
                "card": c["id"], "type": c["type"], "type_zh": t.get("zh", ""),
                "status": t.get("status"),
                "active_if": t.get("active_if") or "",
                "severity": du_cfg.get("cards") or "error",
            })

    n_err = sum(1 for k in F for x in F[k] if x["severity"] == "error")
    n_warn = sum(1 for k in F for x in F[k] if x["severity"] == "warn")
    return {"cards": cards, "findings": F, "errors": n_err, "warns": n_warn,
            "reg": reg, "rules": rules}


# ── 报告 ──────────────────────────────────────────────────────
def _cell(s) -> str:
    return str(s).replace("|", "\\|").replace("\n", " ")


def render_report(res: dict, doc: str) -> str:
    F, cards, reg = res["findings"], res["cards"], res["reg"]
    ti = adapt.type_index(reg)
    L = [f"# 边界审查 · {doc or '全库'}", ""]
    L.append(f"> 生成于 {dt.datetime.now().strftime('%Y-%m-%d %H:%M')} ｜ `tools/boundary.py audit`")
    L.append("> 判据取自 `registry/boundary-rules.yaml`、`ku-types.yaml`、`ku-fields.yaml`、`relation-types.yaml`。")
    L.append("> **本报告不判断任何卡「应该属于哪一类」——只列出它与自己打架的地方。**")
    if any(k in (doc or "").lower() for k in ("fixture", "selftest", "flowtest", "demo", "test")):
        L.append(">")
        L.append("> ⚠ 本文档名表明这是**合成测试数据，非史实**，请勿当作真实审查结论引用。")
        L.append("")
    L.append("| 指标 | 值 |")
    L.append("|---|---|")
    L.append(f"| 审查卡数 | {len(cards)} |")
    L.append(f"| 字段越界 | {len(F['leak'])} |")
    L.append(f"| 端点越界 | {len(F['endpoint'])} |")
    L.append(f"| 同名跨类 | {len(F['same_name'])} 组 |")
    L.append(f"| 边界空洞 | {len(F['boundary'])} |")
    L.append(f"| 休眠类型 | {len(F['dormant'])} |")
    L.append(f"| error / warn | {res['errors']} / {res['warns']} |")
    L.append("")

    if F["leak"]:
        L.append("## 一、字段越界（声明 T，却填了只在 U 登记的字段）")
        L.append("")
        L.append("| 卡片 | 声明 | 越界字段 | 该字段属于 | 该字段要求 | 严重度 |")
        L.append("|---|---|---|---|---|---|")
        for x in F["leak"]:
            L.append(f"| `{x['card']}` | {x['type']}（{x['type_zh']}） "
                     f"| `{x['field']}`（{_cell(x['field_zh'])}） "
                     f"| {x['owner']}（{x['owner_zh']}） | {x['owner_req']} | {x['severity']} |")
        L.append("")
        L.append("三种解释，选一个写进 `research_boundary`，不要沉默："
                 "① 整卡建错类，改 `type`；② 该字段内容其实属于另一张卡，移过去；"
                 "③ 确属本类，先在 `ku-fields.yaml` 登记该字段再建卡。")
        L.append("")

    if F["endpoint"]:
        L.append("## 二、关系端点越界")
        L.append("")
        L.append("| 卡片 | 谓词 | 出错的一侧 | 契约允许 | 实际 | 目标 |")
        L.append("|---|---|---|---|---|---|")
        for x in F["endpoint"]:
            L.append(f"| `{x['card']}` | `{x['predicate']}` | {x['side']} "
                     f"| {', '.join(x['expect'])} | {x['actual']} | {_cell(x['target'])} |")
        L.append("")
        L.append("端点类型不符，通常是两个对象被建成了相邻的类："
                 "例如把展馆建成 `place` 而非 `building`，`exhibited_at` 就会指向错的地方。")
        L.append("")

    if F["same_name"]:
        L.append("## 三、同名跨类（同名不是错，同名却不作区分才是）")
        L.append("")
        L.append("| 名称 | 卡片 A | 卡片 B | 缺什么 |")
        L.append("|---|---|---|---|")
        for x in F["same_name"]:
            L.append(f"| {_cell(x['title'])} | `{x['a']}`（{x['a_zh']}） "
                     f"| `{x['b']}`（{x['b_zh']}） "
                     f"| 标题消歧 或 `associated_with` 互连 |")
        L.append("")
        L.append("设计史最常见的一处：机构与其同名风格（如某校与其风格）。"
                 "两张卡各写各的，用关系连接，不许互相复制内容。")
        L.append("")

    if F["boundary"]:
        L.append("## 四、边界字段（该说「我不是什么」的地方）")
        L.append("")
        L.append("| 卡片 | 字段 | 现值 | 问题 | 严重度 |")
        L.append("|---|---|---|---|---|")
        for x in F["boundary"]:
            L.append(f"| `{x['card']}` | `{x['field']}` | {_cell(x['value']) or '（空）'} "
                     f"| {x['why']} | {x['severity']} |")
        L.append("")

    if F["dormant"]:
        L.append("## 五、休眠类型")
        L.append("")
        L.append("| 卡片 | 类型 | 状态 | 激活条件 |")
        L.append("|---|---|---|---|")
        for x in F["dormant"]:
            L.append(f"| `{x['card']}` | {x['type']}（{x['type_zh']}） "
                     f"| {x['status']} | {_cell(x['active_if'])} |")
        L.append("")
        L.append("休眠类型出现卡，说明它是绕过闸门建的（或类型被改过）。"
                 "要么按 `active_if` 正式激活并留版本记录，要么改回活跃类型。")
        L.append("")

    if not any(F.values()):
        L.append("## 结论")
        L.append("")
        L.append("本轮无矛盾。**这只说明卡片彼此不打架，不说明分类正确。**"
                 "分类是否正确，只能由读过来源的人判断。")
        L.append("")

    L.append("## 六、本轮没查什么")
    L.append("")
    L.append("| 盲区 | 原因 | 由谁补 |")
    L.append("|---|---|---|")
    L.append("| 一张卡是不是真的属于它声明的类 | 需要读来源与对象本身 | 人 |")
    L.append("| 跨文档同名但类型相同的重复卡 | 已在 `flow.py verify` 的重复卡组里报 | 人合并 |")
    L.append("| 字段值是否史实正确 | 只查自洽性，不查真假 | `adapt.py check` + 人 |")
    L.append("| 类型体系是否够用 | 本报告只列矛盾；体系问题走 `discover` | `discover` + 人 |")
    L.append("")
    return "\n".join(L)


def cmd_audit(args) -> int:
    rules = load_rules()
    reg = adapt.load_all()
    out_dir = Path(getattr(args, "reports", "") or REPORTS)
    cards_root = Path(args.cards) if args.cards else CARDS
    cards = cards_of(cards_root, args.doc)
    if not cards:
        print(f"[audit] {cards_root} 下没有可审查的卡片"
              + (f"（doc={args.doc}）" if args.doc else "") + "。")
        return 0
    res = audit(cards, reg, rules)
    F = res["findings"]
    out_dir.mkdir(parents=True, exist_ok=True)
    rep = out_dir / f"boundary-{args.doc or 'all'}.md"
    rep.write_text(render_report(res, args.doc), encoding="utf-8")
    side = out_dir / f"boundary-{args.doc or 'all'}.json"
    side.write_text(json.dumps({
        "doc": args.doc or "all", "cards": len(cards),
        "errors": res["errors"], "warns": res["warns"],
        "leak": len(F["leak"]), "endpoint": len(F["endpoint"]),
        "same_name": len(F["same_name"]), "boundary": len(F["boundary"]),
        "dormant": len(F["dormant"]),
        "at": dt.datetime.now().strftime("%Y-%m-%d %H:%M"),
    }, ensure_ascii=False), encoding="utf-8")
    print(f"[audit] 卡 {len(cards)} ｜ 字段越界 {len(F['leak'])} ｜ 端点越界 {len(F['endpoint'])} "
          f"｜ 同名跨类 {len(F['same_name'])} 组 ｜ 边界空洞 {len(F['boundary'])} "
          f"｜ 休眠类型 {len(F['dormant'])}")
    if args.doc:
        # 本命令按「任一来源」选集，verify 按「主来源」选集，于是一张并以本文档为第二来源的卡
        # 会在这里多算一次（ch02 显示 72，verify 显示 71）。两个数都对，但必须说明，
        # 否则并卡一多，两个命令的卡数会越差越远而没人知道该信哪个。
        m = sum(1 for c in cards if (c.get("doc_ids") or [""])[0] != args.doc)
        if m:
            print(f"        （含 {m} 张以本文档为第二来源的并卡：本命令按任一来源选集，verify 按主来源）")
    print(f"        error {res['errors']} / warn {res['warns']}  → {rep}")
    for k in ("leak", "endpoint", "same_name", "boundary", "dormant"):
        for x in F[k][:3]:
            if k == "leak":
                msg = f"{x['card']} 用 `{x['field']}`（属 {x['owner']}）但声明 {x['type']}"
            elif k == "endpoint":
                msg = f"{x['card']} `{x['predicate']}` 的 {x['side']} 是 {x['actual']}，契约允许 {x['expect']}"
            elif k == "same_name":
                msg = f"「{x['title']}」同时是 {x['a_type']} 与 {x['b_type']}，未消歧也未互连"
            elif k == "boundary":
                msg = f"{x['card']} `{x['field']}` {x['why']}"
            else:
                msg = f"{x['card']} 使用了 {x['status']} 类型 {x['type']}"
            print(f"        ! {msg}")
    return 1 if (args.strict and res["errors"]) else 0


# ── 发现 ──────────────────────────────────────────────────────
PAT_SUB = re.compile(r"子类 `([^`]+)` 不在 `([^`]+)` 受控表内")
PAT_FIELD = re.compile(r"字段 `([^`]+)` 未在 `([^`]+)` 契约中登记")
PAT_PRED = re.compile(r"谓词 `([^`]+)` 未登记")
PAT_TYPE = re.compile(r"类型 `([^`]+)` 未登记")
PAT_DORMANT = re.compile(r"类型 `([^`]+)`（[^）]*）处于 (dormant|retired)")


def type_threshold(reg: dict) -> int:
    """新类型的阈值只有一个来源：ku-types.yaml 的 upgrade_rules。"""
    up = reg["types"].get("upgrade_rules") or {}
    for t in up.get("thresholds") or []:
        m = re.search(r"至少\s*(\d+)\s*个对象", str(t))
        if m:
            return int(m.group(1))
    return 5


def discover(sroot: Path, reg: dict, rules: dict) -> dict:
    """从现场记录里找「类型体系不够用」的证据。不读任何史实。"""
    ti = adapt.type_index(reg)
    dcfg = rules.get("discovery") or {}
    th = dict(dcfg.get("thresholds") or {})
    # type 的阈值统一取自 ku-types.upgrade_rules，避免两处各说各话
    th["type"] = type_threshold(reg)

    clusters = {"type": {}, "sub_type": {}, "field": {}, "predicate": {}}
    dormant_units, hint_rows, scan = [], [], []
    docs = [d for d in sorted(sroot.iterdir()) if d.is_dir()] if sroot.exists() else []

    def bump(kind, key, type_hint, sample):
        c = clusters[kind].setdefault(key, {"key": key, "type": type_hint,
                                            "count": 0, "samples": []})
        c["count"] += 1
        if sample and sample not in c["samples"] and len(c["samples"]) < 5:
            c["samples"].append(sample)

    for d in docs:
        rj = d / "rejects.jsonl"
        n = 0
        if rj.exists():
            for row in pipeline.read_jsonl(rj):
                errs = row.get("errors") or []
                for e in errs:
                    n += 1
                    s = str(e)
                    if (m := PAT_SUB.search(s)):
                        bump("sub_type", m.group(1), m.group(2), row.get("title"))
                    elif (m := PAT_FIELD.search(s)):
                        bump("field", m.group(1), m.group(2), row.get("title"))
                    elif (m := PAT_PRED.search(s)):
                        bump("predicate", m.group(1), "", row.get("title"))
                    elif (m := PAT_TYPE.search(s)):
                        bump("type", m.group(1), "", row.get("title"))
                    elif (m := PAT_DORMANT.search(s)):
                        dormant_units.append({"doc": d.name, "type": m.group(1),
                                              "status": m.group(2), "surface": row.get("title")})
        # 提取文件里出现的休眠类型（schema 会挡，但手工补的 JSON 不一定）
        for f in sorted((d / "extract").glob("*.json")) if (d / "extract").exists() else []:
            try:
                data = json.loads(f.read_text(encoding="utf-8"))
            except Exception:
                continue
            for u in data.get("units") or []:
                t = (u.get("type") or "").strip()
                status = (ti.get(t) or {}).get("status")
                if status and status != "active":
                    dormant_units.append({"doc": d.name, "type": t, "status": status,
                                          "surface": u.get("title")})
        # mentions 台账里「分不清是哪一类」的记录
        mp = d.parent / "mentions.csv"
        if mp.exists():
            import csv
            with mp.open("r", encoding="utf-8-sig", newline="") as fh:
                for r in csv.DictReader(fh):
                    note = (r.get("note") or "")
                    if any(h in note for h in dcfg.get("boundary_hints") or []):
                        hint_rows.append({"doc": d.name, "surface": r.get("id"), "note": note})
        scan.append({"doc": d.name, "reject_errors": n,
                     "extract_files": len(list((d / "extract").glob("*.json")))
                     if (d / "extract").exists() else 0})

    for kind, cl in clusters.items():
        for c in cl.values():
            c["threshold"] = th.get(kind, 3)
            c["reached"] = c["count"] >= c["threshold"]

    return {"clusters": clusters, "dormant_units": dormant_units,
            "hints": hint_rows, "scan": scan, "thresholds": th, "reg": reg}


KIND_ACTION = {
    "type": "同一类对象反复无法归入现有类型 → 按 upgrade_rules 走：先看是否 5 个以上，"
            "再用 sub_type 试运行，最后才提新类型。不许直接改 ku-types.yaml",
    "sub_type": "反复被闸门拒的同一个子类名 → 若确实是该类下的稳定划分，登记进该类型 sub_types；"
                "若只是措辞不同，改提取措辞，不加子类",
    "field": "反复被拒的同一个字段 → 先确认它不是「另一个类型的字段」（见 audit 的字段越界）；"
             "确属本类且确有内容，才登记进 ku-fields.yaml",
    "predicate": "反复被拒的同一个谓词 → 先确认现有 37 个谓词里没有等价表达；"
                 "有，就改提取；没有，才考虑登记新谓词（须给 subject/object 约束）",
}


def render_discovery(res: dict, rules: dict) -> str:
    reg = res["reg"]
    ti = adapt.type_index(reg)
    L = ["# 类型体系提案（由脚本生成，勿手改）", ""]
    L.append(f"> 生成于 {dt.datetime.now().strftime('%Y-%m-%d %H:%M')} ｜ `tools/boundary.py discover`")
    L.append("> **本文件只写提案。类型体系只能由人修改，并须在 `ku-types.yaml` 里升版本号、留旧值映射。**")
    L.append("> 证据只有一种：现场被闸门拦下的记录。没有记录就没有提案。")
    L.append("")
    L.append("| 阈值 | 值 | 依据 |")
    L.append("|---|---|---|")
    L.append(f"| 新类型 | {res['thresholds']['type']} | `ku-types.yaml` · upgrade_rules.thresholds |")
    for k, zh in (("sub_type", "新子类"), ("field", "新字段"), ("predicate", "新谓词")):
        L.append(f"| {zh} | {res['thresholds'][k]} | `boundary-rules.yaml` · discovery.thresholds |")
    L.append("")

    labels = {"type": "新类型", "sub_type": "新子类", "field": "新字段", "predicate": "新谓词"}
    any_cluster = False
    for kind in ("type", "sub_type", "field", "predicate"):
        cl = sorted(res["clusters"][kind].values(), key=lambda x: (-x["count"], x["key"]))
        L.append(f"## {labels[kind]}")
        L.append("")
        if not cl:
            L.append("无记录。")
            L.append("")
            continue
        any_cluster = True
        L.append("| 名称 | 涉及类型 | 次数 | 阈值 | 状态 | 样例 |")
        L.append("|---|---|---:|---:|---|---|")
        for c in cl:
            status = "已达阈值，可提" if c["reached"] else "观察中"
            L.append(f"| `{c['key']}` | {c['type'] or '—'} | {c['count']} | {c['threshold']} "
                     f"| {status} | {_cell('、'.join(c['samples'][:3]))} |")
        L.append("")
        L.append(f"**动作**：{KIND_ACTION[kind]}")
        L.append("")

    if res["dormant_units"]:
        L.append("## 休眠类型被调用")
        L.append("")
        L.append("| 文档 | 类型 | 状态 | 出现对象 |")
        L.append("|---|---|---|---|")
        for x in res["dormant_units"][:20]:
            L.append(f"| {x['doc']} | {x['type']} | {x['status']} | {_cell(x['surface'] or '—')} |")
        L.append("")
        L.append("**动作**：`dormant` 不是「以后再说」，而是「有明确条件才启用」。"
                 "对照 `active_if` 判断是否已满足；满足就正式激活并留版本记录，不满足就把该对象改归活跃类型。")
        L.append("")

    if res["hints"]:
        L.append("## 分不清类型的现场记录")
        L.append("")
        L.append("| 文档 | 提法 | 当时的理由 |")
        L.append("|---|---|---|")
        for x in res["hints"][:20]:
            L.append(f"| {x['doc']} | {_cell(x['surface'] or '—')} | {_cell(x['note'])} |")
        L.append("")
        L.append("**动作**：这些不是新类型信号，是判定顺序或边界规则没写清。"
                 "读一遍原文，如果同一类困惑反复出现，改的是 `decision_order` 的措辞，不是加类型。")
        L.append("")

    if not any_cluster and not res["dormant_units"] and not res["hints"]:
        L.append("## 结论")
        L.append("")
        L.append("**零条建模失败记录。这不是「类型体系够用」的证据，是还没有语料。**")
        L.append("")
        L.append("发现只能来自被拦下的东西。等章节进来、闸门开始拒单元，本文件才会有内容。")
        L.append("")

    L.append("## 扫描范围")
    L.append("")
    L.append("| 文档 | 被拒错误条数 | 提取文件数 |")
    L.append("|---|---:|---:|")
    for s in res["scan"]:
        L.append(f"| {s['doc']} | {s['reject_errors']} | {s['extract_files']} |")
    if not res["scan"]:
        L.append("| （无来源目录） | 0 | 0 |")
    L.append("")
    return "\n".join(L)


def cmd_discover(args) -> int:
    rules = load_rules()
    reg = adapt.load_all()
    sroot = Path(args.sources) if args.sources else pipeline.sources_root(args)
    res = discover(sroot, reg, rules)
    out = REG / "_discoveries.md"
    out.write_text(render_discovery(res, rules), encoding="utf-8")

    tot = sum(len(v) for v in res["clusters"].values())
    reached = sum(1 for v in res["clusters"].values() for c in v.values() if c["reached"])
    print(f"[discover] 扫描 {len(res['scan'])} 个文档 ｜ 提案线索 {tot} 条（达阈值 {reached}）"
          f" ｜ 休眠调用 {len(res['dormant_units'])} ｜ 类型困惑 {len(res['hints'])}")
    for kind, cl in res["clusters"].items():
        for c in cl.values():
            flag = "可提" if c["reached"] else "观察"
            print(f"           {flag}  {kind} `{c['key']}` ×{c['count']}（阈值 {c['threshold']}）")
    print(f"           → {out}")
    return 0


# ── 使用统计 ──────────────────────────────────────────────────
def usage(cards: list, reg: dict) -> dict:
    ti = adapt.type_index(reg)
    out = {}
    for key, t in ti.items():
        mine = [c for c in cards if c["type"] == key]
        subs = {s["key"]: 0 for s in t.get("sub_types") or []}
        for c in mine:
            if c["sub_type"] in subs:
                subs[c["sub_type"]] += 1
        out[key] = {"zh": t["zh"], "status": t.get("status"), "cards": len(mine),
                    "subs": subs, "unused_subs": [k for k, v in subs.items() if v == 0]}
    return out


def cmd_usage(args) -> int:
    reg = adapt.load_all()
    cards_root = Path(args.cards) if args.cards else CARDS
    cards = cards_of(cards_root, args.doc)
    u = usage(cards, reg)
    print(f"[usage] {cards_root} ｜ 卡 {len(cards)} 张")
    print("  | 类型 | 状态 | 卡数 | 已用子类 | 声明未用 |")
    print("  |---|---:|---:|---:|---:|")
    for key, x in sorted(u.items(), key=lambda kv: (-kv[1]["cards"], kv[0])):
        used = sum(1 for v in x["subs"].values() if v)
        print(f"  | {key}（{x['zh']}） | {x['status']} | {x['cards']} | "
              f"{used}/{len(x['subs'])} | {len(x['unused_subs'])} |")
    zero = [k for k, x in u.items() if x["status"] == "active" and x["cards"] == 0]
    if zero:
        print(f"\n  活跃但零卡：{', '.join(zero)}")
        print("  这不说明类型错了，只说明语料里还没出现。等有卡再说，别急着降级。")
    if not cards:
        print("\n  卡区为空：以上统计全为 0，不构成任何关于类型体系的判断。")
    return 0


# ── 策略文档 ──────────────────────────────────────────────────
def cmd_policy(args) -> int:
    rules, reg = load_rules(), adapt.load_all()
    ti = adapt.type_index(reg)
    L = ["# 边界审查与发现（第四步）", ""]
    L.append("> 由 `tools/boundary.py policy` 生成，判据取自 `registry/boundary-rules.yaml`。改配置后重跑，不手改。")
    L.append("")
    L.append("## 这一步补的是什么")
    L.append("")
    L.append("前三步的前提是「这张卡被建成了正确的类型」。前提错了，字段、证据、关系都会在错的基础上自洽——")
    L.append("**它比编造更难发现，因为它看起来很规范**。第四步只做一件事：找出卡与自己打架的地方。")
    L.append("")
    L.append("| 检查 | 判据 | 典型成因 |")
    L.append("|---|---|---|")
    fl = rules["field_leakage"]
    L.append(f"| 字段越界 | 声明 T，填了只在 U 登记的字段（U 的必填字段 → {fl['severity_when_target_must']}，"
             f"其余 → {fl['severity_otherwise']}） | 整卡建错类；或该拆成两张卡 |")
    L.append(f"| 端点越界 | 谓词的 subject/object 不含实际类型 | 把展馆建成 place，`exhibited_at` 就指错 |")
    L.append(f"| 同名跨类 | 同一名称属于两个不同类型，且标题未消歧、两卡未互连 | 机构与其同名风格（{len(rules['same_name']['pairs'])} 组已列） |")
    L.append(f"| 边界空洞 | `*_boundary` 字段写成「无／不适用／详见正文」，"
             f"或既未点类型也未说不含什么 | 用套话顶替「我不是什么」 |")
    L.append(f"| 休眠类型 | 卡片用了 status 非 active 的类型 | 绕过闸门建卡，或类型被改过 |")
    L.append("")
    L.append("## 它明确不做什么")
    L.append("")
    for p in rules.get("principles") or []:
        L.append(f"- {p}")
    L.append("")
    L.append("## 类型体系怎么改")
    L.append("")
    L.append("`discover` 只把被闸门拦下的记录聚类，写进 `registry/_discoveries.md`。"
             "阈值：新类型 "
             f"{type_threshold(reg)} 个对象（取自 `ku-types.yaml` 的 upgrade_rules），"
             f"新子类/字段/谓词各 3 次。")
    L.append("")
    L.append("达到阈值也只意味着「可以提」，不意味着「应该加」——先看能不能用现有类型 + 子类 + 字段表达。")
    L.append("")
    L.append("## 边界字段：两种合法写法")
    L.append("")
    L.append("① 点到别的类型/子类：`与建筑、图纸、图录的界限`")
    L.append("② 说清不含什么：`本卡不含产量、价格与销售渠道`")
    L.append("")
    L.append("第二种不是退让。真实卡片上「不含 X、Y、Z」比「与其他类型有界限」信息量大得多，"
             "只认第一种会把好卡判成空洞——这条判据改过一次，原因就在这里。")
    L.append("")
    L.append("## 一处容易定错的判据：同类内部的界")
    L.append("")
    L.append("`instance_boundary` 区分的是 `work` 内部的「型号 / 实物」，两者同属一类，"
             "要求它点到别的类型名就是错的要求。")
    L.append("这类字段在 `boundary-rules.yaml` 的 `boundary_fields.field_overrides` 里单独给词表，"
             "不用类型名去卡它——**判据要贴合它实际划的那条线。**")
    L.append("")
    L.append("## 当前类型体系")
    L.append("")
    L.append("| 类型 | 状态 | 子类数 | 必填字段数 |")
    L.append("|---|---|---:|---:|")
    for key, t in ti.items():
        fm = adapt.field_map(reg, key)
        must = sum(1 for f in fm.values() if f.get("req") == "must")
        L.append(f"| {key}（{t['zh']}） | {t.get('status')} | "
                 f"{len(t.get('sub_types') or [])} | {must} |")
    L.append("")
    GEN.mkdir(parents=True, exist_ok=True)
    p = GEN / "boundary-review.md"
    p.write_text("\n".join(L), encoding="utf-8")
    print(f"[policy] → {p}")
    return 0


# ── 自测 ──────────────────────────────────────────────────────
CARD_TPL = """---
id: {id}
title: {title}
type: {type}
sub_type: {sub_type}
role: subject
sources:
  - doc_id: boundary-fixture
    citation: "合成测试语料（非史实）"
    location: "S0001"
evidence_status: unverified
confidence: low
created: "2026-12-03"
updated: "2026-12-03"
---

## 描述

合成测试卡，仅用于验证边界审查器，不代表任何真实对象。

## 核心内容

| 字段 | 值 | 值状态 | 证据 |
|---|---|---|---|
{fields}

## 关系

| 谓词 | 目标 | 语境 | 证据 |
|---|---|---|---|
{rels}
"""


def _mk(d: Path, cid, title, tkey, sub, fields, rels=()):
    fm = "\n".join(f"| `{k}` | {v} | {s} | [S0001]「合成测试文本」 |" for k, v, s in fields)
    rl = "\n".join(f"| `{p}` | {t} | 测试语境 | [S0001]「合成测试文本」 |" for p, t in rels)
    text = CARD_TPL.format(id=cid, title=json.dumps(title, ensure_ascii=False), type=tkey,
                           sub_type=sub, fields=fm, rels=rl or "| — | — | — | — |")
    (d / f"{cid}.md").write_text(text, encoding="utf-8")


def cmd_selftest(args) -> int:
    import shutil
    ws = ROOT / ".workbench" / "boundarytest"
    if ws.exists():
        shutil.rmtree(ws)
    cards_dir = ws / "cards"
    cards_dir.mkdir(parents=True)
    reg, rules = adapt.load_all(), load_rules()
    before_sha = pipeline.sha1((REG / "ku-types.yaml").read_text(encoding="utf-8"))
    checks = []

    # 1 好卡：place 卡，边界点到了建筑与制度
    _mk(cards_dir, "place-good", "示例城", "place", "city", [
        ("modern_name", "示例城", "stated"),
        ("place_type", "城市", "stated"),
        ("research_boundary", "与建筑、厂房、行政区划制度的界限：本卡只记城市范围。", "stated"),
    ])
    # 2 越界：place 卡填了 building 的必填字段
    _mk(cards_dir, "place-leak", "示例展馆地块", "place", "site", [
        ("modern_name", "示例展馆地块", "stated"),
        ("place_type", "场地", "stated"),
        ("building_type", "展馆", "stated"),
        ("research_boundary", "与建筑、城市街区、地块的界限。", "stated"),
    ])
    # 3 好卡：work，端点正确指向 event
    _mk(cards_dir, "work-good", "示例折叠凳", "work", "product", [
        ("object_type", "凳", "stated"),
        ("materials", "弯曲木", "stated"),
        ("instance_boundary", "本卡只记型号，不含具体馆藏实物。", "stated"),
        ("research_boundary", "与建筑、图纸、图录的界限。", "stated"),
    ], [("exhibited_at", "event/exhibition-good.md")])
    # 4 端点错：work 用 organized_by（主语须 event）；exhibited_at 指向 place
    _mk(cards_dir, "work-badrel", "示例坏关系凳", "work", "product", [
        ("object_type", "凳", "stated"),
        ("materials", "弯曲木", "stated"),
        ("research_boundary", "与建筑、图纸的界限。", "stated"),
    ], [("organized_by", "person/someone.md"), ("exhibited_at", "place/place-good.md")])
    _mk(cards_dir, "event-exhibition-good", "示例博览会", "event", "fair", [
        ("event_type", "博览会", "stated"),
        ("dates", "1867 年", "stated"),
    ])
    _mk(cards_dir, "person-someone", "某人", "person", "designer", [
        ("name_original", "Someone", "stated"),
        ("professional_roles", "设计师", "stated"),
        ("major_works", "示例折叠凳", "stated"),
        ("research_boundary", "与机构、工场作坊的界限。", "stated"),
    ])
    # 5 同名跨类未消歧
    _mk(cards_dir, "culture-bauhaus", "包豪斯", "culture", "style", [
        ("period_range", "1919–1933", "stated"),
        ("research_boundary", "与机构、学校的界限。", "stated"),
    ])
    _mk(cards_dir, "institution-bauhaus", "包豪斯", "institution", "school", [
        ("official_name", "Bauhaus", "stated"),
        ("founding", "1919 年", "stated"),
        ("research_boundary", "与风格、运动的界限。", "stated"),
    ])
    # 6 同名但已消歧（反向检验，不该报）
    _mk(cards_dir, "culture-deco-style", "装饰艺术（风格）", "culture", "style", [
        ("period_range", "1925–1939", "stated"),
        ("research_boundary", "与机构、展馆的界限。", "stated"),
    ])
    _mk(cards_dir, "institution-deco-hall", "装饰艺术（机构）", "institution", "association", [
        ("official_name", "Deco Society", "stated"),
        ("research_boundary", "与风格、运动的界限。", "stated"),
    ])
    # 7 边界空洞
    _mk(cards_dir, "work-hollow", "示例空洞凳", "work", "product", [
        ("object_type", "凳", "stated"),
        ("materials", "弯曲木", "stated"),
        ("research_boundary", "无", "stated"),
    ])
    # 7b 边界含糊：既没点类型，也没说不含什么（放宽判据后仍须抓住）
    _mk(cards_dir, "work-vague", "示例含糊凳", "work", "product", [
        ("object_type", "凳", "stated"),
        ("materials", "弯曲木", "stated"),
        ("research_boundary", "范围见本文描述。", "stated"),
    ])
    # 8 休眠类型
    _mk(cards_dir, "polity-some", "示例邦", "polity", "state", [
        ("official_name", "示例邦", "stated"),
    ])

    print("── 1/4 审查八类合成卡（含 4 类应为好卡）")
    cards = cards_of(cards_dir)
    res = audit(cards, reg, rules)
    F = res["findings"]
    leak_ids = {x["card"] for x in F["leak"]}
    checks.append(("字段越界抓到 place-leak", leak_ids == {"place-leak"}, f"实际 {sorted(leak_ids)}"))
    checks.append(("越界字段指到 building", any(x["field"] == "building_type" and x["owner"] == "building"
                                              for x in F["leak"]), ""))
    ep = [x for x in F["endpoint"] if x["card"] == "work-badrel"]
    checks.append(("端点越界抓到主语错配", any(x["side"] == "subject" and x["predicate"] == "organized_by"
                                            for x in ep), f"实际 {[(x['predicate'], x['side']) for x in ep]}"))
    checks.append(("端点越界抓到宾语错配", any(x["side"] == "object" and x["actual"] == "place"
                                            for x in ep), ""))
    sn = {frozenset((x["a"], x["b"])) for x in F["same_name"]}
    checks.append(("同名跨类只报未消歧的那一组",
                   sn == {frozenset(("culture-bauhaus", "institution-bauhaus"))}, f"实际 {sn}"))
    bf = {x["card"] for x in F["boundary"]}
    checks.append(("边界空洞抓到「无」", "work-hollow" in bf, f"实际 {sorted(bf)}"))
    vague = [x for x in F["boundary"] if x["card"] == "work-vague"]
    checks.append(("边界含糊（未点类型也未说不含）仍被提示",
                   bool(vague) and vague[0]["severity"] == "warn", f"实际 {vague}"))
    checks.append(("「本卡不含产量、价格」这类写法不误报",
                   not any(x["card"] == "work-good" for x in F["boundary"]), ""))
    checks.append(("休眠类型被抓到", {x["card"] for x in F["dormant"]} == {"polity-some"}, ""))
    good = {"place-good", "work-good", "event-exhibition-good", "person-someone",
            "culture-deco-style", "institution-deco-hall"}
    noisy = {x["card"] for k in ("leak", "endpoint", "boundary", "dormant") for x in F[k]} & good
    checks.append(("好卡零误报", not noisy, f"误报 {sorted(noisy)}"))

    print("\n── 2/4 报告与只读性")
    rep_txt = render_report(res, "selftest")
    checks.append(("报告含盲区声明", "本轮没查什么" in rep_txt and "不判断任何卡" in rep_txt, ""))
    after_sha = pipeline.sha1((REG / "ku-types.yaml").read_text(encoding="utf-8"))
    checks.append(("审查不改类型体系", before_sha == after_sha, ""))

    print("\n── 3/4 发现：从被拒记录聚类")
    doc = ws / "sources" / "boundary-fixture"
    doc.mkdir(parents=True)
    (doc / "raw.md").write_text("合成测试原文。\n", encoding="utf-8")
    (doc / "extract").mkdir()
    pipeline.write_jsonl(doc / "rejects.jsonl", [
        {"batch": "batch-01", "title": "字体家族甲", "type": "work",
         "errors": ["子类 `typeface_family` 不在 `work` 受控表内：['typeface']"]},
        {"batch": "batch-01", "title": "字体家族乙", "type": "work",
         "errors": ["子类 `typeface_family` 不在 `work` 受控表内：['typeface']"]},
        {"batch": "batch-01", "title": "字体家族丙", "type": "work",
         "errors": ["子类 `typeface_family` 不在 `work` 受控表内：['typeface']"]},
        {"batch": "batch-02", "title": "某份执照", "type": "work",
         "errors": ["字段 `licence_no` 未在 `work` 契约中登记"]},
        {"batch": "batch-02", "title": "某政府", "type": "polity",
         "errors": ["类型 `polity`（政治主体）处于 dormant，须先按 active_if 激活：设计史中出现以立法"]},
    ])
    dis = discover(ws / "sources", reg, rules)
    sub = dis["clusters"]["sub_type"].get("typeface_family")
    fld = dis["clusters"]["field"].get("licence_no")
    checks.append(("子类线索计数 3 且达阈值", bool(sub) and sub["count"] == 3 and sub["reached"], str(sub)))
    checks.append(("字段线索 1 条未达阈值", bool(fld) and fld["count"] == 1 and not fld["reached"], str(fld)))
    checks.append(("休眠类型调用被记为观察", any(x["type"] == "polity" for x in dis["dormant_units"]), ""))
    dtxt = render_discovery(dis, rules)
    checks.append(("提案文件写明阈值来源", "upgrade_rules.thresholds" in dtxt, ""))
    checks.append(("提案文件禁止自动改类型", "只能由人修改" in dtxt, ""))
    after2 = pipeline.sha1((REG / "ku-types.yaml").read_text(encoding="utf-8"))
    checks.append(("发现也不改类型体系", before_sha == after2, ""))

    print("\n── 4/4 空库：不许把「没有证据」说成「体系够用」")
    empty = ws / "empty"
    empty.mkdir()
    d2 = discover(empty, reg, rules)
    t2 = render_discovery(d2, rules)
    checks.append(("空库明确写「还没有语料」", "还没有语料" in t2, ""))

    print("")
    print("── 判定 ───────────────────────────────────")
    ok = True
    for name, passed, extra in checks:
        print(f"   {'PASS' if passed else 'FAIL'}  {name} {extra}")
        ok = ok and passed
    print("")
    print(f"BOUNDARY SELFTEST {'PASS' if ok else 'FAIL'}  ({len(checks)} 项)")
    return 0 if ok else 1


# ── CLI ───────────────────────────────────────────────────────
def main() -> int:
    ap = argparse.ArgumentParser(description="边界审查与发现")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, helptext in [("audit", "边界审查"), ("usage", "类型使用统计")]:
        p = sub.add_parser(name, help=helptext)
        p.add_argument("--doc", default="")
        p.add_argument("--cards", default="")
        if name == "audit":
            p.add_argument("--strict", action="store_true", help="有 error 即返回非零")
            p.add_argument("--reports", default="")
    p = sub.add_parser("discover", help="生成类型体系提案")
    p.add_argument("--sources", default="")
    sub.add_parser("policy", help="生成边界审查策略文档")
    sub.add_parser("selftest", help="自测")
    args = ap.parse_args()

    if args.cmd == "audit":
        return cmd_audit(args)
    if args.cmd == "discover":
        return cmd_discover(args)
    if args.cmd == "usage":
        return cmd_usage(args)
    if args.cmd == "policy":
        return cmd_policy(args)
    return cmd_selftest(args)


if __name__ == "__main__":
    sys.exit(main())

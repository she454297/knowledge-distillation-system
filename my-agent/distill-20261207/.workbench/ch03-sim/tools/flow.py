#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
my-agent / flow.py —— 第三步：把五道工序接成可中断、可恢复、可返工的状态机

第二步留下的是五条独立命令，人得自己记住「现在该跑哪一条」。
一份一章还行，一本书三十章就会乱：哪些批次还没提取、哪些被拒了还没修、
哪些卡片的关系端点还悬着——全靠脑子记，记不住就会跳步，跳步就会重复建卡。

这一步不新增任何「判断」，只做三件事：
  1. 把状态从磁盘算出来（不信记忆，不信日志），随时可问「现在该做什么」；
  2. 把不需要语义判断的工序自动跑掉，需要模型的那一步停下来明确交棒；
  3. 把「被拒」变成一个带错误清单的返工任务，而不是一句失败。

命令
    python tools/flow.py status  [--doc X]         # 一台/全部文档的批次状态
    python tools/flow.py next    [--doc X]         # 下一条该做的事（给人和给机器都行）
    python tools/flow.py run     [--doc X]         # 自动跑完所有机械工序，停在需要判断处
    python tools/flow.py repair  --doc X --batch batch-01   # 生成返工提示词
    python tools/flow.py resolve --doc X           # 端点回填：把已建卡的标题接上
    python tools/flow.py verify  --doc X           # 跨批次一致性与悬空端点
    python tools/flow.py doc                       # 生成 generated/workflow.md
    python tools/flow.py selftest                  # 驱动整个循环跑一遍（合成语料）

铁律仍然只有一条：脚本不判断「这是什么」「这重要不重要」。
状态机只判断「文件在不在、闸门过没过」，其余一律交棒。
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import adapt  # noqa: E402
import boundary  # noqa: E402
import pipeline  # noqa: E402

for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

REG, GEN, REPORTS = ROOT / "registry", ROOT / "generated", ROOT / "reports"
CARDS = ROOT / "cards"   # 正式卡区；沙箱/自测一律走 sources 旁边的 cards，见 set_cards()

PROD_SOURCES = ROOT / "sources"


def set_cards(args, sroot: Path) -> Path:
    """卡区必须跟着来源走。

    之前只按仓库根取卡区，结果在 .workbench 沙箱里跑一遍，合成卡片就写进了正式卡区。
    规则改为：显式 --cards 优先；sources 不在仓库默认位置时，卡区放到它旁边，
    这样「在哪儿做实验」和「成果存在哪儿」不会脱钩。
    """
    global CARDS, REPORTS
    c = (getattr(args, "cards", "") or "").strip()
    if c:
        CARDS = Path(c)
    elif Path(sroot).resolve() != PROD_SOURCES.resolve():
        CARDS = Path(sroot) / "cards"
    else:
        CARDS = ROOT / "cards"
    # 报告也一起跟着走。卡进了沙箱而报告留在正式 reports/，
    # 等于在正式目录里留下一句「某沙箱文档已核验」——查的人会以为那是真的。
    if Path(sroot).resolve() != PROD_SOURCES.resolve():
        REPORTS = Path(sroot) / "reports"
    else:
        REPORTS = ROOT / "reports"
    return CARDS

# 同一批次被拒后最多自动返工几轮。
# 定 2 的理由：模型在一批里编了引文，再给一次机会通常能改对措辞；
# 若两轮仍编，说明它在这批材料上缺乏可引的原文，继续重试只是在消耗时间，
# 该由人去看「是不是这段本来就没写」。
MAX_ATTEMPTS = 2

STATES = {
    "no_prompt": "尚未生成提示词",
    "prompted": "已出提示词，待提取",
    "extracted": "已交提取结果，待过闸",
    "partial": "已过闸但有单元被拒，待返工",
    "composed": "全部过闸",
    "empty": "本批 0 单元，无可落卡",
    "blocked": "返工次数用尽，需人判",
}

DANGLING = "（未建卡，端点待补）"


# ── 基础 ──────────────────────────────────────────────────────
def doc_dir(doc: str, sroot: Path) -> Path:
    return sroot / doc


def state_path(d: Path) -> Path:
    return d / ".flow.json"


def load_state(d: Path) -> dict:
    p = state_path(d)
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {"doc_id": d.name, "attempts": {}, "resolved": [], "history": []}


def save_state(d: Path, st: dict) -> None:
    st["updated"] = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    state_path(d).write_text(json.dumps(st, ensure_ascii=False, indent=2), encoding="utf-8")


def compose_state(d: Path) -> dict:
    p = d / "compose-state.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def rel(p: Path) -> str:
    """尽量给相对仓库根的路径；仓库外（如临时沙箱）就原样返回，不抛异常。"""
    try:
        return str(p.resolve().relative_to(ROOT)).replace("\\", "/")
    except Exception:
        return str(p).replace("\\", "/")


def all_docs(sroot: Path) -> list:
    if not sroot.exists():
        return []
    return sorted(p.name for p in sroot.iterdir()
                  if p.is_dir() and (p / "raw.md").exists())


def batches_of(d: Path) -> list:
    names = set()
    for p in (d / "prompts").glob("batch-*.md"):
        names.add(p.stem)
    for p in (d / "extract").glob("batch-*.json"):
        names.add(p.stem)
    return sorted(names)


def file_sha1(p: Path) -> str:
    return pipeline.sha1(p.read_text(encoding="utf-8"))[:12] if p.exists() else ""


def batch_views(d: Path, st: dict) -> list:
    cs = compose_state(d)
    out = []
    for b in batches_of(d):
        prompt_p = d / "prompts" / f"{b}.md"
        extract_p = d / "extract" / f"{b}.json"
        rec = {"batch": b, "prompt": prompt_p.exists(), "extract": extract_p.exists(),
               "attempts": st.get("attempts", {}).get(b, 0)}
        c = cs.get(b)
        if not c:
            rec["state"] = "extracted" if extract_p.exists() else (
                "prompted" if prompt_p.exists() else "no_prompt")
        else:
            rec.update({"units": c.get("units", 0), "cards": c.get("cards", 0),
                        "rejects": c.get("rejects", 0), "mentions": c.get("mentions", 0),
                        "conflicts": c.get("conflicts", 0)})
            if c.get("extract_sha1") and extract_p.exists() and c["extract_sha1"] != file_sha1(extract_p):
                # 提取文件被替换过（多半是返工产出），旧结论作废
                rec["state"] = "extracted"
                rec["note"] = "提取文件已更新，待重新过闸"
            elif c.get("units", 0) == 0 and c.get("cards", 0) == 0:
                # 0 单元的批次（文献综述、纯图注）确实无可落卡，但它不是「查过且干净」，
                # 不能与 composed 混为一谈，否则「全部过闸」会把没查过的空壳算成合格。
                rec["state"] = "empty"
                rec["note"] = "非「过闸通过」：这批本来就没有可落的知识元"
            elif c.get("rejects", 0) == 0 and c.get("conflicts", 0) == 0:
                rec["state"] = "composed"
            elif c.get("rejects", 0) == 0:
                rec["state"] = "blocked"      # 只剩 id 冲突：人合并，模型修不了
                rec["note"] = f"{c.get('conflicts')} 张卡 id 冲突待人工合并"
            elif rec["attempts"] >= MAX_ATTEMPTS:
                rec["state"] = "blocked"
            else:
                rec["state"] = "partial"
        out.append(rec)
    return out


# ── 计划：下一件事是什么 ─────────────────────────────────────
def newest_card_mtime() -> float:
    """卡区最后一次改动时间。报告比它旧，就说明结论已经过期。"""
    mt = 0.0
    for p in CARDS.rglob("*.md"):
        try:
            mt = max(mt, p.stat().st_mtime)
        except OSError:
            pass
    return mt


def fresh(rep: Path) -> bool:
    return rep.exists() and rep.stat().st_mtime >= newest_card_mtime()


def resolvable_dangling() -> int:
    """有多少条悬空端点其实已经能接上。

    只数「有唯一同名卡」的：接不上的那些 resolve 也接不上，数进来会变成死循环。
    """
    idx = card_index(CARDS)
    n = 0
    for p in CARDS.rglob("*.md"):
        if p.name.startswith("_"):
            continue
        try:
            fm, _ = adapt.parse_card(p)
        except Exception:
            continue
        text = p.read_text(encoding="utf-8")
        if DANGLING not in text:
            continue
        for line in text.splitlines():
            if DANGLING not in line:
                continue
            m = REL_ROW.match(line)
            if not m:
                continue
            title = m.group(2).replace(DANGLING, "").strip()
            hit = [h for h in (idx.get(adapt.norm_text(title)) or []) if h[1] != fm.get("id")]
            if len(hit) == 1:
                n += 1
    return n


def boundary_errors(doc: str) -> int:
    side = REPORTS / f"boundary-{doc}.json"
    if not side.exists():
        return 0
    try:
        return int(json.loads(side.read_text(encoding="utf-8")).get("errors") or 0)
    except Exception:
        return 0


def plan(doc: str, sroot: Path) -> list:
    """返回待办动作列表，按执行顺序。第一项即「现在该做的事」。

    这里不判断内容好坏，只判断「文件状态是否允许进入下一道工序」。
    """
    d = doc_dir(doc, sroot)
    acts = []
    raw = d / "raw.md"
    if not raw.exists():
        return [{"action": "add_source", "doc": doc,
                 "hint": f"把章节原文（utf-8，不改写不删节）放到 {raw}"}]

    manifest_p = d / "manifest.json"
    manifest = json.loads(manifest_p.read_text(encoding="utf-8")) if manifest_p.exists() else {}
    cur = pipeline.sha1(raw.read_text(encoding="utf-8"))[:12]

    if not (d / "blocks.jsonl").exists():
        acts.append({"action": "run_stage", "stage": "ingest", "doc": doc,
                     "hint": "切块"})
    elif manifest.get("raw_sha1") and manifest["raw_sha1"] != cur:
        acts.append({"action": "new_version", "doc": doc,
                     "hint": "raw.md 已改动；重切会使历史引文失效，须换新 doc_id 重新摄入"})
        return acts

    if not (d / "candidates.jsonl").exists():
        acts.append({"action": "run_stage", "stage": "mine", "doc": doc,
                     "hint": "机械候选（防漏读）"})
    if not (d / "prompts").exists() or not list((d / "prompts").glob("batch-*.md")):
        acts.append({"action": "run_stage", "stage": "prompt", "doc": doc,
                     "hint": "生成自足提示词"})
        return acts

    if not manifest.get("citation"):
        acts.append({"action": "fill_citation", "doc": doc,
                     "hint": f"在 {manifest_p} 填 citation；没有书目的卡无法回访，compose 会拒绝"})

    views = batch_views(d, load_state(d))
    for v in views:
        b = v["batch"]
        if v["state"] == "extracted":
            acts.append({"action": "run_stage", "stage": "compose", "doc": doc,
                         "batch": b, "hint": "过闸落卡"})
        elif v["state"] == "prompted":
            acts.append({"action": "extract", "doc": doc, "batch": b,
                         "attempt": v["attempts"] + 1,
                         "prompt": rel(d / "prompts" / f"{b}.md"),
                         "schema": rel(d / "schema.json"),
                         "hint": f"照提示词产出 JSON，存到 extract/{b}.json，再跑 flow.py run"})
        elif v["state"] == "partial":
            acts.append({"action": "repair", "doc": doc, "batch": b,
                         "attempt": v["attempts"] + 1, "rejects": v["rejects"],
                         "hint": f"该批被拒 {v['rejects']} 个单元，生成返工提示词"})
        elif v["state"] == "blocked":
            if v.get("conflicts"):
                hint = (f"{v['conflicts']} 张卡 id 与已有卡片冲突（非本流水线生成或已被人工改动）；"
                        "先合并或改名，再跑 run")
            else:
                hint = (f"已返工 {MAX_ATTEMPTS} 轮仍被拒；看 rejects.jsonl 判断"
                        "是材料本来没写，还是模型在编")
            acts.append({"action": "human_review", "doc": doc, "batch": b,
                         "rejects": v["rejects"], "conflicts": v.get("conflicts", 0),
                         "hint": hint})

    if not acts:
        rep = REPORTS / f"coverage-{doc}.md"
        if not rep.exists():
            acts.append({"action": "run_stage", "stage": "audit", "doc": doc, "hint": "覆盖报告"})
            return acts
        # 端点能接就先接上：留着悬空关系去查一致性，只会把「模型当时写不出 id」
        # 误报成「关系有问题」。
        if resolvable_dangling():
            acts.append({"action": "run_stage", "stage": "resolve", "doc": doc,
                         "hint": "已有同名卡的关系端点可以回填"})
            return acts
        # 报告一旦比卡旧，结论就作废。宁可多跑一遍，不可拿旧报告当已查。
        if not fresh(REPORTS / f"verify-{doc}.md"):
            acts.append({"action": "verify", "doc": doc,
                         "hint": "跨批次一致性、悬空端点、重复卡（报告缺失或已过期）"})
            return acts
        if not fresh(REPORTS / f"boundary-{doc}.md"):
            acts.append({"action": "run_stage", "stage": "boundary", "doc": doc,
                         "hint": "边界审查：类型声明与卡内容是否互相打架"})
            return acts
        if boundary_errors(doc):
            acts.append({"action": "human_review", "stage": "boundary", "doc": doc,
                         "errors": boundary_errors(doc),
                         "hint": "边界审查有矛盾未处理：见 reports/boundary-"
                                 f"{doc}.md 的一至五节；脚本不替你决定该归哪一类"})
            return acts
        acts.append({"action": "done", "doc": doc, "hint": "本批次无待办"})
    return acts


def next_action(doc: str, sroot: Path) -> dict:
    acts = plan(doc, sroot)
    return acts[0] if acts else {"action": "done", "doc": doc}


# ── status ───────────────────────────────────────────────────
def cmd_status(args) -> int:
    sroot = pipeline.sources_root(args)
    docs = [args.doc] if args.doc else all_docs(sroot)
    set_cards(args, sroot)
    if not docs:
        print(f"[status] {sroot} 下没有带 raw.md 的文档目录。")
        return 0
    bad = 0
    for doc in docs:
        d = doc_dir(doc, sroot)
        st = load_state(d)
        views = batch_views(d, st)
        print(f"\n── {doc} ─────────────────────────────────────")
        print(f"   卡区：{rel(CARDS)}")
        man = d / "manifest.json"
        if man.exists():
            m = json.loads(man.read_text(encoding="utf-8"))
            print(f"   原文 {m.get('chars', 0):,} 字 / {m.get('blocks', 0)} 块"
                  f" ｜ 书目：{m.get('citation') or '（未填）'}")
        # 提示词里写着生成它的注册表指纹。注册表改过而提示词没重跑，模型就永远不知道
        # 新子类存在——这在外观上看不出任何异常（2026-12-03 的 16 份就是这么过期的）。
        pv = pipeline.stale_prompts(doc, sroot)
        if pv["total"]:
            if pv["stale"]:
                print(f"   提示词：{pv['total']} 份，其中 {len(pv['stale'])} 份由旧注册表生成"
                      f"（当前 {pv['version']}｜{pv['digest']}）→ 须重跑 pipeline.py prompt")
            elif pv["unknown"]:
                print(f"   提示词：{pv['total']} 份，{len(pv['unknown'])} 份无指纹（旧格式），"
                      f"判不了是否过期；当前注册表 {pv['version']}｜{pv['digest']}")
            else:
                print(f"   提示词：{pv['total']} 份，均与当前注册表一致"
                      f"（{pv['version']}｜{pv['digest']}）")
        if not views:
            print("   尚无批次：先跑 flow.py run")
        else:
            print("   | 批次 | 状态 | 单元 | 落卡 | 被拒 | 返工 |")
            print("   |---|---|---:|---:|---:|---:|")
            for v in views:
                label = STATES[v["state"]]
                if v.get("note") and "冲突" in v["note"]:
                    label = "卡片冲突，需人工合并"
                    tail = ""
                else:
                    tail = f"  ← {v['note']}" if v.get("note") else ""
                print(f"   | {v['batch']} | {v['state']}（{label}） "
                      f"| {v.get('units', '—')} | {v.get('cards', '—')} "
                      f"| {v.get('rejects', '—')} | {v['attempts']}/{MAX_ATTEMPTS} |{tail}")
                if v["state"] == "blocked":
                    bad += 1
        a = next_action(doc, sroot)
        print(f"   下一件事：{a['action']} — {a.get('hint', '')}")
    if bad:
        print(f"\n[status] {bad} 个批次需人判。")
    return 0


# ── run：自动跑机械工序，停在需要判断处 ──────────────────────
def do_stage(doc: str, sroot: Path, stage: str, batch: str = "", update: bool = True) -> dict:
    d = doc_dir(doc, sroot)
    if stage == "ingest":
        return pipeline.ingest_doc(doc, sroot)
    if stage == "mine":
        return pipeline.mine_doc(doc, sroot)
    if stage == "prompt":
        return pipeline.prompt_doc(doc, sroot)
    if stage == "compose":
        s = pipeline.compose_doc(doc, sroot, CARDS, only_batch=batch or None, update=update,
                                 mentions_path=CARDS.parent / "mentions.csv")
        # 记录本批结论：状态机据此判断「过没过闸、要不要返工」
        cs = compose_state(d)
        bs = s["by_batch"].get(batch or "", {})
        cs[batch] = {"units": bs.get("units", 0), "cards": bs.get("cards", 0),
                     "rejects": bs.get("rejects", 0), "mentions": bs.get("mentions", 0),
                     "conflicts": bs.get("conflicts", 0),
                     "extract_sha1": file_sha1(d / "extract" / f"{batch}.json"),
                     "at": dt.datetime.now().strftime("%Y-%m-%d %H:%M")}
        (d / "compose-state.json").write_text(
            json.dumps(cs, ensure_ascii=False, indent=2), encoding="utf-8")
        return s
    if stage == "audit":
        return pipeline.audit_doc(doc, sroot, CARDS)
    if stage == "resolve":
        # sources 必须带上：漏了会落到正式 sources/ 下新建一个空目录
        return cmd_resolve(argparse.Namespace(doc=doc, sources=str(sroot), cards=str(CARDS)))
    if stage == "boundary":
        return boundary.cmd_audit(argparse.Namespace(doc=doc, cards=str(CARDS), strict=False,
                                                     reports=str(REPORTS)))
    raise SystemExit(f"未知工序：{stage}")


def cmd_run(args) -> int:
    sroot = pipeline.sources_root(args)
    doc = args.doc
    set_cards(args, sroot)
    if not doc:
        sys.exit("run 需要 --doc")
    d = doc_dir(doc, sroot)

    guard, last = 0, None
    while guard < 40:
        guard += 1
        a = next_action(doc, sroot)
        act = a["action"]
        sig = (act, a.get("stage"), a.get("batch"))
        if sig == last:
            print(json.dumps(a, ensure_ascii=False, indent=2))
            print("[run] 同一动作重复出现，已停止（多半是闸门连续失败）。", file=sys.stderr)
            return 1
        last = sig

        if act == "run_stage" and (not args.dry_run):
            print(f"[run] {a['stage']} {a.get('batch') or ''}".rstrip())
            do_stage(doc, sroot, a["stage"], a.get("batch") or "")
            continue
        if act in ("run_stage",) and args.dry_run:
            print(f"[plan] {a['stage']} {a.get('batch') or ''}")
            return 0
        if act in ("extract", "repair", "human_review", "fill_citation", "new_version",
                   "add_source", "verify", "done"):
            if act == "verify" and not args.dry_run:
                print("[run] verify")
                cmd_verify(args)
                continue
            print(json.dumps(a, ensure_ascii=False, indent=2))
            return 0
        break
    return 0


# ── repair：把「被拒」变成带清单的返工任务 ───────────────────
def build_repair(doc: str, sroot: Path, batch: str) -> Path:
    d = doc_dir(doc, sroot)
    st = load_state(d)
    attempt = st.get("attempts", {}).get(batch, 0) + 1
    rejects = [r for r in pipeline.read_jsonl(d / "rejects.jsonl")
               if r.get("batch") == batch
               and r.get("decided") not in ("mention", "conflict")]
    if not rejects:
        sys.exit(f"{batch} 没有可返工的拒绝记录")

    units = {}
    ef = d / "extract" / f"{batch}.json"
    if ef.exists():
        for u in json.loads(ef.read_text(encoding="utf-8")).get("units") or []:
            units[(u.get("title") or "").strip()] = u

    L = [f"# 返工 · {doc} · {batch} · 第 {attempt} 次", ""]
    L.append("> 由 `tools/flow.py repair` 生成。上一轮有 "
             f"{len(rejects)} 个单元未通过闸门，原文与错误如下。")
    L.append("")
    L.append("## 0 这次只做一件事")
    L.append("")
    L.append("修好下面列出的错误，然后输出**完整的** `" + batch + ".json`"
             "（包含该批全部单元：已通过的逐字照抄，未通过的改好）。")
    L.append("")
    L.append("**允许的修复方式只有三种**：补一条真的在原文里的引文、把值改小到原文能支撑的范围、"
             "或者把它降级为 `not_found` / mentions。**不允许**换一句话凑——"
             "把一条过不了的引文改写成另一条过不了的引文，是这套系统里最坏的失败方式。")
    L.append("")
    L.append("## 1 未通过的原因（程序原文照录，未作解释）")
    L.append("")
    for i, r in enumerate(rejects, 1):
        L.append(f"### {i}. {r.get('title') or '（无标题）'}（{r.get('type')}）")
        L.append("")
        for e in r.get("errors") or []:
            L.append(f"- {e}")
        L.append("")
    L.append("## 2 这些单元的原始产出（JSON，供你原地修改）")
    L.append("")
    L.append("```json")
    for r in rejects:
        u = units.get((r.get("title") or "").strip())
        L.append(json.dumps(u, ensure_ascii=False, indent=2) if u else
                 json.dumps({"(未找到对应单元)": r.get("title")}, ensure_ascii=False))
    L.append("```")
    L.append("")
    L.append("## 3 本轮会被逐条核对的规则")
    L.append("")
    L.append("- 每个 `quote` 必须是所引块原文的连续子串，长度 ≥6 字，不含省略号。")
    L.append("- 值中每一个三位以上数字，必须出现在引文里。")
    L.append("- 字段、子类、谓词必须在契约内；必填字段一行不缺。")
    L.append("- 修不动的，降级为 `not_found` + `scope`，或从 `units` 移到 `mentions` 并写理由。")
    L.append("")
    L.append("## 4 交付前自检")
    L.append("")
    L.append("- [ ] 我改的每一条引文，都在对应块里一字不差地存在（含标点）。")
    L.append("- [ ] 我没有为了让数字通过而删掉原文里的限定词。")
    L.append("- [ ] 我保留了这个批次原有的全部单元，没有借返工新增对象。")
    L.append("")

    out = d / "prompts" / f"repair-{batch}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L) + "\n", encoding="utf-8")

    st.setdefault("attempts", {})[batch] = attempt
    st.setdefault("history", []).append(
        {"at": dt.datetime.now().strftime("%Y-%m-%d %H:%M"), "event": "repair",
         "batch": batch, "attempt": attempt, "rejects": len(rejects)})
    save_state(d, st)
    return out


def cmd_repair(args) -> int:
    sroot = pipeline.sources_root(args)
    bat = args.batch
    if not bat:
        a = next_action(args.doc, sroot)
        if a["action"] != "repair":
            sys.exit(f"当前不必返工：下一件事是 {a['action']}（{a.get('hint','')}）")
        bat = a["batch"]
    p = build_repair(args.doc, sroot, bat)
    print(f"[repair] {rel(p)}")
    print("         按此文件产出新的 extract/"
          f"{bat}.json 后，再跑 flow.py run。")
    return 0


# ── resolve：把已建卡的标题接成真实端点 ─────────────────────
REL_ROW = re.compile(r"^\|\s*`([a-z_]+)`\s*\|\s*(.+?)\s*\|(.*)\|\s*(.*?)\s*\|\s*$")


def card_index(cards_root: Path) -> dict:
    """标题/别名 → (type, id)。只做归一后的精确匹配，不做模糊匹配。"""
    idx = {}
    for p in sorted(cards_root.rglob("*.md")):
        if p.name.startswith("_"):
            continue
        try:
            fm, _ = adapt.parse_card(p)
        except Exception:
            continue
        if not fm.get("id") or not fm.get("type"):
            continue
        keys = [fm.get("title")] + list(fm.get("aliases") or [])
        for k in keys:
            if not k:
                continue
            nk = adapt.norm_text(str(k))
            idx.setdefault(nk, []).append((fm["type"], fm["id"]))
    return idx


def cmd_resolve(args) -> int:
    sroot = pipeline.sources_root(args)
    d = doc_dir(args.doc, sroot)
    set_cards(args, sroot)
    cards_root = CARDS
    idx = card_index(cards_root)
    ledger = pipeline.load_ledger(d)
    st = load_state(d)

    fixed, manual, untouched = 0, [], 0
    for p in sorted(cards_root.rglob("*.md")):
        if p.name.startswith("_"):
            continue
        try:
            fm, _ = adapt.parse_card(p)
        except Exception:
            continue
        if (fm.get("sources") or [{}])[0].get("doc_id") != args.doc:
            continue
        text = p.read_text(encoding="utf-8")
        key = pipeline.rel_key(p)
        rec = ledger.get(key)
        if rec and rec.get("sha1") != pipeline.sha1(text):
            untouched += 1   # 人改过这张卡，不擅自动它
            continue
        lines = text.splitlines()
        changed = False
        for i, line in enumerate(lines):
            if DANGLING not in line:
                continue
            m = REL_ROW.match(line)
            if not m:
                continue
            title = m.group(2).replace(DANGLING, "").strip()
            hit = idx.get(adapt.norm_text(title)) or []
            hit = [h for h in hit if h[1] != fm.get("id")]
            if len(hit) == 1:
                otype, oid = hit[0]
                lines[i] = (f"| `{m.group(1)}` | {otype}/{oid}.md |{m.group(3)}| {m.group(4)} |")
                changed = True
                fixed += 1
            else:
                manual.append((fm.get("id"), title, "多处同名" if hit else "尚无对应卡"))
        if changed:
            new = "\n".join(lines) + ("\n" if text.endswith("\n") else "")
            p.write_text(new, encoding="utf-8")
            if rec:
                rec["sha1"] = pipeline.sha1(new)
                ledger[key] = rec

    pipeline.save_ledger(d, ledger)
    st.setdefault("resolved", []).append(
        {"at": dt.datetime.now().strftime("%Y-%m-%d %H:%M"), "fixed": fixed})
    save_state(d, st)

    print(f"[resolve] 回填 {fixed} 条端点；仍悬空 {len(manual)} 条"
          + (f"；跳过 {untouched} 张人工改过的卡" if untouched else ""))
    for cid, title, why in manual[:15]:
        print(f"          · {cid} → 「{title}」（{why}）")
    return 0


# ── verify：跨批次一致性 ─────────────────────────────────────
def cmd_verify(args) -> int:
    sroot = pipeline.sources_root(args)
    # 卡区与报告区都得先按来源定下来。此前漏了这一步：传 --sources 沙箱，
    # 卡区仍取正式 cards/，结果「卡 0、全 0」的报告被写进正式 reports/——
    # 一份看起来完全合格、实际一张卡都没查的报告。这是同一类 bug 的第三次。
    cards_root = set_cards(args, sroot)
    if not cards_root.exists():
        sys.exit(f"卡区不存在：{cards_root}（--sources / --cards 给错了？）")
    doc = (getattr(args, "doc", "") or "").strip()
    if not doc:
        # 不带 --doc 时旧行为是「按空串查一遍」，结果是 0 张卡、报告写成 verify-.md，
        # 看起来像「全过」。空结果不能长得像合格，所以这里改成逐文档跑。
        docs = all_docs(sroot)
        if not docs:
            sys.exit("没有找到任何文档目录（sources/ 下需要有 raw.md）")
        rc = 0
        for x in docs:
            sub = argparse.Namespace(**{**vars(args), "doc": x})
            rc = max(rc, cmd_verify(sub))
        return rc
    d = doc_dir(doc, sroot)
    g = pipeline.load_grammar()
    rx = pipeline.cite_regex(g)
    blocks = {b["id"]: b for b in pipeline.read_jsonl(d / "blocks.jsonl")}

    issues, cards = [], []
    raw = d / "raw.md"
    man = d / "manifest.json"
    # 一张卡可能并了多个文档的来源（同一概念跨章只建一张卡），每条来源比的是它自己那份 manifest
    cit_by_doc = {}
    for x in all_docs(sroot):
        mp = doc_dir(x, sroot) / "manifest.json"
        if mp.exists():
            v = (json.loads(mp.read_text(encoding="utf-8")).get("citation") or "").strip()
            if v:
                cit_by_doc[x] = v
    if raw.exists() and man.exists():
        cur = pipeline.sha1(raw.read_text(encoding="utf-8"))[:12]
        mj = json.loads(man.read_text(encoding="utf-8"))
        old = mj.get("raw_sha1")
        if old and old != cur:
            issues.append(("stale", f"raw.md 已改动（{old}→{cur}），块号可能已位移"))

    for p in sorted(cards_root.rglob("*.md")):
        if p.name.startswith("_"):
            continue
        try:
            fm, _ = adapt.parse_card(p)
        except Exception:
            continue
        if (fm.get("sources") or [{}])[0].get("doc_id") != doc:
            continue
        text = p.read_text(encoding="utf-8")
        # 卡里的书目是 compose 时从 manifest 抄进去的。回填 manifest 之后忘了 compose，
        # 或手改卡时只改了一半，卡上就会留着旧书目——引文再准，读者也回访不到原书。
        srcs = [s for s in (fm.get("sources") or []) if isinstance(s, dict)]
        cit_bad = [(s.get("citation") or "") for s in srcs
                   if cit_by_doc.get(s.get("doc_id"))
                   and (s.get("citation") or "").strip() != cit_by_doc[s.get("doc_id")]]
        if cit_bad:
            issues.append(("citation", f"{fm.get('id')} 卡内书目与 manifest 不一致："
                                       f"{(cit_bad[0] or '（空）')[:40]}…"))
        cards.append({"id": fm.get("id"), "title": fm.get("title"), "type": fm.get("type"),
                      "path": str(p.relative_to(cards_root)), "dangling": text.count(DANGLING),
                      "cit_bad": len(cit_bad)})
        for _, bid, quote in rx.findall(text):
            b = blocks.get(bid)
            if b is None:
                issues.append(("quote", f"{fm.get('id')} 引用了不存在的块 {bid}"))
            elif pipeline.norm_text(quote) not in pipeline.norm_text(b["text"]):
                issues.append(("quote", f"{fm.get('id')} 引文已不在 {bid} 内：{quote[:24]}…"))

    # 重复卡：同一归一标题出现两张
    seen = {}
    for c in cards:
        k = adapt.norm_text(c["title"] or "")
        seen.setdefault(k, []).append(c)
    dups = [v for v in seen.values() if len(v) > 1]
    for v in dups:
        issues.append(("dup", "同一对象建了多张卡：" + "、".join(f"{x['id']}({x['path']})" for x in v)))

    dangling = [c for c in cards if c["dangling"]]
    idx = card_index(cards_root)

    REPORTS.mkdir(parents=True, exist_ok=True)
    L = [f"# 一致性核验 · {doc}", ""]
    L.append(f"> 生成于 {dt.datetime.now().strftime('%Y-%m-%d %H:%M')} ｜ `tools/flow.py verify`")
    L.append("")
    L.append("| 指标 | 值 |")
    L.append("|---|---|")
    L.append(f"| 卡数 | {len(cards)} |")
    L.append(f"| 引文失效 | {sum(1 for k, _ in issues if k == 'quote')} |")
    L.append(f"| 悬空端点 | {sum(c['dangling'] for c in dangling)} |")
    L.append(f"| 重复卡组 | {len(dups)} |")
    L.append(f"| 书目与 manifest 不一致 | {sum(1 for c in cards if c['cit_bad'])} |")
    L.append("")
    if not cards:
        # 0 张卡的五项全 0 与「查过且全过」长得一模一样。不能让它以合格的样子留在盘上。
        L.insert(2, f"> **本报告无效**：该文档在 `{cards_root}` 下 0 张卡，本次没有核验任何东西。")
        L.insert(3, "")
    if issues:
        L.append("## 须处理")
        L.append("")
        for k, msg in issues[:60]:
            L.append(f"- `{k}` {msg}")
        L.append("")
    if dangling:
        L.append("## 悬空端点（关系指向的对象尚无卡片）")
        L.append("")
        L.append("| 卡片 | 目标标题 | 是否已有同名卡 |")
        L.append("|---|---|---|")
        for c in dangling:
            p = cards_root / c["path"]
            for line in p.read_text(encoding="utf-8").splitlines():
                if DANGLING in line:
                    m = REL_ROW.match(line)
                    if m:
                        t = m.group(2).replace(DANGLING, "").strip()
                        has = "是 → 可 resolve" if adapt.norm_text(t) in idx else "否 → 待建卡"
                        L.append(f"| `{c['id']}` | {t} | {has} |")
        L.append("")
    rep = REPORTS / f"verify-{doc}.md"
    rep.write_text("\n".join(L) + "\n", encoding="utf-8")

    print(f"[verify] 卡 {len(cards)}，引文失效 {sum(1 for k, _ in issues if k == 'quote')}，"
          f"悬空端点 {sum(c['dangling'] for c in dangling)}，重复卡组 {len(dups)}，"
          f"书目不一致 {sum(1 for c in cards if c['cit_bad'])}")
    if not cards:
        print(f"         ! 0 张卡：本次未核验任何东西（卡区 {cards_root}）")
    print(f"         报告 -> {rel(rep)}")
    for k, msg in issues[:6]:
        print(f"         ! {msg}")
    # 退出码要能当判据用，否则只能靠人读屏幕。0 = 查过且干净；1 = 查出问题；
    # 2 = 没查成（0 张卡）。「没查成」不能与「查过且干净」共用一个 0。
    if not cards:
        return 2
    return 1 if issues else 0


# ── doc：把状态机写成可查的一页 ─────────────────────────────
def cmd_doc(args=None) -> int:
    L = ["# 工作流（第三步 · 含第四步接入）", ""]
    L.append("> 由 `tools/flow.py doc` 生成，状态与阈值取自代码本身。改代码后重跑，不手改。")
    L.append("")
    L.append("## 一、这一步改了什么，为什么改")
    L.append("")
    L.append("第二步的五条命令是**线性脚本**：人得记住现在该跑哪条。一份文档还能记住，")
    L.append("一本书几十章就会跳步——跳步的直接后果是同一对象被建两次卡，或一批被拒的单元永远没人修。")
    L.append("所以第三步不加新规则，只把「现在该做什么」从人的记忆里搬到磁盘上。")
    L.append("")
    L.append("| 第二步的做法 | 问题 | 第三步的做法 |")
    L.append("|---|---|---|")
    L.append("| 五条命令，人工记顺序 | 中断后不知道跑到哪；跳步即重复建卡 | `flow.py next` 从磁盘算状态，中断可续 |")
    L.append("| 被拒只打印一行 | 拒绝记录没人回收，坏单元等于丢弃 | `flow.py repair` 生成带错误清单的返工任务，最多 "
             f"{MAX_ATTEMPTS} 轮 |")
    L.append("| 重跑 compose 一律 SKIP | 改一次错就得手删卡，或放任旧卡留着 | 记生成台账：无人改过才允许覆盖 |")
    L.append("| 关系端点在模型给不出 id 时永远悬空 | 已建卡的标题仍显示「未建卡」 | `flow.py resolve` 按标题精确匹配回填 |")
    L.append("| 原文改动后重切 | 块号位移，历史引文静默指错 | ingest 守卫：改了就拒绝重切，要求换 doc_id |")
    L.append("| 卡区固定指向仓库根 | 沙箱跑一遍就把合成卡片写进正式卡区 | 卡区跟着来源走；`--cards` 可显式指定 |")
    L.append("| mentions 每跑一次追加一遍 | 同一决定在台账里刷屏，去重靠人眼 | 按「对象＋理由」去重，台账跟着卡区走 |")
    L.append("")
    L.append("## 二、状态怎么算出来的")
    L.append("")
    L.append("状态不写在自己的日志里，而是从「文件在不在 + 闸门过没过」推出来——")
    L.append("日志会和现实脱节，文件不会。")
    L.append("")
    L.append("| 状态 | 判定条件 | 下一件事 |")
    L.append("|---|---|---|")
    for k, zh in STATES.items():
        nxt = {"no_prompt": "prompt", "prompted": "extract", "extracted": "compose",
               "partial": "repair", "composed": "下一批", "empty": "下一批",
               "blocked": "human_review"}[k]
        L.append(f"| `{k}` | {zh} | {nxt} |")
    L.append("")
    L.append("## 三、循环长什么样")
    L.append("")
    L.append("```")
    L.append("  ┌── flow.py run ──────────────────────────────┐")
    L.append("  │  ingest → mine → prompt  （机械，自动跑）    │")
    L.append("  │  compose（有提取结果就过闸，自动跑）         │")
    L.append("  │  ↓ 没有提取结果时停下，打印一条动作          │")
    L.append("  └──────────────────────────────────────────────┘")
    L.append("           ↓  action = extract / repair")
    L.append("     按提示词（或返工清单）产出 extract/batch-NN.json")
    L.append("           ↓")
    L.append("     flow.py run   （继续过闸；被拒则再次停在 repair）")
    L.append("           ↓")
    L.append("  resolve（端点回填） → verify（一致性） → audit（覆盖）")
    L.append("           ↓")
    L.append("  boundary（边界审查）：类型声明与卡内容是否互相打架")
    L.append("```")
    L.append("")
    L.append("端点能接就自动接：`run` 会先数「已有唯一同名卡」的悬空端点，能接的先回填，"
             "接不上的留给 `verify` 的悬空报告。")
    L.append("")
    L.append("## 四、返工的红线")
    L.append("")
    L.append(f"- 同一批最多自动返工 {MAX_ATTEMPTS} 轮，之后标 `blocked`，必须人判。")
    L.append("- 返工只准做三件事：补一条真在原文里的引文、把值缩小到原文能支撑的范围、降级为 not_found/mentions。")
    L.append("- **不准换一句话凑。** 把过不了的引文换成另一条过不了的引文，是这套系统最坏的失败方式：")
    L.append("  它会让闸门看起来在工作，实际只是把编造往后推了一轮。")
    L.append("")
    L.append("## 五、命令")
    L.append("")
    L.append("```bash")
    for c, h in [("status", "看所有文档/批次的真实状态"),
                 ("next", "只问「现在该做什么」，输出 JSON"),
                 ("run", "自动跑机械工序，停在需要判断处"),
                 ("repair --doc X --batch batch-01", "生成返工提示词"),
                 ("resolve --doc X", "端点回填（只做标题精确匹配）"),
                 ("verify --doc X", "引文失效、悬空端点、重复卡"),
                 ("dup", "跨文档查重（只报不改）"),
                 ("doc", "重生成本文件")]:
        L.append(f"python tools/flow.py {c}".ljust(52) + f"# {h}")
    L.append("```")
    L.append("")
    L.append("## 六、这套状态机不做什么")
    L.append("")
    L.append("- 不判断某段该不该建卡（准入四问是语义裁决）。")
    L.append("- 不判断类型选得对不对（只核对在不在册；自相矛盾由 `boundary.py audit` 报，归属仍交人）。")
    L.append("- 不合并重复卡（只报出来；合并要人看两份描述）。")
    L.append("- 不重试到成功为止（两轮不通就交人，继续重试只是在掩盖材料本身没写）。")
    L.append("")
    L.append("## 七、卡住之后怎么出来")
    L.append("")
    L.append("`blocked` 有两种成因，出口不同：")
    L.append("")
    L.append("| 成因 | 表现 | 出口 |")
    L.append("|---|---|---|")
    L.append(f"| 返工 {MAX_ATTEMPTS} 轮仍被拒 | 交付 `extract/<batch>.json` 再跑 `run` | 状态自动回到 `extracted`，重新过闸 |")
    L.append("| id 撞上不可覆盖的卡 | 卡被人改过，或不是本流水线生成 | 人合并/改名后再跑；机器不替你决定留哪份 |")
    L.append("")
    L.append("判据只看一件事：提取文件的哈希变了没有。变了就是新的证据，旧结论作废。")
    L.append("")
    L.append("## 八、报告会过期")
    L.append("")
    L.append("`verify` 与 `boundary` 的报告都带生成时间。**报告比卡旧，就等于没做过。**")
    L.append("改了任何一张卡，下一次 `run` 会重跑一致性核验与边界审查；")
    L.append("这条是为了防「三个月前查过，之后又改了一堆」这种最典型的假合规。")
    L.append("")
    L.append("## 九、边界审查接入后多了什么")
    L.append("")
    L.append("| 新增 | 位置 | 作用 |")
    L.append("|---|---|---|")
    L.append("| `boundary` 工序 | `run` 自动跑，`verify` 之后 | 找卡与自己打架的地方（字段越界、端点越界、同名跨类、边界空洞、休眠类型） |")
    L.append("| `human_review`（stage=boundary） | 有矛盾时状态机停在这里 | 矛盾不清零就不算做完，不自动跳到 done |")
    L.append("| `reports/boundary-<doc>.json` | 计数旁车 | 状态机据此判断要不要停，不靠解析 Markdown |")
    L.append("")
    L.append("## 十、跨文档查重（`dup`）")
    L.append("")
    L.append("这是全套闸门唯一的盲区，必须单列一条人工工序。")
    L.append("")
    L.append("一张卡独自看是合格的：类型在册、引文逐字、数字覆盖、字段不越界。")
    L.append("两张这样的卡也可能说的是同一个东西——第一章的「文明」与第二章的「文明」，")
    L.append("各引各的原文、各写各的定义，闸门全过，`verify` 的重复卡检查只看同一文档内。")
    L.append("结果是一本书有了两套定义，读者以为看到了两种观点。")
    L.append("")
    L.append("| 分档 | 含义 | 建议 |")
    L.append("|---|---|---|")
    L.append("| 跨文档 · 同类型 | 同一概念建了两张卡 | 保留来源最早的一张作正卡，另一张的字段与证据并进去；**不要**用 `associated_with` 缝起来 |")
    L.append("| 跨文档 · 类型不同 | 两类对象同名（同名跨类） | 不是重复。按同名消歧规则保留两张，各自写清「只处理哪一面」 |")
    L.append("| 同文档 · 同类型 | 分批提取时前后批没通气 | 合并成一张 |")
    L.append("")
    L.append("脚本只归一标题与别名（剥括注、剥标点、统一全半角）后分组，**一张卡都不改**——")
    L.append("合并会动已过闸的卡片，得人看两份描述才能定。以 `_` 开头的文件与无 `id` 的草稿不计入。")

    GEN.mkdir(parents=True, exist_ok=True)
    out = GEN / "workflow.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"[doc] -> {out.relative_to(ROOT)}  ({out.stat().st_size:,} bytes)")
    return 0


# ── selftest：把整个循环驱动一遍 ────────────────────────────
def cmd_selftest(args) -> int:
    ws = ROOT / ".workbench" / "flowtest"
    if ws.exists():
        shutil.rmtree(ws)
    src = ROOT / "fixtures" / "selftest"
    if not src.exists():
        sys.exit(f"缺少自测语料：{src}")
    doc = "flowtest-doc"
    d = ws / doc
    d.mkdir(parents=True)
    shutil.copy(src / "raw.md", d / "raw.md")
    man = json.loads((src / "manifest.json").read_text(encoding="utf-8"))
    man["doc_id"] = doc
    (d / "manifest.json").write_text(json.dumps(man, ensure_ascii=False, indent=2),
                                     encoding="utf-8")

    global CARDS, REPORTS
    CARDS = ws / "cards"
    CARDS.mkdir(parents=True, exist_ok=True)
    # 报告也进沙箱：自测不该在正式 reports/ 里留下「某合成文档已核验」的痕迹
    REPORTS = ws / "reports"
    REPORTS.mkdir(parents=True, exist_ok=True)
    ns = argparse.Namespace(doc=doc, sources=str(ws), cards=str(CARDS), dry_run=False)
    checks = []

    def state_of(batch):
        return {v["batch"]: v for v in batch_views(d, load_state(d))}.get(batch, {}).get("state")

    print("── 1/10 run（空白起点：自动跑完 ingest/mine/prompt 后停在 extract）")
    cmd_run(ns)
    a = next_action(doc, ws)
    checks.append(("自动跑完三道机械工序", (d / "blocks.jsonl").exists()
                   and (d / "candidates.jsonl").exists() and bool(batches_of(d)), ""))
    checks.append(("停在「待提取」，不越权替模型判断", a["action"] == "extract", f"实际 {a['action']}"))
    checks.append(("沙箱卡区未污染正式卡区", CARDS != ROOT / "cards", str(CARDS)))
    checks.append(("沙箱报告区未污染正式 reports/", REPORTS != ROOT / "reports", str(REPORTS)))

    print("\n── 2/10 交第一批提取结果（模拟模型产出，含 3 个故意写坏的单元）")
    (d / "extract").mkdir(exist_ok=True)
    shutil.copy(src / "extract" / "batch-01.json", d / "extract" / "batch-01.json")
    cmd_run(ns)
    cs = compose_state(d).get("batch-01", {})
    checks.append(("自动过闸落卡 5 张", cs.get("cards") == 5, f"实际 {cs.get('cards')}"))
    checks.append(("坏单元计为被拒 3 个", cs.get("rejects") == 3, f"实际 {cs.get('rejects')}"))
    checks.append(("该批标为 partial 而非 composed", state_of("batch-01") == "partial",
                   f"实际 {state_of('batch-01')}"))

    print("\n── 3/10 生成返工清单（错误原文照录）")
    p_rep = build_repair(doc, ws, "batch-01")
    txt = p_rep.read_text(encoding="utf-8")
    checks.append(("返工清单含引文闸错误原文", "未在块内出现" in txt, ""))
    checks.append(("返工清单含数字闸错误原文", "未出现在所引原文中" in txt, ""))
    checks.append(("返工清单禁止「换一句凑」", "换一句话凑" in txt, ""))
    checks.append(("返工次数已记账", load_state(d)["attempts"].get("batch-01") == 1, ""))

    print("\n── 4/10 返工次数用尽 → 必须停下交人（不许无限重试）")
    build_repair(doc, ws, "batch-01")
    st = load_state(d)["attempts"].get("batch-01")
    checks.append((f"第二次返工后标 blocked（{MAX_ATTEMPTS} 轮上限）",
                   state_of("batch-01") == "blocked", f"实际 {state_of('batch-01')}，attempts={st}"))
    checks.append(("blocked 时下一件事是 human_review",
                   next_action(doc, ws)["action"] == "human_review",
                   f"实际 {next_action(doc, ws)['action']}"))

    print("\n── 5/10 交付修复后的提取（诚实降级为 mention）→ 应自动恢复")
    fx = json.loads((d / "extract" / "batch-01.json").read_text(encoding="utf-8"))
    keep, drop = [], []
    for u in fx["units"]:
        (keep if "测试" not in (u.get("title") or "") else drop).append(u)
    fx["units"] = keep
    fx["mentions"] = list(fx.get("mentions") or []) + [
        {"surface": u["title"], "block": "",
         "reason": "引文无法在原文中落实，按返工规则降级为 mention，不建卡"} for u in drop]
    (d / "extract" / "batch-01.json").write_text(
        json.dumps(fx, ensure_ascii=False, indent=2), encoding="utf-8")
    checks.append(("换了提取文件后状态自动回到可处理", state_of("batch-01") == "extracted",
                   f"实际 {state_of('batch-01')}"))
    cmd_run(ns)
    cs = compose_state(d).get("batch-01", {})
    checks.append(("返工后过闸：0 拒 0 冲突", cs.get("rejects") == 0 and cs.get("conflicts") == 0,
                   f"拒 {cs.get('rejects')} 冲突 {cs.get('conflicts')}"))
    checks.append(("该批转 composed", state_of("batch-01") == "composed",
                   f"实际 {state_of('batch-01')}"))
    nxt = next_action(doc, ws)
    checks.append(("机器自动推进到下一批", nxt.get("batch") == "batch-02",
                   f"实际 {nxt.get('batch')}"))

    print("\n── 5b/10 空批次：0 单元必须标 empty，不许混成「全部过闸」")
    (d / "extract" / "batch-02.json").write_text(json.dumps(
        {"doc_id": doc, "batch": "batch-02", "units": [], "mentions": []},
        ensure_ascii=False, indent=2), encoding="utf-8")
    # 只跑 compose，不走 cmd_run：cmd_run 会顺势把「端点回填」也做掉，
    # 让后面 7/10 的断言失去对象（这不是被测行为）。
    do_stage(doc, ws, "compose", "batch-02")
    cs2 = compose_state(d).get("batch-02", {})
    checks.append(("0 单元批次标 empty 而非 composed", state_of("batch-02") == "empty",
                   f"实际 {state_of('batch-02')}，units={cs2.get('units')}"))
    nxt2 = next_action(doc, ws)
    checks.append(("empty 批次不再排 compose / repair",
                   not (nxt2.get("stage") == "compose" or nxt2.get("action") == "repair"),
                   f"实际 {nxt2.get('action')}/{nxt2.get('stage')}"))

    mrows = []
    if (ws / "mentions.csv").exists():
        with (ws / "mentions.csv").open("r", encoding="utf-8-sig", newline="") as fh:
            mrows = list(csv.DictReader(fh))
    checks.append(("mentions 台账去重（重跑不翻倍）", len(mrows) == 4, f"实际 {len(mrows)} 行"))
    root_mp = ROOT / "mentions.csv"
    polluted = root_mp.exists() and "示例折叠凳" in root_mp.read_text(encoding="utf-8-sig")
    checks.append(("沙箱不写正式台账", not polluted, "根 mentions.csv 被写入" if polluted else ""))

    print("\n── 6/10 人改过的卡不被机器覆盖")
    card = next(CARDS.rglob("work-chair-no14-example.md"), None)
    if card:
        orig = card.read_text(encoding="utf-8")
        card.write_text(orig + "\n<!-- 人工批注 -->\n", encoding="utf-8")
        do_stage(doc, ws, "compose", "batch-01")
        kept = "人工批注" in card.read_text(encoding="utf-8")
        checks.append(("人改过的卡不被覆盖", kept, "已被覆盖" if not kept else ""))
        checks.append(("冲突单列为 HOLD，不混进返工队列",
                       compose_state(d)["batch-01"].get("conflicts", 0) == 1,
                       f"conflicts={compose_state(d)['batch-01'].get('conflicts')}"))
        card.write_text(orig, encoding="utf-8")

    print("\n── 7/10 端点回填")
    before = sum(1 for p_ in CARDS.rglob("*.md") if DANGLING in p_.read_text(encoding="utf-8"))
    rd_before = resolvable_dangling()
    checks.append(("可回填端点数可被状态机算出", rd_before == 2, f"实际 {rd_before}"))
    cmd_resolve(argparse.Namespace(doc=doc, sources=str(ws), cards=str(CARDS)))
    after = sum(1 for p_ in CARDS.rglob("*.md") if DANGLING in p_.read_text(encoding="utf-8"))
    checks.append(("端点回填减少悬空", after < before, f"{before} → {after}"))
    checks.append(("回填后不再误判为可回填", resolvable_dangling() == 0, f"实际 {resolvable_dangling()}"))

    print("\n── 8/10 一致性核验")
    cmd_verify(argparse.Namespace(doc=doc, sources=str(ws), cards=str(CARDS)))
    rep = REPORTS / f"verify-{doc}.md"
    checks.append(("核验报告已生成且引文无失效",
                   rep.exists() and "| 引文失效 | 0 |" in rep.read_text(encoding="utf-8"), ""))
    # 不带 --doc 曾经按空串查一遍：0 张卡、报告写成 verify-.md，看起来像「全过」
    cmd_verify(argparse.Namespace(doc="", sources=str(ws), cards=str(CARDS)))
    checks.append(("不给 --doc 时逐文档跑，不产出 verify-.md",
                   not (REPORTS / "verify-.md").exists()
                   and f"# 一致性核验 · {doc}" in rep.read_text(encoding="utf-8"), ""))
    # 回填 manifest 的 citation 之后忘了 compose，卡上会留着旧书目；引文再准也回访不到原书
    probe_c = next((p_ for p_ in CARDS.rglob("*.md") if "citation:" in p_.read_text(encoding="utf-8")), None)
    if probe_c:
        old_c = probe_c.read_text(encoding="utf-8")
        probe_c.write_text(old_c.replace('citation: "', 'citation: "（旧书目）', 1), encoding="utf-8")
        rc_bad = cmd_verify(argparse.Namespace(doc=doc, sources=str(ws), cards=str(CARDS)))
        checks.append(("卡内书目与 manifest 脱节会被报出",
                       "| 书目与 manifest 不一致 | 1 |" in rep.read_text(encoding="utf-8"), ""))
        checks.append(("查出问题时退出码不为 0", rc_bad != 0, f"rc={rc_bad}"))
        probe_c.write_text(old_c, encoding="utf-8")
        rc_ok = cmd_verify(argparse.Namespace(doc=doc, sources=str(ws), cards=str(CARDS)))
        checks.append(("书目补齐后该计数归零",
                       "| 书目与 manifest 不一致 | 0 |" in rep.read_text(encoding="utf-8"), ""))
        checks.append(("干净时退出码为 0", rc_ok == 0, f"rc={rc_ok}"))

    # 从命令行起手时全局卡区还是正式位置：verify 必须自己按 --sources 定卡区与报告区。
    # 漏这一步的后果不是报错，而是拿正式 cards/ 查沙箱文档，得到「卡 0、五项全 0」——
    # 一份完全合格的报告，只是里面什么都没查。
    saved = (CARDS, REPORTS)
    CARDS, REPORTS = ROOT / "cards", ROOT / "reports"
    cmd_verify(argparse.Namespace(doc=doc, sources=str(ws), cards=""))
    zrep = ws / "reports" / f"verify-{doc}.md"
    checks.append(("verify 自己按 --sources 定卡区，不拿正式卡区查沙箱",
                   zrep.exists() and "| 卡数 | 0 |" not in zrep.read_text(encoding="utf-8"), ""))
    checks.append(("沙箱 verify 的报告不写进正式 reports/",
                   not (ROOT / "reports" / f"verify-{doc}.md").exists(), ""))
    CARDS, REPORTS = saved
    set_cards(argparse.Namespace(doc=doc, sources=str(ws), cards=str(CARDS)), ws)
    # 卡区路径给错时应当报错退出，而不是留下 0 张卡的报告
    # 注意：报错前 set_cards 已经把全局改成错路径了，恢复要用事先存下的好路径
    good_cards = ws / "cards"
    bad_ns = argparse.Namespace(doc=doc, sources=str(ws), cards=str(ws / "nope"))
    try:
        cmd_verify(bad_ns)
        bad_exit = False
    except SystemExit:
        bad_exit = True
    set_cards(argparse.Namespace(doc=doc, sources=str(ws), cards=str(good_cards)), ws)
    checks.append(("卡区路径不存在时报错退出（不产出全 0 报告）", bad_exit, ""))
    # 0 张卡 ≠ 查过且干净：报告里写了「本报告无效」，退出码也不能是 0
    nod = ws / "probe-zero-cards"
    nod.mkdir(parents=True, exist_ok=True)
    shutil.copy(d / "blocks.jsonl", nod / "blocks.jsonl")
    rc_zero = cmd_verify(argparse.Namespace(doc="probe-zero-cards", sources=str(ws),
                                            cards=str(good_cards)))
    checks.append(("0 张卡时退出码为 2（没查成不等于查过）", rc_zero == 2, f"rc={rc_zero}"))

    print("\n── 9/10 边界审查接入（报告过期即视为没查）")
    do_stage(doc, ws, "boundary")
    brep = REPORTS / f"boundary-{doc}.md"
    bside = REPORTS / f"boundary-{doc}.json"
    checks.append(("边界审查报告与计数旁车都生成", brep.exists() and bside.exists(), ""))
    checks.append(("旁车计数可被状态机读取",
                   boundary_errors(doc) == json.loads(bside.read_text(encoding="utf-8"))["errors"], ""))
    checks.append(("刚生成的报告算新鲜", fresh(brep), ""))
    probe = next(CARDS.rglob("*.md"), None)
    if probe:
        old = probe.read_text(encoding="utf-8")
        probe.write_text(old + "\n<!-- 改动 -->\n", encoding="utf-8")
        checks.append(("改了卡之后报告立即过期", not fresh(brep), ""))
        probe.write_text(old, encoding="utf-8")

    print("\n── 10/10 跨文档查重（只报不改）")
    # 合成语料：四组该报的 + 一组不该报的 + 一份该被跳过的草稿，全部写在沙箱里
    dc = ws / "dup-cards"

    def mkcard(rel, cid, typ, title, doc_ids, aliases=None):
        q = dc / rel
        q.parent.mkdir(parents=True, exist_ok=True)
        L = ["---", f"id: {cid}", f"type: {typ}", f"title: {title}"]
        if aliases:
            L.append("aliases:")
            L += [f"  - {a}" for a in aliases]
        L.append("sources:")
        L += [f"  - doc_id: {x}" for x in doc_ids]
        L += ["---", "", f"## 核心内容", "",
              "| 字段 | 值 | 状态 | 证据 |", "|---|---|---|---|", ""]
        q.write_text("\n".join(L), encoding="utf-8")
        return q

    mkcard("term/term-ex1.md", "term-ex1", "term", "示例折凳", ["selftest-doc-a"])
    # 括注里是外文名，归一后应与上一条同键（跨文档 · 同类型）
    mkcard("term/term-ex2.md", "term-ex2", "term", "示例折凳（Ex Stool）", ["selftest-doc-b"])
    mkcard("work/work-ex3.md", "work-ex3", "work", "示例印记", ["selftest-doc-a"])
    mkcard("term/term-ex4.md", "term-ex4", "term", "示例印记", ["selftest-doc-b"])
    mkcard("term/term-ex5.md", "term-ex5", "term", "示例陶片", ["selftest-doc-a"])
    mkcard("term/term-ex6.md", "term-ex6", "term", "示例陶片", ["selftest-doc-a"])
    # 靠 aliases 命中：正名不同，别名相同
    mkcard("procedure/proc-ex7.md", "proc-ex7", "procedure", "示例鼓风装置",
           ["selftest-doc-a"], aliases=["示例鼓风器"])
    mkcard("term/term-ex8.md", "term-ex8", "term", "示例鼓风器", ["selftest-doc-b"])
    # 不该报的对照：两张互不相干的卡
    mkcard("term/term-ex9.md", "term-ex9", "term", "示例织机", ["selftest-doc-a"])
    mkcard("term/term-ex10.md", "term-ex10", "term", "示例陶窑", ["selftest-doc-a"])
    # 以 _ 开头的草稿必须被跳过，否则「示例折凳」那组会变成三条
    mkcard("_template.md", "_template", "term", "示例折凳", ["selftest-doc-z"])

    before = {p: p.read_bytes() for p in sorted(dc.rglob("*.md"))}
    dup_rep = ws / "reports" / "dup-cards.md"
    cmd_dup(dc, dup_rep)
    dtxt = dup_rep.read_text(encoding="utf-8")

    def section(title):
        """截出某个二级标题下的正文，便于逐段断言。"""
        i = dtxt.find(f"## {title}")
        if i < 0:
            return ""
        j = dtxt.find("\n## ", i + 3)
        return dtxt[i:j if j > 0 else len(dtxt)]

    checks.append(("查重报告已生成", dup_rep.exists(), ""))
    checks.append(("可疑组总数为 4（3 组该报 + 1 组同文档）",
                   "| 可疑组 | 4 |" in dtxt, ""))
    same = section("跨文档 · 同类型（同一概念建了两张卡）")
    diff = section("跨文档 · 类型不同（同名跨类）")
    in_doc = section("同文档 · 同类型")
    checks.append(("跨文档同类型 1 组，且括注被归一后归到同一条",
                   "| 其中跨文档且同类型（优先处理） | 1 |" in dtxt
                   and "term-ex1" in same and "term-ex2" in same, ""))
    checks.append(("_ 开头的草稿不进分组（该组仍为两条）",
                   same.count("| `term-ex") == 2, f"实际 {same.count('| `term-ex')} 条"))
    checks.append(("跨文档异类型 2 组（同名跨类不合并）",
                   "| 其中跨文档但类型不同（同名跨类，不要合并） | 2 |" in dtxt
                   and "work-ex3" in diff and "term-ex4" in diff, ""))
    checks.append(("别名命中也能报出（正名不同、别名相同）",
                   "proc-ex7" in diff and "term-ex8" in diff, ""))
    checks.append(("同文档同类型单独成档",
                   "term-ex5" in in_doc and "term-ex6" in in_doc, ""))
    checks.append(("互不相干的两张卡不误报",
                   "示例织机" not in dtxt and "示例陶窑" not in dtxt, ""))
    checks.append(("同类型建议是「并卡」而非用 associated_with 缝",
                   "保留来源最早的一张" in same and "associated_with" in same, ""))
    checks.append(("同名跨类建议反过来，明确不要合并",
                   "不是重复" in diff and "associated_with" in diff, ""))
    after = {p: p.read_bytes() for p in sorted(dc.rglob("*.md"))}
    checks.append(("查重一张卡都没改（只报不改）", before == after,
                   "卡片内容被改动" if before != after else ""))
    checks.append(("归一函数剥括注与标点",
                   dup_key("印章（苏美尔）") == "印章"
                   and dup_key("图 2.03 苏美尔圆柱印章") == "图203苏美尔圆柱印章"
                   and dup_key("文明（civilization）") == "文明", ""))

    print("")
    print("── 判定 ───────────────────────────────────")
    ok = True
    for name, passed, extra in checks:
        print(f"   {'PASS' if passed else 'FAIL'}  {name} {extra}")
        ok = ok and passed
    print("")
    print(f"FLOW SELFTEST {'PASS' if ok else 'FAIL'}  ({len(checks)} 项)")
    return 0 if ok else 1



# ── 跨文档查重（只报不改） ──────────────────────────────────
def dup_key(s: str) -> str:
    """归一成一个可比的键：去掉括注（通常是外文名或别名）、标点与空白。"""
    s = unicodedata.normalize("NFKC", s or "")
    s = re.sub(r"[（(][^）)]*[）)]", "", s)
    s = re.sub(r"[\s·・、，。．.\-—_/／:：;；\"'“”‘’]+", "", s)
    return s.lower()


def cmd_dup(cards_dir: Path, out_md: Path) -> int:
    """同一概念在不同章节各建一张卡，是这套流程最容易出、也最不报警的错。

    两张卡各自过闸、各自有引文、各自读起来都对，只是各说一半；
    闸门与边界审查都不管它，因为它不是「错卡」，是「重复」。
    本命令只列可疑组与建议归属，一张卡都不改——合并不合并不是脚本能定的。
    """
    by_key = {}
    for p in sorted(cards_dir.rglob("*.md")):
        if p.name.startswith("_"):
            continue
        try:
            fm, _ = adapt.parse_card(p)
        except Exception:
            continue
        if not fm.get("id"):
            continue
        docs = sorted({s.get("doc_id") for s in (fm.get("sources") or [])
                       if isinstance(s, dict) and s.get("doc_id")})
        keys = {dup_key(fm.get("title") or "")}
        keys |= {dup_key(a) for a in (fm.get("aliases") or [])}
        for k in keys:
            if len(k) < 2:
                continue
            by_key.setdefault(k, []).append({
                "id": fm["id"], "type": fm.get("type"), "title": fm.get("title"),
                "docs": docs, "path": str(p.relative_to(cards_dir))})

    groups = []
    for k, items in by_key.items():
        uniq = {i["id"]: i for i in items}
        if len(uniq) < 2:
            continue
        items = sorted(uniq.values(), key=lambda x: ((x["docs"] or ["zzz"])[0], x["id"]))
        cross = len({tuple(i["docs"]) for i in items}) > 1
        same_type = len({i["type"] for i in items}) == 1
        groups.append({"key": k, "items": items, "cross_doc": cross, "same_type": same_type})

    groups.sort(key=lambda g: (not g["cross_doc"], not g["same_type"], -len(g["items"]), g["key"]))
    cross_same = [g for g in groups if g["cross_doc"] and g["same_type"]]
    cross_diff = [g for g in groups if g["cross_doc"] and not g["same_type"]]

    L = ["# 跨文档查重（只报不改）", "",
         f"> 生成于 {dt.datetime.now():%Y-%m-%d %H:%M} ｜ `tools/flow.py dup`",
         "> 本报告只给候选组与建议归属。合并会改动已过闸的卡片，必须人工决定。", "",
         "| 指标 | 值 |", "|---|---:|",
         f"| 卡片 | {sum(1 for _ in cards_dir.rglob('*.md'))} |",
         f"| 可疑组 | {len(groups)} |",
         f"| 其中跨文档且同类型（优先处理） | {len(cross_same)} |",
         f"| 其中跨文档但类型不同（同名跨类，不要合并） | {len(cross_diff)} |", ""]

    def block(title, gs, advice):
        L.append(f"## {title}")
        L.append("")
        if not gs:
            L.append("无记录。")
            L.append("")
            return
        for g in gs:
            L.append(f"### `{g['key']}`")
            L.append("")
            L.append("| 卡 | 类型 | 来源文档 |")
            L.append("|---|---|---|")
            for i in g["items"]:
                L.append(f"| `{i['id']}`（{i['title']}） | {i['type']} | {'、'.join(i['docs']) or '—'} |")
            L.append("")
            L.append(f"建议：{advice}")
            L.append("")

    block("跨文档 · 同类型（同一概念建了两张卡）", cross_same,
          "保留来源最早的一张作为正卡，把另一张的字段与证据并进它的 `sources` 与对应字段；"
          "并卡后删掉重复卡，不要用 `associated_with` 把两张卡缝起来——那只会让以后更难合并。")
    block("跨文档 · 类型不同（同名跨类）", cross_diff,
          "这不是重复，是两类对象同名。按 `boundary-rules.yaml` 的同名消歧规则保留两张，"
          "各自在描述里写清「本卡只处理哪一面」，并用 `associated_with` 连接。")
    block("同文档 · 同类型", [g for g in groups if not g["cross_doc"]],
          "同一章内建了两张同名卡，通常是分批提取时前后批没通气。合并成一张。")

    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text("\n".join(L), encoding="utf-8")
    print(f"[dup] 可疑组 {len(groups)}（跨文档同类型 {len(cross_same)}，跨文档异类型 {len(cross_diff)}）"
          f"  -> {out_md}")
    for g in cross_same:
        print("   同概念两卡: " + " / ".join(f"{i['id']}[{','.join(i['docs']) or '-'}]" for i in g["items"]))
    return 0


# ── CLI ─────────────────────────────────────────────────────
def main() -> int:
    ap = argparse.ArgumentParser(description="工作流状态机")
    sub = ap.add_subparsers(dest="cmd", required=True)

    for name, helptext in [("status", "批次状态"), ("next", "下一件事"),
                           ("run", "自动跑机械工序"), ("resolve", "端点回填"),
                           ("verify", "一致性核验")]:
        p = sub.add_parser(name, help=helptext)
        p.add_argument("--doc", default="")
        p.add_argument("--sources", default="")
        p.add_argument("--cards", default="")
        if name in ("status",):
            p.add_argument("--out", default="")
        if name == "run":
            p.add_argument("--dry-run", action="store_true")

    p = sub.add_parser("repair", help="生成返工提示词")
    p.add_argument("--doc", required=True)
    p.add_argument("--batch", default="")
    p.add_argument("--sources", default="")
    p.add_argument("--cards", default="")

    p_dp = sub.add_parser("dup", help="跨文档查重（只报不改）")
    p_dp.add_argument("--cards", default="")
    p_dp.add_argument("--out", default="")

    sub.add_parser("doc", help="生成工作流文档")
    p_st = sub.add_parser("selftest", help="驱动整个循环（合成语料）")
    p_st.add_argument("--sources", default="")

    args = ap.parse_args()
    if args.cmd == "status":
        return cmd_status(args)
    if args.cmd == "next":
        sroot = pipeline.sources_root(args)
        docs = [args.doc] if args.doc else all_docs(sroot)
        if not docs:
            sys.exit("没有找到任何文档目录")
        print(json.dumps(next_action(docs[0], sroot), ensure_ascii=False, indent=2))
        return 0
    if args.cmd == "run":
        return cmd_run(args)
    if args.cmd == "repair":
        set_cards(args, pipeline.sources_root(args))
        return cmd_repair(args)
    if args.cmd == "resolve":
        return cmd_resolve(args)
    if args.cmd == "verify":
        return cmd_verify(args)
    if args.cmd == "dup":
        cd = Path(args.cards) if getattr(args, "cards", "") else CARDS
        if getattr(args, "out", ""):
            out = Path(args.out)
        elif cd.resolve() != (ROOT / "cards").resolve():
            # 查的是沙箱卡区，报告就不该进正式 reports/（同 verify 的落点规则）
            out = cd.parent / "reports" / "dup-cards.md"
        else:
            out = REPORTS / "dup-cards.md"
        return cmd_dup(cd, out)
    if args.cmd == "doc":
        return cmd_doc()
    if args.cmd == "selftest":
        return cmd_selftest(args)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

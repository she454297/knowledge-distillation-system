# -*- coding: utf-8 -*-
"""补齐 sources/<doc>/generated.jsonl 的缺失账本记录。

来源：
1) _fix/<doc>/generated.jsonl —— 用 _fixrun.py 单独补落卡片时账本写到了临时来源目录；
2) 无账本且由 qc 修复直接写入的 4 张卡 —— 按卡片 frontmatter 与 extract 批次合成记录。

只补缺失记录，不覆盖、不改写已有行。
"""
import json, sys
from pathlib import Path

sys.path.insert(0, 'tools')
import pipeline as P

ROOT = Path('.')
SRC = ROOT / 'sources'

# ── 1 合并 _fix 账本 ──
merged = 0
for p in sorted((ROOT / '_fix').glob('*/generated.jsonl')):
    doc = p.parent.name
    dst = SRC / doc / 'generated.jsonl'
    if not dst.exists():
        print('目标账本不存在，跳过', doc)
        continue
    ledger = {r['card']: r for r in P.read_jsonl(dst) if r.get('card')}
    add = 0
    for r in P.read_jsonl(p):
        key = r.get('card')
        if not key or key in ledger:
            continue
        ledger[key] = r
        add += 1
    P.write_jsonl(dst, [ledger[k] for k in sorted(ledger)])
    merged += add
    print(f'{doc}: 合并 {add} 条')
print('合并合计', merged)

# ── 2 为仍无账本的卡片合成记录 ──
ledgers = {}
for p in SRC.glob('*/generated.jsonl'):
    ledgers[p.parent.name] = {r['card']: r for r in P.read_jsonl(p) if r.get('card')}

# batch 反查
batch_of = {}
for fp in SRC.rglob('extract/*.json'):
    try:
        data = json.loads(fp.read_text(encoding='utf-8'))
    except Exception:
        continue
    for u in data.get('units') or []:
        if u.get('id'):
            batch_of[u['id']] = fp.stem

added = 0
for p in sorted((ROOT / 'cards').rglob('*.md')):
    key = P.rel_key(p)
    doc_of = None
    for doc, ledger in ledgers.items():
        if key in ledger:
            doc_of = doc
            break
    if doc_of:
        continue
    fm, _ = P.adapt.parse_card(p)
    cid = (fm.get('id') or '').strip()
    doc = ((fm.get('sources') or [{}])[0] or {}).get('doc_id')
    if not cid or not doc:
        print('无法补：缺 id/doc_id', p)
        continue
    text = p.read_text(encoding='utf-8')
    rec = {
        'card': key,
        'id': cid,
        'type': fm.get('type') or '',
        'batch': batch_of.get(cid, ''),
        'sha1': P.sha1(text),
        'at': '2026-12-07',
        'doc_id': doc,
    }
    ledgers.setdefault(doc, {})[key] = rec
    P.write_jsonl(SRC / doc / 'generated.jsonl', [ledgers[doc][k] for k in sorted(ledgers[doc])])
    added += 1
    print(f'合成 {cid} -> {doc} / {rec["batch"]}')
print('合成合计', added)

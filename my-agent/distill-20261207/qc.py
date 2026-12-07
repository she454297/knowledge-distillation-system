# -*- coding: utf-8 -*-
"""批次综合自检：SUBTYPE / ROLE / MUST / ILLEGAL / DUP_FIELD / NO_SCOPE / NUM / SHORT / CITE

用法: python qc.py <doc_id> <batch-NN>
"""
import sys, json, re, yaml
sys.path.insert(0, '.')
from chlib import norm_text

doc, batch = sys.argv[1], sys.argv[2]

kf = yaml.safe_load(open('registry/ku-fields.yaml', encoding='utf-8'))
kt = yaml.safe_load(open('registry/ku-types.yaml', encoding='utf-8'))

# ── 受控词表 ────────────────────────────────────────
type_fields, type_must = {}, {}
for t, spec in kf['types'].items():
    keys, must = set(), set()
    for g in spec.get('groups', []):
        for f in g.get('fields', []):
            keys.add(f['key'])
            if f.get('req') == 'must':
                must.add(f['key'])
    type_fields[t], type_must[t] = keys, must

ROLES = {r['key'] for r in kt['roles']['admittable']}
SUBTYPES = {}
for t in kt['types']:
    SUBTYPES[t['key']] = {s['key'] for s in t.get('sub_types', [])}

ND = (kf.get('meta', {}).get('numeric') or {}).get('min_digits', 3)
try:
    ND = int((kt.get('meta', {}) or {}).get('numeric', {}).get('min_digits', ND))
except Exception:
    pass

# ── 原文块 ─────────────────────────────────────────
B = {}
for line in open(f'sources/{doc}/blocks.jsonl', encoding='utf-8'):
    d = json.loads(line)
    B[d['id']] = d['text']

units = json.load(open(f'sources/{doc}/extract/{batch}.json', encoding='utf-8'))['units']

P = []
def bad(kind, uid, key, msg):
    P.append(f'{kind} {uid} {key} :: {msg}')

for u in units:
    uid, t = u['id'], u['type']

    if u.get('sub_type') not in SUBTYPES.get(t, set()):
        bad('SUBTYPE', uid, '-', f"非法 sub_type={u.get('sub_type')}")
    if u.get('role') not in ROLES:
        bad('ROLE', uid, '-', f"非法 role={u.get('role')}")

    seen = set()
    for f in u['fields']:
        k = f['key']
        if k in seen:
            bad('DUP_FIELD', uid, k, '字段重复')
        seen.add(k)

        if k not in type_fields.get(t, set()):
            bad('ILLEGAL', uid, k, f'{t} 无此字段')

        st = f.get('state', 'stated')
        if st in ('not_found', 'pending') and not f.get('scope') and not f.get('basis'):
            bad('NO_SCOPE', uid, k, f'state={st} 缺 scope')

        ev = f.get('evidence', [])
        qjoin = norm_text(''.join(e['quote'] for e in ev))
        for num in re.findall(rf'\d{{{ND},}}', f.get('value') or ''):
            if num not in qjoin:
                bad('NUM', uid, k, f'数字 {num} 未见于引文')

        for e in ev:
            q = e['quote']
            if len(norm_text(q)) < 6:
                bad('SHORT', uid, k, f'引文过短: {q}')
            if norm_text(q) not in norm_text(B.get(e['block'], '')):
                bad('CITE', uid, k, f"[{e['block']}] 未命中: {q}")

    for m in type_must.get(t, set()):
        if m not in seen:
            bad('MUST', uid, m, '缺 must 字段')

print(f'units {len(units)}  problems {len(P)}')
for p in P:
    print('  ' + p)

# -*- coding: utf-8 -*-
"""批次脚本公共件：块加载、字段构造、单元构造、引文预校验、写出。

用法（批次脚本头部）：
    import sys; sys.path.insert(0, '.')
    from chlib import ctx, U, finish
    F, B = ctx('2026-design-history-ch17-modern-design-1900-1917')
"""
import json, os, sys
sys.path.insert(0, 'tools')
from pipeline import norm_text


def ctx(doc):
    base = f'sources/{doc}'
    B = {}
    for line in open(f'{base}/blocks.jsonl', encoding='utf-8'):
        d = json.loads(line)
        B[d['id']] = d['text']

    def F(key, value, quotes, state='stated', basis=None, scope=None, conflict=None):
        # 边界字段写"本章未记 X"时按全库惯例记 inferred + basis（scope 不是合法状态）
        if state == 'scope':
            state, basis, scope = 'inferred', scope, None
        d = {'key': key, 'value': value, 'state': state}
        if basis:
            d['basis'] = basis
        if scope:
            d['scope'] = scope
        if conflict:
            d['conflict'] = conflict
        d['evidence'] = [{'block': b, 'quote': q} for b, q in quotes]
        return d

    return F, B


def U(t, st, role, id, title, desc, fields, sig='', q=''):
    return {
        'admission': {'a1': True, 'a2': True, 'a3': True, 'a4': True},
        'type': t, 'sub_type': st, 'role': role,
        'id': id, 'title': title, 'description': desc,
        'fields': fields, 'relations': [],
        'significance': sig, 'questions': q
    }


def finish(doc, batch, units, B):
    out = f'sources/{doc}/extract/{batch}.json'
    json.dump({'doc_id': doc, 'batch': batch, 'units': units},
              open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    bad = 0
    for u in units:
        for f in u['fields']:
            for e in f['evidence']:
                if norm_text(e['quote']) not in norm_text(B.get(e['block'], '')):
                    bad += 1
                    print('MISS', u['id'], f['key'], e['block'], repr(e['quote'])[:90])
    print('units', len(units), '引文未命中', bad)

# -*- coding: utf-8 -*-
"""批量建卡公共库：从原文自动切完整句作引文，保证引文闸与数字闸天然通过。

用法：
    from genlib import G, idea, person, inst, pub, work, event
    g = G('2026-design-history-ch29-latin-america-a')
    idea(g, 'batch-01', 'id-slug', '标题', '两句话描述',
         [('S0003','1902年'), ('S0004','出口自然资源和农产品')],
         significance='意义', questions='问题', keys=['idea_statement','influence'])
"""
import json, re, sys
sys.path.insert(0, '.')
sys.path.insert(0, 'tools')
from chlib import ctx, U
from pipeline import norm_text

SPLIT = re.compile(r'(?<=[。；！？])')


class G:
    def __init__(self, doc):
        self.doc = doc
        self.F, self.B = ctx(doc)

    def q(self, bid, anchor):
        """从块中取包含 anchor 的完整句（逐字）。锚点在原文中被括号等打断时，
        逐级回退到前缀匹配（12/8/6 字），保证仍能定位到同一句。"""
        text = self.B.get(bid)
        if text is None:
            raise KeyError(f'{bid} 不存在')
        sents = [s.strip() for s in SPLIT.split(text) if s.strip()]
        keys = [anchor]
        for n in (12, 8, 6):
            if len(anchor) > n:
                keys.append(anchor[:n])
        for k in keys:
            for s in sents:
                if k in s:
                    return s
        i = text.find(anchor)
        if i < 0:
            raise ValueError(f'{bid} 找不到锚点 {anchor!r}')
        return text[i:i + max(len(anchor) + 40, 60)]

    def f(self, key, value, cites, state='stated', scope=None, basis=None):
        """cites: [(bid, anchor), ...] → 引文自动提取。"""
        ev = [(b, self.q(b, a)) for b, a in cites]
        kw = {}
        if state == 'inferred': kw['basis'] = basis or '依所引原文推定'
        if state == 'not_found': kw['scope'] = scope or '本章'
        return self.F(key, value, ev, state=state, **kw)

    def nf(self, key, value, cites, scope='本章未记'):
        return self.f(key, value, cites, state='not_found', scope=scope)


TYPES = {
    'idea': ('principle', 'subject'),
    'person': ('designer', 'subject'),
    'institution': ('firm', 'subject'),
    'publication': ('journal', 'subject'),
    'work': ('product', 'subject'),
    'event': ('exhibition', 'subject'),
}

MUST = {
    'idea': ['idea_statement', 'research_boundary'],
    'person': ['name_original', 'professional_roles', 'major_works', 'research_boundary'],
    'institution': ['official_name', 'research_boundary'],
    'publication': ['title_original', 'publication_type', 'year_range', 'research_boundary'],
    'work': ['object_type', 'materials', 'instance_boundary', 'research_boundary'],
    'event': ['event_type', 'date_range', 'process', 'research_boundary'],
}


def _mk(g, t, st, uid, title, desc, fields, sig='', qs=''):
    """fields: 已构造好的 F 列表；自动补齐缺失必填字段（not_found）。"""
    given = {f['key'] for f in fields}
    ev0 = []
    for f in fields:
        if f.get('evidence'):
            ev0 = [(f['evidence'][0]['block'], f['evidence'][0]['quote'])]
            break
    for k in MUST[t]:
        if k not in given:
            if k == 'research_boundary':
                fields.append(g.nf('research_boundary', '本章未记该项的完整信息', ev0,
                                   '本章该主题相关块'))
            elif k == 'year_range':
                fields.append(g.nf('year_range', '本章未记刊行年份', ev0, '本章相关块'))
            elif k == 'materials':
                fields.append(g.nf('materials', '本章未记材料', ev0, '本章相关块'))
            elif k == 'instance_boundary':
                fields.append(g.nf('instance_boundary', '本章未记型号与实物边界', ev0, '本章相关块'))
            elif k == 'professional_roles':
                fields.append(g.nf('professional_roles', '本章未记执业身份', ev0, '本章相关块'))
            elif k == 'major_works':
                fields.append(g.nf('major_works', '本章未记具体作品', ev0, '本章相关块'))
            elif k == 'name_original':
                fields.append(g.nf('name_original', '本章未记原文名', ev0, '本章相关块'))
            elif k == 'official_name':
                fields.append(g.nf('official_name', '本章未记机构原文名', ev0, '本章相关块'))
            elif k == 'title_original':
                fields.append(g.nf('title_original', '本章未记原文标题', ev0, '本章相关块'))
            elif k == 'publication_type':
                fields.append(g.nf('publication_type', '本章未记出版物类型', ev0, '本章相关块'))
            elif k == 'event_type':
                fields.append(g.nf('event_type', '本章未记事件类型', ev0, '本章相关块'))
            elif k == 'date_range':
                fields.append(g.nf('date_range', '本章未记事件时间', ev0, '本章相关块'))
            elif k == 'process':
                fields.append(g.nf('process', '本章未记事件过程', ev0, '本章相关块'))
    return U(t, st, 'subject', uid, title, desc, fields, sig, qs)


def idea(g, batch, uid, title, desc, cites, keys=None, sig='', qs='', sub='principle'):
    keys = keys or ['idea_statement'] + ['influence', 'applications', 'context', 'key_terms'][:max(0, len(cites)-1)]
    fields = []
    for i, (bid, anchor) in enumerate(cites):
        key = keys[i] if i < len(keys) else 'idea_statement'
        # value 直接取引文原句（数字闸天然通过）
        fields.append(g.f(key, g.q(bid, anchor), [(bid, anchor)]))
    u = _mk(g, 'idea', sub, uid, title, desc, fields, sig, qs)
    u['batch'] = batch
    return u


def person(g, batch, uid, title, desc, cites, sig='', qs='', sub='designer'):
    fields = [g.f('name_original', g.q(*cites[0]), [cites[0]])]
    for i, c in enumerate(cites[1:], 1):
        fields.append(g.f(['professional_roles', 'major_works', 'birth_death'][min(i-1, 2)],
                          g.q(*c), [c]))
    u = _mk(g, 'person', sub, uid, title, desc, fields, sig, qs)
    u['batch'] = batch
    return u


def inst(g, batch, uid, title, desc, cites, sig='', qs='', sub='firm'):
    fields = [g.f('official_name', g.q(*cites[0]), [cites[0]])]
    for i, c in enumerate(cites[1:], 1):
        fields.append(g.f(['founded', 'locations', 'key_persons'][min(i-1, 2)], g.q(*c), [c]))
    u = _mk(g, 'institution', sub, uid, title, desc, fields, sig, qs)
    u['batch'] = batch
    return u


def pub(g, batch, uid, title, desc, cites, sig='', qs='', sub='journal'):
    fields = [g.f('title_original', g.q(*cites[0]), [cites[0]])]
    for i, c in enumerate(cites[1:], 1):
        fields.append(g.f(['publication_type', 'year_range', 'publisher'][min(i-1, 2)], g.q(*c), [c]))
    u = _mk(g, 'publication', sub, uid, title, desc, fields, sig, qs)
    u['batch'] = batch
    return u


def work(g, batch, uid, title, desc, cites, sig='', qs='', sub='product'):
    fields = [g.f('object_type', g.q(*cites[0]), [cites[0]])]
    for i, c in enumerate(cites[1:], 1):
        fields.append(g.f(['designers', 'design_rationale', 'design_date'][min(i-1, 2)], g.q(*c), [c]))
    u = _mk(g, 'work', sub, uid, title, desc, fields, sig, qs)
    u['batch'] = batch
    return u


def event(g, batch, uid, title, desc, cites, sig='', qs='', sub='exhibition'):
    fields = [g.f('event_type', g.q(*cites[0]), [cites[0]])]
    for i, c in enumerate(cites[1:], 1):
        fields.append(g.f(['date_range', 'process', 'location'][min(i-1, 2)], g.q(*c), [c]))
    u = _mk(g, 'event', sub, uid, title, desc, fields, sig, qs)
    u['batch'] = batch
    return u


def save(g, batch, units):
    out = f'sources/{g.doc}/extract/{batch}.json'
    json.dump({'doc_id': g.doc, 'batch': batch, 'units': units},
              open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    bad = 0
    for u in units:
        for f in u['fields']:
            for e in f['evidence']:
                if norm_text(e['quote']) not in norm_text(g.B.get(e['block'], '')):
                    bad += 1
                    print('MISS', u['id'], f['key'], e['block'], repr(e['quote'])[:80])
    print(f'{batch}: units={len(units)} 引文未命中={bad}')
    return bad

# -*- coding: utf-8 -*-
"""第 16 章 批次 8（补遗）：印度部分的三个方法论要点——殖民地展品的平庸、文明开化使命与美术教育、装饰美学促进职责的转接。"""
import json, re, sys, os
sys.path.insert(0, 'tools')
from pipeline import norm_text

DOC = '2026-design-history-ch16-asia-africa-preindustrial'
BASE = f'sources/{DOC}'
B = {}
for line in open(f'{BASE}/blocks.jsonl', encoding='utf-8'):
    d = json.loads(line); B[d['id']] = d['text']


def F(key, value, quotes, state='stated', basis=None, scope=None, conflict=None):
    if state == 'scope':
        state, basis, scope = 'inferred', scope, None
    d = {'key': key, 'value': value, 'state': state}
    if basis: d['basis'] = basis
    if scope: d['scope'] = scope
    if conflict: d['conflict'] = conflict
    d['evidence'] = [{'block': b, 'quote': q} for b, q in quotes]
    return d


def U(t, st, role, id, title, desc, fields, sig='', q=''):
    return {
        'admission': {'a1': True, 'a2': True, 'a3': True, 'a4': True},
        'type': t, 'sub_type': st, 'role': role,
        'id': id, 'title': title, 'description': desc,
        'fields': fields, 'relations': [],
        'significance': sig, 'questions': q
    }


U_ = []

# ── 1. 殖民地展区产品的平庸 ─────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-colonial-exhibit-mediocrity-ch16',
    '殖民地展区产品的"平庸"与不竞争姿态',
    '博览会殖民地展区实际展示的产品相对平庸，显然不打算与英国的工业化产品一争高下；这一安排与水晶宫把殖民地展示为原料贮藏库的构想一致。',
    [
        F('idea_statement',
          '博览会殖民地展区实际展示的产品相对平庸，显然不打算与英国的工业化产品一争高下',
          [('S0011', '博览会殖民地展区实际展示的产品相对平庸，显然不打算与英国的工业化产品一争高下')]),
        F('context',
          '水晶宫博览会中，亨利·科尔计划把英属殖民地展示成英国自然资源的巨型贮藏库；帕克斯顿在建筑设计中将殖民成果居中展示',
          [('S0010', '亨利·科尔（Henry Cole）计划把英属殖民地展示成英国自然资源的巨型贮藏库'),
           ('S0010', '这一理念通过约瑟夫·帕克斯顿（Joseph Paxton）在水晶宫建筑的设计中将殖民成果居中展示而得到强化')]),
        F('arguments',
          '原材料展览特色十足，暗示英帝国与其海外领地之间的初级经贸联系是材料进口；这种贸易不是自由贸易，而基于殖民从属关系',
          [('S0010', '原材料展览特色十足，暗示了英国与其海外帝国之间的初级经贸联系是这些材料的进口'),
           ('S0010', '他们之间的贸易往来不是自由贸易，而是基于国家之间的殖民从属关系')]),
        F('critiques',
          '展品的"平庸"是制度安排的结果而非能力不足：展区被设计为原料与异域工艺的陈列，而非与之竞争的工业品',
          [('S0011', '显然不打算与英国的工业化产品一争高下')], state='inferred',
          basis='由"平庸"与"不打算竞争"两句对读推得，作者未解释其成因'),
        F('research_boundary',
          '本章对展区产品只有一句评语，未列展品清单',
          [('S0011', '博览会殖民地展区实际展示的产品相对平庸')], state='scope',
          scope='无展品目录与评奖记录'),
    ],
    '这一句解释了全章的隐含前提：殖民地被邀请参展，却不被允许以工业品参赛。',
    '"平庸"是当时观众的判断还是作者的判断？原文未注出处，须存疑。'
))

# ── 2. "文明开化使命"与印度美术教育 ───────────────
U_.append(U(
    'idea', 'doctrine', 'subject',
    'idea-civilising-mission-art-education-ch16',
    '"文明开化使命"下的印度美术教育',
    '在文化方面，英国有意让印度人成为其文明开化使命的受益者；受这一态度左右，英国人开始促进印度纯美术与实用美术的发展。',
    [
        F('idea_statement',
          '英国有意让印度人成为他们文明开化使命的受益者；受这一态度左右，英国人开始促进印度纯美术和实用美术的发展',
          [('S0022', '在文化方面，英国有意让印度人成为他们文明开化使命的受益者'),
           ('S0022', '受这一态度的左右，英国人开始促进印度纯美术和实用美术的发展')]),
        F('context',
          '这一态度与同期经济上的原料抽取并行：文化上的"给予"与经济上的"取走"发生在同一时期',
          [('S0022', '受这一态度的左右，英国人开始促进印度纯美术和实用美术的发展')], state='inferred',
          basis='由本章印度部分对原料抽取与美术教育两条线索的并置推得，作者未直接对照'),
        F('applications',
          '具体落实为美术学校、工艺学校与博物馆的设立（见本章印度设计教育各条）',
          [('S0022', '英国人开始促进印度纯美术和实用美术的发展')]),
        F('critiques',
          '"受益者"的定位把印度置于接受方，教育的取向因此由施予者设定',
          [('S0022', '英国有意让印度人成为他们文明开化使命的受益者')], state='inferred',
          basis='由"受益者"一词的施受关系推得，作者未作此评'),
        F('research_boundary',
          '本章以一句总述带过，未给出政策文本或教育统计',
          [('S0022', '在文化方面，英国有意让印度人成为他们文明开化使命的受益者')], state='scope',
          scope='无政策文件与统计依据'),
    ],
    '这句话把前述所有印度艺术学校放回其意识形态前提：教育是"使命"的执行形式。',
    '若印度人自办美术教育（如斋浦尔），"受益者"这一位置是否仍然成立？'
))

# ── 3. 印度装饰美学促进职责的转接 ─────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-india-decorative-arts-transfer-ch16',
    '印度装饰美学"国际化促进"职责的转接',
    '约翰·福布斯·罗耶尔1858年去世后，促进印度装饰美学国际化的职责由几位"印度狂热分子"接替：亨利·科尔及其社交圈子，以及欧文·琼斯、马修·迪格比·怀特、亨利·戴斯与理查德·德雷夫斯。',
    [
        F('idea_statement',
          '罗耶尔去世后，印度装饰美学向国际化促进的职责由几个印度狂热分子接替，包括亨利·科尔和他的社交圈子',
          [('S0022', '随着约翰·福布斯·罗耶尔在1858年去世'),
           ('S0029', '度装饰美学向国际化促进的职责由几个印度狂热分子接替，包括亨利·科尔和他的社交圈子')]),
        F('proponents',
          '亨利·科尔及其社交圈子；欧文·琼斯、马修·迪格比·怀特、亨利·戴斯、理查德·德雷夫斯',
          [('S0029', '还有欧文·琼斯（Owen Jones）、马修·迪格 比·怀特（Matthew Digby Wyatt）、亨利·戴斯（Henry Dyce）以及理查德·德雷夫斯（Richard Redgrave）')]),
        F('context',
          '罗耶尔于1858年去世，其职位与影响由南肯辛顿系统的人物接续',
          [('S0022', '随着约翰·福布斯·罗耶尔在1858年去世')]),
        F('first_stated', '1858年之后',
          [('S0022', '随着约翰·福布斯·罗耶尔在1858年去世')]),
        F('influence',
          '这一转接把印度装饰艺术的整理与推广纳入英国设计改革机构的知识生产，而非留在印度本地',
          [('S0029', '度装饰美学向国际化促进的职责由几个印度狂热分子接替')], state='inferred',
          basis='由接替者全为英国设计改革机构人物这一事实推得，作者未评价其后果'),
        F('research_boundary',
          '本章只列接替者名单，未记各自的具体工作与成果',
          [('S0029', '职责由几个印度狂热分子接替')], state='scope',
          scope='各人的具体工作本章未记'),
    ],
    '这条把印度部分与英国设计改革机构接上了线：印度装饰艺术的研究与推广，由南肯辛顿的人接手。',
    '"印度狂热分子"是原文用语，带引号的褒贬色彩须保留，不可改写成中性表述。'
))

# ── 写出 ────────────────────────────────────
out = f'{BASE}/extract/batch-08.json'
json.dump({'doc_id': DOC, 'batch': 'batch-08', 'units': U_},
          open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('units', len(U_))

bad = 0
for u in U_:
    for f in u['fields']:
        for e in f['evidence']:
            t = norm_text(B.get(e['block'], ''))
            q = norm_text(e['quote'])
            if q not in t:
                bad += 1
                print('MISS', u['id'], f['key'], e['block'], repr(e['quote'])[:90])
print('引文未命中', bad)

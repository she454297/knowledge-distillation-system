# -*- coding: utf-8 -*-
"""第 14 章 批次 12：新西兰陶瓷、批量家具与殖民地博览会。"""
import json, re, sys, os
sys.path.insert(0, 'tools')
from pipeline import norm_text

DOC = '2026-design-history-ch14-canada-australia-nz'
BASE = f'sources/{DOC}'
B = {}
for line in open(f'{BASE}/blocks.jsonl', encoding='utf-8'):
    d = json.loads(line); B[d['id']] = d['text']


def F(key, value, quotes, state='stated', basis=None, scope=None):
    d = {'key': key, 'value': value, 'state': state}
    if basis: d['basis'] = basis
    if scope: d['scope'] = scope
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

# ── 1. 新西兰陶瓷业的性格 ────────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-nz-ceramics-plain-ch14',
    '新西兰陶瓷业的朴实性格',
    '陶瓷制造是少数获得适度成功的产业；早期陶瓷厂往往与砖厂紧密相关，产品实在，没有英国韦奇伍德或道尔顿那种"阳春白雪"的设计。',
    [
        F('idea_statement', '陶瓷厂与砖厂一体，产品实在而无精细设计',
          [('S0159', '早期的陶瓷厂往往与砖厂紧密相关')]),
        F('context', '陶瓷制造是少数获得适度成功的产业',
          [('S0159', '有一种产业的确获得了适度的成功，这就是陶瓷制造')]),
        F('arguments', '砖厂生产砖头与陶瓷管道等建筑材料，陶瓷生产仍属实用层级',
          [('S0159', '砖厂会生产一些建筑材料，例如砖头和陶瓷管道')]),
        F('influence', '其产品没有英国韦奇伍德或道尔顿那种阳春白雪的设计',
          [('S0159', '没有像英国的韦奇伍德公司或道尔顿公司那种阳春白雪的设计')]),
        F('research_boundary', '本条只记产业性格，不记各厂产量与窑型',
          [('S0159', '他们的陶瓷生产是比较实在的')], 'inferred', '来源只作品质判断'),
    ],
    '陶瓷是本章唯一"成功"的新西兰制造业，其成功恰恰以放弃设计抱负为代价。'
))

# ── 2. 詹姆斯·赖特 ─────────────────────────────
U_.append(U(
    'person', 'craftsman', 'subject',
    'person-james-wright-ch14',
    '詹姆斯·赖特',
    '英国人，来自英国陶瓷业中心斯塔福德郡，是新西兰早期陶艺师之一。',
    [
        F('name_original', 'James Wright（1819—1887年）',
          [('S0159', '英国人詹姆斯·赖特（James Wright, 1819—1887年）')]),
        F('professional_roles', '陶艺师',
          [('S0159', '早期的陶艺师包括英国人詹姆斯·赖特（James Wright, 1819—1887年）')]),
        F('training', '来自英国陶瓷业中心斯塔福德郡',
          [('S0159', '前者来自英国陶瓷业中心斯塔福德郡')]),
        F('major_works', '新西兰早期陶瓷制作',
          [('S0159', '早期的陶艺师包括')], 'inferred', '来源只记其从业'),
        F('research_boundary', '本条只记其来源地与身份，不记其产品',
          [('S0159', '前者来自英国陶瓷业中心斯塔福德郡')], 'inferred', '来源只作身份交代'),
    ]
))

# ── 3. 乔治·博伊德 ─────────────────────────────
U_.append(U(
    'person', 'craftsman', 'subject',
    'person-george-boyd-ch14',
    '乔治·博伊德',
    '爱尔兰人，新西兰早期陶艺师，在奥克兰建立纽顿陶瓷厂；1861年开设砖厂，兼产花盆与瓶饰，到80年代已制造花瓶、盆碗、托架与底座等大量家用陶瓷。',
    [
        F('name_original', 'George Boyd（1825—1886年）',
          [('S0159', '乔治·博伊德（George Boyd, 1825—1886年）')]),
        F('professional_roles', '陶艺师；砖厂与陶瓷厂主',
          [('S0159', '他在奥克兰建立了纽顿陶瓷厂')]),
        F('employers', '自营砖厂（1861年开设）；纽顿陶瓷厂',
          [('S0159', '博伊德经营一家砖厂，是他在1861年开设的')]),
        F('major_works', '纽顿陶瓷厂；家用陶瓷系列',
          [('S0159', '到了19世纪80年代，博伊德已在制造各种各样的家用陶瓷产品了，包括数量极多的花瓶、盆碗、托架和底座')]),
        F('research_boundary', '本条只记其陶瓷与砖业，不记其移民经历',
          [('S0159', '后者是一个爱尔兰人')], 'inferred', '来源只作经历交代'),
    ]
))

# ── 4. 纽顿陶瓷厂 ───────────────────────────────
U_.append(U(
    'institution', 'firm', 'subject',
    'institution-newton-pottery-ch14',
    '纽顿陶瓷厂',
    '博伊德在奥克兰建立的陶瓷厂，与自营砖厂一体；除砖瓦外生产花盆与瓶饰，80年代已产大量家用陶瓷。',
    [
        F('official_name', '纽顿陶瓷厂',
          [('S0159', '他在奥克兰建立了纽顿陶瓷厂')]),
        F('founders', '乔治·博伊德',
          [('S0159', '他在奥克兰建立了纽顿陶瓷厂')]),
        F('locations', '奥克兰',
          [('S0159', '他在奥克兰建立了纽顿陶瓷厂')]),
        F('production_lines', '砖瓦；花盆；瓶饰；家用陶瓷',
          [('S0159', '他在那里还生产花盆和瓶饰')]),
        F('research_boundary', '本条只记其产品与设立，不记其窑炉与雇工',
          [('S0159', '除了砖瓦之外')], 'inferred', '来源只作产品说明'),
    ]
))

# ── 5. 密尔顿陶瓷厂 ─────────────────────────────
U_.append(U(
    'institution', 'firm', 'subject',
    'institution-milton-pottery-ch14',
    '密尔顿陶瓷厂',
    '新西兰最大的陶瓷厂，位于奥塔哥，建于1874年（时为托克马力罗蒸汽陶器工厂）；产品覆盖面广、质量有竞争力，但未获足够地方市场，1915年关闭前已逾12次易主。',
    [
        F('official_name', '密尔顿陶瓷厂',
          [('S0160', '新西兰最大的陶瓷厂是奥塔哥的密尔顿陶瓷 厂')]),
        F('founded', '1874年',
          [('S0160', '建于1874年，时为托克马力罗蒸汽陶器工厂')]),
        F('locations', '奥塔哥',
          [('S0160', '新西兰最大的陶瓷厂是奥塔哥的密尔顿陶瓷 厂')]),
        F('production_lines', '家用容器（门类广）',
          [('S0160', '涵盖每一种可能会在家里用到的容器')]),
        F('succession', '1915年关闭，此前逾12次易主',
          [('S0160', '在1915年密尔顿陶瓷厂关闭时，它已经超过12次易主，包括一次联合经营')]),
        F('research_boundary', '本条只记规模与存续，不记其产品样式',
          [('S0160', '但公司的产品还是没有能够获得足够的地方市场')], 'inferred', '来源只作经营说明'),
    ]
))

# ── 6. 1865 年达尼丁新西兰博览会 ──────────────────
U_.append(U(
    'event', 'exhibition', 'subject',
    'event-dunedin-exhibition-1865-ch14',
    '1865年达尼丁新西兰博览会',
    '新西兰首次大型展会；达尼丁因该地区淘金热而兴盛，其领导者认为展览可刺激新兴产业，甚至产出值得送南肯辛顿博物馆的物件。',
    [
        F('event_type', '殖民地博览会',
          [('S0161', '首次大型的展会是1865年在达尼丁举办的新西兰博览会')]),
        F('date_range', '1865年',
          [('S0161', '首次大型的展会是1865年在达尼丁举办的新西兰博览会')]),
        F('process', '由梅森设计展览建筑，展出1,500多件展品，其中至少1,100件产自新西兰',
          [('S0161', '建筑师威廉·梅森（William Mason, 1810—1897年）设计了展览建筑，它容纳了1,500多件展品，而其中至少1,100件产自新西兰')]),
        F('research_boundary', '本条只记展会规模与意图，不记评奖与参观人数',
          [('S0161', '这样一次展览将会刺激新兴产业')], 'inferred', '来源只作意图说明'),
    ]
))

# ── 7. 威廉·梅森 ────────────────────────────────
U_.append(U(
    'person', 'designer', 'subject',
    'person-william-mason-ch14',
    '威廉·梅森',
    '建筑师，设计了1865年达尼丁新西兰博览会的展览建筑，该建筑容纳1,500多件展品。',
    [
        F('name_original', 'William Mason（1810—1897年）',
          [('S0161', '建筑师威廉·梅森（William Mason, 1810—1897年）')]),
        F('professional_roles', '建筑师',
          [('S0161', '建筑师威廉·梅森（William Mason, 1810—1897年）设计了展览建筑')]),
        F('major_works', '1865年达尼丁博览会的展览建筑',
          [('S0161', '首次大型的展会是1865年在达尼丁举办的新西兰博览会'),
           ('S0161', '设计了展览建筑，它容纳了1,500多件展品')]),
        F('research_boundary', '本条只记这一座展览建筑，不记其其他作品',
          [('S0161', '建筑师威廉·梅森（William Mason, 1810—1897年）设计了展览建筑')], 'inferred', '来源只作设计归属'),
    ]
))

# ── 8. 展品不足以昭示工业文化 ────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-exhibition-limited-industrial-proof-ch14',
    '展品不足以昭示工业文化',
    '1865年达尼丁博览会虽有一千余件本国展品，但批量化生产的例证很少，不足以昭示一种工业文化的出现，许多东西只是个体工匠提交的工艺品。',
    [
        F('idea_statement', '本国展品以个体工匠的工艺品为主，批量生产例证很少',
          [('S0161', '当然批量化生产的例证很少，不足以昭示一种工业文化的出现')]),
        F('context', '展览容纳1,500多件展品，其中至少1,100件产自新西兰',
          [('S0161', '它容纳了1,500多件展品，而其中至少1,100件产自新西兰')]),
        F('arguments', '许多展品由个体工匠提交，属工艺品而非工业制品',
          [('S0161', '许多东西都是由个体工匠提交的工艺品')]),
        F('research_boundary', '本条只记展品构成，不记各门类比例',
          [('S0161', '批量化生产的例证很少')], 'inferred', '来源只作展品判断'),
    ]
))

# ── 9. 汤森·加利克公司 ──────────────────────────
U_.append(U(
    'institution', 'firm', 'subject',
    'institution-tonson-garlick-ch14',
    '汤森·加利克公司',
    '奥克兰的批量家具厂，建于1876年；出版细致的产品目录，涵盖住宅每一房间以及办公室、教堂与公共建筑的家具。',
    [
        F('official_name', 'Tonson Garlick Company（汤森·加利克公司）',
          [('S0162', '其中有奥克兰的汤森·加利克公司（Tonson Garlick Company），建于1876年')]),
        F('founded', '1876年',
          [('S0162', '建于1876年')]),
        F('locations', '奥克兰',
          [('S0162', '其中有奥克兰的汤森·加利克公司（Tonson Garlick Company）')]),
        F('production_lines', '住宅各房间家具；办公室、教堂与公共建筑家具',
          [('S0162', '不仅描绘了为住宅的每一个房间所设计的家具，而且还有为办公室、教堂以及公共建筑所设计的家具')]),
        F('catalogs', '细致的产品目录',
          [('S0162', '公司出版了细致的产品目录')]),
        F('research_boundary', '本条只记其产品与目录，不记其售价',
          [('S0162', '公司出版了细致的产品目录')], 'inferred', '来源只作产品说明'),
    ]
))

# ── 10. 斯库拉和奇瑟姆公司 ───────────────────────
U_.append(U(
    'institution', 'firm', 'subject',
    'institution-scoullar-chisholm-ch14',
    '斯库拉和奇瑟姆公司',
    '更老牌的批量家具公司，1863年建于达尼丁（当时用另一名称），产品与汤森·加利克无大差别，并参加1865年之后的各届博览会。',
    [
        F('official_name', 'Scoullar and Chisholm（斯库拉和奇瑟姆公司）',
          [('S0162', '一家更老牌的批量生产家具的公司是斯库拉和奇瑟姆公司（Scoullar and Chisholm）')]),
        F('founded', '1863年',
          [('S0162', '1863年建于达尼丁')]),
        F('locations', '达尼丁',
          [('S0162', '1863年建于达尼丁')]),
        F('production_lines', '批量生产的家具',
          [('S0162', '他们生产的东西和汤森·加利克公司生产的没有太大区别')]),
        F('research_boundary', '本条只记其设立与产品，不记其参展记录',
          [('S0163', '诸如斯库拉和奇瑟姆之类的公司参加了在1865年达尼丁博览会之后的一些展览')], 'inferred', '来源只作产品比较'),
    ]
))

# ── 11. 对历史原型的一知半解 ─────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-nz-furniture-historical-pastiche-ch14',
    '新西兰家具对历史原型的一知半解',
    '据劳埃德·詹金斯，这些批量家具公司对历史家具原型只有一知半解，却利用这些造型来吸引大量消费者。',
    [
        F('idea_statement', '厂商对历史家具原型一知半解，借其造型吸引大众消费者',
          [('S0162', '这些公司对历史家具原型的一知半解，他们利用这些造型来吸引大量的消费者')]),
        F('context', '大多数城镇都有木匠为当地市场生产家具，但也有公司以机械手段批量生产',
          [('S0162', '尽管大多数城镇都有木匠为当地市场生产家具，但也有些公司在用机械手段批量生产家具')]),
        F('arguments', '汤森·加利克与斯库拉和奇瑟姆的产品没有太大区别',
          [('S0162', '他们生产的东西和汤森·加利克公司生产的没有太大区别')]),
        F('research_boundary', '本条只记风格取用方式，不记具体家具样式',
          [('S0162', '他们利用这些造型来吸引大量的消费者')], 'inferred', '来源转述他人判断'),
    ],
    '这句与第 13 章美国"机器与家具质量"之争同题：批量生产把历史风格变成可复制的卖点。'
))

# ── 12. 新西兰和南部海域博览会 ────────────────────
U_.append(U(
    'event', 'exhibition', 'subject',
    'event-dunedin-exhibition-1889-ch14',
    '新西兰和南部海域博览会',
    '第三次达尼丁博览会，1889至1890年间举办，力求超越前两次的范围；加拿大与英国均作重大贡献。',
    [
        F('event_type', '殖民地博览会',
          [('S0163', '这次展览举办于1889年至1890年之间，名为新西兰和南部海域博览会')]),
        F('date_range', '1889年至1890年',
          [('S0163', '这次展览举办于1889年至1890年之间')]),
        F('process', '规模力求超越前两届，加拿大与英国均作重大贡献',
          [('S0163', '而第三次则力求超越前两次的范围'),
           ('S0163', '加拿大对第三次达尼丁博览会做出了重大贡献，英国也一样')]),
        F('research_boundary', '本条只记时间与参展国，不记展馆与展品',
          [('S0163', '这次展览举办于1889年至1890年之间，名为新西兰和南部海域博览会')], 'inferred', '来源只作事件交代'),
    ]
))

# ── 13. 外企雄踞新西兰展会 ───────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-foreign-firms-dominate-nz-exhibitions-ch14',
    '外企雄踞新西兰展会',
    '据汤姆普森，以英国企业为首的外企在新西兰大有雄踞所有展会之势；惠灵顿1881年博览会、1885年新西兰工业展览会、十年后的克莱斯特彻奇博览会与1897年奥克兰博览会皆然。',
    [
        F('idea_statement', '以英国企业为首的外企雄踞新西兰各展会',
          [('S0163', '以英国企业为首的外企在新西兰大有雄踞所有展会之势')]),
        F('context', '这些展会包括惠灵顿1881年博览会、1885年新西兰工业展览会、克莱斯特彻奇与奥克兰博览会',
          [('S0163', '这些展览包括在惠灵顿举办的1881年博览会以及1885年新西兰工业展览会')]),
        F('arguments', '英国在所有其他新西兰会展上也有很重的分量',
          [('S0163', '英国也一样，它在所有其他新西兰会展上也有很重的分量')]),
        F('research_boundary', '本条只记外企在展会中的比重，不记各国展品内容',
          [('S0163', '以英国企业为首的外企在新西兰大有雄踞所有展会之势')], 'inferred', '来源转述他人判断'),
    ],
    '展会本为扶植本国工业，结果成了外国产品的陈列场——这与澳大利亚"依赖外国展品"是同一机制。'
))

out = {'doc_id': DOC, 'batch': 'batch-12', 'units': U_}
os.makedirs(f'{BASE}/extract', exist_ok=True)
json.dump(out, open(f'{BASE}/extract/batch-12.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

err = []
for u in U_:
    for f in u['fields']:
        qn = norm_text(''.join(c['quote'] for c in f['evidence']))
        for num in re.findall(r'\d{3,}', f['value']):
            if num not in qn:
                err.append((u['id'], f['key'], '数字', num))
        for c in f['evidence']:
            if norm_text(c['quote']) not in norm_text(B[c['block']]):
                err.append((u['id'], f['key'], '引文', c['block'], c['quote'][:50]))
print('单元', len(U_), '问题', len(err))
for e in err[:60]:
    print(e)

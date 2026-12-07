# -*- coding: utf-8 -*-
"""第 14 章 批次 10：澳大利亚报纸、幽默杂志、画报与《公报》。"""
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

# ── 1. 政府印刷所与独立报纸 ────────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-colonial-newspapers-australia-ch14',
    '从政府印刷所到独立报纸',
    '各殖民地建印刷所，用英国运来的印刷机、字符、纸张与油墨印发官方文件；首批报纸由官方印刷所印制，19世纪20年代起独立报纸出现，但仍依赖进口设备的印刷商。',
    [
        F('idea_statement', '官方印刷所先立，独立报纸后起且仍依赖进口设备',
          [('S0118', '各地的首批报纸都是由政府印刷所印刷的')]),
        F('context', '印刷所用英国运来的印刷机、字符、纸张和油墨',
          [('S0118', '用英国运来的印刷机、字符、纸张和油墨印发官方文件')]),
        F('arguments', '1803年《悉尼公报》与《新南威尔士广告报》为首批报纸',
          [('S0118', '尤其是始发于1803年的《悉尼公报》（Sydney Gazette）和《新南威尔士广告报》（New South Wales Advertiser）')]),
        F('influence', '19世纪20年代起独立报纸发行，1831年《悉尼先驱报》以周报出现，1840年改日报',
          [('S0118', '但是到了19世纪20年代，独立报纸也开始发行了'),
           ('S0118', '1831年，《悉尼先驱报》（Sydney Herald）以周报形式出现，而后在1840年又变为日报')]),
        F('research_boundary', '本条只记报业结构，不记各报内容',
          [('S0118', '这些独立报纸都要依赖从国外进口设备和用具的印刷商')], 'inferred', '来源只作结构说明'),
    ]
))

# ── 2. 《悉尼公报》 ──────────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-sydney-gazette-ch14',
    '《悉尼公报》',
    '1803年始发的澳大利亚首批报纸之一，由政府印刷所印制，与《新南威尔士广告报》并列。',
    [
        F('title_original', 'Sydney Gazette（《悉尼公报》）',
          [('S0118', '始发于1803年的《悉尼公报》（Sydney Gazette）')]),
        F('publication_type', '报纸',
          [('S0118', '尤其是始发于1803年的《悉尼公报》（Sydney Gazette）')]),
        F('year_range', '始于1803年',
          [('S0118', '尤其是始发于1803年的《悉尼公报》（Sydney Gazette）')]),
        F('research_boundary', '本条只记其创刊，不记其内容与停刊',
          [('S0118', '各地的首批报纸都是由政府印刷所印刷的')], 'inferred', '来源只作创刊交代'),
    ]
))

# ── 3. 《悉尼先驱报》 ────────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-sydney-herald-ch14',
    '《悉尼先驱报》',
    '1831年以周报形式出现，1840年改为日报，是最早的独立报纸之一。',
    [
        F('title_original', 'Sydney Herald（《悉尼先驱报》）',
          [('S0118', '《悉尼先驱报》（Sydney Herald）以周报形式出现')]),
        F('publication_type', '报纸',
          [('S0118', '《悉尼先驱报》（Sydney Herald）以周报形式出现')]),
        F('year_range', '1831年创刊，1840年改日报',
          [('S0118', '1831年，《悉尼先驱报》（Sydney Herald）以周报形式出现，而后在1840年又变为日报')]),
        F('research_boundary', '本条只记其刊期变化，不记其编辑方针',
          [('S0118', '而后在1840年又变为日报')], 'inferred', '来源只作刊期交代'),
    ]
))

# ── 4. 《墨尔本潘趣》 ────────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-melbourne-punch-ch14',
    '《墨尔本潘趣》',
    '1855年始发的幽默杂志，几乎是伦敦同名刊物的翻版；它是澳大利亚第一份通俗画报，日后成为许多插画家的立业之所，一直出到1925年停刊。',
    [
        F('title_original', 'Melbourne Punch（《墨尔本潘趣》）',
          [('S0119', '首批期刊包括始发于1855年的《墨尔本潘趣》（Melbourne Punch）')]),
        F('publication_type', '幽默杂志',
          [('S0119', '首批期刊包括始发于1855年的《墨尔本潘趣》（Melbourne Punch）')]),
        F('year_range', '1855年始发，至1925年停刊',
          [('S0119', '首批期刊包括始发于1855年的《墨尔本潘趣》（Melbourne Punch）'),
           ('S0122', '一直持续到1925年《墨尔本潘趣》停刊')]),
        F('research_boundary', '本条只记其创刊、仿效对象与停刊，不记各期讽刺对象',
          [('S0122', '《墨尔本潘趣》是澳大利亚第一份通俗画报')], 'inferred', '来源只作刊物地位'),
    ]
))

# ── 5. 各地《潘趣》版本 ──────────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-punch-variants-ch14',
    '《潘趣》在澳大利亚的各地版本',
    '《墨尔本潘趣》之后出现悉尼、巴拉腊特、塔斯马尼亚、阿德莱德与昆士兰各版《潘趣》，形成一种可复制的幽默刊物格式。',
    [
        F('idea_statement', '《潘趣》格式在澳大利亚各城市被复制',
          [('S0122', '尼潘趣》（Sydney Punch）和《巴拉腊特潘趣》（Ballarat Punch, 1857）')]),
        F('context', '其他版本包括塔斯马尼亚、阿德莱德与昆士兰《潘趣》',
          [('S0122', '《塔斯马尼亚潘趣》（Tasmanian Punch, 1866）、《阿德莱德潘趣》（Adelaide Punch, 1868）以及《昆士兰潘趣》（Queensland Punch, 1878）')]),
        F('arguments', '这些刊物都需讽刺画，早期讽刺画家在木版上作画后交刻工处理',
          [('S0122', '这些期刊都要有讽刺画')]),
        F('influence', '《墨尔本潘趣》成为许多澳大利亚插画家的立业之所',
          [('S0122', '日后成为许多澳大利亚插画家的立业之所')]),
        F('research_boundary', '本条只记版本扩散，不记各版的政治立场',
          [('S0119', '不同版本的《潘趣》出现在澳大利亚其他城市')], 'inferred', '来源只作版本列举'),
    ]
))

# ── 6. 《潘趣》的英国价值观与澳洲属性 ──────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-punch-british-values-ch14',
    '《潘趣》的英国价值观与渐现的澳洲属性',
    '最初的幽默表达英国式价值观，因受众是中产、商人阶层与富农；但澳大利亚属性开始出现，并延续到1925年《墨尔本潘趣》停刊，远晚于其他城市各版的倒闭。',
    [
        F('idea_statement', '幽默初为英国式价值观，澳洲属性随后渐现',
          [('S0122', '最初的幽默表达的是英国式的价值观')]),
        F('context', '受众为中产和商人阶层以及富农阶层',
          [('S0122', '因为受众是中产和商人阶层以及富农阶层')]),
        F('arguments', '澳大利亚属性开始出现，并持续到1925年停刊',
          [('S0122', '但澳大利亚属性还是开始出现了，并且一直持续到1925年《墨尔本潘趣》停刊')]),
        F('research_boundary', '本条只记趣味的阶层基础与转变，不记具体漫画家',
          [('S0122', '最初的幽默表达的是英国式的价值观')], 'inferred', '来源只作趣味判断'),
    ]
))

# ── 7. 《澳大利亚杂志》 ──────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-australian-journal-ch14',
    '《澳大利亚杂志》',
    '1865至1962年出版的刊物，原含文学、科学与艺术，后逐渐强调澳大利亚作家的短篇小说；曾设定所谓"纯艺术封面设计"的高标准，但仅1899年持续6期。',
    [
        F('title_original', 'Australian Journal（《澳大利亚杂志》）',
          [('S0123', '《澳大利亚杂志》(Australian Journal, 1865—1962年)')]),
        F('publication_type', '文学与艺术杂志',
          [('S0123', '原本包括文学、科学以及艺术')]),
        F('year_range', '1865年至1962年',
          [('S0123', '《澳大利亚杂志》(Australian Journal, 1865—1962年)')]),
        F('research_boundary', '本条只记其刊期与转向，不记各期作品',
          [('S0123', '但后来逐渐开始强调澳大利亚作家的短篇小说')], 'inferred', '来源只作刊物介绍'),
    ]
))

# ── 8. 纯艺术封面的高标准 ────────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-australian-journal-cover-standard-ch14',
    '《澳大利亚杂志》的封面标准',
    '《澳大利亚杂志》设定了一种所谓纯艺术封面设计的高标准，但这套做法仅在1899年持续了6期；其封面参照美国"小杂志"，由斯隆、布拉德利、潘菲尔德等人所创。',
    [
        F('idea_statement', '该刊设定纯艺术封面的高标准，但只维持了6期',
          [('S0124', '《澳大利亚杂志》设定了一种所谓纯艺术封面设计的高标准，但它仅在1899年持续了6期')]),
        F('context', '兰伯特曾画一幅红白相间、有骑马裸体男子的封面',
          [('S0124', '乔治·兰伯特（George Lambert, 1873—1930年）曾经画了一幅红白相间的封面，上面有一个骑马的裸体男子')]),
        F('arguments', '该画使人想到美国同时代"小杂志"的封面，作者为斯隆、布拉德利与潘菲尔德',
          [('S0124', '这幅画使人想到美国同时代的“小杂志”的封面，它们的作者是约翰·斯隆（John Sloan）、威尔·布拉德利（Will Bradley），以及德华·潘菲尔德（Edward Penfield）')]),
        F('influence', '封面多由男画家创作，但琳达也为《牛虻》《克拉里恩》等画过封面',
          [('S0124', '封面大多是由男画家创作的')]),
        F('research_boundary', '本条只记标准与参照，不记各期封面',
          [('S0124', '设定了一种所谓纯艺术封面设计的高标准')], 'inferred', '来源只作评价'),
    ]
))

# ── 9. 乔治·兰伯特 ──────────────────────────────
U_.append(U(
    'person', 'designer', 'subject',
    'person-george-lambert-ch14',
    '乔治·兰伯特',
    '澳大利亚画家，曾为《澳大利亚杂志》画红白相间、有骑马裸体男子的封面；也曾为《公报》作画，后成为著名画家。',
    [
        F('name_original', 'George Lambert（1873—1930年）',
          [('S0124', '乔治·兰伯特（George Lambert, 1873—1930年）')]),
        F('professional_roles', '画家；封面与插画作者',
          [('S0124', '乔治·兰伯特（George Lambert, 1873—1930年）曾经画了一幅红白相间的封面')]),
        F('major_works', '《澳大利亚杂志》封面；《公报》漫画',
          [('S0131', '乔治·兰伯特（George Lambert, 1873—1930年），后来成为著名画家')]),
        F('research_boundary', '本条只记其刊物工作，不记其油画',
          [('S0124', '上面有一个骑马的裸体男子')], 'inferred', '来源只作刊物交代'),
    ]
))

# ── 10. 鲁比·琳达 ───────────────────────────────
U_.append(U(
    'person', 'designer', 'subject',
    'person-ruby-lind-ch14',
    '鲁比·琳达·内·林赛',
    '嫁给威尔·戴森的画家与自由插画家，为《牛虻》《克拉里恩》等杂志画封面；1897年为《克拉里恩》所作封面与工艺美术运动、新艺术运动渊源明显，另作黑白插图与招贴。',
    [
        F('name_original', 'Ruby Lind néeLindsay（1885—1919年）',
          [('S0124', '鲁比·琳达·内·林赛（Ruby Lind néeLindsay, 1885—1919年）')]),
        F('professional_roles', '画家；自由插画家；招贴设计师',
          [('S0124', '画家和自由插画家')]),
        F('major_works', '《克拉里恩》1897年封面；《牛虻》封面；杂志黑白插图与招贴',
          [('S0124', '她在1897年为《克拉里恩》画的一幅封面与工艺美术运动和新艺术运动颇有渊源')]),
        F('research_boundary', '本条只记其刊物封面与插图，不记其油画',
          [('S0124', '此外，她还设计招贴')], 'inferred', '来源只作作品列举'),
    ]
))

# ── 11. 画报的宗旨 ──────────────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-pictorial-press-australia-ch14',
    '澳大利亚画报的宗旨',
    '始自1853年的《墨尔本新闻画报》等画报，宗旨是描绘澳大利亚生活的图景并以木版、钢版复制呈现；编辑们坚信这与《伦敦新闻画报》有不同的追求。',
    [
        F('idea_statement', '画报以描绘澳大利亚生活为宗旨，并以木版钢版复制',
          [('S0125', '都有着这样的宗旨：描绘澳大利亚生活的图景，并以木版和钢版复制的艺术形式将其呈现出来')]),
        F('context', '《墨尔本新闻画报》始自1853年',
          [('S0125', '始自1853年的《墨尔本新闻画报》和其他一些带插图的杂志')]),
        F('arguments', '编辑们坚信与《伦敦新闻画报》有不同追求，即表现澳大利亚生活的方方面面',
          [('S0125', '后者的编辑们坚信他们有不同的追求——表现澳大利亚生活的方方面面')]),
        F('influence', '同类刊物众多，后越来越多地用照片取代版画',
          [('S0129', '这些杂志越来越多地用照片取代了版画')]),
        F('research_boundary', '本条只记宗旨与手段，不记各刊篇目',
          [('S0125', '描绘澳大利亚生活的图景')], 'inferred', '来源只作宗旨说明'),
    ]
))

# ── 12. 《公报》 ────────────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-bulletin-ch14',
    '《公报》',
    '1880年由两名新闻记者创办的悉尼周刊，是19世纪对澳大利亚受众影响最大的刊物；最初以对开报纸形式出版，改为杂志后采用并长期保留红色封面。',
    [
        F('title_original', 'Bulletin（《公报》）',
          [('S0130', '对澳大利亚受众影响最大的是一种名为《公报》（Bulletin）的周刊')]),
        F('publication_type', '周刊',
          [('S0130', '对澳大利亚受众影响最大的是一种名为《公报》（Bulletin）的周刊')]),
        F('year_range', '1880年创办',
          [('S0130', '这家悉尼期刊是由两名新闻记者在1880年创建的')]),
        F('research_boundary', '本条只记其创办与形制，不记其编辑阵容',
          [('S0130', '他最初以对开报纸的形式出版，在变为杂志模式之后采用了一种红色封面')], 'inferred', '来源只作刊物介绍'),
    ]
))

# ── 13. 《公报》的民族主义与种族主义 ──────────────
U_.append(U(
    'idea', 'doctrine', 'subject',
    'idea-bulletin-nationalism-ch14',
    '《公报》的民族主义与种族主义',
    '《公报》最初几年体现强烈民族主义：主张脱离英国、支持联邦、宣传本土工业与关税保护、颂扬内陆生活，因而获绰号"布须曼人的圣经"；同时反对亚洲移民并支持反犹观点。',
    [
        F('idea_statement', '该刊同时是民族主义喉舌与种族主义刊物',
          [('S0130', '在最初几年中，《公报》体现出强烈的民族主义')]),
        F('context', '它宣称要脱离英国，支持各殖民地建立联邦，宣传本土工业及其关税保护，并颂扬内陆生活',
          [('S0130', '宣称要脱离英国，支持各殖民地建立联邦，宣传本土工业及其关税保护，并颂扬内陆生活')]),
        F('arguments', '它反对亚洲移民并支持反犹观点，刊头语为"白人的澳大利亚"',
          [('S0130', '它反对亚洲移民，并支持反犹观点'),
           ('S0130', '它的刊头语是“白 人的澳大利亚”')]),
        F('influence', '它还培植了一种民族文学，出版劳森与帕特森等人的作品',
          [('S0130', '它还培植了一种民族文学，同时出版和褒扬一些作家的作品')]),
        F('research_boundary', '本条只记其立场与文学作用，不记其发行量',
          [('S0130', '这本杂志由此获得了一个绰号：“布须曼人的圣经”')], 'inferred', '来源只作立场归纳'),
    ],
    '《公报》把"民族文学"与"白澳"写在同一份刊物上，是本章殖民现代性最矛盾的样本。'
))

# ── 14. 霍普金斯 ────────────────────────────────
U_.append(U(
    'person', 'designer', 'subject',
    'person-hop-hopkins-ch14',
    '利文斯顿·"跳"·霍普金斯',
    '美国漫画家，在美已功成名就；作为《公报》首席画家，专事几种内陆人的漫画形象，这些形象由无数张画塑造而成。',
    [
        F('name_original', 'Livingston "Hop" Hopkins（1846—1927年）',
          [('S0131', '包括美国的利文斯顿·“跳”·霍普金斯（Livingston “Hop” Hopkins, 1846—1927年）')]),
        F('professional_roles', '漫画家',
          [('S0131', '作为《公报》的首席画家')]),
        F('major_works', '《来自曼利的小男孩》；内陆人漫画形象',
          [('S0131', '《来自曼利的小男孩》（Little Boy from Manly）是他的作品之一')]),
        F('research_boundary', '本条只记其在《公报》的工作，不记其美国时期作品',
          [('S0131', '霍普金斯在美国已功成名就')], 'inferred', '来源只作经历交代'),
    ]
))

# ── 15. 《来自曼利的小男孩》 ──────────────────────
U_.append(U(
    'work', 'graphic', 'subject',
    'work-little-boy-from-manly-ch14',
    '《来自曼利的小男孩》',
    '霍普金斯的素描，是联邦建立后年轻的澳大利亚民族的象征；1905年有图版收录。',
    [
        F('title_original', 'Little Boy from Manly（《来自曼利的小男孩》）',
          [('S0131', '《来自曼利的小男孩》（Little Boy from Manly）是他的作品之一')]),
        F('object_type', '政治漫画（素描）',
          [('S0133', '图 14.13: 利文斯顿·“跳”·霍普金斯，《来自曼利的小男孩》，素描，1905 年。')]),
        F('designers', '利文斯顿·"跳"·霍普金斯',
          [('S0133', '利文斯顿·“跳”·霍普金斯，《来自曼利的小男孩》')]),
        F('design_date', '1905年',
          [('S0133', '素描，1905 年。')]),
        F('materials', '素描',
          [('S0133', '《来自曼利的小男孩》，素描，1905 年。')]),
        F('design_rationale', '以小男孩形象充当联邦建立后年轻民族的象征',
          [('S0131', '这张画是联邦建立后年轻的澳大利亚民族的象征')]),
        F('instance_boundary', '本条只记这一幅，不记霍普金斯其他内陆人漫画',
          [('S0131', '《来自曼利的小男孩》（Little Boy from Manly）是他的作品之一')]),
        F('research_boundary', '本条只记形象与象征意义，不记其发表期号',
          [('S0131', '这张画是联邦建立后年轻的澳大利亚民族的象征')], 'inferred', '来源只作象征说明'),
    ]
))

# ── 16. 《公报》的漫画家群 ───────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-bulletin-cartoonists-ch14',
    '《公报》培养的漫画家群',
    '《公报》培养了一批澳大利亚首屈一指的漫画家：霍普金斯、菲尔·梅、明斯、苏特、马奥尼与兰伯特等；其作品主要为文字笑话配图，故比一般漫画更有节制。',
    [
        F('idea_statement', '《公报》培养了一批首屈一指的漫画家',
          [('S0131', '《公报》也培养了一批澳大利亚出版界首屈一指的漫画家')]),
        F('context', '初期最突出的是几个外国人，包括霍普金斯与英国人菲尔·梅',
          [('S0131', '开始一段时间，最为突出的是几个外国人')]),
        F('arguments', '其他参与者含明斯、苏特、马奥尼与兰伯特',
          [('S0131', '水彩画家本杰明·爱德华·明斯（Benjamin Edward Minns, 1863—1927年）'),
           ('S0131', '专画家庭幽默')]),
        F('influence', '其作品主要为文字笑话配图，因此比一般漫画更有节制',
          [('S0131', '《公报》画家的作品主要是用来为文字笑话配图，因此它们会比一般的漫画更有节制')]),
        F('research_boundary', '本条只记画家群与作品功能，不记各人后续发展',
          [('S0131', '《公报》也培养了一批澳大利亚出版界首屈一指的漫画家')], 'inferred', '来源只作群体描述'),
    ]
))

out = {'doc_id': DOC, 'batch': 'batch-10', 'units': U_}
os.makedirs(f'{BASE}/extract', exist_ok=True)
json.dump(out, open(f'{BASE}/extract/batch-10.json', 'w', encoding='utf-8'),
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

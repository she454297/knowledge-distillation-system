# -*- coding: utf-8 -*-
"""第 15 章 批次 3：巴西——皇家印刷所、德·保拉·布里托、弗洛伊斯、阿格斯蒂尼与累西腓平版业。"""
import json, re, sys, os
sys.path.insert(0, 'tools')
from pipeline import norm_text

DOC = '2026-design-history-ch15-early-industrialization'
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

# ── 1. 葡萄牙王室迁往里约与皇家印刷所 ─────────────
U_.append(U(
    'event', 'commission', 'context',
    'event-royal-press-brazil-ch15',
    '葡萄牙王室迁往里约与皇家印刷所的建立',
    '1807年，为躲避拿破仑对葡萄牙的侵略，国王若昂六世逃到里约热内卢，随身带去几台印刷机；在他的指令下印刷业在巴西正式发展，他一到里约便建立起一座皇家印刷所。',
    [
        F('event_type', '王室迁驻与官办印刷所的建立',
          [('S0061', '在他的指令下，印刷业在巴西得以正式发展')]),
        F('date_range', '1807年迁驻，随后建立印刷所',
          [('S0061', '1807年，为躲避拿破仑·波拿巴对葡萄牙的侵略，国王若昂六世逃到里约热内卢')]),
        F('location', '里约热内卢',
          [('S0061', '国王若昂六世逃到里约热内卢')]),
        F('process', '国王携数台印刷机抵达；下令发展印刷业；到里约后即建皇家印刷所',
          [('S0061', '他随身带去几台印刷机'),
           ('S0061', '若昂一到里约，就建立起一座皇家印刷所')]),
        F('outputs', '皇家印刷所于次年出版第一份巴西报纸',
          [('S0061', '印刷所在1808年出版了第一份巴西报纸')]),
        F('research_boundary', '本条只记印刷所建立的经过，不记其后的官营沿革',
          [('S0061', '印刷业在巴西得以正式发展')], 'inferred', '来源只作建立交代'),
    ],
    '巴西印刷业的起点是王室的逃亡，而非本地需求——这条起点决定了此后印刷与政权的高度绑定。'
))

# ── 2. 《里约热内卢公报》 ──────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-gazeta-rio-ch15',
    '《里约热内卢公报》（Gazeta de Rio de Janeiro）',
    '1808年由皇家印刷所出版的第一份巴西报纸；其文章取自此前在葡萄牙与英国新闻界出现过的文字，代表已成立的观点，而非独立视角。',
    [
        F('title_original', 'Gazeta de Rio de Janeiro（《里约热内卢公报》）',
          [('S0061', '即《里约热内卢公报》（Gazeta de Rio de Janeiro）')]),
        F('publication_type', '报纸',
          [('S0061', '出版了第一份巴西报纸')]),
        F('year_range', '1808年',
          [('S0061', '印刷所在1808年出版了第一份巴西报纸')]),
        F('publisher', '皇家印刷所',
          [('S0061', '若昂一到里约，就建立起一座皇家印刷所')]),
        F('place', '里约热内卢',
          [('S0061', '国王若昂六世逃到里约热内卢')]),
        F('editorial_stance', '文章代表已经成立的观点，不是一种独立的视角',
          [('S0061', '这些文章代表的是已经成立的观点，而不是一种独立的视角')]),
        F('contents', '转载此前在葡萄牙与英国新闻界出现过的文章',
          [('S0061', '尽管这份报纸汲取了以前在葡萄牙和英国新闻界出现过的文章')]),
        F('research_boundary', '本条只记其创刊与内容来源，不记其发行量与读者',
          [('S0061', '出版了第一份巴西报纸')], 'inferred', '来源只作创刊交代'),
    ],
    '官方报纸加转载内容，说明巴西的印刷公共领域一开始是自上而下建立的。'
))

# ── 3. 德·保拉·布里托 ────────────────────────
U_.append(U(
    'person', 'designer', 'actor',
    'person-paula-brito-ch15',
    '弗朗西斯科·德·保拉·布里托（Francisco de Paula Brito）',
    '巴西最早的出版商与设计师之一，1809—1861年；原为国家铸造厂学徒，1831至1861年在里约经营印刷工坊，该工坊成为关心现代性问题的知识分子与音乐家的汇聚地；所出书籍、杂志与评论均在工坊内设计，设计者是他本人或助手。',
    [
        F('name_original', 'Francisco de Paula Brito',
          [('S0067', '弗朗西斯科·德·保拉·布里托（Francisco de Paula Brito, 1809—1861 年）')]),
        F('birth_death', '1809—1861年',
          [('S0067', '弗朗西斯科·德·保拉·布里托（Francisco de Paula Brito, 1809—1861 年）')]),
        F('training', '原为国家铸造厂（Impressão 或 Tipografia Nacional）的学徒',
          [('S0067', '原先是 Impressão 或 Tipografia Nacional（国家铸造厂）的学徒')]),
        F('professional_roles', '出版商；设计师；印刷工坊主',
          [('S0067', '他是巴西最早的出版商和设计师之一')]),
        F('employers', '1831至1861年在里约经营印刷工坊',
          [('S0067', '1831 年至 1861 年期间，他在里约经营一家印刷工坊')]),
        F('major_works', '重要的书籍、杂志与评论，均在工坊内设计',
          [('S0067', '德·保拉·布里托出版了一些重要的书籍、杂志和评论，它们都是在工坊内进行设计的')]),
        F('attribution_note', '设计者或为他本人，或为其助手，来源未逐一署名',
          [('S0067', '设计者要么是他，要么就是他的助手们')]),
        F('research_boundary', '本条只记其出版与设计活动，不列具体刊名',
          [('S0067', '他是巴西最早的出版商和设计师之一')], 'inferred',
          '来源只作身份与工坊交代'),
    ],
    '工坊内完成设计，是此期拉美出版的通例；设计者身份模糊，正是"出版商即设计师"阶段的特征。'
))

# ── 4. 弗洛伊斯 ───────────────────────────────
U_.append(U(
    'person', 'designer', 'actor',
    'person-fleuiss-ch15',
    '恩里克·弗洛伊斯（Henrique Fleuiss）',
    '生于德国的艺术家，1824—1882年；19世纪后期巴西重要的出版商、平面艺术家与美术指导。1858年抵巴西，与兄长及艺术家卡洛斯·林德共同建立平版印刷所；其漫画常刊于《图画周刊》，并相继创办《巴西画刊》与《新图画周刊》。',
    [
        F('name_original', 'Henrique Fleuiss',
          [('S0068', '出生于德国的艺术家恩里克·弗洛伊斯（Henrique Fleuiss, 1824—1882年）')]),
        F('birth_death', '1824—1882年',
          [('S0068', '恩里克·弗洛伊斯（Henrique Fleuiss, 1824—1882年）')]),
        F('professional_roles', '出版商；平面艺术家；美术指导；漫画家',
          [('S0068', '是19世纪后期另一位重要的出版商、平面艺术家和美术指导')]),
        F('employers', '1858年抵巴西，与兄长及卡洛斯·林德建立平版印刷所',
          [('S0068', '他在1858年到达巴西，并和他的哥哥以及艺术家卡洛斯·林德（Carlos Linde）一起建立了平版印刷所')]),
        F('major_works', '《图画周刊》的漫画；创办《巴西画刊》与《新图画周刊》',
          [('S0068', '他的画常常出现在《图画周刊》（Semana Ilustrada）上'),
           ('S0069', '弗洛伊斯又启动了 其他几种画报')]),
        F('writings', '来源未记其文字著述，只记其画报',
          [('S0068', '他的画常常出现在《图画周刊》（Semana Ilustrada）上')],
          'not_found', scope='来源只记画报与漫画，未记文字著述'),
        F('research_boundary', '本条只记其在巴西的画报与印刷活动，不记其在德国的经历',
          [('S0068', '出生于德国的艺术家')], 'inferred', '来源只作一句出身交代'),
    ],
    '弗洛伊斯把欧洲画报的整套做法（石版、漫画、连载）搬到里约，是"模式移植"最直接的一例。'
))

# ── 5. 《图画周刊》 ───────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-semana-ilustrada-ch15',
    '《图画周刊》（Semana Ilustrada）',
    '巴西首批重要画报之一，1860年创刊，在很大程度上步《伦敦新闻画报》后尘；一位评论家称它是里约日常生活的博物馆，记述城市的发展与居民的风俗习惯。',
    [
        F('title_original', 'Semana Ilustrada（《图画周刊》）',
          [('S0068', '《图画周刊》（Semana Ilustrada）上')]),
        F('publication_type', '画报',
          [('S0068', '这家刊物是巴西首批重要的画报之一')]),
        F('year_range', '1860年创刊',
          [('S0068', '创刊于1860年')]),
        F('place', '里约热内卢',
          [('S0068', '《图画周刊》是里约日常生活的博物馆')]),
        F('authors_editors', '弗洛伊斯为其主要漫画作者',
          [('S0068', '他的画常常出现在《图画周刊》（Semana Ilustrada）上')]),
        F('editorial_stance', '在很大程度上步《伦敦新闻画报》的后尘',
          [('S0068', '它在很大程度上也是在步《伦敦新闻画报》的后尘')]),
        F('contents', '记述城市的发展及其居民的风俗习惯，被一位评论家称为里约日常生活的博物馆',
          [('S0068', '《图画周刊》是里约日常生活的博物馆，它记述着这座城市的发展及其居民的风俗习惯')]),
        F('research_boundary', '本条只记其创刊与内容取向，不记其刊期与总期数',
          [('S0068', '创刊于1860年')], 'inferred', '来源只作创刊交代'),
    ],
    '以《伦敦新闻画报》为范本的画报，在殖民地城市充当了"城市自我记录"的工具。'
))

# ── 6. 《走马灯》 ─────────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-laterna-magica-ch15',
    '《走马灯》（A Laterna Mágica）',
    '巴西带插图杂志的早期典范，1844年出现，编辑者为诗人与画家曼努埃尔·阿罗约·波尔图-阿莱格里，插图作者为精于石版画、以漫画著称的拉斐尔·曼德斯·德·卡瓦略，其作品讽刺王室的陈规陋习。',
    [
        F('title_original', 'A Laterna Mágica（《走马灯》）',
          [('S0068', '《走马灯》（A Laterna Mágica）是巴西带插图杂志的早期典范')]),
        F('publication_type', '带插图杂志',
          [('S0068', '是巴西带插图杂志的早期典范')]),
        F('year_range', '1844年',
          [('S0068', '它出现在1844年')]),
        F('authors_editors', '曼努埃尔·阿罗约·波尔图-阿莱格里编辑；拉斐尔·曼德斯·德·卡瓦略插图',
          [('S0068', '编辑者为诗人和画家曼努埃尔·阿罗约·波尔图-阿莱格里（Manuel Araújo Porto-Alegre, 1806—1879年）'),
           ('S0068', '插图作者是拉斐尔·曼德斯·德·卡瓦略（Rafael Mendes de Carvalho, 1817—1870年）')]),
        F('editorial_stance', '插图讽刺王室的陈规陋习',
          [('S0068', '他的作品讽刺了王室的陈规陋习')]),
        F('illustrations', '石版画插图，作者以漫画著称',
          [('S0068', '这是一位精通石版画的艺术家，以漫画著称')]),
        F('research_boundary', '本条只记其创刊与作者，不记其发行范围',
          [('S0068', '《走马灯》（A Laterna Mágica）是巴西带插图杂志的早期典范')],
          'inferred', '来源只作典范性定位'),
    ]
))

# ── 7. 阿格斯蒂尼 ─────────────────────────────
U_.append(U(
    'person', 'designer', 'actor',
    'person-agostini-ch15',
    '安吉洛·阿格斯蒂尼（Ángelo Agostini）',
    '漫画家、记者与编辑，1843—1910年；生于意大利，幼年抵巴西，早年在圣保罗多家杂志发表漫画，移居里约后与《丑角》《O Figaro》《O Mosquito》《里约生活》等刊物合作；1876年创办《图画评论》并任编辑二十年，其间发表讽刺画与系列绘画，包括《As Aventuras de Zê Caipora》。',
    [
        F('name_original', 'Ángelo Agostini',
          [('S0069', '安吉洛·阿格斯蒂尼（Ángelo Agostini, 1843—1910年）')]),
        F('birth_death', '1843—1910年',
          [('S0069', '安吉洛·阿格斯蒂尼（Ángelo Agostini, 1843—1910年）')]),
        F('birthplace', '意大利；幼年抵巴西',
          [('S0069', '阿格斯蒂尼生于意大利，孩提时来到巴西')]),
        F('professional_roles', '漫画家；记者；编辑',
          [('S0069', '漫画家、记者和编辑')]),
        F('employers', '圣保罗多家杂志；里约的《丑角》《O Figaro》《O Mosquito》《里约生活》',
          [('S0069', '他早期在圣保罗的各种杂志上发表过漫画'),
           ('S0069', '如《丑角》（Arlequim）、O Figaro、O Mosquito以及《里约生活》（Vida Fluminense）')]),
        F('major_works', '《图画评论》的讽刺画；《As Aventuras de Nhô Quim》《As Aventuras de Zê Caipora》',
          [('S0069', '这是同名连环画的早期版本'),
           ('S0069', '尤其是As Aventuras de Zê Caipora')]),
        F('research_boundary', '本条只记其办刊与画作，不记其政治立场演变',
          [('S0069', '阿格斯蒂尼一直是它的编辑')], 'inferred', '来源只作业绩交代'),
    ],
    '阿格斯蒂尼一人兼任漫画、记者与编辑，是此期拉美"图文一体"的职业形态。'
))

# ── 8. 《图画评论》 ───────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-revista-ilustrada-ch15',
    '《图画评论》（Revista Ilustrada）',
    '1876年由阿格斯蒂尼创办的巴西画报，共发行20年，他一直是其编辑；刊中除讽刺画外还有成系列的绘画作品，主要竞争者是弗洛伊斯的《巴西画刊》与《新图画周刊》。',
    [
        F('title_original', 'Revista Ilustrada（《图画评论》）',
          [('S0069', '创办于1876年的《图画评论》（Revista Ilustrada）')]),
        F('publication_type', '画报',
          [('S0069', '创办于1876年的《图画评论》（Revista Ilustrada）')]),
        F('year_range', '1876年创刊，发行20年',
          [('S0069', '创办于1876年的《图画评论》（Revista Ilustrada）'),
           ('S0069', '《图画评论》一共发行了20年')]),
        F('authors_editors', '阿格斯蒂尼创办并任编辑',
          [('S0069', '而阿格斯蒂尼一直是它的编辑')]),
        F('contents', '讽刺画与成系列的绘画作品',
          [('S0069', '他不仅发表了讽刺画，还发表过成系列的绘画作品')]),
        F('illustrations', '以图说形式叙事，使不识字者也能看懂',
          [('S0069', '由于采取图说的形式，许多不识字的人也能看得懂')]),
        F('research_boundary', '本条只记其刊行与内容，不记其政治事件报道',
          [('S0069', '《图画评论》一共发行了20年')], 'inferred', '来源只作刊史交代'),
    ]
))

# ── 9. 连环画与不识字读者 ──────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-comic-illiterate-readers-ch15',
    '图说连环画与不识字读者',
    '《里约生活》上连载的《As Aventuras de Nhô Quim》是后来同名连环画的早期版本，表现城乡文化差别并带政治评论；因其采取图说形式，许多不识字的人也能看得懂。',
    [
        F('idea_statement', '图说形式的连载故事使不识字者也能读懂带政治评论的内容',
          [('S0069', '由于采取图说的形式，许多不识字的人也能看得懂')]),
        F('arguments', '故事表现城乡文化的差别，并带有政治评论',
          [('S0069', '这个故事表现了城乡文化的差别，带有政治评论')]),
        F('applications', '《As Aventuras de Nhô Quim》在《里约生活》上连载，是后来同名连环画的早期版本',
          [('S0069', '这是同名连环画的早期版本')]),
        F('research_boundary', '本条只记图说与读者的关系，不追索连环画体裁的起源',
          [('S0069', '许多不识字的人也能看得懂')], 'inferred', '来源只作一句说明'),
    ],
    '识字率低的社会里，图说不是装饰而是通道：这条判断可用以解释后面中国《点石斋画报》与月份牌的流行。'
))

# ── 10. 累西腓的第一个平版印刷所 ────────────────
U_.append(U(
    'event', 'commission', 'context',
    'event-recife-lithography-ch15',
    '累西腓第一家平版印刷所的建立',
    '除里约热内卢之外，巴西北部的累西腓是另一个印刷与商业艺术中心；1834年这里建立了第一个平版印刷所，其他印刷所接踵而至，创建者主要是外国人。',
    [
        F('event_type', '印刷所的建立',
          [('S0070', '1834年，这里建立了第一个平版印刷所')]),
        F('date_range', '1834年',
          [('S0070', '1834年，这里建立了第一个平版印刷所')]),
        F('location', '巴西北部的累西腓',
          [('S0070', '还有一个印刷和商业艺术中心，这就是巴西北部的累西腓')]),
        F('participants', '创建者主要是外国人',
          [('S0070', '创建者主要都是外国人')]),
        F('process', '首所建立后其他印刷所接踵而至，累西腓成为印刷与商业艺术中心',
          [('S0070', '其他印刷所接踵而至')]),
        F('outputs', '累西腓成为巴西另一个印刷与商业艺术中心',
          [('S0070', '还有一个印刷和商业艺术中心，这就是巴西北部的累西腓')]),
        F('research_boundary', '本条只记印刷所的建立与创办者构成，不记各所业务',
          [('S0070', '1834年，这里建立了第一个平版印刷所')], 'inferred',
          '来源只作一句交代'),
    ],
    '印刷业在两座城市分别起步，说明殖民地—帝国时期的巴西已出现区域性的商业艺术中心。'
))

# ── 11. 卡尔与他的平版印刷公司 ─────────────────
U_.append(U(
    'institution', 'firm', 'subject',
    'institution-carls-lithography-ch15',
    '卡尔平版印刷公司（累西腓）',
    '德国人弗里德里希·海因里希·卡尔（1808—1894年）在累西腓经营的平版印刷公司；承担往来信件、公文与正式文件，以及地图、乐谱、肖像和画报等印刷，最重要的一项业务是为巴西北部出产的雪茄等产品创作并印刷商标。',
    [
        F('official_name', '卡尔（Friedrich Heinrich Carls）的平版印刷公司',
          [('S0070', '德国人弗里德里希·海因里希·卡尔（Friedrich Heinrich Carls, 1808—1894年）')]),
        F('founders', '弗里德里希·海因里希·卡尔，德国人',
          [('S0070', '其中的佼佼者是德国人弗里德里希·海因里希·卡尔（Friedrich Heinrich Carls, 1808—1894年）')]),
        F('locations', '巴西北部的累西腓',
          [('S0070', '这就是巴西北部的累西腓')]),
        F('production_lines', '往来信件、公文与正式文件；地图、乐谱、肖像、画报；雪茄等产品的商标',
          [('S0070', '他的平版印刷公司承担了各种印刷工作，如往来信件、公文，以及其正式文件，还有地图、乐谱、肖像和画报等'),
           ('S0070', '公司最重要的一种工作是为产于巴西北部的雪茄烟和其他产品创作和印刷商标')]),
        F('founded', '来源未记公司成立年份，只记1834年该城已有平版印刷所',
          [('S0070', '1834年，这里建立了第一个平版印刷所')], 'not_found',
          scope='来源未给该公司成立年，只给城市首所建立的年份'),
        F('research_boundary', '本条只记其业务范围，不记其设备与雇工',
          [('S0070', '承担了各种印刷工作')], 'inferred', '来源只作业务列举'),
    ],
    '商标成为这家公司最重要的业务，说明商业图像在拉美的需求已足以支撑专门的平版企业。'
))

# ── 12. 商标拼合学院派图像 ─────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-trademark-academic-pastiche-ch15',
    '拉美商标拼合学院派图像',
    '巴西北部卡尔公司所印的商标风格各异，将取自学院派绘画的图像拼合在一起，字体富于装饰感；这一做法与古巴雪茄商标的图像来源同型。',
    [
        F('idea_statement', '拉美商标把学院派绘画的图像拼合起来，再配以装饰性字体',
          [('S0070', '它们将取自学院派绘画的图像拼合在一')]),
        F('arguments', '商标风格各异，字体富于装饰感',
          [('S0071', '起，字体富于装饰感')]),
        F('applications', '卡尔公司为巴西北部雪茄等产品创作并印刷这类商标',
          [('S0070', '为产于巴西北部的雪茄烟和其他产品创作和印刷商标')]),
        F('research_boundary', '本条只记图像来源与拼合手法，不判定各商标的具体出处',
          [('S0070', '这些商标风格各异')], 'inferred', '来源只作风格描述'),
    ],
    '把高雅绘画拆成可拼贴的图像库，是商业图像在缺乏本地图像传统时的通用解法。'
))

# ── 落盘 ──────────────────────────────────────
out = f'{BASE}/extract/batch-03.json'
os.makedirs(os.path.dirname(out), exist_ok=True)
json.dump({'doc_id': DOC, 'batch': 'batch-03', 'units': U_}, open(out, 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

bad = 0
for u in U_:
    probs = []
    for f in u['fields']:
        for e in f['evidence']:
            if e['block'] not in B:
                probs.append((u['id'], f['key'], '块不存在', e['block'])); continue
            if norm_text(e['quote']) not in norm_text(B[e['block']]):
                probs.append((u['id'], f['key'], '引文不符', e['quote'][:24]))
        if f['state'] in ('inferred', 'disputed', 'not_found', 'not_applicable', 'pending'):
            need = {'inferred': 'basis', 'disputed': 'conflict', 'not_found': 'scope',
                    'not_applicable': 'reason', 'pending': 'trigger'}[f['state']]
            if not f.get(need):
                probs.append((u['id'], f['key'], '缺' + need, ''))
        nums = set(re.findall(r'\d[\d,\.]{2,}', f['value']))
        if nums:
            joined = ' '.join(norm_text(e['quote']) for e in f['evidence'])
            for n in nums:
                if n not in joined:
                    probs.append((u['id'], f['key'], '数字', n))
    if probs:
        bad += len(probs)
        print('单元', u['id'], '问题', len(probs))
        for p in probs: print('  ', p)
print('单元', len(U_), '问题合计', bad)

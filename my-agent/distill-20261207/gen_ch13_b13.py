# -*- coding: utf-8 -*-
import json, re, sys, os
sys.path.insert(0, 'tools')
from pipeline import norm_text

DOC = '2026-design-history-ch13-usa-1840-1900'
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

# ── 1. 詹姆斯·戈登·贝内特 ────────────────────────────
U_.append(U(
    'person', 'entrepreneur', 'subject',
    'person-james-gordon-bennett-ch13',
    '詹姆斯·戈登·贝内特',
    '《纽约先驱报》创办者，第一个将新闻图画作为报道一部分的报纸编辑；以足量木版插画强调"报道当天任何地点新闻"的编辑策略，并开启描绘在世人物的先例。',
    [
        F('name_original', 'James Gordon Bennett（詹姆斯·戈登·贝内特）',
          [('S0290', '詹姆斯·戈登·贝内特(James')]),
        F('professional_roles', '报纸编辑；发行人',
          [('S0291', '贝内特试图使他的报纸卓尔不群')]),
        F('major_works', '《纽约先驱报》',
          [('S0291', '的《纽约先驱报》（New York Herald）第一个将新闻图画作为其报道的一部分。')]),
        F('research_boundary', '本条只记其报纸图像策略，不记其生平',
          [('S0291', '贝内特试图使他的报纸卓尔不群')], 'inferred', '来源只作编辑策略'),
    ],
    '贝内特是本章"报纸先于杂志重视图像"论断的主语。'
))

# ── 2. 《纽约先驱报》 ────────────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-new-york-herald-ch13',
    '《纽约先驱报》',
    '分币报纸时代由贝内特主持，第一个将新闻图画作为报道的一部分；1845年刊发第一版全页日报图画描绘杰克逊总统葬礼，并开启描绘在世人物先例，约1850年后停止印图。',
    [
        F('title_original', 'New York Herald',
          [('S0291', '的《纽约先驱报》（New York Herald）第一个将新闻图画作为其报道的一部分。')]),
        F('publication_type', '日报',
          [('S0291', '《纽约先驱报》（New York Herald）')]),
        F('authors_editors', '詹姆斯·戈登·贝内特',
          [('S0290', '詹姆斯·戈登·贝内特(James')]),
        F('year_range', '19世纪30年代分币报纸鼎盛期；1845年首版全页图画',
          [('S0290', '分币报纸在19世纪30年代处于鼎盛时期'),
           ('S0291', '并且在1845年刊发了第一版全页日报图画')]),
        F('contents', '新闻图画；图画故事；在世人物肖像',
          [('S0291', '报纸发展了“图画故事”')]),
        F('illustrations', '木版插画',
          [('S0291', '而且他还以足量的木版插画强调了这种编辑策略。')]),
        F('research_boundary', '本条只记其图像实践与转折，不记发行量',
          [('S0291', '他不再印图片')], 'inferred', '来源只作编辑史叙述'),
    ],
    '《先驱报》的起落说明报纸图片化并非线性进步，而受广告与版面经济的制约。'
))

# ── 3. 报纸图画故事与图片印刷的重启 ──────────────────
U_.append(U(
    'idea', 'theory', 'context',
    'idea-picture-story-newspaper-ch13',
    '报纸的"图画故事"与图片印刷的重启',
    '报纸发展出"图画故事"，1845年首版全页日报图画；1850至80年代首要日报图像很少，把图片新闻让给周刊；80年代普利策《纽约世界报》重启图片印刷以增发行量，公众为之震惊。',
    [
        F('idea_statement', '日报在19世纪中期放弃图像，把图片新闻让给周刊，至80年代才重启',
          [('S0291', '从1850年至19世纪80年代，全国首要的日报报纸刊载的新闻图像都很少，将图片新闻留给了那些周刊')]),
        F('arguments', '贝内特以版面换新闻与广告；普利策以图片换发行量',
          [('S0291', '他不再印图片，因为他倾向于用报纸上的空间刊载更多的新闻和付费广告。'),
           ('S0291', '当约瑟夫·普利策（Joseph Pulitzer）的《纽约世界报》（New York World）在80年代重启图片印刷以增加发行量时')]),
        F('context', '1845年第一版全页日报图画描绘杰克逊总统葬礼',
          [('S0291', '并且在1845年刊发了第一版全页日报图画，描绘安德鲁·杰克逊总统的葬礼。')]),
        F('influence', '公众对图片印刷的重启感到新奇',
          [('S0291', '公众都为之震惊，觉得新奇。')]),
        F('research_boundary', '本条只记日报图像使用的起落，不记各报发行数据',
          [('S0291', '将图片新闻留给了那些周刊')], 'inferred', '来源只作趋势判断'),
    ],
    '这条曲线解释了为何本章的图片新闻主体是周刊而非日报。'
))

# ── 4. 族群报刊的兴起 ────────────────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-ethnic-press-ch13',
    '美国族群报刊的兴起',
    '19世纪后期大规模移民潮（欧洲、中国及世界其他地区）催生锁定特定民族群落的出版物；受众还包括1863年随奴隶制终结获得自由的黑人、墨西哥人与波多黎各人。',
    [
        F('idea_statement', '移民与解放运动催生锁定特定族群的双语与外语报刊',
          [('S0292', '出版物也会锁定特定的民族群落，它们在19世纪后期开始蓬勃发展')]),
        F('arguments', '移民潮来自欧洲、中国及世界其他地区；黑人、墨西哥人、波多黎各人各有其刊',
          [('S0292', '这是由于大规模的移民潮，他们来自欧洲、中国以及世界其他地区。'),
           ('S0292', '还有波多黎各人，很多是在争取从西班牙独立时作为流民生活在纽约的。')]),
        F('context', '1863年奴隶制终结后黑人获得自由',
          [('S0292', '他们在1863年随着奴隶制的终结获得了自由')]),
        F('applications', '中文、阿拉伯文、乌克兰文、希腊文、犹太文、西班牙文与波多黎各文报刊',
          [('S0379', '如乌克兰语的《美国》（Ameryka）、希腊语的《新世界》（Neos Kosmos）和犹太语的《犹太每日新闻》（Yiddishe Tageblat）。')]),
        F('research_boundary', '本条只记族群报刊的成因与语种，不记各刊发行量',
          [('S0292', '出版物也会锁定特定的民族群落')], 'inferred', '来源只作成因说明'),
    ],
    '族群报刊是本章"传播分化"的一面：大众市场之外，还有按语言与身份切分的读者群。'
))

# ── 5. 《金山新闻》 ──────────────────────────────────
U_.append(U(
    'publication', 'journal', 'context',
    'publication-golden-hills-news-ch13',
    '《金山新闻》',
    '50年代早期的中文报纸，文字部分用毛笔书写后以平版印刷复制；后来的中文报纸改用金属活字印刷。',
    [
        F('title_original', 'Golden Hills News（《金山新闻》）',
          [('S0293', '中文报纸《金山新闻》（Golden Hills News）')]),
        F('publication_type', '中文报纸',
          [('S0293', '中文报纸《金山新闻》（Golden Hills News）')]),
        F('year_range', '50年代早期',
          [('S0293', '在50年代早期，中文报纸《金山新闻》（Golden Hills News）的文字部分是用毛笔书写而成的')]),
        F('contents', '以毛笔书写文字，平版印刷复制',
          [('S0293', '的文字部分是用毛笔书写而成的，而后以平版印刷复制')]),
        F('research_boundary', '本条只记其制作方式与年代，不记其编辑内容',
          [('S0293', '中文报纸《金山新闻》（Golden Hills News）')], 'inferred', '来源只作技术说明'),
    ],
    '《金山新闻》说明非拉丁文字报刊必须自行解决字体与制版，这是本章技术条件差异的具体例证。'
))

# ── 6. 《美国之星》 ──────────────────────────────────
U_.append(U(
    'publication', 'journal', 'context',
    'publication-kawkab-amrika-ch13',
    '《美国之星》',
    '第一份阿拉伯文报纸，1892年出现，以阿拉伯字体印刷；该字体须从奥斯曼苏丹处获得，而苏丹此前已下令禁运这些字体。',
    [
        F('title_original', 'Kawkab Amrika（《美国之星》）',
          [('S0293', '第一份阿拉伯文报纸名为《美国之星》（Kawkab Amrika）')]),
        F('publication_type', '阿拉伯文报纸',
          [('S0293', '第一份阿拉伯文报纸名为《美国之星》')]),
        F('year_range', '1892年',
          [('S0379', '出现在1892年。')]),
        F('contents', '以阿拉伯字体印刷',
          [('S0379', '这份报纸以阿拉伯字体印刷')]),
        F('research_boundary', '本条只记其首创地位与字体来源，不记其编辑方针',
          [('S0379', '出版商们只有从奥斯曼土耳其帝国苏丹阿卜杜勒·哈米德二世（Sultan AbdulHamid II）那里才能弄得到。')], 'inferred', '来源只作字体说明'),
    ]
))

# ── 7. 《美国之声》 ──────────────────────────────────
U_.append(U(
    'publication', 'journal', 'context',
    'publication-la-voz-de-america-ch13',
    '《美国之声》',
    '波多黎各语报刊的重要例子，1865年创建于纽约，主要目的是宣扬独立、摆脱西班牙统治。',
    [
        F('title_original', 'La Voz de America（《美国之声》）',
          [('S0380', '创建于1865年的《美国之声》（La Voz de America）是重要的例子。')]),
        F('publication_type', '波多黎各语报刊',
          [('S0380', '在各种波多黎各语的报刊中')]),
        F('place', '纽约',
          [('S0380', '在纽约，波多黎各语出版物的主要目的就是宣扬独立')]),
        F('year_range', '1865年',
          [('S0380', '创建于1865年的《美国之声》（La Voz de America）')]),
        F('editorial_stance', '宣扬独立，摆脱西班牙统治',
          [('S0380', '在纽约，波多黎各语出版物的主要目的就是宣扬独立，摆脱西班牙统治。')]),
        F('research_boundary', '本条只记其创刊与政治立场，不记其编者',
          [('S0380', '创建于1865年的《美国之声》（La Voz de America）是重要的例子。')], 'inferred', '来源只作一句'),
    ]
))

# ── 8. 弗雷德里克·道格拉斯 ───────────────────────────
U_.append(U(
    'person', 'entrepreneur', 'subject',
    'person-frederick-douglass-ch13',
    '弗雷德里克·道格拉斯',
    ' former slave and 黑人解放代言人，1847年起以《北极星》周报开启一系列出版事业，1858年创办强烈反对奴隶制的《道格拉斯月刊》。',
    [
        F('name_original', 'Frederick Douglass（1818—1895年）',
          [('S0380', '弗雷德里克·道格拉斯（Frederick Douglass, 1818—1895年）')]),
        F('professional_roles', '报纸发行人；废奴运动者',
          [('S0380', '他以前是奴隶，也是黑人解放的代言人')]),
        F('major_works', '《北极星》；《道格拉斯月刊》',
          [('S0380', '他以一份名为《北极星》（North Star）的周报起家')]),
        F('research_boundary', '本条只记其出版事业，不记其政治活动全貌',
          [('S0380', '此人开启了一系列始于1847年的出版事业')], 'inferred', '来源只作出版叙述'),
    ],
    '道格拉斯是本章黑人报刊的核心人物，其刊物把废奴政治与新闻业结合。'
))

# ── 9. 《北极星》 ────────────────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-north-star-ch13',
    '《北极星》',
    '道格拉斯1847年起的周报，是其一系列出版事业的起点。',
    [
        F('title_original', 'North Star（《北极星》）',
          [('S0380', '他以一份名为《北极星》（North Star）的周报起家')]),
        F('publication_type', '周报',
          [('S0380', '他以一份名为《北极星》（North Star）的周报起家')]),
        F('authors_editors', '弗雷德里克·道格拉斯',
          [('S0380', '弗雷德里克·道格拉斯（Frederick Douglass, 1818—1895年）')]),
        F('year_range', '1847年起',
          [('S0380', '此人开启了一系列始于1847年的出版事业')]),
        F('editorial_stance', '黑人解放与废奴',
          [('S0380', '也是黑人解放的代言人')]),
        F('research_boundary', '本条只记其创刊与立场，不记各期内容',
          [('S0380', '他以一份名为《北极星》（North Star）的周报起家')], 'inferred', '来源只作一句'),
    ]
))

# ── 10. 《有色美国人杂志》 ───────────────────────────
U_.append(U(
    'publication', 'journal', 'context',
    'publication-colored-american-magazine-ch13',
    '《有色美国人杂志》',
    '1900至1909年的带插图月刊，宣扬黑人在艺术与科学方面的成就；艺术总监为J.亚历山大斯基特。',
    [
        F('title_original', 'The Colored American Magazine',
          [('S0380', '《有色美国人杂志》（The Colored American Magazine, 1900—1909年）是一种带插图的月刊')]),
        F('publication_type', '带插图月刊',
          [('S0380', '是一种带插图的月刊')]),
        F('year_range', '1900至1909年',
          [('S0380', '（The Colored American Magazine, 1900—1909年）')]),
        F('contents', '宣扬黑人在艺术与科学方面的成就，刊登黑人作家写作',
          [('S0380', '几家“种族”刊物宣扬了黑人在艺术和科学方面的成就，同时也刊登黑人作家的写作。')]),
        F('research_boundary', '本条只记其性质、年代与内容取向，不记各期目录',
          [('S0380', '是一种带插图的月刊')], 'inferred', '来源只作说明'),
    ]
))

# ── 11. 《黑人之声》 ─────────────────────────────────
U_.append(U(
    'publication', 'journal', 'context',
    'publication-voice-of-negro-ch13',
    '《黑人之声》',
    '1904至1908年间的刊物，刊登黑人艺术家、插画家、卡通画家、散文家与诗人小约翰·亨利·亚当斯的作品，资金由一位白人出版商提供。',
    [
        F('title_original', 'Voice of the Negro（《黑人之声》）',
          [('S0380', '《黑人 之声》（Voice of the Negro）是一个出现在1904至1908年之间的刊物')]),
        F('publication_type', '文学与政治刊物',
          [('S0380', '是一个出现在1904至1908年之间的刊物')]),
        F('year_range', '1904至1908年',
          [('S0380', '是一个出现在1904至1908年之间的刊物')]),
        F('contents', '刊登黑人艺术家、插画家、卡通画家、散文家与诗人的作品',
          [('S0380', '它刊登了黑人艺术家、插画家、卡通画家、散文家和诗人小约翰·亨利·亚当斯')]),
        F('research_boundary', '本条只记其年代、作者与资金来源，不记各期篇目',
          [('S0380', '尽管其资金是由一位白人出版商提供的')], 'inferred', '来源只作说明'),
    ]
))

# ── 12. 小约翰·亨利·亚当斯 ──────────────────────────
U_.append(U(
    'person', 'designer', 'subject',
    'person-john-henry-adams-ch13',
    '小约翰·亨利·亚当斯',
    '非裔艺术家、插画家、卡通画家、散文家与诗人，为《黑人之声》供稿；在艺术与商业间往来，必要时从纯艺术转至卡通，并力图营造积极的黑人形象以对抗媒体中的消极形象。',
    [
        F('name_original', 'John Henry Adams Jr.（1880—卒年不详）',
          [('S0380', '小约翰·亨利·亚当斯（John Henry Adams Jr., 1880-卒年不详）')]),
        F('professional_roles', '插画家；卡通画家；作家',
          [('S0380', '黑人艺术家、插画家、卡通画家、散文家和诗人')]),
        F('major_works', '《黑人之声》的插画与卡通',
          [('S0380', '它刊登了黑人艺术家、插画家、卡通画家、散文家和诗人小约翰·亨利·亚当斯')]),
        F('research_boundary', '本条只记其画报工作与形象立场，不记其作品全目',
          [('S0380', '亚当斯力图营造一种积极的黑人形象')], 'inferred', '来源只作立场说明'),
    ],
    '亚当斯的"积极形象"策略是本章图像政治的另一面：少数族裔主动争夺自我再现权。'
))

# ── 13. 美国书籍设计的平庸 ──────────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-american-book-design-mediocrity-ch13',
    '19世纪美国书籍设计的平庸',
    '英美两国19世纪图书业均显平庸：英国人喜好的卡斯隆字体在美国也成功，大陆字体优化与狄多点到博多尼的改进未对大众书籍设计造成多大冲击；直到90年代凯姆斯科特与英国私人印刷运动到达美国，书籍设计才改变。',
    [
        F('idea_statement', '19世纪美国大众书籍设计长期平庸，字体改良影响有限',
          [('S0382', '总的来说，19世纪的图书业在美国显得十分平庸，在英国也是这样。')]),
        F('arguments', '卡斯隆字体主导；大陆字体改良与狄多点到博多尼的改进冲击有限',
          [('S0382', '英国人喜好卡斯隆字体，而后它在美国也取得了成功'),
           ('S0382', '并没有对两国大众读者阅读的书籍的设计造成多大冲击')]),
        F('context', '纽约到1850年控制出版业',
          [('S0382', '到1850年时控制了出版业')]),
        F('influence', '90年代凯姆斯科特与私人印刷运动到达美国东西海岸后才改变',
          [('S0382', '直到90年代，威廉·莫里斯的凯姆斯科特印刷所和英国私人印刷运动到达美国东西海岸')]),
        F('research_boundary', '本条只记书籍设计的整体水平与转折，不记各社书目',
          [('S0382', '总的来说，19世纪的图书业在美国显得十分平庸')], 'inferred', '来源只作判断'),
    ],
    '这条判断为后面罗杰斯与阿普迪克的"超越工艺美术"叙事提供了起点。'
))

# ── 14. 《哈珀彩色精装新图版圣经》 ──────────────────
U_.append(U(
    'work', 'graphic', 'subject',
    'work-harpers-illuminated-bible-ch13',
    '《哈珀彩色精装新图版圣经》',
    '1843至1846年间出版，含1600幅历史版画，其中1,400多幅出自查普曼原创；布局拥挤，但规模、精致华丽的彩色封面与54次印数显示出版雄心。',
    [
        F('title_original', "Harper's Illuminated and New Pictorial Bible",
          [('S0383', '《哈珀彩色精装新图版圣经》（Harper\'s Illuminated and New Pictorial Bible）')]),
        F('object_type', '插图版圣经',
          [('S0383', '出版于1843至1846年之间的《哈珀彩色精装新图版圣经》')]),
        F('designers', '约瑟夫·A.亚当斯；约翰·加兹比·查普曼',
          [('S0383', '由画家约瑟夫·A.亚当斯（Joseph A. Adams, 1803—1880年）绘制。')]),
        F('design_date', '1843至1846年',
          [('S0383', '出版于1843至1846年之间')]),
        F('materials', '彩色封面；版画',
          [('S0383', '精致华丽的彩色封面')]),
        F('design_rationale', '以规模与插图数量显示出版雄心，布局拥挤',
          [('S0383', '尽管书的布局像许多19世纪的书籍一样拥挤')]),
        F('procedures', '1600幅历史版画，1,400多幅为查普曼原创',
          [('S0383', '这本书包含1600幅历史版画'),
           ('S0383', '其中1,400多幅出自于约翰·加兹比·查普曼（John Gadsby Chapman, 1808—1889年）的原创。')]),
        F('quantity', '54次印数',
          [('S0383', '以及54次的印数')]),
        F('manufacturers', '哈珀公司',
          [('S0383', '哈珀公司注重书籍的外在品质')]),
        F('instance_boundary', '本条只记1843至1846年版这一部圣经，不记后续版本',
          [('S0383', '出版于1843至1846年之间的《哈珀彩色精装新图版圣经》')]),
        F('research_boundary', '本条只记规模、插图与印数，不记装帧工艺细节',
          [('S0383', '它在这方面出类拔萃')], 'inferred', '来源只作评价'),
    ]
))

# ── 15. 科普蓝和戴公司 ──────────────────────────────
U_.append(U(
    'institution', 'publisher', 'subject',
    'institution-copeland-day-ch13',
    '科普蓝和戴公司',
    '波士顿小型文学印刷所，在美国分销《黄面志》与比亚兹莱插图的《莎乐美》，促进美国对西亚兹莱的接纳；早期书籍多由古德休依凯姆斯科特理念设计，整体策略趋于保守。',
    [
        F('official_name', 'Copeland & Day（科普蓝和戴公司）',
          [('S0384', '如波士顿的科普蓝和戴公司（Copeland & Day）')]),
        F('founded', '来源未记成立年',
          [], 'not_found', scope='来源只记其出版物与设计策略，未记成立年'),
        F('locations', '波士顿',
          [('S0384', '如波士顿的科普蓝和戴公司')]),
        F('production_lines', '文学作品；《黄面志》与《莎乐美》分销',
          [('S0384', '科普蓝和戴公司在美国分销《黄面志》（The Yellow Book）')]),
        F('research_boundary', '本条只记其分销与设计取向，不记书目全目',
          [('S0384', '然而，该公司的整体设计策略却是趋于保守的。')], 'inferred', '来源只作策略评述'),
    ],
    '科普蓝和戴说明美国小型印刷所的"保守"：接受英国范本，但少有自己的版式主张。'
))

# ── 16. 斯通和金博尔公司 ────────────────────────────
U_.append(U(
    'institution', 'publisher', 'subject',
    'institution-stone-kimball-ch13',
    '斯通和金博尔公司',
    '90年代早期由波士顿迁至芝加哥的小型印刷所，由斯通与金博尔领导，吸引叶芝、梅特林克、易卜生、坡与桑塔亚纳等作家；出版《小伙子》并委托布拉德利、罗杰斯作书装。',
    [
        F('official_name', 'Stone & Kimball（斯通和金博尔公司）',
          [('S0384', '芝加哥的斯通和金博尔公司（Stone & Kimball）')]),
        F('founded', '90年代早期迁至芝加哥',
          [('S0385', '斯通和金博尔公司在90年代早期从波士顿迁至芝加哥')]),
        F('locations', '波士顿；芝加哥',
          [('S0385', '斯通和金博尔公司在90年代早期从波士顿迁至芝加哥')]),
        F('founders', '赫伯特·斯通；英戈尔斯·金博尔',
          [('S0385', '领导公司的两位年轻人赫伯特·斯通（Herbert Stone）和英戈尔斯·金博尔（Ingalls Kimball）')]),
        F('production_lines', '文学书籍；《小伙子》杂志',
          [('S0385', '也出版了颇为成功的90年代的“小杂志”（little magazine），名为《小伙子》（The Chap Book）')]),
        F('research_boundary', '本条只记其作者群与出版策略，不记书目',
          [('S0385', '全心全意要把书做得很好')], 'inferred', '来源只作概述'),
    ],
    '斯通和金博尔是本章"小型印刷所提升书籍品质"的核心案例。'
))

# ── 17. 《小伙子》 ──────────────────────────────────
U_.append(U(
    'publication', 'journal', 'context',
    'publication-the-chap-book-ch13',
    '《小伙子》',
    '斯通和金博尔出版的90年代"小杂志"，介绍当时美国与欧洲所有文学与艺术运动，插图包括斯隆、布拉德利、布拉格登的素描版画与比尔博姆的讽刺画。',
    [
        F('title_original', 'The Chap Book（《小伙子》）',
          [('S0385', '名为《小伙子》（The Chap Book）')]),
        F('publication_type', '"小杂志"',
          [('S0385', '也出版了颇为成功的90年代的“小杂志”（little magazine）')]),
        F('publisher', '斯通和金博尔公司',
          [('S0385', '斯通和金博尔公司也出版了')]),
        F('year_range', '19世纪90年代',
          [('S0385', '也出版了颇为成功的90年代的“小杂志”')]),
        F('contents', '介绍当时美国与欧洲的文学和艺术运动',
          [('S0385', '介绍了当时美国和欧洲所有的文学和艺术运动')]),
        F('illustrations', '斯隆、布拉德利、布拉格登的素描与版画；比尔博姆的讽刺画',
          [('S0385', '《小伙子》还刊登了画家约翰·斯隆（John Sloan, 1871—1951年）、威尔·布拉德利（Will Bradley, 1868—1962年）以及克劳德·费耶特·布拉格登（Claude Fayette Bragdon, 1866—1946年）的素描和版画')]),
        F('research_boundary', '本条只记其定位、内容与插图作者，不记各期篇目',
          [('S0385', '名为《小伙子》（The Chap Book）')], 'inferred', '来源只作说明'),
    ],
    '《小伙子》是美国"小杂志"运动的样本：以有限发行量换取版式与内容的自由。'
))

out = {'doc_id': DOC, 'batch': 'batch-13', 'units': U_}
json.dump(out, open(f'{BASE}/extract/batch-13.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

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
for e in err[:40]:
    print(e)

# -*- coding: utf-8 -*-
"""第 14 章 批次 2：加拿大印刷业、字体依赖、木刻与刻版、平版、网版发明。"""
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

# ── 1. 企业家带动的印刷业 ──────────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-entrepreneurial-printing-canada-ch14',
    '个体企业家带动的加拿大印刷业',
    '加拿大印刷业的发展归功于个体企业家：他们把机器带到没有印刷业的地方开业，印广告单与商业材料，有些还创办报纸杂志。',
    [
        F('idea_statement', '印刷业发展归功于把机器带到无印刷业之地的个体企业家',
          [('S0039', '加拿大印刷业的发展归功于一些个体企业家。他们来到没有印刷业的地方，带去了自己的机器，并且在那里开业，提供广告单、传单以及其他商业材料的印刷业务')]),
        F('context', '加拿大第一台手动印刷机1751年从波士顿带到哈利法克斯',
          [('S0039', '加拿大第一台手动印刷机是在1751年从波士顿带到哈利法克斯的')]),
        F('arguments', '用它印出英属北美殖民地首批报纸之一《哈利法克斯公报》，其中含第一则正式广告（黄油出售公告）',
          [('S0039', '人们用它印出了英属北美殖民地的首批报纸之一，即英文的《哈利法克斯公报》（Halifax Gazette）'),
           ('S0039', '除了文字内容之外，该报还包含了第一则正式的广告，这是一份黄油出售公告')]),
        F('influence', '1764年首份双语报纸《魁北克公报》出版，1778年出现最早的法语杂志',
          [('S0039', '1764年，第一份双语报纸《魁北克公报》（Quebec Gazette/Gazette de Québec）出版'),
           ('S0039', '最早的法语杂志《商业与文学公报》（Gazette du Commerce et Literature）出现在1778年')]),
        F('research_boundary', '本条只记印刷业兴起的方式，不记各报的编辑方针',
          [('S0039', '有些还创建了报纸和杂志')], 'inferred', '来源只作行业起源叙述'),
    ],
    '这条说明加拿大的印刷业不是从行会而是从流动的个体设备起家，与第 13 章美国的"艺术指导制度"形成两种路径。'
))

# ── 2. 《哈利法克斯公报》 ──────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-halifax-gazette-ch14',
    '《哈利法克斯公报》',
    '英属北美殖民地首批报纸之一，用 1751 年自波士顿运来的手动印刷机印出；作为正规的英国政府出版物于次年开始发行，并载有第一则正式广告。',
    [
        F('title_original', 'Halifax Gazette（《哈利法克斯公报》）',
          [('S0039', '即英文的《哈利法克斯公报》（Halifax Gazette）')]),
        F('publication_type', '报纸',
          [('S0039', '人们用它印出了英属北美殖民地的首批报纸之一，即英文的《哈利法克斯公报》（Halifax Gazette）')]),
        F('year_range', '印刷机1751年运抵，次年开始发行',
          [('S0039', '加拿大第一台手动印刷机是在1751年从波士顿带到哈利法克斯的'),
           ('S0039', '这份正规的英国政府出版物于次年开始发行')]),
        F('research_boundary', '本条只记其创刊与广告，不记其后续报史',
          [('S0039', '该报还包含了第一则正式的广告')], 'inferred', '来源只作创刊交代'),
    ]
))

# ── 3. 《魁北克公报》 ──────────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-quebec-gazette-ch14',
    '《魁北克公报》',
    '1764年出版的第一份双语报纸，是加拿大双语报刊的起点。',
    [
        F('title_original', 'Quebec Gazette / Gazette de Québec（《魁北克公报》）',
          [('S0039', '第一份双语报纸《魁北克公报》（Quebec Gazette/Gazette de Québec）出版')]),
        F('publication_type', '双语报纸',
          [('S0039', '第一份双语报纸《魁北克公报》（Quebec Gazette/Gazette de Québec）出版')]),
        F('year_range', '1764年',
          [('S0039', '1764年，第一份双语报纸《魁北克公报》（Quebec Gazette/Gazette de Québec）出版')]),
        F('research_boundary', '本条只记其创刊与双语性质，不记其内容',
          [('S0039', '第一份双语报纸')], 'inferred', '来源只作创刊交代'),
    ]
))

# ── 4. 詹姆斯·埃文斯 ─────────────────────────────
U_.append(U(
    'person', 'craftsman', 'subject',
    'person-james-evans-ch14',
    '詹姆斯·埃文斯',
    '卫理公会派牧师与印刷者，1841年印出《克里语音律的赞美诗》；因克里语口语音节没有现成字样，用旧茶叶盒里的铅衬做出单体字块。',
    [
        F('name_original', 'James Evans（1801—1846 年）',
          [('S0039', '它由卫理公会派牧师詹姆斯·埃文斯（James Evans, 1801—1846 年）于 1841 年印刷出版')]),
        F('professional_roles', '卫理公会牧师；印刷者；字块制作者',
          [('S0039', '它由卫理公会派牧师詹姆斯·埃文斯（James Evans, 1801—1846 年）于 1841 年印刷出版')]),
        F('major_works', '《克里语音律的赞美诗》；克里语音节单体字块',
          [('S0039', '如 《克里语音律的赞美诗》（Cree Syllabic Hymn Book）')]),
        F('research_boundary', '本条只记其印刷与制字，不记其传教经历',
          [('S0039', '埃文斯就用他在旧茶叶盒子里找到的铅衬做出单体的字块')], 'inferred', '来源只作技术交代'),
    ]
))

# ── 5. 《克里语音律的赞美诗》 ──────────────────────
U_.append(U(
    'work', 'product', 'subject',
    'work-cree-syllabic-hymn-book-ch14',
    '《克里语音律的赞美诗》',
    '1841年印行的宗教印刷品，为传播教义而制；因克里语口语音节无现成字样，字块由旧茶叶盒的铅衬制成。',
    [
        F('title_original', '《克里语音律的赞美诗》（Cree Syllabic Hymn Book）',
          [('S0039', '如 《克里语音律的赞美诗》（Cree Syllabic Hymn Book）')]),
        F('object_type', '宗教印刷品',
          [('S0039', '但其中也有些是为传播宗教教义的')]),
        F('designers', '詹姆斯·埃文斯',
          [('S0039', '它由卫理公会派牧师詹姆斯·埃文斯（James Evans, 1801—1846 年）于 1841 年印刷出版')]),
        F('design_date', '1841年',
          [('S0039', '于 1841 年印刷出版')]),
        F('materials', '旧茶叶盒中的铅衬制成的单体字块',
          [('S0039', '埃文斯就用他在旧茶叶盒子里找到的铅衬做出单体的字块')]),
        F('design_rationale', '克里语口语音节没有现成字样，故自制字块',
          [('S0039', '由于克里语的口语音节没有现成的字样')]),
        F('instance_boundary', '本条只记这一种赞美诗，不记其他克里语出版物',
          [('S0039', '如 《克里语音律的赞美诗》（Cree Syllabic Hymn Book）')]),
        F('research_boundary', '本条只记字块来源与用途，不记其译本流传',
          [('S0039', '为传播宗教教义的')], 'inferred', '来源只作出版目的'),
    ],
    '这是本章唯一一件"为无文字语言造字"的设计案例，字块材料本身就是殖民物资的再利用。'
))

# ── 6. 字体依赖国外 ───────────────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-canadian-type-dependence-ch14',
    '加拿大字体长期依赖国外',
    '早年所有字体设计都来自国外；加拿大第一种字体卡蒂亚直到1967年才设计出来，多伦多铸字厂也只是分配美国铸模。',
    [
        F('idea_statement', '早年加拿大所用字体设计全部来自国外',
          [('S0040', '是加拿大最早的字体生产商之一，而当时所有的字体设计都来自国外')]),
        F('context', '蒙特利尔铸字厂创建于19世纪30年代，是最早的字体生产商之一',
          [('S0040', '蒙特利尔铸字厂（Montreal Type Foundry）创建于19世纪30年代')]),
        F('arguments', '1887年印刷中心由蒙特利尔移至多伦多，多伦多铸字厂把美国铸模分配到各地分厂',
          [('S0040', '到了1887年，加拿大的印刷中心已从蒙特利尔移至多伦多；同年，这里创建了多伦多铸字厂，它将美国铸模分配到全国各地的分厂')]),
        F('influence', '加拿大第一种字体卡蒂亚直到1967年才设计出来',
          [('S0040', '事实上，加拿大的第一种字体卡蒂亚字体直到1967年才设计出来')]),
        F('research_boundary', '本条只记字体来源的依赖，不记铸字厂的经营',
          [('S0040', '而当时所有的字体设计都来自国外')], 'inferred', '来源只作依赖判断'),
    ]
))

# ── 7. 蒙特利尔铸字厂 ─────────────────────────────
U_.append(U(
    'institution', 'firm', 'subject',
    'institution-montreal-type-foundry-ch14',
    '蒙特利尔铸字厂',
    '19世纪30年代创建，加拿大最早的字体生产商之一；当时所有字体设计均来自国外。',
    [
        F('official_name', 'Montreal Type Foundry（蒙特利尔铸字厂）',
          [('S0040', '蒙特利尔铸字厂（Montreal Type Foundry）创建于19世纪30年代')]),
        F('founded', '19世纪30年代',
          [('S0040', '创建于19世纪30年代')]),
        F('production_lines', '活字铸造',
          [('S0040', '是加拿大最早的字体生产商之一')]),
        F('research_boundary', '本条只记其创立与业务，不记其字模来源',
          [('S0040', '而当时所有的字体设计都来自国外')], 'inferred', '来源只作行业地位'),
    ]
))

# ── 8. 多伦多铸字厂 ───────────────────────────────
U_.append(U(
    'institution', 'firm', 'subject',
    'institution-toronto-type-foundry-ch14',
    '多伦多铸字厂',
    '1887年印刷中心移至多伦多时创建，把美国铸模分配到全国各地分厂。',
    [
        F('official_name', '多伦多铸字厂',
          [('S0040', '同年，这里创建了多伦多铸字厂')]),
        F('founded', '1887年',
          [('S0040', '到了1887年，加拿大的印刷中心已从蒙特利尔移至多伦多；同年，这里创建了多伦多铸字厂')]),
        F('locations', '多伦多',
          [('S0040', '到了1887年，加拿大的印刷中心已从蒙特利尔移至多伦多')]),
        F('production_lines', '分配美国铸模至全国分厂',
          [('S0040', '它将美国铸模分配到全国各地的分厂')]),
        F('research_boundary', '本条只记其成立与分销方式，不记其产品目录',
          [('S0040', '它将美国铸模分配到全国各地的分厂')], 'inferred', '来源只作业务说明'),
    ]
))

# ── 9. 约翰·阿伦森 ───────────────────────────────
U_.append(U(
    'person', 'craftsman', 'subject',
    'person-john-allanson-ch14',
    '约翰·阿伦森',
    '加拿大木刻家，比尤伊克的学生；1852年办《英美杂志》与《加拿大杂志》两种画报，主要使用木版。',
    [
        F('name_original', 'John Allanson（1800—1859年）',
          [('S0041', '其中一位名叫约翰·阿伦森（John Allanson, 1800—1859年）')]),
        F('professional_roles', '木刻家；画报创办人',
          [('S0041', '是木刻家托马斯·比尤伊克（Thomas Bewick）的学生')]),
        F('teachers', '托马斯·比尤伊克',
          [('S0041', '是木刻家托马斯·比尤伊克（Thomas Bewick）的学生')]),
        F('major_works', '《英美杂志》；《加拿大杂志》',
          [('S0041', '1852年，阿伦森办了两种画报，主要使用木版，它们是《英美杂志》（Anglo-American Magazine）和《加拿大杂志》（Canadian Journal）')]),
        F('research_boundary', '本条只记其画报与师承，不记其插图作品细目',
          [('S0041', '阿伦森办了两种画报')], 'inferred', '来源只作经历交代'),
    ]
))

# ── 10. 弗雷德里克·布里格登 ────────────────────────
U_.append(U(
    'person', 'craftsman', 'subject',
    'person-frederick-brigden-ch14',
    '弗雷德里克·布里格登',
    '英国木刻家，师从比尤伊克的弟子林登学白线雕，并在沃津曼大学向拉斯金学素描；1872年迁加，1877年建多伦多刻版公司。',
    [
        F('name_original', 'Frederick Brigden Sr.（1841—1917年）',
          [('S0041', '弗雷德里克·布里格登（Frederick Brigden Sr., 1841—1917年）')]),
        F('professional_roles', '木刻家；刻版公司创办人',
          [('S0041', '于1877年在那里建立了多伦多刻版公司')]),
        F('teachers', 'W.J.林登（白线雕）；约翰·拉斯金（素描）',
          [('S0041', '他曾在伦敦师从比尤伊克的弟子W.J.林登（Bewick\'s disciple W.J. Linton），学到了白线雕技术'),
           ('S0041', '布里格登也曾在沃津曼大学向约翰·拉斯金学习素描')]),
        F('major_works', '多伦多刻版公司',
          [('S0041', '于1877年在那里建立了多伦多刻版公司')]),
        F('research_boundary', '本条只记其训练与公司，不记其为各刊所作版画',
          [('S0041', '拉斯 金关于艺术工匠而非美术家的观念对他影响很深')], 'inferred', '来源只作影响交代'),
    ]
))

# ── 11. 多伦多刻版公司 ────────────────────────────
U_.append(U(
    'institution', 'firm', 'subject',
    'institution-toronto-engraving-co-ch14',
    '多伦多刻版公司',
    '布里格登1877年创办，雇用当地艺术家供稿、雕刻师刻成木版或转金属版；后采用摄影与照相凸版并设印刷部。',
    [
        F('official_name', '多伦多刻版公司',
          [('S0041', '于1877年在那里建立了多伦多刻版公司')]),
        F('founded', '1877年',
          [('S0041', '于1877年在那里建立了多伦多刻版公司')]),
        F('founders', '弗雷德里克·布里格登',
          [('S0041', '布里格登和家人于1872年迁往加拿大，于1877年在那里建立了多伦多刻版公司')]),
        F('production_lines', '木版与金属版雕刻；照相凸版；印刷',
          [('S0041', '公司雇用了许多当地艺术家，由他们提供绘画，再由公司的雕刻师刻成木版或转至金属版'),
           ('S0046', '弗雷德里克·布里格登（Frederick Brigden）采用了最新的复制技术，包括摄影和照相凸版印刷')]),
        F('research_boundary', '本条只记其业务与技术，不记其客户名录',
          [('S0041', '公司雇用了许多当地艺术家，由他们提供绘画')], 'inferred', '来源只作业务说明'),
    ]
))

# ── 12. 《风景如画的加拿大》 ────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-picturesque-canada-ch14',
    '《风景如画的加拿大》',
    '以木版为主要印刷媒介的画报，被认为是那个时代最为雄心勃勃的刊物；1882至1884年成系列发行，后出两卷本。',
    [
        F('title_original', 'Picturesque Canada（《风景如画的加拿大》）',
          [('S0042', '木版也是《风景如画的加拿大》（Picturesque Canada）的主要印刷媒介')]),
        F('publication_type', '画报',
          [('S0042', '这本杂志被认为是那个时代最为雄心勃勃的刊物')]),
        F('year_range', '1882年至1884年成系列发行',
          [('S0042', '它在1882年至1884年之间成系列发行，后来又以两卷本发行')]),
        F('research_boundary', '本条只记其出版形式与插图来源，不记各期篇目',
          [('S0042', '最终大多数被选中的投稿人仍是美国人，这是因为人们认为他们在刻版工艺上更为娴熟')], 'inferred', '来源只作出版交代'),
    ]
))

# ── 13. 卢修斯·奥布莱恩 ───────────────────────────
U_.append(U(
    'person', 'designer', 'subject',
    'person-lucius-obrien-ch14',
    '卢修斯·李察·奥布莱恩',
    '多伦多画家与木刻家，《风景如画的加拿大》美术编辑，并成为加拿大皇家美术学院首任校长。',
    [
        F('name_original', "Lucius Richard O'Brien（1832—1899年）",
          [('S0042', "卢修斯·李察·奥布莱恩（Lucius Richard O'Brien, 1832—1899年）")]),
        F('professional_roles', '画家；木刻家；美术编辑；美术学院校长',
          [('S0042', '它的美术编辑是多伦多画家和木刻家卢修斯·李察·奥布莱恩')]),
        F('major_works', '《风景如画的加拿大》美术编辑；加拿大皇家美术学院首任校长',
          [('S0042', '他还成为加拿大皇家美术学院的首任校长')]),
        F('research_boundary', '本条只记其编辑与校长身份，不记其绘画作品',
          [('S0042', '它的美术编辑是多伦多画家和木刻家')], 'inferred', '来源只作职务交代'),
    ]
))

# ── 14. 安森·麦基姆 ───────────────────────────────
U_.append(U(
    'person', 'entrepreneur', 'subject',
    'person-anson-mckim-ch14',
    '安森·麦基姆',
    '加拿大第一个广告代理公司的创办人；1889年因报纸广告增多而在蒙特利尔开办A.麦基姆公司，其早期成功靠的是在报纸上安插广告而非稿件与插图。',
    [
        F('name_original', 'Anson McKim（1855—1917年）',
          [('S0046', '这促使安森·麦基姆（Anson McKim, 1855—1917年）创建了加拿大第一个广告代理公司')]),
        F('professional_roles', '广告代理商；公司创办人',
          [('S0046', '创建了加拿大第一个广告代理公司')]),
        F('major_works', 'A.麦基姆公司',
          [('S0046', '最早叫作A.麦基姆公司（A. McKim and Company）')]),
        F('research_boundary', '本条只记其公司与经营方式，不记其后代理业务',
          [('S0046', '他靠的不是激动人心的稿件和插图，而是在报纸上安插广告')], 'inferred', '来源只作经营方式说明'),
    ]
))

# ── 15. A.麦基姆公司 ──────────────────────────────
U_.append(U(
    'institution', 'agency', 'subject',
    'institution-a-mckim-ch14',
    'A.麦基姆公司',
    '加拿大第一个广告代理公司，1889年设于蒙特利尔；早期业务核心是在报纸上安插广告。',
    [
        F('official_name', 'A. McKim and Company（A.麦基姆公司）',
          [('S0046', '最早叫作A.麦基姆公司（A. McKim and Company）')]),
        F('founded', '1889年',
          [('S0046', '到了1889年，报纸刊载的广告增多，这促使安森·麦基姆（Anson McKim, 1855—1917年）创建了加拿大第一个广告代理公司')]),
        F('founders', '安森·麦基姆',
          [('S0046', '这促使安森·麦基姆（Anson McKim, 1855—1917年）创建了加拿大第一个广告代理公司')]),
        F('locations', '蒙特利尔',
          [('S0046', '它位于蒙特利尔')]),
        F('production_lines', '报纸广告代理',
          [('S0046', '他靠的不是激动人心的稿件和插图，而是在报纸上安插广告')]),
        F('research_boundary', '本条只记其成立与业务，不记其后的合并',
          [('S0046', '创建了加拿大第一个广告代理公司')], 'inferred', '来源只作首创地位'),
    ]
))

# ── 16. 多伦多平版印刷公司 ────────────────────────
U_.append(U(
    'institution', 'firm', 'subject',
    'institution-toronto-lithographing-ch14',
    '多伦多平版印刷公司',
    '加拿大最大的平版印刷企业，19世纪90年代成为北美最先进者之一；除为画报工作外自出版版画，美术部雇用加拿大最优秀的画家。',
    [
        F('official_name', 'Toronto Lithographing Company（多伦多平版印刷公司）',
          [('S0047', '最大的使用这种技术的公司是多伦多平版印刷公司（Toronto Lithographing Company）')]),
        F('production_lines', '石版画；画报印刷；自出版版画；广告海报',
          [('S0047', '除了为一些画报工作外，公司还出版自己的版画')]),
        F('key_persons', 'W.D.布罗切；威廉·本戈；J.D.凯利；C.W.杰弗里斯；J.E.H.麦克唐纳',
          [('S0047', '包括首席插画师W.D.布罗切（W.D.Blatchly, 1838—1903年）')]),
        F('research_boundary', '本条只记其业务与画师阵容，不记其具体印品',
          [('S0047', '它到了19世纪90年代已成为北美最先进的平版印刷企业之一')], 'inferred', '来源只作行业地位'),
    ]
))

# ── 17. 仿柯里尔和艾伍兹的自出版版画 ──────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-canadian-lithography-currier-model-ch14',
    '仿柯里尔和艾伍兹的加拿大石版画',
    '多伦多平版印刷公司除为画报工作外自出版版画，很像美国的柯里尔和艾伍兹；其美术部雇用本国最优秀的画家。',
    [
        F('idea_statement', '加拿大平版企业自出版版画，模式近似美国柯里尔和艾伍兹',
          [('S0047', '公司还出版自己的版画，这很像美国的柯里尔和艾伍兹公司（Currier and Ives）')]),
        F('context', '其美术部雇用了加拿大最优秀的画家',
          [('S0047', '它的美术部雇用了加拿大最优秀的画家')]),
        F('arguments', '首席插画师布罗切的战争场面以石版画形式流传各地',
          [('S0047', '他的战争场面的绘画以石版画的形式流传各地')]),
        F('influence', '本戈、凯利、杰弗里斯与麦克唐纳等均曾为其工作',
          [('S0047', '其他为公司工作的艺术家包括威廉·本戈（William Bengough, 1863—1932年）')]),
        F('research_boundary', '本条只记自出版模式与画师，不记单幅版画的流通量',
          [('S0047', '公司还出版自己的版画')], 'inferred', '来源只作模式比较'),
    ]
))

# ── 18. 网版技术在加拿大 ──────────────────────────
U_.append(U(
    'procedure', 'printing', 'subject',
    'procedure-halftone-canada-ch14',
    '网版技术的加拿大发明',
    '以不同纯度的小点模拟连续色调图像：图像透过丝网拍照转为点状图案，再转到印版；1869年由德巴拉茨与莱戈引入《加拿大新闻画报》。',
    [
        F('action_name', '透过丝网拍照，把连续色调转为点状图案后制版',
          [('S0048', '在网版印刷中，图像要透过丝网拍照，以将其转化为点状图案，而后再转到印版之上')]),
        F('purpose', '模拟连续色调图像以供印刷',
          [('S0048', '这是一种能够通过使用不同纯度的小点来模拟连续色调图像的新技术')]),
        F('inputs', '连续色调图像；丝网；印版',
          [('S0048', '图像要透过丝网拍照')]),
        F('steps', '丝网拍照；转为点状图案；转到印版；印刷',
          [('S0048', '以将其转化为点状图案，而后再转到印版之上')]),
        F('outputs', '1869年《加拿大新闻画报》上的首批网版插图',
          [('S0048', '于1869年将网版插图引入他的杂志《加拿大新闻画报》（Canadian Illustrated News）')]),
        F('research_boundary', '本条只记工序与首用，不记其在美国的后续改进',
          [('S0048', '当然，网版技术是加拿大人的发明')], 'inferred', '来源只作发明归属'),
    ],
    '这条把第 13 章"网版工序是美国发明"的默认说法纠正为加拿大起源，是两章之间必须对齐的一处。'
))

# ── 19. 德巴拉茨 ─────────────────────────────────
U_.append(U(
    'person', 'entrepreneur', 'subject',
    'person-desbarats-ch14',
    '乔治·爱德华·德巴拉茨',
    '加拿大出版者，与刻版师莱戈合作于1869年把网版插图引入《加拿大新闻画报》；1871年起另出法文版《民意》。',
    [
        F('name_original', 'Georges-Édouard Desbarats（1838—1893年）',
          [('S0048', '乔治·爱德华·德巴拉茨（Georges-Édouard Desbarats, 1838—1893年）')]),
        F('professional_roles', '出版者；印刷商',
          [('S0048', '德巴拉茨开始出版《加拿大新闻画报》的法国版本《民意》（L\'Opinion Publique）杂志')]),
        F('major_works', '《加拿大新闻画报》；《民意》',
          [('S0048', '于1869年将网版插图引入他的杂志《加拿大新闻画报》（Canadian Illustrated News）')]),
        F('research_boundary', '本条只记其刊物与网版引入，不记其印刷厂经营',
          [('S0048', '德巴拉茨开始出版《加拿大新闻画报》的法国版本')], 'inferred', '来源只作出版交代'),
    ]
))

# ── 20. 威廉·莱戈 ────────────────────────────────
U_.append(U(
    'person', 'craftsman', 'subject',
    'person-william-leggo-ch14',
    '威廉·莱戈',
    '加拿大刻版师，与德巴拉茨合作于1869年将网版插图引入《加拿大新闻画报》。',
    [
        F('name_original', 'William Leggo（1830—1915年）',
          [('S0048', '与刻版师威廉·莱戈（William Leggo, 1830—1915年）合作')]),
        F('professional_roles', '刻版师',
          [('S0048', '与刻版师威廉·莱戈（William Leggo, 1830—1915年）合作')]),
        F('major_works', '《加拿大新闻画报》的网版插图',
          [('S0048', '于1869年将网版插图引入他的杂志《加拿大新闻画报》（Canadian Illustrated News）')]),
        F('research_boundary', '本条只记其网版合作，不记其专利',
          [('S0048', '与刻版师威廉·莱戈（William Leggo, 1830—1915年）合作')], 'inferred', '来源只作合作交代'),
    ]
))

# ── 21. 《加拿大新闻画报》 ─────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-canadian-illustrated-news-ch14',
    '《加拿大新闻画报》',
    '蒙特利尔出版、格局追随《伦敦新闻画报》的画报，是第一个带有印刷照片的加拿大出版物；1869年引入网版插图，1871年另出法文版《民意》。',
    [
        F('title_original', 'Canadian Illustrated News（《加拿大新闻画报》）',
          [('S0048', '于1869年将网版插图引入他的杂志《加拿大新闻画报》（Canadian Illustrated News）')]),
        F('publication_type', '画报',
          [('S0048', '它是第一个带有 印刷照片的加拿大出版物')]),
        F('year_range', '1869年引入网版插图',
          [('S0048', '于1869年将网版插图引入他的杂志《加拿大新闻画报》（Canadian Illustrated News）')]),
        F('research_boundary', '本条只记其技术与版面格局，不记各期篇目',
          [('S0048', '其格局追随先前的《伦敦新闻画报》（Illustrated LondonNews）')], 'inferred', '来源只作格局说明'),
    ]
))

out = {'doc_id': DOC, 'batch': 'batch-02', 'units': U_}
os.makedirs(f'{BASE}/extract', exist_ok=True)
json.dump(out, open(f'{BASE}/extract/batch-02.json', 'w', encoding='utf-8'),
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

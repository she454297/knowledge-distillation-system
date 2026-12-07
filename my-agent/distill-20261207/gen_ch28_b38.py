# -*- coding: utf-8 -*-
"""第 28 章 · 批次 38：广告插画师群与广告—杂志共生关系（S0377–S0379）。"""
import sys; sys.path.insert(0, '.')
from chlib import ctx, U, finish

DOC = '2026-design-history-ch28-usa'
F, B = ctx(DOC)
U_ = []

# ── 1. 科尔斯·菲利普斯 ─────────────
U_.append(U('person', 'designer', 'actor',
    'person-coles-phillips-ch28',
    '科尔斯·菲利普斯（Coles Phillips）',
    '以描绘留着短发、衣着暴露的女郎闻名的插画家，用该形象推销裤袜和许多平凡商品。',
    [
        F('name_original', 'Coles Phillips',
          [('S0377', '科尔斯·菲利普斯（Coles Phillips, 1880—1927）')]),
        F('professional_roles', '插画家；以描绘短发女郎闻名',
          [('S0377', '科尔斯·菲利普斯（Coles Phillips, 1880—1927）擅长描绘留着短发、衣着暴露的女郎')]),
        F('major_works', '描绘留着短发、衣着暴露的女郎，推销裤袜以及很多平凡的商品',
          [('S0377', '擅长描绘留着短发、衣着暴露的女郎，她推销裤袜以及很多平凡的商品')]),
        F('birth_death', '1880—1927',
          [('S0377', '科尔斯·菲利普斯（Coles Phillips, 1880—1927）')]),
        F('research_boundary', '本章未记其完整客户名单',
          [('S0377', '科尔斯·菲利普斯（Coles Phillips, 1880—1927）')],
          state='not_found', scope='完整客户名单未见于本章'),
    ],
    '他代表以固定人物类型建立识别度的广告插画。',
    '完整客户名单需另查。'))

# ── 2. 克拉伦斯·安德伍德 ─────────────
U_.append(U('person', 'designer', 'actor',
    'person-clarence-underwood-ch28',
    '克拉伦斯·安德伍德（Clarence Underwood）',
    '选用娴静而非大胆的模特，销售伍德伯里和棕榄香皂的插画家。',
    [
        F('name_original', 'Clarence Underwood',
          [('S0377', '克拉伦斯·安德伍德（Clarence Underwood, 1871—1929）')]),
        F('professional_roles', '广告插画家',
          [('S0377', '克拉伦斯·安德伍德（Clarence Underwood, 1871—1929）选用的娴静的模特')]),
        F('major_works', '选用娴静的模特销售伍德伯里和棕榄香皂',
          [('S0377', '选用的娴静的模特不那么大胆，但仍有足够的吸引力以销售伍德伯里和棕榄香皂')]),
        F('birth_death', '1871—1929',
          [('S0377', '克拉伦斯·安德伍德（Clarence Underwood, 1871—1929）')]),
        F('research_boundary', '本章未记其完整客户名单',
          [('S0377', '克拉伦斯·安德伍德（Clarence Underwood, 1871—1929）')],
          state='not_found', scope='完整客户名单未见于本章'),
    ],
    '他以较含蓄的女性形象区别于菲利普斯的路径。',
    '完整客户名单需另查。'))

# ── 3. 阿尔伯特·施特勒 ─────────────
U_.append(U('person', 'designer', 'actor',
    'person-albert-staehle-ch28',
    '阿尔伯特·施特勒（Albert Staehle）',
    '擅长画动物的多才多艺艺术家，其奶牛图像引发波顿"埃尔西奶牛运动"，1944年创作最早"护林熊"海报。',
    [
        F('name_original', 'Albert Staehle',
          [('S0377', '阿尔伯特·施特勒（Albert Staehle, 1899—1974）')]),
        F('professional_roles', '多才多艺的艺术家，擅长画动物',
          [('S0377', '尽管擅长画动物，但也是一位多才多艺的艺术家')]),
        F('major_works', '绘制奶牛用一瓶波顿牛奶喂养牛犊的图像，导致波顿"埃尔西奶牛运动"；1944年创作最早的"护林熊"海报',
          [('S0377', '他绘制的奶牛用一瓶波顿牛奶喂养牛犊的图像导致了波顿的“埃尔西奶牛运动”'),
           ('S0377', '施特勒 1944 年还创作了最早的“护林熊”')]),
        F('birth_death', '1899—1974',
          [('S0377', '阿尔伯特·施特勒（Albert Staehle, 1899—1974）')]),
        F('research_boundary', '本章未记其完整作品',
          [('S0377', '阿尔伯特·施特勒（Albert Staehle, 1899—1974）')],
          state='not_found', scope='完整作品未见于本章'),
    ],
    '他创造了两个延续多年的美国广告形象。',
    '完整作品需另查。'))

# ── 4. 露西尔·帕特森·马什 ─────────────
U_.append(U('person', 'designer', 'actor',
    'person-lucille-patterson-marsh-ch28',
    '露西尔·帕特森·马什（Lucille Patterson Marsh）',
    '专门为家电制造商工作的女性广告插画师，向妇女的家庭购物冲动和烹饪能力提出诉求。',
    [
        F('name_original', 'Lucille Patterson Marsh',
          [('S0378', '露西尔·帕特森·马什（Lucille Patterson Marsh, 1890—?）')]),
        F('professional_roles', '女性广告插画师，专门为家电制造商工作',
          [('S0378', '广告业的女性插画师有露西尔·帕特森·马什'),
           ('S0378', '马什专门为家电制造商工作')]),
        F('major_works', '为家电制造商创作广告，向妇女的家庭购物冲动和烹饪能力提出诉求',
          [('S0378', '马什专门为家电制造商工作，试图向妇女的家庭购物冲动和她们的烹饪能力提出诉求')]),
        F('birth_death', '1890—?',
          [('S0378', '露西尔·帕特森·马什（Lucille Patterson Marsh, 1890—?）')]),
        F('research_boundary', '本章未记其具体作品',
          [('S0378', '马什专门为家电制造商工作')],
          state='not_found', scope='具体作品未见于本章'),
    ],
    '她代表面向女性家庭消费的广告插画分工。',
    '具体作品需另查。'))

# ── 5. 罗斯·奥尼尔 ─────────────
U_.append(U('person', 'designer', 'actor',
    'person-rose-oneill-ch28',
    "罗斯·奥尼尔（Rose O'Neill）",
    '擅长表现腼腆孩子的女性广告插画师，"丘比特娃娃"也许是第一款被单独做成商品的广告形象。',
    [
        F('name_original', "Rose O'Neill",
          [("S0378", "罗斯·奥尼尔（Rose O'Neill, 1875—1944）")]),
        F('professional_roles', '女性广告插画师，擅长表现腼腆的孩子',
          [('S0378', '而奥尼尔擅长表现腼腆的孩子')]),
        F('major_works', '为吉露果冻、家乐氏和奥克多公司创作以腼腆孩子为形象的广告；"丘比特娃娃"也许是第一款被单独做成商品的广告形象',
          [('S0378', '他们的形象被吉露果冻、家乐氏和奥克多（Oxydol）公司采用'),
           ('S0378', '奥尼尔在她的一些广告中使用的“丘比特娃娃”，也许是第一款被单独做成商品的广告形象')]),
        F('birth_death', '1875—1944',
          [("S0378", "罗斯·奥尼尔（Rose O'Neill, 1875—1944）")]),
        F('research_boundary', '本章未记其完整作品',
          [('S0378', '而奥尼尔擅长表现腼腆的孩子')],
          state='not_found', scope='完整作品未见于本章'),
    ],
    '她把广告形象延伸为可独立销售的商品。',
    '完整作品需另查。'))

# ── 6. 尼萨·麦克梅恩 ─────────────
U_.append(U('person', 'designer', 'actor',
    'person-neysa-mcmein-ch28',
    '尼萨·麦克梅恩（Neysa McMein）',
    '把妇女画得比传统形象更有深度的女性插画师，1936年为通用磨坊创作"贝蒂妙厨"形象。',
    [
        F('name_original', 'Neysa McMein',
          [('S0378', '尼萨·麦克梅恩（Neysa McMein, 1888—1949）')]),
        F('professional_roles', '女性广告插画师',
          [('S0378', '和尼萨·麦克梅恩（Neysa McMein, 1888—1949）')]),
        F('major_works', '把妇女画成埃及公主、护士或社会名流；1936年为通用磨坊食品公司创作"贝蒂妙厨"形象并多年持续更新商标',
          [('S0378', '她将她们在棕榄香皂和其他一些重要顾客的广告上画成埃及公主、护士或社会名流'),
           ('S0378', '1936年，她为通用磨坊食品公司创作了“贝蒂妙厨”的形象，并且多年持续更新这个商标')]),
        F('birth_death', '1888—1949',
          [('S0378', '尼萨·麦克梅恩（Neysa McMein, 1888—1949）')]),
        F('research_boundary', '本章未记其完整作品',
          [('S0378', '尼萨·麦克梅恩（Neysa McMein, 1888—1949）')],
          state='not_found', scope='完整作品未见于本章'),
    ],
    '她以更有深度的女性形象改造了广告人物类型。',
    '完整作品需另查。'))

# ── 7. 广告与杂志的共生关系 ─────────────
U_.append(U('idea', 'theory', 'subject',
    'idea-advertising-magazine-interdependence-ch28',
    '广告与杂志的共生关系',
    '大部分广告发表在流通广泛的杂志上，广告实际上支撑了杂志出版，插画师在两个世界之间流通。',
    [
        F('idea_statement', '广告与杂志两个世界联系非常紧密：大部分广告发表在流通广泛的杂志上，而广告实际上支撑了杂志出版；插画师在两个世界之间流通',
          [('S0379', '这两个世界事实上联系非常紧密，因为大部分广告会发表在流通广泛的杂志上，而广告实际上支撑了杂志出版'),
           ('S0379', '他们在两次世界大战之间的日子里，在广告和杂志两个世界之间流通')]),
        F('influence', '为《星期六晚邮报》设计封面拓宽了艺术家的公众认知度，实际上也提升了他们在广告业中的地位',
          [('S0379', '为《星期六晚邮报》设计的封面拓宽了艺术家的公众认知度，实际上也提升了他们在广告业中的地位')]),
        F('research_boundary', '本章未记广告收入占比',
          [('S0379', '而广告实际上支撑了杂志出版')],
          state='not_found', scope='广告收入占比未见于本章'),
    ],
    '它解释了本章插画师跨广告与封面两界执业的结构条件。',
    '广告收入占比需另查。'))

finish(DOC, 'batch-38', U_, B)

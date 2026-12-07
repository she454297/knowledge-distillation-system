# -*- coding: utf-8 -*-
"""ch37 细卡 batch-k03：日本《漫画》杂志／美国战时刊物与广告（4 块 S0396–S0434）"""
from genlib import G, idea, save
from chlib import U

DOC = '2026-design-history-ch37-wwii'
g = G(DOC)
B = 'batch-k03'
units = []


def I(uid, title, desc, cites, keys, sig=''):
    units.append(idea(g, B, uid, title, desc, cites, keys=keys, sig=sig))


def ENT(t, sub, uid, title, desc, fields, sig='', qs=''):
    fields = list(fields)
    if not any(f['key'] == 'research_boundary' for f in fields):
        ev = [(fields[0]['evidence'][0]['block'], fields[0]['evidence'][0]['quote'])] if fields else []
        fields.append(g.F('research_boundary', '本章未记该项的完整信息', ev,
                          state='not_found', scope='本章该主题相关块'))
    units.append(U(t, sub, 'subject', uid, title, desc, fields, sig, qs))


# ── S0396 日本《漫画》月刊 ──
ENT('publication', 'journal', 'pub-manga-magazine-ch37',
    '《漫画》月刊',
    '1940年11月由支持新秩序的“新漫画家协会”创办，刊卡通、漫画与文章，获政府信息局支持，1941年取得帝国统治援助协会宣传部出版许可；编辑为漫画家近藤日出造（1908—1979），此前在《东京顽童》与《读卖新闻》发表漫画，并负责该刊多数封面与双页彩页。杂志以漫画攻击嘲笑敌国领袖罗斯福、丘吉尔与蒋介石，随战局不利渐将其妖魔化，甚至画成人面兽身；日本漫画家亦制作投向澳大利亚的宣传单页。',
    [g.f('title_original', '《漫画》', [('S0396', '开始出版卡通、 漫画和文章月刊《漫画》')]),
     g.f('publication_type', '宣传漫画月刊', [('S0396', '开始出版卡通、 漫画和文章月刊')]),
     g.f('year_range', '1940年11月起', [('S0396', '1940年11月')]),
     g.f('authors_editors', '近藤日出造（Kondo Hidezo, 1908—1979）', [('S0396', '《漫画》的编辑是漫画家Kondo Hidezo（1908—1979）')]),
     g.f('publisher', '新漫画家协会；政府信息局与帝国统治援助协会宣传部支持',
         [('S0396', '支持新秩序的“新漫画家协会”')]),
     g.f('contents', '以漫画攻击敌国领袖，战局不利时妖魔化；另作投向澳大利亚的宣传单页',
         [('S0396', '杂志里以漫画形式攻击和嘲笑敌人')])],
    '日本战前已有《日本潘趣》以来的卡通刊物传统，宣传刊物是其延续。')

# ── S0424 《美国人》的战地艺术家 ──
I('idea-yank-magazine-artists-ch37', '《美国人》的战地艺术家与摄影',
  '该刊作者包括因《生活》与《星期六晚邮报》插图知名的科金斯、《芝加哥论坛报》前插图师格林哈尔、《旧金山纪事报》前员工布罗迪；亦发表布雷格的《特种部队》与贝克的《冒失鬼》漫画，并刊登战事摄影师之作，如艾伦与康纳沃尔——后者在该刊发表梦露在军队慰问演出的部分照片。',
  [('S0424', '杰克·科金斯（Jack Coggins, 1911—2006）'),
   ('S0424', '乔治·贝克（George Baker, 1915—1975）')],
  ['idea_statement', 'context', 'applications'],
  '军队刊物把报纸插图师、漫画家与摄影师编入同一生产流程。')

# ── S0430 科纳与 OWI 海报 ──
ENT('person', 'designer', 'person-charles-coiner-ch37',
    '查尔斯·科纳',
    '1930年代任 N.W. 艾尔父子公司艺术总监，因在广告中使用现代艺术元素而负盛名；在应急处置办公室（后为作战新闻处）期间，持续发布马特、李奥尼、比尔与卡吕等现代设计师的海报，试图实现图像局无法完成的现代图形。',
    [g.f('name_original', '查尔斯·科纳（Charles Coiner）', [('S0430', '科纳在30年代担当N.W.艾尔父子公司艺术总监')]),
     g.f('professional_roles', '广告公司艺术总监、政府宣传艺术指导',
         [('S0430', '在应急处置办公室他依然还是会不断发布现代设计师')]),
     g.f('employers', 'N.W. 艾尔父子公司；应急处置办公室／作战新闻处',
         [('S0430', '在30年代担当N.W.艾尔父子公司艺术总监')]),
     g.f('major_works', '主持发布马特、李奥尼、比尔、卡吕等人的战时海报；卡吕《美国的答案！生产！》',
         [('S0430', '卡吕设计的海报《美国的答案！生产！》')])],
    '把广告业的现代主义班底整体搬进政府宣传机构。')

# ── S0434 芝加哥集装箱公司广告 ──
I('idea-container-corporation-ads-ch37', '芝加哥集装箱公司的战时企业广告',
  '该公司为宣传纸板制品的战时用途，在《财富》上发起广告系列，由时任 N.W. 艾尔艺术总监的科纳组织设计人员；不打爱国主义牌，而以信息性与概念挑战性解释纸板产品如何助战。参与者有利鲍维茨、诺纳斯特与公司艺术总监雅各布森，另有科纳特意给予机会的现代主义者拜耶、玛特、卡吕，以及莱格这样的艺术家；他还雇用前卫摄影师曼·雷——此人此前曾为伦敦地铁设计醒目海报。',
  [('S0434', '芝加哥集装箱公司为了宣传其纸板制品在战时的使用'),
   ('S0434', '科纳也雇佣了前卫摄影师曼·雷（Man Ray）')],
  ['idea_statement', 'applications', 'influence'],
  '企业广告成为现代主义进入美国商业视觉的通道。')

save(g, B, units)

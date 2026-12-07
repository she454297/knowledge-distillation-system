# -*- coding: utf-8 -*-
"""第 14 章 批次 14：新西兰早期印刷、报纸、毛利语报刊、哈丁与商标。"""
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

# ── 1. 早期印刷与报刊的起步 ──────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-nz-early-printing-ch14',
    '新西兰早期印刷与报刊的起步',
    '早期印刷商大量为皈依基督教的毛利人印圣经与赞美诗；1840年《怀唐伊条约》签订后报纸开始面世，最早为1841年的《新西兰先驱报》与《奥克兰公报》。',
    [
        F('idea_statement', '印刷业先服务传教，条约签订后报纸才面世',
          [('S0171', '早期的新西兰印刷商做了许多给皈依基督教的毛利人印刷圣经和赞美诗的工作')]),
        F('context', '1840年《怀唐伊条约》签订后一些报纸开始面世',
          [('S0171', '在1840年《怀唐伊条约》（Treaty of Waitangi）签订后，一些报纸开始面世了')]),
        F('arguments', '最早几家为《新西兰先驱报》与《奥克兰公报》，1841年首出',
          [('S0171', '最早的几家包括《新西兰先驱报》（The New Zealand Herald）和《奥克兰公报》（Auckland Gazette），它们首次出版于1841年')]),
        F('influence', '两年后《南十字星报》在奥克兰发行',
          [('S0171', '两年之后，《南十字星报》（The Southern Cross）开始在奥克兰发行')]),
        F('research_boundary', '本条只记印刷与报刊的先后，不记各报内容',
          [('S0171', '早期的新西兰印刷商做了许多给皈依基督教的毛利人印刷圣经和赞美诗的工作')], 'inferred', '来源只作行业起步说明'),
    ]
))

# ── 2. 《新西兰先驱报》 ──────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-nz-herald-ch14',
    '《新西兰先驱报》',
    '1841年首次出版的新西兰最早报纸之一，1876年与《南十字星日报》合并。',
    [
        F('title_original', 'The New Zealand Herald（《新西兰先驱报》）',
          [('S0171', '最早的几家包括《新西兰先驱报》（The New Zealand Herald）')]),
        F('publication_type', '报纸',
          [('S0171', '最早的几家包括《新西兰先驱报》（The New Zealand Herald）和《奥克兰公报》（Auckland Gazette），它们首次出版于1841年')]),
        F('year_range', '1841年首出',
          [('S0171', '它们首次出版于1841年')]),
        F('research_boundary', '本条只记其创刊与合并，不记其编辑方针',
          [('S0172', '1876年，《南十字星日报》与《新西兰先驱报》合并')], 'inferred', '来源只作刊史交代'),
    ]
))

# ── 3. 《南十字星报》与《新西兰人报》的对立 ────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-nz-press-polarity-ch14',
    '《南十字星报》与《新西兰人报》的对立',
    '《南十字星报》支持商业利益，与竞争对手《新西兰人报》的自由思想势同水火；后者始于1845年，支持普通定居者与毛利人。1862年《南十字星报》成为奥克兰第一份日报。',
    [
        F('idea_statement', '两报分别代表商业利益与自由思想，立场对立',
          [('S0171', '它对于商业利益的支持与竞争对手')]),
        F('context', '《新西兰人报》始于1845年，支持普通定居者与毛利人',
          [('S0172', '后者始于1845年，支持普通定居者和毛利人')]),
        F('arguments', '《南十字星报》1862年成为奥克兰第一份日报，并更名《南十字星日报》',
          [('S0172', '1862年，《南十字星报》成为奥克兰第一份日报，并更名为《南十字星日报》（The Daily Southern Cross）')]),
        F('influence', '1876年《南十字星日报》与《新西兰先驱报》合并',
          [('S0172', '1876年，《南十字星日报》与《新西兰先驱报》合并')]),
        F('research_boundary', '本条只记两报立场与合并，不记其发行量',
          [('S0172', 'Zealander）的自由思想势同水火')], 'inferred', '来源只作立场交代'),
    ]
))

# ── 4. 毛利语报刊 ───────────────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-maori-language-press-ch14',
    '毛利语报刊的四十年',
    '第一份毛利语报纸是政府刊物《新西兰信报》，1842年创刊，其后又有约40家毛利语报纸；毛利人拥有并经营其中一些，但多数非常短命。',
    [
        F('idea_statement', '毛利语报刊自1842年起涌现约40家，多数短命',
          [('S0172', '第一份毛利语报纸是政府刊物，名为《新西兰信报》（Te Karereo Niu Tireni），它创刊于1842年')]),
        F('context', '后来又有了其他40家毛利语报纸',
          [('S0172', '后来又有了其他40家毛利语报纸')]),
        F('arguments', '毛利人拥有并经营其中一些',
          [('S0172', '毛利人拥有和经营着其中一些，尽管它们大多数都非常短命')]),
        F('influence', '《军舰鸟报》是第一家从毛利人视角写文章的刊物，始于1859年',
          [('S0172', '《军舰鸟报》（Te Hokioi）是第一家从毛利人的视角写文章的刊物'),
           ('S0172', '它始于1859年')]),
        F('research_boundary', '本条只记报刊数量与视角，不记各报的编者',
          [('S0172', '后来又有了其他40家毛利语报纸')], 'inferred', '来源只作数量与性质说明'),
    ],
    '与澳大利亚"原住民被排除在印刷业外"对照：新西兰至少出现了毛利人自办的报纸，这是殖民地之间的实质差别。'
))

# ── 5. 《军舰鸟报》 ─────────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-te-hokioi-ch14',
    '《军舰鸟报》',
    '第一家从毛利人视角写文章的刊物，始于1859年；当时两位年轻毛利酋长从波兰带回印刷机。',
    [
        F('title_original', 'Te Hokioi（《军舰鸟报》）',
          [('S0172', '《军舰鸟报》（Te Hokioi）是第一家从毛利人的视角写文章的刊物')]),
        F('publication_type', '毛利语报纸',
          [('S0172', '《军舰鸟报》（Te Hokioi）是第一家从毛利人的视角写文章的刊物')]),
        F('year_range', '始于1859年',
          [('S0172', '它始于1859年')]),
        F('research_boundary', '本条只记其创办与设备来源，不记其内容',
          [('S0172', '当时，两位年轻的毛利酋长从波兰带回了印刷机')], 'inferred', '来源只作创办交代'),
    ]
))

# ── 6. 《新西兰图景和妇女杂志》 ────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-nz-graphic-ch14',
    '《新西兰图景和妇女杂志》',
    '新西兰最早的带插图刊物，1890年面世，持续到1908年；主要由印刷商排版与排字，雇有画家与摄影师，刊头含手写字体、画家调色盘与米诺娃侧面像。',
    [
        F('title_original', "The New Zealand Graphic and Ladies' Journal（《新西兰图景和妇女杂志》）",
          [('S0173', "新西兰最早的带插图的刊物是《新西兰图景和妇女杂志》（The New Zealand Graphic and Ladies' Journal）")]),
        F('publication_type', '插图杂志',
          [('S0173', "新西兰最早的带插图的刊物是《新西兰图景和妇女杂志》（The New Zealand Graphic and Ladies' Journal）")]),
        F('year_range', '1890年至1908年',
          [('S0173', '于1890年面世，一直持续到1908年')]),
        F('research_boundary', '本条只记其创刊与刊头，不记各期内容',
          [('S0173', '这份报纸主要是由印刷商排版的，排字也是他们做的')], 'inferred', '来源只作刊物介绍'),
    ]
))

# ── 7. 罗伯特·库普兰·哈丁 ────────────────────────
U_.append(U(
    'person', 'craftsman', 'subject',
    'person-robert-harding-ch14',
    '罗伯特·库普兰·哈丁',
    '新西兰19世纪后期最杰出的排版专家，也是获国际承认的字体批评家；印刷商与装订商之子，1880年起出版《哈丁新西兰年鉴》，1887年创办《排字工》。',
    [
        F('name_original', 'Robert Coupland Harding（1849—1916年）',
          [('S0174', '罗伯特·库普兰·哈丁（Robert Coupland Harding, 1849—1916年）')]),
        F('professional_roles', '排版专家；字体批评家；印刷商；刊物主编',
          [('S0174', '事实上他也是一个获得国际承认的字体批评家')]),
        F('training', '印刷商和装订商的孩子，年轻时即与欧美印刷与铸字业精英建立联系',
          [('S0174', '作为印刷商和装订商的孩子，他在年轻时就与欧洲和北美的印刷业和铸字业精英们建立了联系')]),
        F('major_works', '《哈丁新西兰年鉴》；《排字工》',
          [('S0174', '1880年，他开始出版《哈丁新西兰年鉴》（Harding\'s New Zealand Almanac）'),
           ('S0175', '这就是《排字工：月报和文学评论》（Typo: A Monthly Newspaper and Literary Review），于1887年开始出版')]),
        F('writings', '为《排字工》撰写大部分文字',
          [('S0175', '他撰写了大部分文字，并将其与自己在字体、版式和装饰运用方面的高雅品位结合在一起')]),
        F('research_boundary', '本条只记其出版与批评，不记其晚年记者生涯',
          [('S0180', '而哈丁做了惠灵顿的《晚邮报》（Evening Post）的记者和编辑')], 'inferred', '来源只作经历交代'),
    ],
    '哈丁是本章唯一进入国际字体批评场域的殖民地人物，其《排字工》还催生了印刷商协会。'
))

# ── 8. 《哈丁新西兰年鉴》 ────────────────────────
U_.append(U(
    'publication', 'annual', 'subject',
    'publication-harding-almanac-ch14',
    '《哈丁新西兰年鉴》',
    '哈丁1880年开始出版的年鉴，示范印刷的艺术，展示其成功的边框设计，包括费城约翰逊铸字厂1879年生产的"书籍边框"；因版式与印刷出色而在国内外获高度评价。',
    [
        F('title_original', "Harding's New Zealand Almanac（《哈丁新西兰年鉴》）",
          [('S0174', '1880年，他开始出版《哈丁新西兰年鉴》（Harding\'s New Zealand Almanac）')]),
        F('publication_type', '年鉴',
          [('S0174', '他开始出版《哈丁新西兰年鉴》（Harding\'s New Zealand Almanac）')]),
        F('year_range', '1880年起出版',
          [('S0174', '1880年，他开始出版《哈丁新西兰年鉴》')]),
        F('research_boundary', '本条只记其版式特点与反响，不记各年内容',
          [('S0175', '《哈丁新西兰年鉴》在版式和印刷上出类拔萃')], 'inferred', '来源只作版式评价'),
    ]
))

# ── 9. 《排字工》 ───────────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-typo-harding-ch14',
    '《排字工：月报和文学评论》',
    '哈丁1887年创办的印刷业刊物，副题标明致力于"文字排印艺术的进步"与印刷、出版、书业、文具诸业之利益；大部分文字由哈丁自撰，1897年初因财政原因停业。',
    [
        F('title_original', 'Typo: A Monthly Newspaper and Literary Review（《排字工：月报和文学评论》）',
          [('S0175', '这就是《排字工：月报和文学评论》（Typo: A Monthly Newspaper and Literary Review），于1887年开始出版')]),
        F('publication_type', '印刷业期刊',
          [('S0175', '这就是《排字工：月报和文学评论》')]),
        F('year_range', '1887年创刊，1897年初停业',
          [('S0175', '这就是《排字工：月报和文学评论》（Typo: A Monthly Newspaper and Literary Review），于1887年开始出版'),
           ('S0180', '由于财政方面的原因，《排字工》在1897年年初停业')]),
        F('publisher', '哈丁自印自刊',
          [('S0190', 'PRINTED AND PUBLISHED BY B. COUPLAND HARDING.')]),
        F('research_boundary', '本条只记其刊期与停业，不记各期篇目',
          [('S0175', '他撰写了大部分文字')], 'inferred', '来源只作刊物说明'),
    ]
))

# ── 10. 标准化铸字与造纸衡量系统 ──────────────────
U_.append(U(
    'idea', 'method_creed', 'subject',
    'idea-harding-standardization-ch14',
    '为新西兰争取标准化铸字与造纸衡量系统',
    '哈丁是第一个为在新西兰建立标准化铸字和造纸衡量系统而奔走的人；作为国际新字体批评家，其评论极有影响，以致芝加哥《内陆印刷商》在铸字商要求下停止刊载。',
    [
        F('idea_statement', '哈丁率先推动新西兰建立标准化铸字与造纸衡量系统',
          [('S0180', '他是第一个为在新西兰建立标准化铸字和造纸衡量系统而奔走的人')]),
        F('context', '他的字体评论影响力极大',
          [('S0180', '作为一位国际新字体批评家，他的评论是非常有影响力的')]),
        F('arguments', '芝加哥《内陆印刷商》在铸字商一再要求下停止发表这些评论',
          [('S0180', '以至于芝加哥《内陆印刷商》（Inland Printer）在铸字商们的一再要求下停止发表这些评论')]),
        F('research_boundary', '本条只记标准化主张与批评影响，不记具体标准条文',
          [('S0180', '他是第一个为在新西兰建立标准化铸字和造纸衡量系统而奔走的人')], 'inferred', '来源只作主张说明'),
    ],
    '在殖民地做"标准"是件逆流的事：本地印刷商要靠外来铸字与纸张，标准化等于向供应方要说法。'
))

# ── 11. 广告支撑的报刊与商标来源 ──────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-nz-advertising-trademarks-ch14',
    '广告支撑的新西兰报刊与商标来源',
    '报纸与期刊的兴办靠各类广告支撑，投放最多的是啤酒公司、食品与成药生产商、烟草公司及肥皂洗涤剂制造商；产品多以商标识别，商标文化来源不一。',
    [
        F('idea_statement', '报刊由广告支撑，产品靠商标识别，商标来源多元',
          [('S0181', '报纸和期刊的兴办得到各类广告的支持')]),
        F('context', '投放最多的是啤酒公司、食品和成药生产商、烟草公司及肥皂与洗涤剂制造商',
          [('S0181', '其中数量最多的是啤酒公司、食品和成药生产商、烟草公司，以及肥皂和洗涤剂一类家用产品的制造商')]),
        F('arguments', '商标文化来源不一，有些涉及英国与殖民地主题，有些衍生于不断增强的地方身份意识',
          [('S0181', '而这些商标的文化来源各不相同，有些涉及英国和殖民地主题，有些又衍生于不断增强的地方身份意识')]),
        F('influence', '本土形象取鸟兽与植物，含鹬鸵、恐鸟、蜜雀、提基、大蜥蜴、短尾蝙蝠、贝壳杉与羊齿植物',
          [('S0181', '包括鹬鸵、恐鸟、蜜雀、提基、大蜥蜴、短尾蝙蝠、贝壳杉以及羊齿植物')]),
        F('research_boundary', '本条只记广告结构与图像来源，不记各企业商标',
          [('S0181', '许多产品都以商标识别')], 'inferred', '来源只作结构说明'),
    ]
))

# ── 12. 毛利形象与毛利语命名 ─────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-nz-trademark-maori-imagery-ch14',
    '商标中的毛利形象与毛利语命名',
    '毛利人形象及衍生于毛利语的产品名与广告语是重要的文化来源：卡派制靴厂取自"kapai"（意为"好"），火山牌肥皂用羊齿植物与文身毛利人形象；与澳大利亚的夸张描绘不同，新西兰的毛利人多被较写实地描绘。',
    [
        F('idea_statement', '毛利语与毛利形象成为商标与广告语的重要来源',
          [('S0181', '另外一个重要的文化来源是毛利人的形象以及衍生于毛利语的产品名称和广告语')]),
        F('context', '卡派制靴厂之名取自毛利语"kapai"，意为"好"',
          [('S0181', '例如，卡派制靴厂的名称取自于毛利语词汇“kapai”，意为“好”')]),
        F('arguments', '旺阿努伊火山牌肥皂在商标上用羊齿植物与一个文身的毛利人形象',
          [('S0181', '而旺阿努伊的火山牌肥皂公司在商标上使用了羊齿植物和一个文身的毛利人形象')]),
        F('influence', '与澳大利亚的夸张描绘不同，新西兰的毛利人多被较写实地描绘，面孔常带浓重文身',
          [('S0181', '而在新西兰，毛利人通常被描绘得比较写实，面孔往往还带有浓重的文身')]),
        F('research_boundary', '本条只记命名与图像的挪用方式，不记各商标的注册',
          [('S0181', '被用作商标的毛利人的提基神像则多数画得很夸张')], 'inferred', '来源只作图像分析'),
    ],
    '这一条与澳大利亚"原住民形象营销"形成对照：同样是挪用，新澳两地在"写实/夸张"上刚好相反。'
))

# ── 13. 惠特科姆和图穆兹公司 ──────────────────────
U_.append(U(
    'institution', 'publisher', 'subject',
    'institution-whitcombe-tombs-ch14',
    '惠特科姆和图穆兹公司',
    '1882年由一家书商与一家印刷商合伙在克莱斯特彻奇成立，是新西兰运营时间最长的出版商；主营教育出版，以习字簿和课本著称。',
    [
        F('official_name', '惠特科姆和图穆兹公司',
          [('S0182', '在克莱斯特彻奇成立了惠特科姆和图穆兹公司')]),
        F('founded', '1882年',
          [('S0182', '1882年，一家书商和一家印刷商合伙，在克莱斯特彻奇成立了惠特科姆和图穆兹公司')]),
        F('founders', '一家书商与一家印刷商合伙',
          [('S0182', '1882年，一家书商和一家印刷商合伙')]),
        F('locations', '克莱斯特彻奇',
          [('S0182', '在克莱斯特彻奇成立了惠特科姆和图穆兹公司')]),
        F('production_lines', '教育出版；习字簿；课本',
          [('S0182', '这家公司主要是做教育出版，以其习字簿和课本著称')]),
        F('research_boundary', '本条只记其成立与出版方向，不记其书目',
          [('S0182', '这是新西兰运营时间最长的出版商')], 'inferred', '来源只作地位说明'),
    ]
))

out = {'doc_id': DOC, 'batch': 'batch-14', 'units': U_}
os.makedirs(f'{BASE}/extract', exist_ok=True)
json.dump(out, open(f'{BASE}/extract/batch-14.json', 'w', encoding='utf-8'),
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

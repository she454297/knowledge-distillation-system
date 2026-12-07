# -*- coding: utf-8 -*-
"""第 15 章 批次 2：拉美平面艺术与墨西哥——进口字体、甘布里多、波萨达与阿罗约。"""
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

# ── 1. 教会印刷与世俗文学的兴起 ─────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-latin-church-printing-ch15',
    '拉美教会印刷与世俗印刷的转向',
    '天主教会早在16世纪就在拉美建立印刷所，其他传教印刷机构亦然；巴西在殖民时代终结前印刷一直受打压。印刷商原以宗教文本为主，18世纪出现世俗文学，部分由政治动荡引发：受法国与美国革命鼓舞的知识分子找印刷商发表政论与哲学宣传册和期刊，而西班牙统治者禁止小说出版，南美文学因此长期不盛。',
    [
        F('idea_statement', '拉美印刷由教会宗教文本起步，18世纪转为世俗政论与文学',
          [('S0013', '天主教会早在16世纪就在拉丁美洲建立了印刷所')]),
        F('context', '巴西在殖民时代终结前印刷一直受到打压和贬低',
          [('S0013', '尽管在殖民时代终结之前，印刷在巴西一直是受到打压和贬低的')]),
        F('arguments', '18世纪世俗文学形成，一定程度由政治动荡引发；受法美革命鼓舞的知识分子借印刷发表政论与哲学宣传册和期刊',
          [('S0013', '到了18世纪，一种世俗文学得以形成，这在一定程度上是由政治动荡引发的'),
           ('S0013', '并找印刷商发表政治和哲学方面的宣传册和期刊')]),
        F('critiques', '西班牙统治者禁止小说出版，南美文学直到西班牙失去殖民地控制后才改变',
          [('S0013', '西班牙的统治者们禁止小说的出版，因此南美大陆的文学一直没有繁荣起来')]),
        F('applications', '城市化与中产形成带来报纸、杂志、小册子、书籍与公开声明的需求，地方企业又拉动标签与招贴',
          [('S0013', '城市化和逐渐形成的中产阶级造成了对于各类印刷品的需求'),
           ('S0013', '而啤酒厂和家具公司之类的地方企业的增多又拉动了标签、招贴等商业图像的需求')]),
        F('research_boundary', '本条只记印刷业的需求结构，不记各国出版物数量',
          [('S0013', '天主教会早在16世纪就在拉丁美洲建立了印刷所')], 'inferred',
          '来源只作业态交代'),
    ]
))

# ── 2. 进口字体与装饰浓重的美学 ──────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-latin-type-imports-ch15',
    '拉美印刷商的进口字体与装饰浓重美学',
    '19世纪拉美印刷商自有印刷厂，字体与装饰图案从国外进口，出版物却在本土设计；墨西哥印刷商常是最重要知识分子刊物的出版者，以法国巴洛克与洛可可风格书籍为模版，迪渡字体（Didot）最常用，菲金斯、索罗古德、威廉·卡斯隆等英文装饰字体也很流行，用于宽幅报纸与书籍、期刊扉页。',
    [
        F('idea_statement', '拉美印刷的字体与装饰靠进口，版面趣味以法国巴洛克洛可可為模版',
          [('S0018', '印刷商们拥有印刷厂，并从国外进口字体和装饰图案，但却在拉丁美洲设计出版物')]),
        F('arguments', '以法国巴洛克和洛可可风格书籍为模版，迪渡字体使用最广',
          [('S0018', '他们常常以法国巴洛克和洛可可风格的书籍（设计）为模版，而迪渡字体（Didot）是使用最为广泛的字体')]),
        F('applications', '菲金斯、索罗古德、威廉·卡斯隆等英文装饰字体流行，用于宽幅报纸与书籍、期刊扉页',
          [('S0018', '菲金斯（Figgins）、索罗古德（Thorowgood）、威廉·卡斯隆（William Caslon）等英文装饰字体也非常流行'),
           ('S0018', '这些字体被用于宽幅报纸以及书籍和期刊的扉页上')]),
        F('influence', '19世纪拉美字体意识放任，印刷商在字体设计上极尽装饰，形成装饰浓重的美学',
          [('S0018', '19世纪拉丁美洲的字体意识是放任的，印刷商们在其字体设计上极尽装饰之能，形成一种装饰浓重的美学')]),
        F('research_boundary', '本条只记字体来源与趣味，不判定各家印刷厂的字盘构成',
          [('S0018', '并从国外进口字体和装饰图案')], 'inferred', '来源只作总体描述'),
    ],
    '字体进口而版面自制，这种"材料外购、设计本地"的分工，是后发地区平面设计的一般处境。'
))

# ── 3. 甘布里多 ───────────────────────────────
U_.append(U(
    'person', 'designer', 'actor',
    'person-cumplido-ch15',
    '伊格纳西奥·甘布里多（Ignacio Cumplido）',
    '墨西哥印刷商，1811—1887年；生于瓜达拉哈拉，1832年起在墨西哥城经营印刷，做过宗教日历、报纸、杂志等多种印刷项目；为备足字盘多次赴欧洲，尤其法国与英国，购买字体和装饰图案。',
    [
        F('name_original', 'Ignacio Cumplido',
          [('S0019', '墨西哥人伊格纳西奥·甘布里多（Ignacio Cumplido, 1811—1887年）见证了这些服务于城市客户的印刷商的方法和品位')]),
        F('birth_death', '1811—1887年',
          [('S0019', '伊格纳西奥·甘布里多（Ignacio Cumplido, 1811—1887年）')]),
        F('birthplace', '瓜达拉哈拉',
          [('S0019', '甘布里多来自于瓜达拉哈拉')]),
        F('professional_roles', '印刷商；刊物编辑与出版者',
          [('S0019', '于1832年开始在墨西哥城作印刷商'),
           ('S0020', '这位印刷商也是这本评论的编辑者和出版者')]),
        F('major_works', '《墨西哥专辑》（1849）；《文艺复兴》扉页（1869）',
          [('S0020', '在甘氏编辑出版的1849年《墨西哥专辑》(El Album Mexicano，图15.01)中'),
           ('S0020', '作于1869年的评论《文艺复兴》（El Renacimiento）的扉页上')]),
        F('training', '来源未记其学徒或学校经历，只记赴欧购字体',
          [('S0019', '为备足字盘，他多次去欧洲等国购买字体和装饰图案')], 'not_found',
          scope='来源只记其执业与采购，未记训练'),
        F('research_boundary', '本条只记其印刷与出版活动，不记其政治立场',
          [('S0019', '1832年开始在墨西哥城作印刷商')], 'inferred', '来源只作业绩交代'),
    ],
    '甘布里多是"印刷商兼编辑"的典型：字盘、版面与刊物内容由同一人决定，设计判断与编辑判断尚未分家。'
))

# ── 4. 《墨西哥专辑》 ──────────────────────────
U_.append(U(
    'publication', 'book', 'subject',
    'publication-album-mexicano-ch15',
    '《墨西哥专辑》（El Album Mexicano）',
    '甘布里多1849年编辑出版的书籍，向客户展示各种可用的字体与装饰：将多种装饰字体呈现在页面上，两边饰以站在基座上的纪念碑式人像，托着花丛形成边框的拱顶。',
    [
        F('title_original', 'El Album Mexicano（《墨西哥专辑》）',
          [('S0020', '在甘氏编辑出版的1849年《墨西哥专辑》(El Album Mexicano，图15.01)中')]),
        F('publication_type', '书籍（字体与装饰样本性质）',
          [('S0021', '在这本书里，甘布里多向客户展示了各种可用的字体和装饰')]),
        F('year_range', '1849年',
          [('S0020', '在甘氏编辑出版的1849年《墨西哥专辑》(El Album Mexicano，图15.01)中')]),
        F('authors_editors', '甘布里多编辑并出版',
          [('S0020', '在甘氏编辑出版的1849年《墨西哥专辑》')]),
        F('contents', '多种装饰字体同页呈现，两侧为站在基座上的纪念碑式人像，托花丛形成边框拱顶；另含大量装饰性首字母与字母系统',
          [('S0020', '他将多种装饰字体呈现在页面上，两边饰以站在基座上的纪念碑式人像，他们托着花丛，形成边框的拱顶'),
           ('S0021', '他的书里包括了无数的装饰性首字母的例子以及大量的字母系统')]),
        F('editorial_stance', '封面设计显示其对18世纪简约英伦风格的了解：边框有节制、留白更多、免除装饰性字体',
          [('S0021', '他给这本书的封面做的设计也说明他对18世纪简约的英伦风格是有所了解的'),
           ('S0021', '这体现在他对于装饰性边框有节制的使用上，体现在更多留白的运用上')]),
        F('research_boundary', '本条只记其字体与装饰内容，不评其作为样本册的发行范围',
          [('S0021', '在这本书里，甘布里多向客户展示了各种可用的字体和装饰')], 'inferred',
          '来源只作内容说明'),
    ],
    '这本书的性质近于字体样本册：装饰能力与克制能力同时展示，说明进口字体的使用已进入自我反思的阶段。'
))

# ── 5. 《文艺复兴》扉页 ────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-el-renacimiento-ch15',
    '《文艺复兴》（El Renacimiento）',
    '1869年的评论刊物，扉页由迪亚斯·德·莱昂内·怀特设计，采用受文艺复兴或巴洛克风格启示的装饰手法；与甘布里多一样，这位印刷商同时是刊物的编辑者与出版者。',
    [
        F('title_original', 'El Renacimiento（《文艺复兴》）',
          [('S0020', '作于1869年的评论《文艺复兴》（El Renacimiento）的扉页上')]),
        F('publication_type', '评论刊物',
          [('S0020', '作于1869年的评论《文艺复兴》（El Renacimiento）')]),
        F('year_range', '1869年',
          [('S0020', '迪亚斯·德·莱昂内·怀特（Díaz de Leóny White）作于1869年的评论')]),
        F('authors_editors', '迪亚斯·德·莱昂内·怀特任印刷商兼编辑者与出版者',
          [('S0020', '像甘氏一样，这位印刷商也是这本评论的编辑者和出版者')]),
        F('illustrations', '扉页沿用受文艺复兴或巴洛克风格启示的装饰手法',
          [('S0020', '类似的受到文艺复兴或巴洛克风格启示的装饰手法在甘布里多其他的扉页设计中也非常明显')]),
        F('research_boundary', '本条只记其扉页装饰，不记该刊的编辑方针',
          [('S0020', '作于1869年的评论《文艺复兴》（El Renacimiento）的扉页上')], 'inferred',
          '来源只作扉页举例'),
    ]
))

# ── 6. 加西亚·托里斯与劳拉 ──────────────────────
U_.append(U(
    'person', 'designer', 'actor',
    'person-garcia-torres-ch15',
    '维森特·加西亚·托里斯（Vicente García Torres）',
    '墨西哥印刷商，1811—1894年；激进刊物《共和监督者》的创立者，与甘布里多同期出版高品质书籍与期刊。',
    [
        F('name_original', 'Vicente García Torres',
          [('S0021', '维森特·加西亚·托里斯（Vicente García Torres, 1811—1894年）')]),
        F('birth_death', '1811—1894年',
          [('S0021', '维森特·加西亚·托里斯（Vicente García Torres, 1811—1894年）')]),
        F('professional_roles', '印刷商；刊物创办者',
          [('S0021', '激进刊物《共和监督者》（El Monitor Republicano）的创立者')]),
        F('major_works', '《共和监督者》',
          [('S0021', '激进刊物《共和监督者》（El Monitor Republicano）的创立者')]),
        F('writings', '来源未记其著述，只记其办刊',
          [('S0021', '激进刊物《共和监督者》（El Monitor Republicano）的创立者')],
          'not_found', scope='来源只记办刊，未记著述'),
        F('research_boundary', '本条只记其印刷与办刊身份，不记该刊的政治主张细节',
          [('S0021', '其他出版过高品质书籍和期刊的印刷商包括')], 'inferred',
          '来源只作并列列举'),
    ],
    '与甘布里多的宫廷趣味相对，托里斯代表激进刊物的印刷路线，说明同一城市的字体趣味可以服务相反的政治立场。'
))

U_.append(U(
    'person', 'designer', 'actor',
    'person-jose-mariano-lara-ch15',
    '何塞·马里亚诺·劳拉（José Mariano Lara）',
    '墨西哥印刷商与编辑，生卒年不详；其编辑的出版物展示文本、首字母、装饰图案与插图之间的平衡，被来源称为典范。',
    [
        F('name_original', 'José Mariano Lara',
          [('S0021', '何塞·马里亚诺·劳拉（José Mariano Lara，生卒年不详）')]),
        F('birth_death', '生卒年不详',
          [('S0021', '何塞·马里亚诺·劳拉（José Mariano Lara，生卒年不详）')], 'not_found',
          scope='来源明记生卒年不详'),
        F('professional_roles', '印刷商；编辑',
          [('S0021', '她编辑的东西展示了一种文本、首字母、装饰图案和插图之间的平衡，堪称典范')]),
        F('reception', '其编辑物在文本、首字母、装饰图案与插图的平衡上被来源称为典范',
          [('S0021', '她编辑的东西展示了一种文本、首字母、装饰图案和插图之间的平衡，堪称典范')]),
        F('major_works', '来源未列具体刊名',
          [('S0021', '何塞·马里亚诺·劳拉（José Mariano Lara，生卒年不详）')], 'not_found',
          scope='来源只作评价，未列刊名'),
        F('research_boundary', '本条只记来源对其版面的评价，不推定其出版书目',
          [('S0021', '她编辑的东西展示了一种文本、首字母、装饰图案和插图之间的平衡，堪称典范')], 'inferred', '来源只作一句评价'),
    ]
))

# ── 7. 波萨达 ─────────────────────────────────
U_.append(U(
    'person', 'designer', 'actor',
    'person-posada-ch15',
    '何塞·瓜达卢普·波萨达（José Guadalupe Posada）',
    '墨西哥版画家与插图家，1852—1913年；以图画而非文字为媒介，从石版转木刻与锌版，最后归于锌版蚀刻。创作生涯主要在阿罗约的印刷企业度过，从刻工马尼拉处学得锌版雕刻，为廉价书籍设计封面、为时事宽幅报纸画插图，并最先使用骷髅（calavera）形象作时事的隐喻。',
    [
        F('name_original', 'José Guadalupe Posada',
          [('S0022', '何塞·瓜达卢普·波萨达（José Guadalupe Posada, 1852—1913年）的作品却是为大众创作的')]),
        F('birth_death', '1852—1913年',
          [('S0022', '何塞·瓜达卢普·波萨达（José Guadalupe Posada, 1852—1913年）')]),
        F('training', '在阿罗约的企业中从著名刻工曼努埃尔·马尼拉处学得锌版雕刻技术',
          [('S0023', '波萨达从阿罗约手下的著名刻工曼努埃尔·马尼拉（Manuel Manilla，约1830—1895年）那里学到了锌版雕刻技术')]),
        F('employers', '安东尼奥·贝内加斯·阿罗约的印刷企业',
          [('S0023', '波萨达的创作生涯主要是在安东尼奥·贝内加斯·阿罗约（Antonio Vanegas Arroyo, 1850—1917年）的印刷企业中度过的')]),
        F('professional_roles', '版画家；插图家；书籍封面设计者',
          [('S0022', '波萨达的媒介是图画，而非文字')]),
        F('major_works', '阿罗约出版的廉价书籍封面、时事宽幅报纸插图、《Calaveras del Montón》',
          [('S0023', '波萨达为阿罗约出版的那些廉价的书籍设计封面'),
           ('S0023', '波萨达最先使用了骷髅的形象')]),
        F('research_boundary', '本条只记其在阿罗约企业的版画与插图工作，不记其早期在其它城市的活动',
          [('S0022', '波萨达的媒介是图画，而非文字')], 'inferred', '来源只作职业概述'),
    ],
    '波萨达把骷髅变成时事的评论工具：这一形象后来成为墨西哥视觉文化最著名的符号，而其起点是街头两分钱一份的宽幅报纸。'
))

# ── 8. 锌版蚀刻技法 ───────────────────────────
U_.append(U(
    'procedure', 'printing', 'context',
    'procedure-zinc-etch-posada-ch15',
    '锌版蚀刻（波萨达所用画法）',
    '用耐酸蜡笔直接在锌版上快速作画，再由酸腐蚀掉画面的其余部分，从而得到可用于印刷的凸版图像；波萨达从石版经木刻、锌版转至此法。',
    [
        F('action_name', '在锌版上以耐酸蜡笔作画并经酸蚀',
          [('S0022', '最后归于一种锌版蚀刻技巧')]),
        F('purpose', '使画家能在版面上飞快作画并直接得到可印的图像',
          [('S0022', '这使他能够用一种耐酸蜡笔在锌版上飞快地画画')]),
        F('inputs', '锌版；耐酸蜡笔；酸',
          [('S0022', '再由酸腐蚀掉画面的其他部分')]),
        F('tools', '耐酸蜡笔',
          [('S0022', '用一种耐酸蜡笔在锌版上飞快地画画')]),
        F('steps', '以耐酸蜡笔在锌版上作画；以酸腐蚀掉画面其余部分；留下可印的图像',
          [('S0022', '再由酸腐蚀掉画面的其他部分')]),
        F('outputs', '可上机印刷的凸版图像',
          [('S0022', '最后归于一种锌版蚀刻技巧')]),
        F('mechanization', '手工制版，机械印刷',
          [('S0022', '再由酸腐蚀掉画面的其他部分')], 'inferred',
          basis='来源只记制版手法，未记印刷环节'),
        F('research_boundary', '本条只记波萨达所用的一种制版画法，不涵盖石版与木刻',
          [('S0022', '他从石版开始，而后转至木刻和锌版')], 'inferred',
          '来源只作技法序列交代'),
    ]
))

# ── 9. 阿罗约印刷企业 ─────────────────────────
U_.append(U(
    'institution', 'publisher', 'subject',
    'institution-vanegas-arroyo-ch15',
    '安东尼奥·贝内加斯·阿罗约印刷企业',
    '为大众发行文学与政治宽幅报纸的印刷出版企业；也出版廉价书籍，题材含奇幻故事、菜谱、歌谱乃至情书写作指南，并办有《丢失的分币》《街公报》《新闻快报》等大众报纸。宽幅报纸印在廉价有色纸上，街头只卖两分钱。',
    [
        F('official_name', '安东尼奥·贝内加斯·阿罗约（Antonio Vanegas Arroyo）的印刷企业',
          [('S0023', '安东尼奥·贝内加斯·阿罗约（Antonio Vanegas Arroyo, 1850—1917年）的印刷企业')]),
        F('production_lines', '文学与政治宽幅报纸；廉价书籍（奇幻故事、菜谱、歌谱、情书写作指南）；大众报纸',
          [('S0023', '这家企业为大众发行文学和政治方面的宽幅报纸'),
           ('S0023', '这些书包括奇幻故事、菜谱、歌谱')]),
        F('locations', '圣特雷莎第二街43号',
          [('S0056', '2a Calle de Santa Teresa, Número 43')]),
        F('key_persons', '波萨达任插图与封面设计；马尼拉任刻工；诗人康斯坦西奥·苏亚雷斯参与文字',
          [('S0023', '他与马尼拉（Manilla）和诗人康斯坦西奥·苏亚雷斯（Constancio Suárez）密切合作')]),
        F('brands', '《丢失的分币》《街公报》《新闻快报》',
          [('S0023', '这些报纸包括《丢失的分币》（El Centavo Perdido）、《街公报》（la Gaceta Callejera），以及《新闻快报》（El Boletín）')]),
        F('distribution', '街头零售，每份两分钱，印在廉价有色纸上',
          [('S0023', '这些宽幅报纸印在廉价的有色纸张上面，在大街上只卖两分钱')]),
        F('founded', '来源未记创办年份，只记1910年已在其名下印行',
          [('S0056', 'méxico año de 1910')], 'not_found',
          scope='来源未给创办年，只给1910年的印行记录'),
        F('research_boundary', '本条只记其出版与发行，不记企业的规模与设备',
          [('S0023', '这家企业为大众发行文学和政治方面的宽幅报纸')], 'inferred',
          '来源只作出版活动交代'),
    ],
    '阿罗约企业是"廉价印刷—街头零售—民间图像"的完整链路，波萨达的骷髅形象正是这条链路的产物。'
))

# ── 10. 马尼拉 ────────────────────────────────
U_.append(U(
    'person', 'craftsman', 'actor',
    'person-manuel-manilla-ch15',
    '曼努埃尔·马尼拉（Manuel Manilla）',
    '墨西哥刻工，约1830—1895年；阿罗约手下的著名刻工，波萨达从他处学得锌版雕刻技术，他本人也为该出版商创作了许多通俗插图。',
    [
        F('name_original', 'Manuel Manilla',
          [('S0023', '阿罗约手下的著名刻工曼努埃尔·马尼拉（Manuel Manilla，约1830—1895年）')]),
        F('birth_death', '约1830—1895年',
          [('S0023', '曼努埃尔·马尼拉（Manuel Manilla，约1830—1895年）')]),
        F('professional_roles', '刻工；通俗插图作者',
          [('S0023', '阿罗约手下的著名刻工')]),
        F('employers', '安东尼奥·贝内加斯·阿罗约的印刷企业',
          [('S0023', '马尼拉也为这位出版商创作了许多通俗插图')]),
        F('teaching', '波萨达从其处学得锌版雕刻技术',
          [('S0023', '波萨达从阿罗约手下的著名刻工曼努埃尔·马尼拉（Manuel Manilla，约1830—1895年）那里学到了锌版雕刻技术')]),
        F('major_works', '为该出版商所作的大量通俗插图',
          [('S0023', '马尼拉也为这位出版商创作了许多通俗插图')]),
        F('research_boundary', '本条只记其刻工与插图工作，不记其个人画风',
          [('S0023', '阿罗约手下的著名刻工')], 'inferred', '来源只作身份交代'),
    ]
))

# ── 11. 《Calaveras del Montón》 ────────────────
U_.append(U(
    'publication', 'book', 'subject',
    'publication-calaveras-monton-ch15',
    '《Calaveras del Montón》第 1 号',
    '阿罗约印刷所1910年左右在墨西哥印行的宽幅骷髅诗画，封面由波萨达作；以骷髅（calavera）形象评论时事，把总统、军官、议员等一并写成"成堆的骷髅"。',
    [
        F('title_original', 'NUMERO 1. CALAVERAS DEL MONTON.',
          [('S0025', 'NUMERO 1. CALAVERAS DEL MONTON.')]),
        F('publication_type', '宽幅诗画（单页印张）',
          [('S0057', '图 15.02: 何塞·瓜达卢普·波萨达，1 号，封面，1910 年左右。')]),
        F('year_range', '1910年左右',
          [('S0057', '封面，1910 年左右。')]),
        F('publisher', '安东尼奥·贝内加斯·阿罗约印刷所',
          [('S0056', 'Imprenta de Antonio Vanegas Arroyo')]),
        F('place', '墨西哥城',
          [('S0056', 'méxico año de 1910')]),
        F('contents', '以韵文逐一点名总统、部长、军官、议员等，皆作骷髅；含"成堆的骷髅"叠句',
          [('S0029', 'Del que ha sido presidente'),
           ('S0031', 'Coronales. . . . Generales')]),
        F('illustrations', '封面为波萨达所作，用亡灵节传统的骷髅形象作时事的隐喻',
          [('S0023', '在报纸上，它被当作一种隐喻，用以描绘当代事件')]),
        F('audience', '街头大众；印在廉价有色纸上零售',
          [('S0023', '这些宽幅报纸印在廉价的有色纸张上面，在大街上只卖两分钱')]),
        F('research_boundary', '本条只记第 1 号的封面与印行信息，不整理全篇诗文',
          [('S0025', 'NUMERO 1. CALAVERAS DEL MONTON.')], 'inferred',
          '来源只给封面与书末印行行'),
    ],
    '把国家元首写进骷髅名单，是印刷品对政治的直接评论；这种文体依赖廉价单页与街头零售才可能流通。'
))

# ── 12. 鲁拉斯 ────────────────────────────────
U_.append(U(
    'person', 'designer', 'actor',
    'person-ruelas-ch15',
    '胡里奥·鲁拉斯（Julio Ruelas）',
    '墨西哥插图家，1870—1907年；1898至1911年在墨西哥城发行的《现代评论》的首席插画家。原在墨西哥学画，被家人送往德国卡尔斯鲁厄完成学业，受象征主义画家克林格尔、斯托克与德国浪漫主义画家博科林影响。',
    [
        F('name_original', 'Julio Ruelas',
          [('S0024', '胡里奥·鲁拉斯(Julio Ruelas, 1870—1907年)采取了另一种画插图的方式')]),
        F('birth_death', '1870—1907年',
          [('S0024', '胡里奥·鲁拉斯(Julio Ruelas, 1870—1907年)')]),
        F('training', '原在墨西哥学习绘画，后赴德国卡尔斯鲁厄大学完成学业',
          [('S0024', '鲁拉斯原本是在墨西哥学习绘画，但他的家人把他送到德国，让他在卡尔斯鲁厄大学完成学业')]),
        F('teachers', '受象征主义画家马克斯·克林格尔、法兰兹·冯·斯托克与德国浪漫主义画家阿诺德·博科林影响',
          [('S0024', '他受到象征主义画家马克斯·克林格尔（Max Klinger）、法兰兹·冯·斯托克（Franz von Stuck）以及19世纪德国浪漫主义画家阿诺德·博科林（Arnold Böcklin）的影响')]),
        F('professional_roles', '插图家；刊物刊头与装饰设计者',
          [('S0024', '他是自1898年至1911年在墨西哥城发行的《现代评论》（Revista Moderna）的首席插画家')]),
        F('major_works', '《现代评论》的插图、刊头与装饰',
          [('S0024', '鲁拉斯也为杂志设计刊头、装')]),
        F('research_boundary', '本条只记其在《现代评论》的插图工作，不记其油画',
          [('S0024', '采取了另一种画插图的方式')], 'inferred', '来源只作插图路线对照'),
    ],
    '与波萨达的街头路线相对，鲁拉斯代表学院—象征主义的精英路线，两条路线同期存在于墨西哥城。'
))

# ── 13. 《现代评论》 ───────────────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-revista-moderna-ch15',
    '《现代评论》（Revista Moderna）',
    '1898至1911年在墨西哥城发行的刊物，呈现当时最先进的现代思想，包括文学与诗歌；鲁拉斯为其首席插画家，并为杂志设计刊头、装饰性边框、首字母与装饰图案。',
    [
        F('title_original', 'Revista Moderna（《现代评论》）',
          [('S0024', '在墨西哥城发行的《现代评论》（Revista Moderna）')]),
        F('publication_type', '期刊',
          [('S0024', '他是自1898年至1911年在墨西哥城发行的《现代评论》（Revista Moderna）的首席插画家')]),
        F('year_range', '1898—1911年',
          [('S0024', '他是自1898年至1911年在墨西哥城发行的《现代评论》（Revista Moderna）的首席插画家')]),
        F('place', '墨西哥城',
          [('S0024', '在墨西哥城发行的《现代评论》（Revista Moderna）')]),
        F('authors_editors', '鲁拉斯任首席插画家',
          [('S0024', '《现代评论》（Revista Moderna）的首席插画家')]),
        F('editorial_stance', '呈现当时最先进的现代思想，包括文学与诗歌',
          [('S0024', '《现代评论》呈现了当时最为先进的现代思想，也包括文学和诗歌')]),
        F('illustrations', '鲁拉斯设计刊头、装饰性边框、首字母与装饰图案',
          [('S0059', '饰性边框、首字母以及装饰图案')]),
        F('research_boundary', '本条只记其刊行与插图，不记其撰稿人名单',
          [('S0024', '呈现了当时最为先进的现代思想')], 'inferred', '来源只作刊物性质交代'),
    ]
))

# ── 落盘 ──────────────────────────────────────
out = f'{BASE}/extract/batch-02.json'
os.makedirs(os.path.dirname(out), exist_ok=True)
json.dump({'doc_id': DOC, 'batch': 'batch-02', 'units': U_}, open(out, 'w', encoding='utf-8'),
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

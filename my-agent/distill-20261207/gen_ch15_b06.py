# -*- coding: utf-8 -*-
"""第 15 章 批次 6：日本浮世绘、瓦版、横滨版画与福泽谕吉的西洋图说书籍。"""
import json, re, sys, os
sys.path.insert(0, 'tools')
from pipeline import norm_text

DOC = '2026-design-history-ch15-early-industrialization'
BASE = f'sources/{DOC}'
B = {}
for line in open(f'{BASE}/blocks.jsonl', encoding='utf-8'):
    d = json.loads(line); B[d['id']] = d['text']


def F(key, value, quotes, state='stated', basis=None, scope=None, conflict=None):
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

# ── 1. 浮世绘的生产分工 ───────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-ukiyoe-division-ch15',
    '浮世绘的三段分工',
    '在江户时代，木版画是记录日常生活的主要视觉手段，画家描绘艺伎、演员与山川风貌，作品被称作"浮世绘"；通常画家制作画稿，刻工将其转至木板之上，印刷工再做出色彩丰富的版画。',
    [
        F('idea_statement', '浮世绘由画家、刻工、印刷工三段分工完成，画稿并不等于成品',
          [('S0105', '通常，画家们制作画稿，刻工们会将其转至木板之上，而后印刷工们会做出色彩丰富的版画')]),
        F('context', '木版画是江户时代记录日常生活的主要视觉手段',
          [('S0105', '在江户时代，木版画是记录日常生活的主要视觉手段')]),
        F('arguments', '画家描绘艺伎、演员与山川风貌，作品被称作"浮世绘"',
          [('S0105', '画家们描绘着那个时代的艺伎、演员和山川风貌'),
           ('S0105', '那些版画被称作“浮世绘”')]),
        F('research_boundary', '本条只记生产分工，不评价各画家的个人风格',
          [('S0105', '刻工们会将其转至木板之上')], 'inferred', '来源只作工序交代'),
    ],
    '把画稿与成品分开，是理解浮世绘的关键：署名的是画家，决定最终色彩与质感的是刻工与印刷工。'
))

# ── 2. 浮世绘的形式特征与西传 ──────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-ukiyoe-western-influence-ch15',
    '浮世绘的形式特征及其对西方艺术的影响',
    '浮世绘后来对西方艺术家产生很大影响，其特性有四：非对称构图；主体形象周围有充足留白；以坚实的黑色轮廓线勾勒形体；不同木版印出的平面化色彩结合在画面之上。',
    [
        F('idea_statement', '浮世绘以非对称、留白、黑轮廓与平面色四项特征影响了西方艺术家',
          [('S0105', '这种风格后来对西方艺术家产生了很大的影响')]),
        F('arguments', '四项特性：非对称构图、充足留白、坚实黑轮廓、平面化色彩叠加',
          [('S0105', '非对称构图，主体形象周围有充足的留白，坚实的黑色轮廓线勾勒形体，不同的木版印出的平面化色彩结合在画面之上')]),
        F('research_boundary', '本条只记形式特征与影响方向，不评价具体西方画家',
          [('S0105', '这种风格后来对西方艺术家产生了很大的影响')], 'inferred',
          '来源只作特征概括'),
    ],
    '这四项特征正是后来欧洲海报与装饰艺术借用的形式语汇。'
))

# ── 3. 瓦版画 ────────────────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-kawaraban-ch15',
    '瓦版画与早期新闻印刷',
    '佩里访问之后，画家们做出名为瓦版画（kawaraban）的宽幅印刷品，以某种喜剧性的方式描绘有新闻价值的事件；日本在明治时代初期才有现代报刊，读卖瓦版实为其前身。',
    [
        F('idea_statement', '瓦版画以喜剧方式报道新闻，是明治现代报刊的前身',
          [('S0106', '画家们做出了名为瓦版画（kawaraban）的宽幅印刷品，以某种喜剧性的方式描绘有新闻价值的事件')]),
        F('context', '日本在明治时代初期才有现代报刊',
          [('S0106', '日本在明治时代初期有了现代报刊')]),
        F('influence', '读卖瓦版是现代报刊的前身',
          [('S0106', '日本在明治时代初期有了现代报刊，读卖瓦版实为其')]),
        F('research_boundary', '本条只记瓦版画与报刊的接续关系，不记其发行量',
          [('S0106', '以某种喜剧性的方式描绘有新闻价值的事件')], 'inferred',
          '来源只作一句交代'),
    ]
))

# ── 4. 横滨的西方人版画 ────────────────────────
U_.append(U(
    'event', 'commission', 'context',
    'event-yokohama-prints-ch15',
    '横滨的西方人题材版画（1860—1861）',
    '在外国人都要光顾的重要港口城市横滨，1860至1861年间大约发行了800幅描绘西方人的版画；画家们还制作了横滨和其他城市的木版地图。',
    [
        F('event_type', '版画的集中出版',
          [('S0108', '1860年和1861年期间大约发行了800幅描绘西方人的版画')]),
        F('date_range', '1860—1861年',
          [('S0108', '1860年和1861年期间大约发行了800幅描绘西方人的版画')]),
        F('location', '横滨',
          [('S0108', '在许多外国人都要光顾的重要港口城市横滨')]),
        F('process', '以西方人为题材成批出版；同时制作横滨等城市的木版地图',
          [('S0108', '画家们还制作了横滨和其他城市的木版地图')]),
        F('outputs', '约800幅描绘西方人的版画',
          [('S0108', '大约发行了800幅描绘西方人的版画')]),
        F('research_boundary', '本条只记数量与题材，不记各画作者',
          [('S0108', '大约发行了800幅描绘西方人的版画')], 'inferred',
          '来源只作数量交代'),
    ],
    '八百幅是一个可观的数字：它说明"看西方人"本身已构成一个出版门类。'
))

# ── 5. 桥本桢彦 ──────────────────────────────
U_.append(U(
    'person', 'designer', 'actor',
    'person-hashimoto-sadahide-ch15',
    '桥本桢彦（Hashimoto Sadahide）',
    '日本木版画家，1807—1878年；用详细的鸟瞰全景记录横滨的发展，其画有时长达6英尺。',
    [
        F('name_original', 'Hashimoto Sadahide',
          [('S0108', '画家桥本桢彦（Hashimoto Sadahide, 1807—1878年）')]),
        F('birth_death', '1807—1878年',
          [('S0108', '桥本桢彦（Hashimoto Sadahide, 1807—1878年）')]),
        F('professional_roles', '木版画家',
          [('S0108', '画家桥本桢彦（Hashimoto Sadahide, 1807—1878年）用详细的鸟瞰全景记录了横滨的发展')]),
        F('major_works', '横滨的鸟瞰全景版画，有的长达6英尺',
          [('S0108', '他的画有时长达6英尺')]),
        F('research_boundary', '本条只记其横滨全景版画，不记其其他题材',
          [('S0108', '用详细的鸟瞰全景记录了横滨的发展')], 'inferred',
          '来源只作一项业绩交代'),
    ]
))

# ── 6. 歌川芳虎与《西人制衣图》 ─────────────────
U_.append(U(
    'work', 'graphic', 'subject',
    'work-yoshikazu-sewing-ch15',
    '歌川芳虎《西人制衣图》（Foreigner Making Clothes）',
    '活跃于横滨的木版画家歌川芳虎所作版画：一位西方妇女坐在缝纫机旁，一位或许是她丈夫的男子带着两个孩子坐在后面，背景中另一名女子在熨衣服；据艺术史家佩卡里克，此图实为美国《弗兰克·莱斯利新闻画报》上两幅插图的拼合。',
    [
        F('title_original', 'Foreigner Making Clothes（《西人制衣图》）',
          [('S0109', '他的《西人制衣图》（Foreigner Making Clothes）')]),
        F('object_type', '木版画',
          [('S0109', '活跃于横滨地区的木版画家歌川芳虎（Utagawa Yoshikazu，生卒年不详）专门画这类题材的作品')]),
        F('designers', '歌川芳虎（Utagawa Yoshikazu）',
          [('S0109', '活跃于横滨地区的木版画家歌川芳虎（Utagawa Yoshikazu，生卒年不详）')]),
        F('design_rationale', '画面为西方家庭日常：妇女踏缝纫机、男子与孩子同坐、背景女子熨衣',
          [('S0109', '一位西方妇女坐在缝纫机旁，而一位或许是她丈夫的男子带着他们的两个孩子坐在后面'),
           ('S0109', '背景中还有另一名女子在熨衣服')]),
        F('procedures', '木版彩印',
          [('S0109', '木版画家歌川芳虎')]),
        F('variants', '图像实为《弗兰克·莱斯利新闻画报》两幅插图的拼合',
          [('S0109', '这种版画实则是美国刊物《弗兰克·莱斯利新闻画报》（Frank Leslie\'s Illustrated Newspaper）上面两幅插图的拼合')]),
        F('materials', '来源未记纸张与颜料',
          [('S0109', '他的《西人制衣图》（Foreigner Making Clothes）')], 'not_found',
          scope='来源只记画面与图像来源，未记材料'),
        F('intended_use', '向日本人介绍西方服饰、家庭分工与新技术',
          [('S0110', '作为一种教育类图像，这幅版画向日本人展现了西方社会的许多东西')]),
        F('instance_boundary', '本条描述的是这幅版画的设计，不指某一件存世印张',
          [('S0109', '他的《西人制衣图》（Foreigner Making Clothes）')], 'inferred',
          basis='来源只给图像描述'),
        F('research_boundary', '本条只记其图像构成与来源，不判定其在日本的流通量',
          [('S0109', '专门画这类题材的作品')], 'inferred', '来源只作图像说明'),
    ],
    '一幅日本版画由两幅美国插图拼成：这既是图像的进口，也是"西方"被二次编排的过程。'
))

# ── 7. 版画作为教育图像 ────────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-print-educational-image-ch15',
    '版画作为西方生活的教育图像',
    '这类版画向日本人展现了西方社会的许多东西：人物身着西式服饰（女人穿拖地长裙，男人打领结、穿马甲、长裤与皮鞋）；呈现妇女工作而男人与孩子玩耍，且父亲与小女孩其乐融融而非板起面孔；描绘新近发明的缝纫机与蒸汽熨斗；以古典圆柱与山墙体现西方住宅特征。',
    [
        F('idea_statement', '版画同时传递服饰、性别分工、新技术与建筑四类西方信息',
          [('S0110', '作为一种教育类图像，这幅版画向日本人展现了西方社会的许多东西')]),
        F('arguments', '服饰：女人拖地长裙，男人打领结、穿马甲、长裤与皮鞋',
          [('S0110', '女人穿着拖地长裙，男人打着领结，穿着马甲、长裤和皮鞋')]),
        F('applications', '新技术：新近发明的缝纫机与蒸汽熨斗；建筑：古典圆柱与山墙',
          [('S0110', '它还描绘了西方的新技术——新近发明出来的缝纫机和蒸汽熨斗'),
           ('S0110', '它用古典的圆柱和山墙体现出西方住宅的特征')]),
        F('critiques', '对多数日本人而言，西方人的形象与服饰仍属异域，属于上层',
          [('S0110', '对于大多数日本人而言， 西方人的形象和他们的服饰仍然属于异域，属于上层')]),
        F('research_boundary', '本条只记版画所传递的信息类别，不评价其准确性',
          [('S0110', '作为一种教育类图像')], 'inferred', '来源只作内容分析'),
    ],
    '"父亲与孩子其乐融融"被特意点出，说明图像传播的不只是器物，还有家庭关系的样式。'
))

# ── 8. 《西洋事情》 ──────────────────────────
U_.append(U(
    'publication', 'book', 'subject',
    'publication-seiyojijo-ch15',
    '《西洋事情》（Seiyojijo）',
    '福泽谕吉的第一本书，1866年出版且销售量巨大，使他成为西方文化的权威。',
    [
        F('title_original', 'Seiyojijo（《西洋事情》）',
          [('S0111', '福泽的第一本书《西洋事情》（Seiyojijo）在1866年销售量巨大')]),
        F('publication_type', '书籍',
          [('S0111', '福泽的第一本书《西洋事情》（Seiyojijo）')]),
        F('year_range', '1866年',
          [('S0111', '福泽的第一本书《西洋事情》（Seiyojijo）在1866年销售量巨大')]),
        F('authors_editors', '福泽谕吉',
          [('S0111', '福泽的第一本书《西洋事情》（Seiyojijo）')]),
        F('illustrations', '木版画插图，描绘西方服饰与器物',
          [('S0111', '他的好几本书都有木版画插图')]),
        F('distribution', '销售量巨大',
          [('S0111', '在1866年销售量巨大')]),
        F('research_boundary', '本条只记其刊行与影响，不记其内容目录',
          [('S0111', '并使他成为西方文化的权威')], 'inferred', '来源只作一句交代'),
    ],
    '畅销书把"西方"变成可购买的知识，这是日本设计启蒙的商业前提。'
))

# ── 9. 《西洋衣食住》 ─────────────────────────
U_.append(U(
    'publication', 'book', 'subject',
    'publication-seiyoshokuju-ch15',
    '《西洋衣食住》（Seiyoshokuju）',
    '福泽谕吉的第二本书，于《西洋事情》次年出版，恰逢明治复辟开始；向读者展示西洋风俗中如何吃饭、穿衣乃至如厕，含内衣、长裤、长袜、外罩与高顶礼帽，餐具与一系列西洋用具（从酒器到牙刷），并有家具的木版图样：梳妆台、椅子与床。',
    [
        F('title_original', 'Seiyoshokuju（《西洋衣食住》）',
          [('S0111', '他的第二本书《西洋衣食住》（Seiyoshokuju）于次年出版')]),
        F('publication_type', '书籍',
          [('S0111', '他的第二本书《西洋衣食住》（Seiyoshokuju）')]),
        F('year_range', '《西洋事情》次年出版，恰逢明治复辟开始',
          [('S0111', '于次年出版，恰逢明治复辟的开始')]),
        F('authors_editors', '福泽谕吉',
          [('S0111', '他的第二本书《西洋衣食住》（Seiyoshokuju）')]),
        F('contents', '西洋风俗中的吃饭、穿衣乃至如厕；内衣、长裤、长袜、外罩、高顶礼帽；餐具与从酒器到牙刷的用具；家具图样（梳妆台、椅子、床）',
          [('S0111', '这本书向读者们展示了在西洋风俗中人们是如何吃饭、穿衣的，甚至还有如何上厕所'),
           ('S0111', '它还展示了家具的木版图样，包括梳妆台、椅子')]),
        F('illustrations', '木版图样',
          [('S0111', '它还展示了家具的木版图样')]),
        F('audience', '想接纳西洋风俗的精英；儿童亦经粗劣的黑白木刻英语课本接触其内容',
          [('S0111', '以这类书籍为依据，接纳西洋风俗的精英们可以到当地的裁缝那里，让人给他们做西式服装')]),
        F('research_boundary', '本条只记其内容与读者，不记其版次与印数',
          [('S0111', '这本书向读者们展示了在西洋风俗中人们是如何吃饭、穿衣的')], 'inferred',
          '来源只作内容说明'),
    ],
    '"椅子"被特别提到——此前日本人在家里一直用不惯椅子，家具图样因此是生活方式的移植。'
))

# ── 10. 西式家具的有限进口市场 ──────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-western-furniture-market-ch15',
    '西式家具的有限进口市场',
    '以西式图说书籍为依据，接纳西洋风俗的精英可以找本地裁缝做西式服装；这些人形成了有限的、然而热情的西式家具及其他产品的进口市场。',
    [
        F('idea_statement', '图说书籍催生了一个狭小但热情的西式家具进口市场',
          [('S0111', '这些人形成了有限的，然而又是热情的西式家具及其他产品的进口市场')]),
        F('arguments', '精英据书籍找本地裁缝制作西式服装',
          [('S0111', '接纳西洋风俗的精英们可以到当地的裁缝那里，让人给他们做西式服装')]),
        F('research_boundary', '本条只记市场的规模与性质，不记进口额',
          [('S0111', '有限的，然而又是热情的')], 'inferred', '来源只作定性描述'),
    ],
    '"有限而热情"是后发地区消费市场的典型状态：人数少，但示范效应强。'
))

# ── 11. 木版画与现代化 ────────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-prints-and-modernization-ch15',
    '大众木版画对日本现代化的作用',
    '据艺术史家佩卡里克，大众性木版画对日本现代化起了重要作用：不仅描绘西方风俗、货品与人的行为，还为明治时代后对西方更广泛的接纳作了准备；在与中国和俄国的战争中，描绘日本胜利的木版画助长了爱国主义与扩军备战；此后的木版画已与前工业时代的江户版画大相径庭。',
    [
        F('idea_statement', '木版画既传播西方风俗，也在战争中充当动员工具',
          [('S0112', '大众性木版画对于日本的现代化起到了重要的作用')]),
        F('proponents', '艺术史家朱莉娅·米奇·佩卡里克（Julia Meech-Pekarik）',
          [('S0112', '艺术史家朱莉娅·米奇·佩卡里克（Julia Meech-Pekarik）指出')]),
        F('arguments', '描绘西方风俗、货品与人的行为，为更广泛的接纳作准备',
          [('S0112', '它们不仅描绘了西方的风俗、货品以及人的行为，而且还为明治时代后对于西方更广泛的接纳做好了准备')]),
        F('influence', '战争题材版画助长爱国主义与扩军备战；此后版画与江户时代大相径庭',
          [('S0112', '描绘日本胜利的木版画助长了爱国主义和扩军备战'),
           ('S0112', '之后的木版画已与前工业时代的江户时代的版画大相径庭')]),
        F('research_boundary', '本条转引佩卡里克的判断，不另作评价',
          [('S0112', '大众性木版画对于日本的现代化起到了重要的作用')], 'inferred',
          '来源转述他人研究结论'),
    ],
    '同一媒介先传播西方生活、后动员战争，说明大众图像的政治可塑性。'
))

# ── 落盘 ──────────────────────────────────────
out = f'{BASE}/extract/batch-06.json'
os.makedirs(os.path.dirname(out), exist_ok=True)
json.dump({'doc_id': DOC, 'batch': 'batch-06', 'units': U_}, open(out, 'w', encoding='utf-8'),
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

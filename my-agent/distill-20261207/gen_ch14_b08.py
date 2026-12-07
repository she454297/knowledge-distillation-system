# -*- coding: utf-8 -*-
"""第 14 章 批次 8：澳大利亚实用美术教育与设计学校。"""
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

# ── 1. 技工学校作为前身 ──────────────────────────
U_.append(U(
    'idea', 'theory', 'subject',
    'idea-mechanics-institutes-ch14',
    '技工学校是实用美术教育的前身',
    '19世纪后期澳大利亚各殖民地的实用艺术与设计学校，前身是面向成人（尤重技术）教育的技工学校；其样本取自英国与苏格兰的同类学校。',
    [
        F('idea_statement', '实用艺术与设计学校的前身是面向成人的技工学校',
          [('S0112', '19世纪后期，澳大利亚各殖民地建立的实用艺术与设计教育学校的前身是一些技工学校')]),
        F('context', '这些学校用于成人教育，尤其是技术方面的成人教育',
          [('S0112', '这些学校是用于成人教育的，尤其是技术方面的成人教育')]),
        F('arguments', '第一所设在塔斯马尼亚霍巴特，1827年开办，其他在悉尼、墨尔本相继建立',
          [('S0112', '澳大利亚第一所这样的学校是在塔斯马尼亚霍巴特开办的，时间是1827年')]),
        F('influence', '技工学校以英国和苏格兰的学校为样本，而后者也只早建立几年',
          [('S0112', '澳大利亚的技工学校是以英国和苏格兰的学校为样本建立起来的，而那里的学校也只是早建立了几年而已')]),
        F('research_boundary', '本条只记制度来源与首所，不记各校课程',
          [('S0112', '前身是一些技工学校')], 'inferred', '来源只作制度沿革'),
    ]
))

# ── 2. 霍巴特技工学校 ────────────────────────────
U_.append(U(
    'institution', 'school', 'subject',
    'institution-hobart-mechanics-ch14',
    '霍巴特技工学校',
    '澳大利亚第一所技工学校，1827年开办于塔斯马尼亚霍巴特，属成人技术教育机构，为后来的实用艺术与设计学校之前身。',
    [
        F('official_name', '霍巴特技工学校',
          [('S0112', '澳大利亚第一所这样的学校是在塔斯马尼亚霍巴特开办的')]),
        F('founded', '1827年',
          [('S0112', '时间是1827年')]),
        F('locations', '塔斯马尼亚霍巴特',
          [('S0112', '在塔斯马尼亚霍巴特开办的')]),
        F('production_lines', '成人技术教育',
          [('S0112', '这些学校是用于成人教育的，尤其是技术方面的成人教育')]),
        F('research_boundary', '本条只记开办时间与地点，不记其课程与存续',
          [('S0112', '澳大利亚第一所这样的学校')], 'inferred', '来源只作首创交代'),
    ]
))

# ── 3. 悉尼的技术学院 ────────────────────────────
U_.append(U(
    'institution', 'school', 'subject',
    'institution-sydney-technical-college-ch14',
    '悉尼机修技术学院与悉尼技术学院',
    '悉尼机修技术学院自1883年起在设计学院提供课程；次年悉尼技术学院开始提供一系列理论与实践课程，其工业艺术系学生设计瓷砖、壁纸与铁艺。',
    [
        F('official_name', '悉尼机修技术学院；悉尼技术学院',
          [('S0113', '悉尼机修技术学院自1883年起开始在其设计学院提供课程')]),
        F('founded', '1883年起设设计学院课程',
          [('S0113', '悉尼机修技术学院自1883年起开始在其设计学院提供课程')]),
        F('locations', '悉尼',
          [('S0113', '在悉尼，悉尼机修技术学院自1883年起开始在其设计学院提供课程')]),
        F('production_lines', '设计课程；理论与实践课程；工业艺术',
          [('S0113', '第二年，悉尼技术学 院开始提供一系列理论和实践课程')]),
        F('research_boundary', '本条只记课程设立与产出类型，不记学制与人数',
          [('S0113', '工业艺术系的学生设计的产品有瓷砖、壁纸以及铁艺')], 'inferred', '来源只作课程说明'),
    ]
))

# ── 4. 吕西安·亨利 ──────────────────────────────
U_.append(U(
    'person', 'educator', 'subject',
    'person-lucien-henry-ch14',
    '吕西安·亨利',
    '法国流亡者，悉尼技术学院工业艺术系教师；曾师从维欧勒·勒·杜克，因巴黎公社活动被判死刑流放加多利，以采用澳洲原生动植物图样的装饰柱式著称。',
    [
        F('name_original', 'Lucien Henry（1850—1896年）',
          [('S0113', '法国流亡者吕西安·亨利（Lucien Henry, 1850—1896年）')]),
        F('professional_roles', '设计教师；装饰艺术家',
          [('S0113', '学院里一位表现突出的教师是法国流亡者吕西安·亨利')]),
        F('teachers', '建筑师维欧勒·勒·杜克',
          [('S0113', '他在法国时曾经师从建筑师维欧勒·勒·杜克（Viollet-le-Duc）')]),
        F('major_works', '采用澳洲原生动植物图样的装饰柱式；1888年文章《澳大利亚艺术》',
          [('S0113', '亨利以其别具一格的装饰柱式而著称，这种柱式采用了澳大利亚原生动植物图样'),
           ('S0113', '在作于1888年的文章《澳大利亚艺术》（Australian Art）中')]),
        F('research_boundary', '本条只记其教学与装饰主张，不记其政治活动细节',
          [('S0113', '后来因为是1871年巴黎公社的活跃分子被判处死刑，被流放到了加多利')], 'inferred', '来源只作经历交代'),
    ],
    '亨利把"民族装饰"当作设计问题提出：拒绝希腊罗马范本，改以本土植物为母题。这是全章最明确的一次风格去殖民化主张。'
))

# ── 5. 亨利的本土装饰主张 ────────────────────────
U_.append(U(
    'idea', 'doctrine', 'subject',
    'idea-henry-native-ornament-ch14',
    '以本土动植物取代希腊罗马范本',
    '亨利拒绝希腊罗马式传统，试图创造不委身于欧洲先例的民族艺术；1888年《澳大利亚艺术》一文中，他品鉴本土植物、花卉与灌木，认为它们可取代希腊罗马范例。',
    [
        F('idea_statement', '以本土植物花卉取代希腊罗马范例，创造民族装饰艺术',
          [('S0113', '他拒绝采用希腊罗马式传统，并试图创造一种不委身于欧洲先例的民族艺术')]),
        F('context', '其装饰柱式采用澳大利亚原生动植物图样',
          [('S0113', '这种柱式采用了澳大利亚原生动植物图样')]),
        F('arguments', '1888年《澳大利亚艺术》品鉴各种本土植物、花卉和灌木',
          [('S0113', '在作于1888年的文章《澳大利亚艺术》（Australian Art）中'),
           ('S0113', '亨利品鉴了各种本土植物、花卉和灌木，认为它们可以在澳大利亚民族装饰艺术的创造中取代希腊罗马式范例')]),
        F('influence', '影响通过学生扩大，毕业生相继成为装饰艺术家或教师',
          [('S0113', '他的影响通过他的学生们得以扩大，他们在毕业后相继成为装饰艺术家或教师')]),
        F('research_boundary', '本条只记这一主张与传播，不记其具体纹样设计',
          [('S0113', '他拒绝采用希腊罗马式传统')], 'inferred', '来源只作主张转述'),
    ]
))

# ── 6. 吕西安·迪尚尼约 ──────────────────────────
U_.append(U(
    'person', 'educator', 'subject',
    'person-lucien-dechaineaux-ch14',
    '吕西安·迪尚尼约',
    '亨利的学生，任教于塔斯马尼亚朗塞斯顿技术学院，后成为霍巴特技术学院校长。',
    [
        F('name_original', 'Lucien Dechaineaux（1869—1957年）',
          [('S0113', '吕西安·迪尚尼约（Lucien Dechaineaux, 1869—1957年）')]),
        F('professional_roles', '设计教师；技术学院校长',
          [('S0113', '他任教于塔斯马尼亚的朗塞斯顿技术学院，后又成为霍巴特技术学院的校长')]),
        F('major_works', '朗塞斯顿技术学院与霍巴特技术学院的教学与校务',
          [('S0113', '他任教于塔斯马尼亚的朗塞斯顿技术学院')]),
        F('research_boundary', '本条只记其教职，不记其作品',
          [('S0113', '其中一个是吕西安·迪尚尼约（Lucien Dechaineaux, 1869—1957年）')], 'inferred', '来源只作师承交代'),
    ]
))

# ── 7. 南澳艺术学校设计学院 ──────────────────────
U_.append(U(
    'institution', 'school', 'subject',
    'institution-sa-school-of-art-ch14',
    '南澳艺术学校设计学院',
    '1861年已在阿德莱德建立设计学院；1882年由南肯辛顿出身的哈里·吉尔任院长，他信奉拉斯金思想并引入陶瓷设计与装饰课程。',
    [
        F('official_name', '南澳艺术学校设计学院',
          [('S0114', '早在1861年，位于阿德莱德的南澳艺术学校就已建立起一个设计学院')]),
        F('founded', '1861年',
          [('S0114', '早在1861年，位于阿德莱德的南澳艺术学校就已建立起一个设计学院')]),
        F('locations', '阿德莱德',
          [('S0114', '位于阿德莱德的南澳艺术学校')]),
        F('key_persons', '哈里·吉尔（1882年任院长）',
          [('S0114', '1882年，哈里·吉尔（Harry Gill, 1855—1916年）担任院长')]),
        F('production_lines', '设计教育；陶瓷设计与装饰课程',
          [('S0114', '他雄心勃勃地引入了一个陶瓷设计和装饰的')]),
        F('research_boundary', '本条只记其设立与课程，不记学生人数',
          [('S0114', '就已建立起一个设计学院')], 'inferred', '来源只作建院交代'),
    ]
))

# ── 8. 哈里·吉尔 ────────────────────────────────
U_.append(U(
    'person', 'educator', 'subject',
    'person-harry-gill-ch14',
    '哈里·吉尔',
    '英国人，曾在伦敦南肯辛顿的国家艺术培训学校学习；1882年任南澳艺术学校设计学院院长，信奉拉斯金思想，引入陶瓷设计与装饰课程。',
    [
        F('name_original', 'Harry Gill（1855—1916年）',
          [('S0114', '哈里·吉尔（Harry Gill, 1855—1916年）')]),
        F('professional_roles', '设计教育者；学院院长',
          [('S0114', '1882年，哈里·吉尔（Harry Gill, 1855—1916年）担任院长')]),
        F('training', '伦敦南肯辛顿的国家艺术培训学校',
          [('S0114', '这个英国人曾经在位于伦敦南肯辛顿的国家艺术培训学校学习')]),
        F('major_works', '南澳艺术学校设计学院的陶瓷设计与装饰课程',
          [('S0114', '他雄心勃勃地引入了一个陶瓷设计和装饰的')]),
        F('research_boundary', '本条只记其教育主张，不记其设计作品',
          [('S0114', '吉尔信奉拉斯金的思想')], 'inferred', '来源只作思想交代'),
    ]
))

# ── 9. 杰姆斯·林顿 ──────────────────────────────
U_.append(U(
    'person', 'educator', 'subject',
    'person-james-linton-ch14',
    '杰姆斯·W.R.林顿',
    '画家之子，其父曾是拉斯金与莫里斯的朋友；来澳前在伦敦斯莱德美术学院学习，1901年在珀斯创建林顿艺术学院，专重家具设计。',
    [
        F('name_original', 'James W.R.Linton（1869—1947年）',
          [('S0115', '杰姆斯·W.R.林顿（James W.R.Linton,1869—1947年）')]),
        F('professional_roles', '设计教育者；艺术学院创办人',
          [('S0115', '1901年，他在珀斯创建了林顿艺术学院')]),
        F('training', '伦敦斯莱德美术学院',
          [('S0115', '来澳之前曾在伦敦斯莱德美术学院学习')]),
        F('major_works', '林顿艺术学院；家具设计教学',
          [('S0115', '1901年，他在珀斯创建了林顿艺术学院')]),
        F('reception', '安妮·格雷认为他对实用美术与装饰艺术的影响比任何人都大',
          [('S0115', '安妮·格雷（Anne Gray）认为，在这一时期的澳大利亚，林顿对于实用美术和装饰艺术的影响比任何人都要大')]),
        F('research_boundary', '本条只记其办学与影响，不记其绘画作品',
          [('S0115', '并鼓励这种教育的发展，尤其是他所擅长的家具设计')], 'inferred', '来源只作办学交代'),
    ],
    '林顿的家世（拉斯金与莫里斯之友）说明工艺美术观念在澳大利亚是通过师承网络而非制度移植进来的。'
))

# ── 10. 林顿艺术学院 ─────────────────────────────
U_.append(U(
    'institution', 'school', 'subject',
    'institution-linton-art-school-ch14',
    '林顿艺术学院',
    '1901年由林顿在珀斯创建，以实用美术教育为宗旨，尤重家具设计；其学生日后成为各领域杰出设计师。',
    [
        F('official_name', '林顿艺术学院',
          [('S0115', '1901年，他在珀斯创建了林顿艺术学院')]),
        F('founded', '1901年',
          [('S0115', '1901年，他在珀斯创建了林顿艺术学院')]),
        F('founders', '杰姆斯·W.R.林顿',
          [('S0115', '1901年，他在珀斯创建了林顿艺术学院')]),
        F('locations', '珀斯',
          [('S0115', '1901年，他在珀斯创建了林顿艺术学院')]),
        F('production_lines', '实用美术教育；家具设计',
          [('S0115', '林顿看到了实用美术教育的匮乏，并鼓励这种教育的发展，尤其是他所擅长的家具设计')]),
        F('research_boundary', '本条只记其设立与教学重点，不记课程结构',
          [('S0115', '他培养的学生日后都成为各领域杰出的设计师')], 'inferred', '来源只作成果评价'),
    ]
))

# ── 11. 约瑟夫·克拉克 ────────────────────────────
U_.append(U(
    'person', 'educator', 'subject',
    'person-joseph-clarke-ch14',
    '约瑟夫·奥古斯丁·克拉克',
    '南肯辛顿毕业生，来澳前在印度孟买设计学院授课；1881年任布里斯班技术学院院长，同时是画家、艺术评论家与杂志插画家。',
    [
        F('name_original', 'Joseph Augustine Clarke（1844—1890年）',
          [('S0116', '约瑟夫·奥古斯丁·克拉克（Joseph Augustine Clarke, 1844—1890年）')]),
        F('professional_roles', '艺术教育家；画家；艺术评论家；杂志插画家',
          [('S0116', '他在那里不仅是一位艺术教育家，还是一位画家、艺术评论家以及杂志插画家')]),
        F('training', '南肯辛顿；曾在印度孟买设计学院授课',
          [('S0116', '是南肯辛顿毕业生'),
           ('S0116', '克拉克来澳之前曾在印度孟买设计学院授课')]),
        F('major_works', '布里斯班技术学院院长（1881年）',
          [('S0116', '在1881年成为布里斯班技术学院的院长')]),
        F('research_boundary', '本条只记其教职与身份，不记其具体作品',
          [('S0116', '在1881年成为布里斯班技术学院的院长')], 'inferred', '来源只作任职交代'),
    ]
))

# ── 12. 刘易斯·哈维 ──────────────────────────────
U_.append(U(
    'person', 'designer', 'subject',
    'person-lewis-harvey-ch14',
    '刘易斯·贾维斯·哈维',
    '克拉克的学生，后任教于布里斯班技术学院，专长木刻与陶瓷；在家具设计中利用木料、木材纹理与花纹达到特殊效果。',
    [
        F('name_original', 'Lewis Jarvis Harvey（1871—1949年）',
          [('S0116', '刘易斯·贾维斯·哈维（Lewis Jarvis Harvey, 1871—1949年）')]),
        F('professional_roles', '木刻师；陶瓷师；设计教师',
          [('S0116', '专业是木刻和陶瓷')]),
        F('teachers', '约瑟夫·奥古斯丁·克拉克',
          [('S0116', '他的一位名叫刘易斯·贾维斯·哈维（Lewis Jarvis Harvey, 1871—1949年）学生')]),
        F('major_works', '家具设计与木料纹理处理',
          [('S0116', '在家具设计中，哈维利用木料、木材纹理和花纹以达到特殊的效果')]),
        F('research_boundary', '本条只记其专长与师承，不记其具体作品',
          [('S0116', '专业是木刻和陶瓷')], 'inferred', '来源只作专长交代'),
    ]
))

out = {'doc_id': DOC, 'batch': 'batch-08', 'units': U_}
os.makedirs(f'{BASE}/extract', exist_ok=True)
json.dump(out, open(f'{BASE}/extract/batch-08.json', 'w', encoding='utf-8'),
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

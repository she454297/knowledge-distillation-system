import json, sys, re, os
sys.path.insert(0,'tools')
from pipeline import norm_text
DOC='2026-design-history-ch12-art-nouveau'
B={json.loads(l)['id']:json.loads(l)['text'] for l in open(f'sources/{DOC}/blocks.jsonl',encoding='utf-8') if l.strip()}
def F(key,value,quotes,state='stated',basis=None,scope=None):
    d={'key':key,'value':value,'state':state}
    if basis: d['basis']=basis
    if scope: d['scope']=scope
    d['evidence']=[{'block':b,'quote':q} for b,q in quotes]
    return d
def U(t,st,role,id,title,desc,fields,sig=''):
    return {'admission':{'a1':True,'a2':True,'a3':True,'a4':True},'type':t,'sub_type':st,'role':role,
            'id':id,'title':title,'description':desc,'fields':fields,'relations':[],'significance':sig,'questions':''}
U_=[]

U_.append(U('publication','journal','subject','publication-ver-sacrum-ch12','《圣春》（Ver Sacrum）',
'分离派于1897至1903年出版的艺术杂志，试图推广分离派的理想和计划。本卡只记来源所述。',[
 F('title_original','Ver Sacrum',[('S0228','“分离派”于1897至1903年出版的艺术杂志《圣春》（Ver Sacrum）')]),
 F('publication_type','艺术杂志',[('S0228','“分离派”于1897至1903年出版的艺术杂志《圣春》（Ver Sacrum）')]),
 F('year_range','1897至1903年',[('S0228','“分离派”于1897至1903年出版的艺术杂志《圣春》（Ver Sacrum）')]),
 F('contents','正文大部分是诗和散文，以一种浓重的衬线体予以排版，被从花到螺旋线以及方块组成的几何图案所包围',[('S0228','正文，大部分是诗和散文，以一种浓重的衬线体予以排版，尽管它们被从花到螺旋线以及方块组成的几何图案所包围（图12.26）')]),
 F('editorial_stance','试图推广“分离派”的理想和计划',[('S0228','《圣春》试图推广“分离派”的理想和计划')]),
 F('research_boundary','本卡只记刊名、刊期与版面特色，不记各期目录',[('S0228','主要的“分离派”艺术家和设计师——克里姆特、奥布里兹、霍夫曼和穆萨')],'inferred','来源另列供稿人'),
],'来源以其为维也纳平面艺术的主要载体。'))

U_.append(U('work','graphic','context','work-klimt-first-secession-poster-ch12','克里姆特第一届分离派展览海报',
'以特修斯与米诺陶罗斯之战隐喻分离派与老一代艺术家之争的海报。本卡只记来源所述。',[
 F('object_type','海报',[('S0229','古斯塔夫·克里姆特为第一届“分离派”展览所做的海报描绘了')]),
 F('designers','古斯塔夫·克里姆特',[('S0229','古斯塔夫·克里姆特为第一届“分离派”展览所做的海报描绘了')]),
 F('design_rationale','描绘分离派艺术家与艺术家之家老一代艺术家之间像特修斯和米诺陶罗斯之间的战斗一样的斗争',[('S0229','描绘了“分离派”艺术家与他们“艺术家之家”（Künstlerhaus）里的老一代艺术家之间所发生的像特修斯（Teseus）和米诺陶罗斯（Minotaur）之间的战斗一样的斗争')]),
 F('instance_boundary','本卡只记第一届分离派展览的该张海报',[('S0229','古斯塔夫·克里姆特为第一届“分离派”展览所做的海报')],'inferred','来源只记该张海报'),
 F('research_boundary','本卡只记来源所述题材与构图，不记后期分离派海报',[('S0229','在上部正在搏斗的特修斯和底部的字母之间，是克里姆特所留下来的前所未有的大块白色空间')],'inferred','来源另记构图'),
],'来源以其说明早期分离派海报的大块白色空间。'))

U_.append(U('person','scholar','actor','person-rudolf-von-larisch-ch12','鲁道夫·凡·拉里奇',
'在应用艺术学校教授字体排印学和纹章学、提出正负空间理论的学者。本卡只记来源所述。',[
 F('name_original','Rudolf von Larisch',[('S0230','鲁道夫·凡·拉里奇(Rudolf von Larisch, 1856—1934年)')]),
 F('birth_death','1856—1934年',[('S0230','鲁道夫·凡·拉里奇(Rudolf von Larisch, 1856—1934年)')]),
 F('professional_roles','在应用艺术学校教授字体排印学和纹章学',[('S0230','他在应用艺术学校（School of Applied Arts）教授字体排印学和纹章学')]),
 F('major_works','《艺术字体范例》；《装饰字体指导》',[('S0230','他将自己的理论出版在一个多卷本研究专著《艺术字体范例》（Beispiele künstlerischer Schrift）之中'),('S0230','他1905年的手稿《装饰字体指导》（Unterricht in Ornamentaler Schrift）包含他学生的很多原创字母表样本')]),
 F('research_boundary','本卡只记来源所述教学与著述，不记全部字体理论',[('S0230','克里姆特对装饰字母的兴趣源于鲁道夫·凡·拉里奇(Rudolf von Larisch, 1856—1934年)的理论')],'inferred','来源只作影响说明'),
],'来源以其为维也纳装饰字母的理论来源。'))

U_.append(U('idea','theory','context','idea-larisch-positive-negative-space-ch12','凡·拉里奇的正负空间理论',
'来源所述使前景和背景图画价值相等、表现为字母稠密纹理区域的理论。本条只记来源所述。',[
 F('idea_statement','凡·拉里奇想出一种正负空间的理论，使前景和背景的图画价值相等',[('S0230','凡·拉里奇想出一种正负空间的理论，使前景和背景的图画价值相等')]),
 F('proponents','鲁道夫·凡·拉里奇',[('S0230','克里姆特对装饰字母的兴趣源于鲁道夫·凡·拉里奇(Rudolf von Larisch, 1856—1934年)的理论')]),
 F('applications','表现为字母所形成的稠密纹理区域',[('S0230','因此表 现为字母所形成的稠密纹理区域')]),
 F('influence','在卡拉曼·穆萨和阿尔弗莱德·罗勒为“分离派”后期设计的海报中也很明显',[('S0230','凡·拉里奇的理论在卡拉曼·穆萨和阿尔弗莱德·罗勒为“分离派”后期设计的海报中也很明显（彩图44）')]),
 F('research_boundary','本条只记来源所述理论及其影响，不写成普遍字体学法则',[('S0230','霍夫曼和穆萨也曾在这里执教')],'inferred','来源另记执教关系'),
],'来源以其解释维也纳装饰字母的视觉逻辑。'))

U_.append(U('publication','book','context','publication-beispiele-kunstlerischer-schrift-ch12','《艺术字体范例》',
'凡·拉里奇出版其正负空间理论的多卷本研究专著。本卡只记来源所述。',[
 F('title_original','Beispiele künstlerischer Schrift',[('S0230','《艺术字体范例》（Beispiele künstlerischer Schrift）')]),
 F('publication_type','多卷本研究专著',[('S0230','他将自己的理论出版在一个多卷本研究专著《艺术字体范例》（Beispiele künstlerischer Schrift）之中')]),
 F('year_range','第一卷面世于1900年',[('S0230','第一卷面世于1900年')]),
 F('authors_editors','鲁道夫·凡·拉里奇',[('S0230','他将自己的理论出版在一个多卷本研究专著《艺术字体范例》（Beispiele künstlerischer Schrift）之中')]),
 F('research_boundary','本卡只记书名、性质与首卷年份，不记各卷内容',[('S0230','他1905年的手稿《装饰字体指导》（Unterricht in Ornamentaler Schrift）包含他学生的很多原创字母表样本')],'inferred','来源另记另一手稿'),
],'来源以其为装饰字体理论的出版载体。'))

U_.append(U('idea','principle','context','idea-hungarian-folk-national-style-ch12','匈牙利现代民族风格取向',
'来源所述匈牙利把民间传统塑造成现代民族风格、而非完全新奇设计的方法。本条只记来源所述。',[
 F('idea_statement','匈牙利工匠和设计师试图 把他们的民间传统塑造成一种现代民族风格而不是完全新奇的设计的方法',[('S0236','匈牙利工匠和设计师试图 把他们的民间传统塑造成一种现代民族风格而不是完全新奇的设计的方法')]),
 F('context','匈牙利在奥匈帝国中只有省的地位，将对新艺术的兴趣与蓬勃发展的国家认同感结合起来',[('S0236','匈牙利在奥匈帝国中只有省的地位，于是将它对一种新艺术的兴趣与蓬勃发展的国家认同感结合起来')]),
 F('critiques','维也纳分离派艺术家对艺术与手工艺运动中的民间或乡村方面不太感兴趣',[('S0236','在维也纳，“分离派”艺术家对于“艺术与手工艺运动”中的民间或乡村方面的内容不太感兴趣')]),
 F('research_boundary','本条只记来源所述取向，不写成完整匈牙利设计史',[('S0236','相反，他们寻求发展一种受城市富有的中产阶级所喜欢的精致城市风格')],'inferred','来源另记维也纳取向'),
],'来源以其区分匈牙利与维也纳的新艺术路径。'))

U_.append(U('institution','association','subject','institution-godollo-colony-ch12','葛德乐艺术家聚居地',
'大约成立于1901年、受拉斯金与莫里斯及托尔斯泰启发的匈牙利艺术家聚居地。本卡只记来源所述。',[
 F('official_name','葛德乐（Gödöllő）艺术家聚居地',[('S0237','一个位于离布达佩斯不远的葛德乐（Gödöllő）市，大约成立于1901年的艺术家聚居地')]),
 F('founded','大约成立于1901年',[('S0237','大约成立于1901年的艺术家聚居地')]),
 F('founders','阿拉达·克洛索夫-克里奇、桑多·纳齐、伊斯特凡·麦德亚兹、艾德·塔罗兹凯－魏干德、马里斯卡·伍迪、里奥·贝尔芒特',[('S0237','该聚居地的其他成员包括平面艺术家及设计师桑多·纳齐（Sándor Nagy, 1868—1950年）'),('S0237','这里一名主要工匠是纺织工人里奥·贝尔芒特（Leo Belmonte, 1875—1956 年）')]),
 F('workforce','到1906年，编织工作室已经雇用了40到50名当地女孩',[('S0238','到1906年，它已经雇用了40到50名当地女孩生产墙帷')]),
 F('production_lines','挂毯、地毯、陶瓷、玻璃、金属制品、书籍装帧和工人公寓用的标准化家具',[('S0238','他们所生产出来的作品有挂毯、地毯、陶瓷、玻璃、金属制品、书籍装帧和工人公寓用的标准化家具')]),
 F('research_boundary','本卡只记来源所述宗旨、规模与产品，不记全部成员作品',[('S0238','葛德乐的艺术家寻求雇佣手工艺人，将其作为一种创造融洽的精神社区的方式')],'inferred','来源只作宗旨说明'),
],'来源以其为匈牙利民间传统与现代设计结合的机构。'))

U_.append(U('person','designer','actor','person-aladar-korosfoi-kriesch-ch12','阿拉达·克洛索夫-克里奇',
'拉斯金和莫里斯最强有力的匈牙利追随者，葛德乐艺术家聚居地的创办人和领导者。本卡只记来源所述。',[
 F('name_original','Aladár Körösföi-Kriesch',[('S0237','阿拉达·克洛索夫-克里奇（Aladár Körösföi-Kriesch, 1863—1920年）')]),
 F('birth_death','1863—1920年',[('S0237','阿拉达·克洛索夫-克里奇（Aladár Körösföi-Kriesch, 1863—1920年）')]),
 F('professional_roles','艺术家；葛德乐艺术家聚居地创办人和领导者',[('S0237','拉斯金和莫里斯最强有力的追随者是艺术家阿拉达·克洛索夫-克里奇（Aladár Körösföi-Kriesch, 1863—1920年）'),('S0237','艺术家聚居地创办人和领导者')]),
 F('major_works','创办并领导葛德乐艺术家聚居地；以匈牙利民间艺术为基础创造公共生活方式',[('S0237','艺术家聚居地创办人和领导者'),('S0239','克洛索夫－克里奇和其他的葛德乐艺术家以他们对匈牙利民间艺术的热爱为基础努力创造一种公共生活方式')]),
 F('research_boundary','本卡只记来源所述办聚居地与主张，不记全部绘画作品',[('S0239','由于克洛索夫-克里奇的去世')],'inferred','来源另记聚居地衰落'),
],'来源以其为匈牙利艺术与手工艺运动的核心人物。'))

U_.append(U('publication','book','context','publication-magyar-nep-muveszete-ch12','《匈牙利人民艺术》',
'葛德乐艺术家为其绘制图画、由丹索·马拉亚编辑的五卷本民间艺术学术作品。本卡只记来源所述。',[
 F('title_original','A magyar nép művészete',[('S0239','《匈牙利人民艺术》（A magyar nép művészete）')]),
 F('publication_type','五卷本学术作品',[('S0239','该书是一部五卷本学术作品')]),
 F('year_range','来源未给刊行年',[],'not_found',scope='来源本段只记卷数、编者与内容'),
 F('authors_editors','编辑及主要写作人是艺术作家丹索·马拉亚',[('S0239','编辑及主要写作人是艺术作家丹索·马拉亚（Dezső Malonyay）')]),
 F('contents','民间服装、刺绣及木刻用图案、家具设计和关于乡村建筑的广泛信息',[('S0239','内容包括民间服装、刺绣及木刻用图案、家具设计和关于乡村建筑的广泛信息')]),
 F('research_boundary','本卡只记书名、性质与内容，不记各卷细目',[('S0239','葛德乐艺术家为《匈牙利人民艺术》（A magyar nép művészete）绘制了很多图画')],'inferred','来源另记绘图关系'),
],'来源以其为葛德乐民间传统研究的文本。'))

U_.append(U('institution','firm','context','institution-zsolnay-ceramics-ch12','乔纳伊陶瓷公司',
'1853年由米克洛斯·乔纳伊创办、生产现代陶瓷器物并以伊红釉著称的匈牙利公司。本卡只记来源所述。',[
 F('official_name','乔纳伊陶瓷公司',[('S0240','米克洛斯·乔纳伊（Miklós Zsolnay, 1800—1880年）1853年创办的乔纳伊陶瓷公司')]),
 F('founded','1853年创办',[('S0240','米克洛斯·乔纳伊（Miklós Zsolnay, 1800—1880年）1853年创办的乔纳伊陶瓷公司')]),
 F('founders','米克洛斯·乔纳伊',[('S0240','米克洛斯·乔纳伊（Miklós Zsolnay, 1800—1880年）1853年创办的乔纳伊陶瓷公司')]),
 F('production_lines','从建筑嵌板和瓷砖到花瓶、碗、盘子和更适应于国际市场的茶托',[('S0240','生产了一系列现代陶瓷器物，从建筑嵌板和瓷砖到花瓶、碗、盘子和更适应于国际市场的茶托')]),
 F('research_boundary','本卡只记来源所述创办与产品，不记全部国际合作',[('S0240','公司还与著名的匈牙利艺术家约瑟夫·里坡－罗奈（Jószef Rippl-Rónai, 1861—1927年）合作')],'inferred','来源另记合作'),
],'来源以其为匈牙利新艺术陶瓷的代表。'))

U_.append(U('work','ceramic','context','work-zsolnay-eosin-ceramics-ch12','乔纳伊伊红釉陶瓷器物',
'以明显对比颜色和伊红虹彩釉为特色的乔纳伊公司现代陶瓷器物。本卡只记来源所述。',[
 F('object_type','陶瓷器物',[('S0240','生产了一系列现代陶瓷器物')]),
 F('designers','茱莉亚·乔纳伊；约瑟夫·里坡－罗奈',[('S0240','为公司设计了很多图案的公司创办人的女儿茱莉亚·乔纳伊'),('S0240','公司还与著名的匈牙利艺术家约瑟夫·里坡－罗奈（Jószef Rippl-Rónai, 1861—1927年）合作')]),
 F('materials','被称作“伊红”（eosin）的丰富虹彩釉',[('S0240','被称作“伊红”（eosin）的丰富虹彩釉')]),
 F('instance_boundary','本卡只记乔纳伊公司生产的该类现代陶瓷器物',[('S0240','生产了一系列现代陶瓷器物')],'inferred','来源只记该类产品'),
 F('research_boundary','本卡只记该类器物的材料与设计者，不记全部器型',[('S0240','在1878年的巴黎博览会上获得巨大成功之后')],'inferred','来源另记博览会'),
],'来源以其为匈牙利新艺术陶瓷的材料特色。'))

U_.append(U('person','designer','actor','person-julia-zsolnay-ch12','茱莉亚·乔纳伊',
'乔纳伊公司创办人的女儿，为公司设计很多图案并以兰花图案设计咖啡及茶器具。本卡只记来源所述。',[
 F('name_original','Júlia Zsolnay',[('S0240','茱莉亚·乔纳伊（Júlia Zsolnay, 1856—1950年）')]),
 F('birth_death','1856—1950年',[('S0240','茱莉亚·乔纳伊（Júlia Zsolnay, 1856—1950年）')]),
 F('professional_roles','为乔纳伊陶瓷公司设计图案的设计师',[('S0240','为公司设计了很多图案的公司创办人的女儿茱莉亚·乔纳伊')]),
 F('major_works','用兰花图案设计的一套咖啡及茶的器具',[('S0240','用兰花图案设计了一套咖啡及茶的器具（图12.27）')]),
 F('research_boundary','本卡只记来源所述图案设计，不记全部作品',[('S0240','她的丈夫泰德·斯库斯基（Tide Sikorski, 1852—1940年）是为乔纳伊公司工作的人中最著名的 艺术家之一')],'inferred','来源另记其丈夫'),
],'来源以其为乔纳伊公司图案设计的代表。'))

U_.append(U('term','technique_name','context','term-eosin-glaze-ch12','伊红（eosin）釉',
'乔纳伊公司瓷器所用的丰富虹彩釉。本卡只记来源所述。',[
 F('term_original','eosin',[('S0240','被称作“伊红”（eosin）的丰富虹彩釉')]),
 F('term_zh','伊红',[('S0240','被称作“伊红”（eosin）的丰富虹彩釉')]),
 F('definition','丰富的虹彩釉',[('S0240','被称作“伊红”（eosin）的丰富虹彩釉')]),
 F('scope_note','乔纳伊公司的瓷器以明显的对比颜色和伊红釉为特色',[('S0240','公司的瓷器以明显的对比颜色和被称作“伊红”（eosin）的丰富虹彩釉为特色')]),
 F('term_type','工艺名',[('S0240','被称作“伊红”（eosin）的丰富虹彩釉')],'inferred','来源以釉色命名'),
 F('research_boundary','本卡只记来源所述釉名与特色，不记全部陶瓷釉料',[('S0240','乔纳伊陶瓷公司继续为国际客户包括维也纳罗斯柴尔德家族（Viennese Rothschild family）生产瓷器')],'inferred','来源另记客户'),
],'来源以其为乔纳伊瓷器的辨识特征。'))

U_.append(U('idea','principle','context','idea-godollo-folk-art-interest-ch12','葛德乐对民间传统的探索与宣传',
'来源所述葛德乐聚居地不同于英国同类组织之处在于探索与宣传民间传统。本条只记来源所述。',[
 F('idea_statement','葛德乐聚居地和它在英国同类组织的一个不同之处是其成员对于探索和宣传民间传统的兴趣',[('S0239','葛德乐聚居地和它在英国同类组织的一个不同之处是其成员对于探索和宣传民间传统的兴趣')]),
 F('applications','为《匈牙利人民艺术》绘制了很多图画；把民间材料运用到巨大壁画、彩绘玻璃、挂毯和建筑中',[('S0239','葛德乐艺术家为《匈牙利人民艺术》（A magyar nép művészete）绘制了很多图画'),('S0239','他们还把这些材料运用到自己的作品中，以巨大壁画、彩绘玻璃、挂毯 和建筑为特色')]),
 F('influence','塔罗兹凯－魏甘德在一次适用于工人阶级家庭的家具竞赛中获得了头奖',[('S0239','塔罗兹凯－魏甘德在一次适用于工人阶级家庭的家具竞赛中获得了头奖')]),
 F('research_boundary','本条只记来源所述民间传统取向，不写成全部葛德乐活动',[('S0239','他们想要融合艺术与生活的意图与当时欧洲其他艺术团体的想法相似')],'inferred','来源只作比较'),
],'来源以其区分匈牙利聚居地与英国艺术与手工艺组织。'))

for u in U_:
    if u['type']=='work' and not any(f['key']=='materials' for f in u['fields']):
        u['fields'].append(F('materials','来源未给材料',[],'not_found',scope='来源本段未记材料'))
err=[]
for u in U_:
    for f in u['fields']:
        qn=norm_text(''.join(c['quote'] for c in f['evidence']))
        for num in re.findall(r'\d{3,}',f['value']):
            if num not in qn: err.append((u['id'],f['key'],'数字',num))
        for c in f['evidence']:
            if norm_text(c['quote']) not in norm_text(B[c['block']]):
                err.append((u['id'],f['key'],'引文',c['block'],c['quote'][:60]))
print('单元',len(U_),'问题',len(err))
for e in err: print(e)
if not err:
    p=f'sources/{DOC}/extract/batch-10.json'
    json.dump({'doc_id':DOC,'batch':'batch-10','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

import json, sys, re, os
sys.path.insert(0,'tools')
from pipeline import norm_text
DOC='2026-design-history-ch10-arts-and-crafts'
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

U_.append(U('publication','journal','subject','publication-hobby-horse-ch10','《木马》',
'世纪行会1884年开始发行的文学与艺术季刊，英国19世纪后期第一本自觉设计的小杂志。本卡只记来源所述。',[
 F('title_original','《木马》（Hobby Horse）',[('S0133','文学与艺术季刊《木马》（Hobby Horse）')]),
 F('publication_type','文学与艺术季刊',[('S0133','文学与艺术季刊')]),
 F('year_range','1884年开始发行',[('S0133','世纪行会于1884年开始发行文学与艺术季刊')]),
 F('authors_editors','马克穆多；赫伯特·霍恩',[('S0133','该杂志的编辑是马克穆多和赫伯特·霍恩（Herbert Horne, 1864—1916年）')]),
 F('editorial_stance','目的是提升人们对世纪行会的兴趣，并出版优秀年轻作家和艺术家的作品',[('S0133','目的是提升人们对世纪行会的兴趣，并出版优秀年轻作 家和艺术家的作品。')]),
 F('research_boundary','本卡只记刊名、刊期、编辑与目的，不记各期目录',[('S0135','《木马》是英国19世纪后期自觉设计的第一本小杂志')],'inferred','来源只作地位说明'),
],'来源称其为英国19世纪后期自觉设计的第一本小杂志。'))

U_.append(U('person','designer','context','person-emery-walker-ch10','艾莫瑞·沃克',
'奇西威克印刷厂的印刷和字体排印大师，马克穆多的设计顾问，后引导莫里斯建厂。本卡只记来源所述。',[
 F('name_original','Emery Walker',[('S0135','艾莫瑞·沃克（Emery Walker, 1851—1933年）')]),
 F('birth_death','1851—1933年',[('S0135','艾莫瑞·沃克（Emery Walker, 1851—1933年）')]),
 F('professional_roles','奇西威克印刷厂的印刷和字体排印大师',[('S0135','奇西威克印刷厂（Chiswick Press）的印刷和字体排印大师')]),
 F('major_works','《木马》设计顾问；1888年艺术与手工艺展览协会印刷讲座；丹弗印刷厂字体设计',[('S0135','马克穆多在设计和字体排印方面的顾问是艾莫瑞·沃克'),('S0139','1888年，对印刷史有着广泛知识和许多实践经验的沃克，受邀为“艺术与手工艺展览协会”举办了一次关于印刷的讲座。'),('S0160','沃克为印刷厂设计的罗马字体源于尼古拉斯·詹森（Nicolas Jenson）16世纪的原型“普林尼”（Pliny）。')]),
 F('research_boundary','本卡只记其印刷与字体排印角色，不记私人生活',[('S0139','这次讲座以及随后与沃克的交流使莫里斯决心成立自己的印刷企业')],'inferred','来源只作影响说明'),
],'来源把莫里斯建厂决心归于与沃克的讲座和交流。'))

U_.append(U('idea','principle','context','idea-hobby-horse-design-ch10','《木马》的整体设计',
'来源所述《木马》在版面和插图上的整体设计及其对欧洲小杂志的影响。本条只记来源所述。',[
 F('idea_statement','印刷在手工纸上的《木马》有着以宽页边距和雅致字体排印所形成的得体版面设计',[('S0136','印刷在手工纸上的《木马》有着以宽页边距和雅致字体排印所形成的得体版面设计。')]),
 F('applications','马克穆 多、赫伯特·豪恩（Herbert Horne）和希文·伊米奇为文章设计木版插图、首字母和相关配饰',[('S0136','马克穆 多、赫伯特·豪恩（Herbert Horne）和希文·伊米奇为文章设计木版插图、首字母和相关配饰。')]),
 F('influence','它同样成为欧洲大陆其他小杂志的样板，如比利时的《当下及以后》，可能还有维也纳的《圣春》和德国的《潘》和《青年》',[('S0136','它同样成为欧洲大陆其他小杂志的样板，如比利时的《当下及以后》（Van Nu en Straks），可能还有维也纳的《圣春》（Ver Sacrum）和德国的《潘》（Pan）和《青年》（Jugend）。')]),
 F('research_boundary','本条只记来源所述设计与影响，不把“可能”写成确定因果',[('S0136','可能还有维也纳的《圣春》（Ver Sacrum）和德国的《潘》（Pan）和《青年》（Jugend）。')],'inferred','来源用“可能”限定'),
],'来源称其已成为向欧洲大陆介绍英国设计的杂志。'))

U_.append(U('institution','publisher','subject','institution-kelmscott-press-ch10','凯尔姆斯哥特印刷厂',
'莫里斯决心成立、设计自己字体的私人印刷企业，1892至1898年间出版53种书刊。本卡只记来源所述。',[
 F('official_name','凯尔姆斯哥特印刷厂（Kelmscott Press）',[('S0139','凯尔姆斯哥特印刷厂')]),
 F('founded','来源未给成立年，只记已有1892年版本页',[('S0141','版本页，1892 年')],'not_found',scope='来源本段以1892年版本页与1894年印刷为据'),
 F('founders','威廉·莫里斯',[('S0139','使莫里斯决心成立自己的印刷企业凯尔姆斯哥特印刷厂')]),
 F('production_lines','书刊',[('S0147','出版了53种不同的书刊。')]),
 F('holdings','53种不同的书刊',[('S0147','出版了53种不同的书刊。')]),
 F('research_boundary','本卡只记成立缘由与出版规模，不记各书目录',[('S0147','莫里斯在世时及去世后的两年是凯尔姆斯哥特印刷厂兴旺发展的六年')],'inferred','来源只作时期说明'),
],'来源强调其经营动机是生产有美感的书而非政治宣传。'))

U_.append(U('work','typeface','subject','work-golden-typeface-ch10','金色字体',
'莫里斯第一种字体，源于15世纪威尼斯字体与鲁伯斯字母。本卡只记来源所述。',[
 F('object_type','字体',[('S0143','作为莫里斯第一种字体的典范')]),
 F('title_original','GOLDEN',[('S0143','他称其为“金色”（GOLDEN）')]),
 F('designers','威廉·莫里斯',[('S0143','他称其为“金色”')]),
 F('design_rationale','他想用它印制《贾科布·德·沃罗根的金色传说》',[('S0143','他称其为“金色”（GOLDEN）是因为他想用它印制《贾科布·德·沃罗根的金色传说》（The Golden Legend by Jacobus de Voragine）。')]),
 F('structure_joint','获得金色的基本形式源自于描画照相放大版的鲁伯斯字母，减少了粗体和细体之间的反差',[('S0143','莫里斯获得金色的基本形式源自于描画照 相放大版的鲁伯斯字母，减少了粗体和细体之间的反差')]),
 F('instance_boundary','本卡指该字体设计，不推及莫里斯其他字体',[('S0143','作为莫里斯第一种字体的典范')],'inferred','来源用“第一种”限定'),
 F('research_boundary','本卡只记命名与形式来源，不记全部字模',[('S0143','对反差的偏见致使他特别不喜欢波多尼字体')],'inferred','来源只作偏好说明'),
],'来源以鲁伯斯字母和威尼斯字体说明其形式来源。'))

U_.append(U('work','typeface','context','work-troy-chaucer-typefaces-ch10','特洛伊体与乔叟体',
'莫里斯设计的两种附属字体，分别用于《特洛伊史》与《杰弗雷·乔叟作品集》。本卡只记来源所述。',[
 F('object_type','字体',[('S0144','莫里斯还设计了两种附属字体：“特洛伊”和“乔叟”。')]),
 F('title_original','Troy / Chaucer',[('S0144','“特洛伊”和“乔叟”')]),
 F('designers','威廉·莫里斯',[('S0144','莫里斯还设计了两种附属字体')]),
 F('design_rationale','前者的命名是因为他将这种字体用于再版的威廉·卡克斯顿翻译的《特洛伊史》',[('S0144','前者的命名是因为他将这种字体用于再版的威廉·卡克斯顿（William Caxton）翻译的《特洛伊史》（The Recuyell of the Histories of Troy）')]),
 F('variants','他创造的第三种字体“乔叟”，是特洛伊体的简化版，用于他的中世纪诗作《杰弗雷·乔叟作品集》的出版',[('S0144','他创造的第三种字体“乔叟”，是特洛伊体的简化版，用于他的中世纪诗作《杰弗雷·乔叟作品集》（The Works of Geoffrey Chaucer）的出版。')]),
 F('instance_boundary','本卡指两款附属字体设计，不推及金色字体',[('S0144','两种附属字体')],'inferred','来源用“附属”限定'),
 F('research_boundary','本卡只记命名、用途与关系，不记字形细节',[('S0144','对于特洛伊字体，莫里斯被德国第一位印刷工人的早期德文黑体字（Fraktur font）所吸引')],'inferred','来源只作来源说明'),
],'来源把乔叟体作为特洛伊体的简化版。'))

U_.append(U('publication','book','subject','publication-chaucer-kelmscott-ch10','凯尔姆斯哥特版《杰弗雷·乔叟作品集》',
'莫里斯版556页著作，花四年完成，有87套伯恩－琼斯木刻插图。本卡只记来源所述。',[
 F('title_original','《杰弗雷·乔叟作品集》（The Works of Geoffrey Chaucer）',[('S0148','莫里斯版的《杰弗雷·乔叟作品集》（The Works of Geoffrey Chaucer）')]),
 F('publication_type','书',[('S0148','这本556页的书花了四年时间才完成')],'inferred','依来源所述出版形式'),
 F('year_range','在他去世前四个月才完工',[('S0148','在他去世前四个月才完工')]),
 F('authors_editors','威廉·莫里斯',[('S0148','凯尔姆斯哥特印刷厂的至高无上荣耀是莫里斯版的')]),
 F('illustrations','87套由伯恩-琼斯绘画的木刻插图',[('S0148','有87套由伯恩-琼斯绘画的木刻插图。')]),
 F('contents','一部14世纪后期的书，其中包含了一群英国朝圣者在去坎特伯雷托马斯·贝克特圣陵参观的路上所讲的一系列故事',[('S0148','这是一部14世纪后期的书， 其中包含了一群英国朝圣者在去坎特伯雷托马斯·贝克特圣陵（Thomas Becket in Canterbury）参观的路上所讲的一系列故事')]),
 F('research_boundary','本卡只记页数、工期、插图与装饰数量，不记全部故事',[('S0148','莫里斯为插图设计了14个大的和18个较小的框边')],'inferred','来源只作数量说明'),
],'来源称其为凯尔姆斯哥特印刷厂的至高无上荣耀。'))

U_.append(U('idea','principle','context','idea-kelmscott-page-design-ch10','凯尔姆斯哥特的跨页设计方法',
'莫里斯把跨页而非单页视作设计基本单元，并将建筑学方法带入书籍设计。本条只记来源所述。',[
 F('idea_statement','莫里斯将一种建筑学方法带入到书籍设计中，他相信从纸和墨的选择到边缘空白尺寸和字母空间的所有元素共同构成了书籍的美',[('S0146','莫里斯将一种建筑学方法带入到书籍设计中，他相信从纸和墨的选择到边缘空白尺寸和字母空间的所有元素共同构成了书籍的美。')]),
 F('applications','二人倡导对一种早期方式的回归，即将跨页而不是许多现代印刷人所认为的单页视作 设计的基本单元',[('S0146','二人倡导对一种早期方式的回归，即将跨页而不是许多现代印刷人所认为的单页视作 设计的基本单元。')]),
 F('key_terms','《闪亮平原的故事》',[('S0146','这是一部名为《闪亮平原的故事》（The Story of the Glittering Plain, 1894 年）（图 10.13）的神话小说。')]),
 F('research_boundary','本条只记该方法在来源中的表述，不记全部版面实例',[('S0146','莫里斯对于文本和插图在跨页幅面中平衡的深思熟虑')],'inferred','来源只作评价'),
],'来源以《闪亮平原的故事》作为该方法实例。'))

U_.append(U('institution','publisher','context','institution-doves-press-ch10','丹弗印刷厂',
'1900年由科布登-桑德森与艾莫瑞·沃克创办，出版约50部书。本卡只记来源所述。',[
 F('official_name','丹弗印刷厂（Doves Press）',[('S0150','那些在产品质量上最能够与凯尔姆斯哥特印刷厂相比的印刷厂是艾什德尼印刷厂（Ashendene Press）和丹弗印刷厂（Doves Press）。')]),
 F('founded','1900年',[('S0159','和私人印刷厂运动的“灰衣主教”（éminence grise）艾莫瑞·沃克于1900年创办。')]),
 F('founders','库布顿·桑德森；艾莫瑞·沃克',[('S0159','该印刷厂由书籍装订商库布顿·桑德森（T. J. Cobden-Sanderson, 1840—1922年）和私人印刷厂运动的“灰衣主教”')]),
 F('production_lines','书',[('S0160','丹弗印刷厂出版了约50部书。')]),
 F('research_boundary','本卡只记创办年、创办人与产量，不记全部书目',[('S0159','丹弗印刷厂对于莫里斯在装饰性页面爱好的追随最少')],'inferred','来源只作比较'),
],'来源称其追随莫里斯装饰性页面最少。'))

U_.append(U('publication','book','context','publication-doves-bible-ch10','《丹弗圣经》',
'五卷本，1903至1905年发行，指明通向现代字体排印风格的道路。本卡只记来源所述。',[
 F('title_original','《丹弗圣经》（Doves Bible）',[('S0160','五卷本《丹弗圣经》（Doves')]),
 F('publication_type','书',[('S0160','其最大成果是五卷本')],'inferred','依来源所述出版形式'),
 F('year_range','发行于1903至1905年',[('S0161','Bible），发行于1903至1905年。')]),
 F('editorial_stance','因为其严格的布局和对字体的依赖而不是传达文本观念的装饰，《丹弗圣经》指明了通向现代字体排印风格的道路',[('S0161','因为其严格的布局和对字体的依赖而不是传达文本观念的装饰，《丹弗圣经》指明了通向现代字体排印风格的道路。')]),
 F('illustrations','爱德华·约翰斯顿所设计的首字母为该书增色很多',[('S0161','爱德华·约翰斯顿（Edward Johnston）所设计的首字母为该书增色很多')]),
 F('research_boundary','本卡只记卷数、发行年与风格判断，不记全部经文',[('S0161','这位书法大家在中心学校（Central School）时曾在莱斯比指导下学习和工作')],'inferred','来源只作背景'),
],'来源把它视为通向现代字体排印风格的标志。'))

U_.append(U('institution','publisher','context','institution-ashendene-press-ch10','艾什德尼印刷厂',
'霍恩斯比创办，产品质量最能与凯尔姆斯哥特相比的私人印刷厂之一。本卡只记来源所述。',[
 F('official_name','艾什德尼印刷厂（Ashendene Press）',[('S0150','艾什德尼印刷厂（Ashendene Press）')]),
 F('founders','查尔斯·亨利·圣约翰·霍恩斯比',[('S0150','艾什德尼印刷厂由查尔斯·亨利·圣约翰·霍恩斯比（Charles Henry St. John Hornsby, 1867—1946年）创办')]),
 F('founded','1895年',[('S0150','他1895年在这里印制了自己的第一本小书。')]),
 F('research_boundary','本卡只记创办人、首印年与质量定位，不记全部书目',[('S0150','像莫里斯一样，霍恩斯对于能够提供激动人心可能性的字体处理的书籍更感兴趣')],'inferred','来源只作取向说明'),
],'来源把它与丹弗印刷厂并列为质量最接近凯尔姆斯哥特的印刷厂。'))

U_.append(U('institution','publisher','context','institution-essex-house-press-ch10','艾塞克斯府印刷厂',
'阿什比在成立手工艺行会与学校两年后于伦敦创办。本卡只记来源所述。',[
 F('official_name','艾塞克斯府印刷厂（Essex House Press）',[('S0162','艾塞克斯府印刷厂（Essex House Press）')]),
 F('founded','来源记为成立手工艺行会与学校两年后',[('S0162','查尔斯·罗伯特·阿什比在他成立手工艺行会和学校的两年后在伦敦创办了')]),
 F('founders','查尔斯·罗伯特·阿什比',[('S0162','阿什比在他成立手工艺行会和学校的两年后在伦敦创办了')]),
 F('production_lines','文学书籍；《圣诗集》',[('S0163','艾塞克斯大厦印刷厂印刷了一些文学书籍'),('S0163','艾塞克斯大厦印刷厂所出的主要作品是1902年印刷的用16世纪白话英语写作的《圣诗集》（Psalter）。')]),
 F('research_boundary','本卡只记创办缘由与产品，不记全部书目',[('S0162','他购买的两台莫里斯曾经在凯尔姆斯哥特用过的阿尔宾印刷机')],'inferred','来源只作设备说明'),
],'来源说他购得莫里斯用过的阿尔宾印刷机并雇佣其团队关键成员。'))

U_.append(U('event','commission','context','event-central-school-of-arts-crafts-ch10','中央工艺美术学校的建立',
'1896年伦敦市议会选定莱斯比为新学校联合校长，意在发展装饰艺术的工业化应用。本条只记来源所述。',[
 F('event_type','新学校的建立与校长任命',[('S0171','他被伦敦市议会选定为一个新学校——中央工艺美术学校的联合校长')]),
 F('date_range','1896年',[('S0171','1896年，他被伦敦市议会选定为一个新学校')]),
 F('participants','威廉·理查德·莱斯比；伦敦市议会',[('S0171','他被伦敦市议会选定为一个新学校')]),
 F('process','该校意图发展装饰艺术的工业化应用',[('S0171','该校意图发展装饰艺术的工业化应用。')]),
 F('result','莱斯比继续将自己定位为一个教育家而不是建筑师或家具设计师',[('S0171','莱斯比继续将自己定位为一个教育家而不是建筑师或家具设计师。')]),
 F('research_boundary','本条只记建校与任命，不记全部课程',[('S0172','制图和绘画是工匠教育的一部分')],'inferred','来源另段述课程'),
],'来源以该校作为莱斯比教育转向的标志。'))

U_.append(U('idea','principle','context','idea-lethaby-practical-training-ch10','莱斯比的实践训练教育',
'中央工艺美术学校以制图和绘画为工匠教育一部分，坚持教职人员为从业设计师。本条只记来源所述。',[
 F('idea_statement','莱斯比坚持让他的所有员工都要像教师一样是从业设计师',[('S0172','莱斯比坚持让他的所有员工都要像教师一样是从业设计师。')]),
 F('proponents','莱斯比',[('S0172','在中央工艺美术学校里')]),
 F('applications','制图和绘画是工匠教育的一部分',[('S0172','在中央工艺美术学校里，制图和绘画是工匠教育的一部分')]),
 F('influence','这种聚焦于实践经验的方式是英国设计教育的重大改变，为欧洲大陆上艺术学校改革中类似的强调工艺技术的做法指 出了道路',[('S0172','这种聚焦于实践经验的方式是英国设计教育的重大改变，为欧洲大陆上艺术学校改革中类似的强调工艺技术的做法指 出了道路。')]),
 F('research_boundary','本条只记该教育方式及其影响，不记全部课程表',[('S0171','虽然莱斯比不是拉斯金或者莫里斯的绝对追随者，但他分享了他们关于技艺重要性的信念')],'inferred','来源只作思想背景'),
],'来源把这一方式视为英国设计教育的重大改变。'))

U_.append(U('person','educator','subject','person-crane-educator-ch10','瓦尔特·克兰（教育家）',
'艺术工作者协会创办人之一，1893年任曼彻斯特艺术学校设计教学负责人，后任皇家艺术学院院长。本卡只记来源所述。',[
 F('name_original','Walter Crane',[('S0173','瓦尔特·克兰（Walter Crane）')]),
 F('professional_roles','设计教育家',[('S0173','艺术工作者协会的另一位创办人瓦尔特·克兰（Walter Crane）成为曼彻斯特艺术学校设计教学的负责人。')]),
 F('major_works','《装饰艺术的主张》；《设计的基础》；《线与形》',[('S0173','1892年，他出版了《装饰艺术的主张》（The Claims of Decorative Art）'),('S0173','1898年，他关于设计的演讲集以《设计的基础》（The Bases of Design）面世。'),('S0173','《线与形》（Line and Form）出版于1900年')]),
 F('research_boundary','本卡只记其教育职务与著作，不记其插画作品',[('S0173','这使他成为当时英国最重要的设计教育家。')],'inferred','来源只作评价'),
],'来源称他为当时英国最重要的设计教育家。'))

U_.append(U('publication','journal','subject','publication-studio-ch10','《工作室》',
'英国第一份艺术期刊，由霍尔姆与怀特推动，向欧洲大陆传播英国艺术与手工艺运动。本卡只记来源所述。',[
 F('title_original','《工作室》',[('S0177','《工作室》，英国的第一份艺术期刊')]),
 F('publication_type','艺术期刊',[('S0177','英国的第一份艺术期刊')]),
 F('authors_editors','查尔斯·霍尔姆；格里森·怀特',[('S0177','查尔斯·霍尔姆（Charles Holme, 1848—1923年）和艺术作家格里森·怀特（Gleeson White, 1851—1898年）'),('S0177','他成为杂志的第一位编辑。')]),
 F('illustrations','比亚兹莱设计了杂志第一期的封面',[('S0177','如奥博利·比亚兹莱，他设计了杂志第一期的封面。')]),
 F('contents','文章是有关于所有当时主要艺术与手工艺设计师和新插图师的',[('S0177','《工作室》的特色是，文章是有关于所有当时主要艺术与手工艺设计师和新插图师的，如奥博利·比亚兹莱，他设计了杂志第一期的封面。')]),
 F('distribution','这份杂志在欧洲大陆被热切地阅读着，这无疑使他们对莫里斯、马克穆多、阿什比和其他人的作品产生了极大的兴趣',[('S0177','这份杂志在欧洲大陆被热切地阅读着，这无疑使他们对莫里斯、马克穆多、阿什比和其他人的作品产生了极大的兴趣。')]),
 F('year_range','来源未给创刊年',[],'not_found',scope='来源本段未记创刊年与刊期'),
 F('research_boundary','本卡只记刊名、推动者与传播作用，不记各期目录',[('S0177','文章是有关于所有当时主要艺术与手工艺设计师和新插图师的')],'inferred','来源只作内容概述'),
],'来源把它列为运动向国外传播的三个渠道之一。'))

U_.append(U('event','exhibition','context','event-arts-crafts-overseas-ch10','艺术与手工艺展览协会的海外展览',
'1891年布鲁塞尔首次海外展览及1902年都灵博览会意大利展出。本条只记来源所述。',[
 F('event_type','海外展览',[('S0178','第三个推动艺术与手工艺的渠道是英国设计师作品的展览。')]),
 F('date_range','1891年；1902年',[('S0178','第一次海外展览是在1891年的布鲁塞尔'),('S0178','还在1902年都灵博览会上 一个由瓦尔特·克兰组织的展览中在意大利展出。')]),
 F('location','布鲁塞尔；都灵',[('S0178','第一次海外展览是在1891年的布鲁塞尔'),('S0178','在1902年都灵博览会上')]),
 F('process','在布鲁塞尔激发了一个类似的组织“艺术协会”，并强烈影响了艺术家组织“自由美学”',[('S0178','在那里它激发了一个类似的组织“艺术协会”（L’Association pour l’Art），并强烈影响了艺术家组织“自由美学”')]),
 F('research_boundary','本条只记两次海外展览，不记全部巡展',[('S0178','其成员专注于所有艺术形式的联合。')],'inferred','来源只作组织说明'),
],'来源以布鲁塞尔展览说明该运动在欧洲大陆的组织扩散。'))

U_.append(U('person','scholar','context','person-muthesius-ch10','赫曼·穆特修斯',
'受普鲁士贸易局派遣赴英学习，回国后著《英国的房子》并在德意志制造联盟建立中起作用。本卡只记来源所述。',[
 F('name_original','Hermann Muthesius',[('S0179','赫曼·穆特修斯（Hermann Muthesius（1861—1927年）')]),
 F('birth_death','1861—1927年',[('S0179','赫曼·穆特修斯（Hermann Muthesius（1861—1927年）')]),
 F('professional_roles','德国建筑与设计研究者',[('S0179','写作了大量关于英国建筑和设计的文章')]),
 F('major_works','《英国的房子》',[('S0179','其中的大部分收录在他1904至1905年间的庞大三卷本研究著作《英国的房子》中。')]),
 F('research_boundary','本卡只记其英国考察与著述，不记德意志制造联盟全部活动',[('S0179','在致力于将德国艺术与产业联合起来的“德意志制造联盟”在1907年的建立中')],'inferred','来源跨块叙述'),
],'来源把他作为德国接受英国艺术与手工艺影响的关键人物。'))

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
                err.append((u['id'],f['key'],'引文',c['block'],c['quote'][:50]))
print('单元',len(U_),'问题',len(err))
for e in err: print(e)
if not err:
    p=f'sources/{DOC}/extract/batch-05.json'
    json.dump({'doc_id':DOC,'batch':'batch-05','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

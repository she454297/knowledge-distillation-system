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
def U(t,st,role,id,title,desc,fields,sig='',q=''):
    return {'admission':{'a1':True,'a2':True,'a3':True,'a4':True},'type':t,'sub_type':st,'role':role,
            'id':id,'title':title,'description':desc,'fields':fields,'relations':[],'significance':sig,'questions':q}
U_=[]

U_.append(U('person','designer','subject','person-mackmurdo-ch10','阿瑟·赫吉特·马克穆多',
'世纪行会创办人，追随拉斯金并追求简洁风格。本卡只记来源所述。',[
 F('name_original','Arthur Heygate Mackmurdo',[('S0061','阿瑟·赫吉特·马克穆多（Arthur Heygate Mackmurdo, 1851—1942 年）')]),
 F('birth_death','1851—1942 年',[('S0061','阿瑟·赫吉特·马克穆多（Arthur Heygate Mackmurdo, 1851—1942 年）')]),
 F('professional_roles','世纪行会创办人；设计师',[('S0061','怀着将普通物品的生产提升至艺术领域的目的在 1882 年成立了“世纪行会”')]),
 F('major_works','世纪行会；《雷恩市教堂》扉页；“克罗莫的鸟”印花棉布',[('S0061','成立了“世纪行会”（Century Guild）'),('S0065','他1883年设计的《雷恩市教堂》（Wren\'s City Churches）'),('S0070','“克罗莫的鸟”（Cromer Bird）印花棉布设计')]),
 F('training','在牛津主要听拉斯金讲座，就读于其所在绘画学院',[('S0061','马克穆多进入牛津后主要是听他的讲座，并就读于他所在的绘画学院。')]),
 F('research_boundary','本卡只记其设计身份与代表作为，不记其社会改革著作',[('S0063','马克穆多对于社会哲学的兴趣比对现实政治中日常事务的兴趣要更多')],'inferred','来源只作兴趣说明'),
],'来源称拉斯金比莫里斯对他影响更大。'))

U_.append(U('institution','association','subject','institution-century-guild-ch10','世纪行会',
'1882年由马克穆多与希文·伊米奇成立，1888年解散。本卡只记来源所述。',[
 F('official_name','世纪行会（Century Guild）',[('S0061','“世纪行会”（Century Guild）')]),
 F('founded','1882年',[('S0061','在 1882 年成立了“世纪行会”（Century Guild）')]),
 F('founders','阿瑟·赫吉特·马克穆多；希文·伊米奇',[('S0061','马克穆多和希文·伊米奇（Selwyn Image, 1849—1930 年）')]),
 F('dissolved','1888年解散，不是因为财务困难，而是成员发展出其他兴趣',[('S0071','仅仅六年之后，1888年世纪行会就解散了，不是因为财务困难，而是因为其成员发展出其他兴趣，决定走他们各自的路。')]),
 F('production_lines','铁和黄铜的门扣、合页、板材、烛台，以及其他金工制品；壁纸；纺织品；家具',[('S0071','尤其是铁和黄铜的门扣、合页、板材、烛台，以及其他金工制品，和壁纸设计、纺织品和其他商业公司生产的家具')]),
 F('research_boundary','本卡只记成立、解散与产品类别，不记每件作品',[('S0064','世纪行会的许多工作是以马克穆多的设计为基础。')],'inferred','来源只作概述'),
],'来源把它与莫里斯公司对照，尤重其简洁风格。'))

U_.append(U('publication','journal','context','publication-fors-clavigera-ch10','《福斯·克拉维基亚》',
'拉斯金月刊，马克穆多热切追随，其中提出一些社会理论。本卡只记来源所述。',[
 F('title_original','《福斯·克拉维基亚》[Fors Clavigera]',[('S0061','《福斯·克拉维基亚》[Fors Clavigera')]),
 F('publication_type','月刊',[('S0061','他热切地追随着拉斯金的月刊')]),
 F('year_range','1871年开始发行',[('S0061','在该杂志 1871 年开始发行的前一年')]),
 F('authors_editors','拉斯金',[('S0061','在该杂志中，拉斯金提出了他曾在《给未来者言》')]),
 F('research_boundary','本卡只记刊名、刊期与马克穆多的追随，不记译注全文',[('S0061','一些奇怪社会理论')],'inferred','来源只作概述'),
],'来源指出该刊承载拉斯金在《给未来者言》中首次明确提出的社会理论。'))

U_.append(U('institution','association','context','institution-guild-of-st-george-ch10','圣乔治公会',
'拉斯金1871年成立，意图以中世纪理想生活为基础建立艺术家和技工社区。本卡只记来源所述。',[
 F('official_name','圣乔治公会（Guild of St. George）',[('S0062','圣乔治公会（Guild of St. George）的成立')]),
 F('founded','1871年',[('S0062','他在1871年成立该公会的目的是')]),
 F('founders','拉斯金',[('S0062','拉斯金宣布了圣乔治公会（Guild of St. George）的成立')]),
 F('research_boundary','本卡只记成立目的与来源所述结果，不记公会章程',[('S0062','公会并没有什么成果。')],'inferred','来源只作结果'),
],'来源称除了小村舍博物馆与少量工人住所外并无成果。'))

U_.append(U('idea','polemic','context','idea-mackmurdo-craft-status-ch10','恢复装饰工艺的应有地位',
'马克穆多提议在绘画和雕塑之外恢复建筑、装饰等工艺的地位。本条只记来源所述。',[
 F('idea_statement','在绘画和雕塑之外恢复建筑、装饰、玻璃彩绘、陶器、木刻和金属工艺的应有地位',[('S0061','马克穆多提议：“在绘画和雕塑之外恢复建筑、装饰、玻璃彩绘、陶器、木刻和金属工艺的应有地位。”')]),
 F('proponents','马克穆多',[('S0061','遵循着莫里斯对“次要艺术”（The Lesser Arts）的呼吁')]),
 F('research_boundary','本条只记该提议在来源中的表述，不记其实施结果',[('S0061','以消除美术与装饰艺术的分离')],'inferred','来源只作目的'),
],'来源把它与莫里斯“次要艺术”的呼吁相连。'))

U_.append(U('idea','principle','context','idea-century-guild-outsourcing-ch10','世纪行会的设计外包',
'世纪行会相当一部分设计工作由已成立的制造商生产。本条只记来源所述。',[
 F('idea_statement','世纪行会相当一部分设计工作由已成立的制造商生产',[('S0064','世纪行会相当一部分设计工作由已成立的制造商生产')]),
 F('applications','壁纸是杰弗里公司，纺织品是辛普森－古德里公司，家具是柯林斯－洛克公司',[('S0064','比如壁纸是杰弗里公司（Jeffrey and Co.），纺织品是辛普森－古德里公司（Simpson & Godlee），家具是柯林斯－洛克公司（Collins & Lock）。')]),
 F('critiques','莫里斯试图有选择地使用机器，而马克穆多则不太关心是否由他本人亲自做',[('S0064','莫里斯试图有选择地使用机器，而马克穆多则不太关心是否由他本人亲自做。')]),
 F('research_boundary','本条只记外包方式，不记各厂商合同条款',[('S0064','马克穆多则追求一种简洁的风格。')],'inferred','来源只作风格对照'),
],'来源以三家厂商说明其生产组织与莫里斯的差异。'))

U_.append(U('work','graphic','subject','work-wrens-city-churches-title-ch10','《雷恩市教堂》扉页',
'马克穆多1883年设计，以其弯曲线条被一些学者视为新艺术早期例子。本卡只记来源所述。',[
 F('object_type','书籍扉页',[('S0067','图 10.05：阿瑟·赫吉特·马克穆多，《雷恩市教堂》扉页，1883 年。')]),
 F('title_original','Wren\'s City Churches',[('S0065','《雷恩市教堂》（Wren\'s City Churches）')]),
 F('designers','阿瑟·赫吉特·马克穆多',[('S0065','马克穆多卓越的绘图技巧在他1883年设计的')]),
 F('design_date','1883 年',[('S0067','《雷恩市教堂》扉页，1883 年。')]),
 F('markings','扉页上弯曲的线',[('S0065','马克穆多扉页上弯曲的线是新艺术的早期例子')]),
 F('instance_boundary','本卡指该幅扉页设计，不推及全书装帧',[('S0065','一书的扉页上彰显无遗')],'inferred','来源指扉页'),
 F('research_boundary','本卡只记年份、设计者与被来源讨论的线条，不判定新艺术归属',[('S0065','但是这个看法仅仅只是建立在形式类比之上的，并不受历史环境所支持。')],'stated','来源明确存疑'),
],'来源反对仅凭形式类比把它定为新艺术，更建议联系日本印刷品。'))

U_.append(U('idea','theory','context','idea-mackmurdo-japanese-line-ch10','马克穆多线条的日本关联',
'来源认为把扉页线条与日本印刷品飘逸线条相联系比新艺术归属更有意义。本条只记来源所述。',[
 F('idea_statement','将该扉页与马克穆多可能已经知道的日本印刷品中飘逸的线条相联系更有意义',[('S0065','因此，将该扉页与马克穆多可能已经知道的日本印刷品中飘逸的线条相联系更有意义。')]),
 F('critiques','很多学者赞成历史学家尼古拉斯·佩夫斯纳的论断：马克穆多扉页上弯曲的线是新艺术的早期例子，但是这个看法仅仅只是建立在形式类比之上的',[('S0065','很多学者赞成历史学家尼古拉斯·佩夫斯纳（Nikolaus Pevsner）的论断：马克穆多扉页上弯曲的线是新艺术的早期例子，但是这个看法仅仅只是建立在形式类比之上的')]),
 F('research_boundary','本条只记来源所作的解释倾向，不断定影响事实',[('S0065','可能已经知道')],'inferred','来源用“可能”限定'),
],'来源保留了“可能已经知道”的限定。'))

U_.append(U('work','textile','context','work-cromer-bird-ch10','“克罗莫的鸟”印花棉布',
'马克穆多设计，在清淡花卉背景上印有花卉和鸟的花纹。本卡只记来源所述。',[
 F('object_type','印花棉布',[('S0070','“克罗莫的鸟”（Cromer Bird）印花棉布设计')]),
 F('title_original','Cromer Bird',[('S0070','“克罗莫的鸟”（Cromer Bird）')]),
 F('designers','阿瑟·赫吉特·马克穆多',[('S0070','马克穆多在其1883年的雕花椅的花型剪影上重复了他在《雷恩市教堂》中所用的旋转线条')]),
 F('markings','在清淡的花卉背景上印有花卉和鸟的花纹',[('S0070','在清淡的花卉背景上印有花卉和鸟的花纹。')]),
 F('instance_boundary','本卡指该图案设计，不推及马克穆多其他织物',[('S0070','印花棉布设计')],'inferred','来源指单款'),
 F('research_boundary','本卡只记纹样，不记印制厂商',[('S0064','纺织品是辛普森－古德里公司')],'inferred','来源另述通用外包'),
],'来源以它与雕花椅并列说明旋转线条的重复使用。'))

U_.append(U('event','disruption','context','event-century-guild-dissolution-ch10','世纪行会解散',
'1888年世纪行会解散，原因是成员兴趣转移而非财务困难。本条只记来源所述。',[
 F('event_type','世纪行会解散',[('S0071','1888年世纪行会就解散了')]),
 F('date_range','1888年',[('S0071','仅仅六年之后，1888年世纪行会就解散了')]),
 F('cause','其成员发展出其他兴趣，决定走他们各自的路',[('S0071','不是因为财务困难，而是因为其成员发展出其他兴趣，决定走他们各自的路。')]),
 F('process','仅仅六年之后，1888年世纪行会就解散了',[('S0071','仅仅六年之后，1888年世纪行会就解散了')]),
 F('research_boundary','本条只记来源所述解散时间与原因，不记成员后续去向',[('S0071','不是因为财务困难')],'stated','来源明确排除财务原因'),
],'来源明确把解散归于成员兴趣转移。'))

U_.append(U('event','exhibition','context','event-london-international-exhibition-1862-ch10','1862年伦敦国际博览会',
'科尔策划、为1851年水晶宫展览后续，设有展示阿礼国收藏的日本庭院。本条只记来源所述。',[
 F('event_type','伦敦国际博览会',[('S0073','“伦敦国际博览会”（London\'s International Exhibition）')]),
 F('date_range','1862年',[('S0073','第一次正式在英格兰露面是在1862年的“伦敦国际博览会”')]),
 F('organizers','亨利·科尔',[('S0073','该展览由亨利·科尔策划')]),
 F('process','为1851年水晶宫展览的后续；展览的一个特色是日本庭院',[('S0073','为1851年水晶宫展览的后续。展览的一个特色是日本庭院')]),
 F('participants','英国首任驻日公使阿礼国爵士',[('S0073','里面展示的是英国首任驻日公使阿礼国爵士（Sir Rutherford Alcock）收藏的手工艺品。')]),
 F('research_boundary','本条只记展览策划、年份与日本庭院，不记全部展品',[('S0073','暗含着日本美学的马克穆多作品第一次正式在英格兰露面')],'inferred','来源只作背景'),
],'来源以该展览作为日本美学在英国正式露面的场合。'))

U_.append(U('idea','theory','context','idea-japanese-aesthetics-art-movement-ch10','日本美学与艺术运动',
'来源所述日本美学使艺术运动设计师厌恶笨重维多利亚家具与杂乱面貌。本条只记来源所述。',[
 F('idea_statement','日本美学使艺术运动中的设计师们厌恶笨重的维多利亚风格家具和在典型中产阶级休息室中所展现出来的杂乱面貌',[('S0074','日本美学使艺术运动中的设计师们厌恶笨重的维多利亚风格家具和在典型中产阶级休息室中所展现出来的杂乱面貌')]),
 F('key_terms','艺术运动或唯美主义',[('S0074','这一风格在19世纪60至70年代很流行')]),
 F('critiques','一般而言，日本手工艺品对艺术与手工艺设计师们几乎没有什么影响，但要将马克穆多和深受其影响的查尔斯·安尼斯雷·沃塞除外',[('S0074','一般而言，日本手工艺品对艺术与手工艺设计师们几乎没有什么影响，但这要将马克穆多和深受其影响的查尔斯·安尼斯雷·沃塞')]),
 F('research_boundary','本条只记来源所述影响范围，不记全部日本主义作品',[('S0074','尽管这一状况在戈德温（E.W.Godwin）设计的家具上尤为明显。')],'inferred','来源只作例外说明'),
],'来源把影响明确限定在马克穆多与沃塞等人。'))

U_.append(U('person','designer','context','person-voysey-ch10','查尔斯·安尼斯雷·沃塞',
'深受马克穆多影响的英国设计师。本卡只记来源所述。',[
 F('name_original','Charles Annesley Voysey',[('S0074','查尔斯·安尼斯雷·沃塞（Charles Annesley Voysey, 1857—1941年）')]),
 F('birth_death','1857—1941年',[('S0074','查尔斯·安尼斯雷·沃塞（Charles Annesley Voysey, 1857—1941年）')]),
 F('professional_roles','设计师',[('S0074','深受其影响的查尔斯·安尼斯雷·沃塞')]),
 F('major_works','来源只记其受马克穆多影响，未列具体作品',[],'not_found',scope='来源本段只作影响陈述'),
 F('research_boundary','本卡只记该影响关系，不记其作品',[('S0074','深受其影响的')],'inferred','来源只作影响说明'),
],'来源把他列为日本美学影响的少数例外之一。'))

U_.append(U('idea','theory','context','idea-art-movement-market-ch10','艺术运动与中产消费市场',
'来源所述批量化艺术产品市场与中产阶级身份确立的关系。本条只记来源所述。',[
 F('idea_statement','这些设计师的成功表明了新兴的批量化生产的艺术性产品市场和崛起的中产阶级消费群体想要通过对有品位的家具及家用装饰品的选择来确立其身份这两者间的密切关系',[('S0075','这些设计师的成功表明了新兴的批量化生产的艺术性产品市场和崛起的中产阶级消费群体想要通过对有品位的家具及家用装饰品的选择来确立其身份这两者间的密切关系。')]),
 F('applications','艺术运动设计师们主要是为家具、壁纸、陶瓷和金属制品制造商工作',[('S0075','艺术运动设计师们主要是为家具、壁纸、陶瓷和金属制品制造商工作。')]),
 F('key_terms','他们的顾客是想寻求一种更为轻松和更现代家庭陈设风格的英国中产阶级人士',[('S0075','他们产品的顾客是想寻求一种更为轻松和更现代家庭陈设风格的英国中产阶级人士。')]),
 F('research_boundary','本条只记来源所述的市场关系，不记销售数据',[('S0075','为个人客户委托和批量化产品的设计。')],'inferred','来源只作生产形态说明'),
],'来源把设计成功与中产阶级身份消费相连。'))

U_.append(U('person','designer','subject','person-godwin-ch10','爱德华·威廉·戈德温',
'最欣赏日本美学的艺术运动设计师，关注空间的抽象运用。本卡只记来源所述。',[
 F('name_original','E. W. Godwin',[('S0076','戈德温（E. W. Godwin, 1833—1886年）')]),
 F('birth_death','1833—1886年',[('S0076','戈德温（E. W. Godwin, 1833—1886年）')]),
 F('professional_roles','艺术运动设计师',[('S0076','艺术运动设计师并没有接受拉斯金和莫里斯的道德价值和社会理想')]),
 F('major_works','1867年自助餐桌；为惠斯勒设计的“白屋”',[('S0076','戈德温1867年的自助餐桌'),('S0080','戈德温1878年给他设计了一处被称为“白屋”（White House）的住所')]),
 F('research_boundary','本卡只记其日本美学取向与两件作品，不记全部作品',[('S0076','戈德温（E. W. Godwin, 1833—1886年）是最为欣赏日本美学的人')],'inferred','来源只作评价'),
],'来源强调他关注抽象空间与比例而非表面的日本图像。'))

U_.append(U('work','furniture','subject','work-godwin-sideboard-ch10','戈德温1867年自助餐桌',
'乌木餐柜，以实与虚的平衡体现日本美学情感，后由威廉·瓦特批量生产。本卡只记来源所述。',[
 F('object_type','自助餐桌',[('S0076','戈德温1867年的自助餐桌最早是设计出来给他自己用的')]),
 F('designers','爱德华·威廉·戈德温',[('S0076','戈德温1867年的自助餐桌')]),
 F('design_date','1867年',[('S0078','红木（乌木）餐柜，1867年。')]),
 F('manufacturers','威廉·瓦特',[('S0076','后来由英国家具制造商威廉·瓦特（William Watt）投入批量化生产')]),
 F('materials','乌木',[('S0078','红木（乌木）餐柜，1867年。')]),
 F('structure_joint','桌面的上面是直线型框架，托着两个被装饰着蓝、白色瓷片的托架所分开的长方形柜子',[('S0076','桌面的上面是直线型框架，托着两个被装饰着蓝、白色瓷片的托架所分开的长方形柜子。')]),
 F('instance_boundary','本卡指该餐桌设计，不推及瓦特生产的其他家具',[('S0076','这件家具典型体现了他对日本美学情感的运用')],'inferred','来源指单件设计'),
 F('research_boundary','本卡只记年份、材料、结构与生产者，不记尺寸',[('S0076','实与虚的平衡赋予了餐桌以一种轻灵')],'inferred','来源只作风格评价'),
],'来源以它作为盎格鲁－日本客厅系列家具的风格特征。'))

U_.append(U('idea','principle','context','idea-godwin-void-solid-ch10','戈德温的虚实平衡',
'来源所述戈德温以实与虚的平衡赋予餐桌轻灵，体现日本美学情感。本条只记来源所述。',[
 F('idea_statement','实与虚的平衡赋予了餐桌以一种轻灵',[('S0076','实与虚的平衡赋予了餐桌以一种轻灵')]),
 F('proponents','戈德温',[('S0076','塑造出了戈德温为瓦特所设计的盎格鲁－日本（Anglo-Japanese）客厅系列家具的风格特征。')]),
 F('key_terms','他对比较抽象地运用的空间和比例更感兴趣',[('S0076','他对比较抽象地运用的空间和比例更感兴趣。')]),
 F('research_boundary','本条只记该原则在来源中的表述，不推及全部日本美学',[('S0076','相对于别致的表象而言，如樱花、身着和服的女人，或者宁静的园林')],'inferred','来源只作对照'),
],'来源把抽象空间与比例置于表象之上。'))

U_.append(U('person','designer','context','person-whistler-ch10','麦克尼尔·惠斯勒',
'美国侨民、画家，以“为艺术而艺术”信念吸引公众注意。本卡只记来源所述。',[
 F('name_original','McNeill Whistler',[('S0080','麦克尼尔·惠斯勒（McNeill Whistler, 1834—1903年）')]),
 F('birth_death','1834—1903年',[('S0080','麦克尼尔·惠斯勒（McNeill Whistler, 1834—1903年）')]),
 F('professional_roles','画家',[('S0080','作为一名画家，他相信艺术的视觉快感')]),
 F('major_works','《玫瑰色和银白色的组合：瓷国公主》；《蓝与金的协奏曲：老巴特西桥》；孔雀屋',[('S0080','《玫瑰色和银白色的组合：瓷国公主》（Rose and Silver: The Princess from the Land of Porcelain, 1864年）'),('S0080','《蓝与金的协奏曲：老巴特西桥》（Harmony in Blue and Gold: Old Battersea Bridge, 1872年）'),('S0081','这间餐厅又被称作“孔雀屋”（The Peacock Room）')]),
 F('research_boundary','本卡只记其艺术主张与代表作品，不记生平细节',[('S0080','惠斯勒引人注目的个性和为艺术而艺术的信念')],'inferred','来源只作评价'),
],'来源称其个性把公众注意带向艺术运动。'))

U_.append(U('building','interior','subject','building-peacock-room-ch10','孔雀屋',
'惠斯勒为利兰设计的餐厅，以统一色彩设计服从于一种氛围。本卡只记来源所述。',[
 F('building_type','餐厅室内',[('S0081','这间餐厅又被称作“孔雀屋”（The Peacock Room）')]),
 F('location','来源未给所在城市',[],'not_found',scope='来源本段只记委托方为利物浦商人'),
 F('original_name','The Peacock Room',[('S0081','“孔雀屋”（The Peacock Room）')]),
 F('designers','麦克尼尔·惠斯勒',[('S0081','惠斯勒将他对氛围的兴趣用于他为一位富有的利物浦商人弗里德里克·利兰（Frederick Leyland）所设计的餐厅之中。')]),
 F('clients','弗里德里克·利兰',[('S0081','为一位富有的利物浦商人弗里德里克·利兰（Frederick Leyland）所设计的餐厅')]),
 F('spatial_program','把墙涂成了蓝色，在木制品上装饰金色的图案，在表面上用金色和银色画了两只孔雀',[('S0081','但惠斯勒把墙涂成了蓝色，在木制品上装饰金色的图案，在表面上用金色和银色画了两只孔雀（彩图32）。')]),
 F('research_boundary','本卡只记委托、色彩处理与评价，不记争论详情',[('S0081','因为利兰对惠斯勒设计的不满所引发的争论而声名狼藉。')],'inferred','来源只作争议提及'),
],'来源称其为19世纪70年代室内设计美学的主要范例。'))

U_.append(U('idea','principle','context','idea-whistler-art-for-art-ch10','惠斯勒的为艺术而艺术',
'惠斯勒相信艺术的视觉快感及传达氛围而非具体意义或道德宣言。本条只记来源所述。',[
 F('idea_statement','他相信艺术的视觉快感以及它传达一种氛围而非具体的意义或者道德宣言',[('S0080','作为一名画家，他相信艺术的视觉快感以及它传达一种氛围而非具体的意义或者道德宣言。')]),
 F('proponents','惠斯勒',[('S0080','惠斯勒引人注目的个性和为艺术而艺术的信念')]),
 F('critiques','这些绘画是罗塞蒂和其他拉斐尔前派成员在他们绘画中所描绘的中世纪传说的解药',[('S0080','这些绘画是罗塞蒂和其他拉斐尔前派成员在他们绘画中所描绘的中世纪传说的解药。')]),
 F('research_boundary','本条只记该信念在来源中的表述，不记其全部画作',[('S0080','这些绘画是罗塞蒂和其他拉斐尔前派成员在他们绘画中所描绘的中世纪传说的解药。')],'inferred','来源只作举例'),
],'来源把这一信念与拉斐尔前派中世纪传说相对照。'))

U_.append(U('person','designer','context','person-talbert-ch10','布鲁斯·塔伯特',
'为杰弗里公司设计纺织品与壁纸、并著书讨论家具哥特形式的艺术家。本卡只记来源所述。',[
 F('name_original','Bruce Talbert',[('S0082','布鲁斯·塔伯特（Bruce Talbert, 1838—1881年）')]),
 F('birth_death','1838—1881年',[('S0082','布鲁斯·塔伯特（Bruce Talbert, 1838—1881年）')]),
 F('professional_roles','艺术运动设计师',[('S0082','其他的艺术运动设计师包括布鲁斯·塔伯特')]),
 F('major_works','《应用于家具、金属加工和家庭装饰的哥特形式》',[('S0082','该书名为《应用于家具、金属加工和家庭装饰的哥特形式》')]),
 F('research_boundary','本卡只记其产品设计领域与著作，不记全部作品',[('S0082','塔波特给杰弗里公司所设计的纺织品和壁纸上有经常是来源于日本的大画幅花、水果和装饰清淡的地面上的树叶。')],'inferred','来源只作作品概述'),
],'来源称其著作提升了他作为家具设计师的声望。'))

U_.append(U('publication','book','context','publication-gothic-forms-ch10','《应用于家具、金属加工和家庭装饰的哥特形式》',
'塔伯特1868年著作，含单件设计与整体室内陈设建议。本卡只记来源所述。',[
 F('title_original','《应用于家具、金属加工和家庭装饰的哥特形式》（Gothic Forms Applied to Furniture, Metal Work and Decoration for Domestic Purposes）',[('S0082','《应用于家具、金属加工和家庭装饰的哥特形式》（Gothic Forms Applied to Furniture, Metal Work and Decoration for Domestic Purposes）')]),
 F('publication_type','书',[('S0082','因为他1868年的一本书而得到提升')],'inferred','依来源所述出版形式'),
 F('year_range','1868年',[('S0082','因为他1868年的一本书而得到提升')]),
 F('authors_editors','布鲁斯·塔伯特',[('S0082','塔伯特作为一名家具设计师的声望因为他1868年的一本书而得到提升，该书名为《应用于家具、金属加工和家庭装饰的哥特形式》')]),
 F('contents','里面既有单个物件的设计，也有对整个室内陈设的建议',[('S0082','里面既有单个物件的设计，也有对整个室内陈设的建议。')]),
 F('research_boundary','本卡只记出版年与内容范围，不记各图版',[('S0082','塔伯特作为一名家具设计师的声望')],'inferred','来源只作评价'),
],'来源以该书说明设计师通过出版提升声望。'))

U_.append(U('person','designer','context','person-lewis-day-ch10','路易斯·戴依',
'为多家生产商设计多门类装饰品并出版教材的设计师。本卡只记来源所述。',[
 F('name_original','Lewis F. Day',[('S0082','路易斯·戴依（Lewis. F. Day, 1845—1910年）')]),
 F('birth_death','1845—1910年',[('S0082','路易斯·戴依（Lewis. F. Day, 1845—1910年）')]),
 F('professional_roles','设计师',[('S0083','作为一名设计师，戴依（Lewis F. Day）成功地招揽到了业务')]),
 F('major_works','《图案解析》；《装饰策划》；《装饰 中的自然》',[('S0083','这包括《图案解析》（The Anatomy of Pattern, 1887年）、《装饰策划》（The Planning of Ornament, 1890年）和《装饰 中的自然》（Nature in Ornament, 1892 年）。')]),
 F('research_boundary','本卡只记其跨门类设计与教材，不记全部作品',[('S0083','他为不同的生产商进行壁纸、彩绘玻璃、刺绣、地毯、瓷砖、陶器和书籍封面方面的设计')],'inferred','来源只作门类列举'),
],'来源把他与塔波特、德莱赛并列为多产设计师。'))

U_.append(U('publication','book','context','publication-hints-household-taste-ch10','《家居品位指导》',
'伊斯特列克1867年著作，19世纪70至80年代最具影响力的中产家庭布置手册。本卡只记来源所述。',[
 F('title_original','《家居品位指导》（Hints on Household Taste, 1867年）',[('S0084','《家居品位指导》（Hints on Household Taste, 1867年）')]),
 F('publication_type','参考手册',[('S0084','最具影响力的参考手册')]),
 F('year_range','1867年',[('S0084','《家居品位指导》（Hints on Household Taste, 1867年）')]),
 F('authors_editors','查尔斯·伊斯特列克',[('S0084','查尔斯·伊斯特列克（Charles Eastlake, 1836—1906年）所写的')]),
 F('editorial_stance','该书最重要的是拉斯金价值观中的对材料的诚实和设计的简洁性',[('S0084','该书最重要的是拉斯金价值观中的对材料的诚实和设计的简洁性。')]),
 F('illustrations','大量由伊斯特列克亲手绘制的插图提升了不同时期家具、地毯、壁纸和瓷砖的感染力',[('S0084','大量由伊斯特列克亲手绘制的插图提升了不同时期家具、地毯、壁纸和瓷砖的感染力。')]),
 F('research_boundary','本卡只记出版年、立场与插图，不记全书条目',[('S0084','作为范例，他提供了一幅传统温莎椅的制图。')],'inferred','来源只作举例'),
],'来源称其不能明确等同于艺术运动，但影响巨大。'))

U_.append(U('person','critic','context','person-oscar-wilde-ch10','奥斯卡·王尔德',
'诗人、剧作家及散文家，最大程度提升艺术运动的美学重要性。本卡只记来源所述。',[
 F('name_original','Oscar Wilde',[('S0085','奥斯卡·王尔德（Oscar Wilde）')]),
 F('professional_roles','诗人、剧作家及散文家',[('S0085','诗人、剧作家及散文家奥斯卡·王尔德')]),
 F('major_works','1882年“家庭装饰”演讲',[('S0085','在1882年于美国发表的“家庭装饰”（House Decoration）演讲中')]),
 F('training','在牛津期间在拉斯金指导下学习',[('S0085','尽管在牛津期间他在拉斯金的指导下学习')]),
 F('research_boundary','本卡只记其对艺术运动的作用，不记其文学全部作品',[('S0085','他还是惠斯勒的崇拜者，并成为惠斯勒的“为艺术而艺术”哲学的热心代言人。')],'inferred','来源只作立场说明'),
],'来源以他作为惠斯勒哲学的代言人。'))

U_.append(U('person','designer','context','person-edmund-evans-ch10','艾德蒙·伊文斯',
'彩色印刷商，与克兰合作生产玩具书。本卡只记来源所述。',[
 F('name_original','Edmund Evans',[('S0087','艾德蒙·伊文斯（Edmund Evans）')]),
 F('professional_roles','彩色印刷商',[('S0087','由彩色印刷商艾德蒙·伊文斯（Edmund Evans）生产')]),
 F('major_works','与瓦尔特·克兰合作的玩具书',[('S0087','瓦尔特·克兰（Walter Crane, 1845—1915年）为之绘制插图的玩具书。')]),
 F('research_boundary','本卡只记其印刷角色与克兰合作，不记全部出版物',[('S0088','艾德蒙·伊文斯在彩色印刷上所开创的技术优势')],'inferred','来源另述技术优势'),
],'来源以他所开创的彩色印刷技术优势说明儿童书籍插图的变化。'))

U_.append(U('person','designer','context','person-walter-crane-ch10','瓦尔特·克兰',
'为伊文斯绘制玩具书插图的艺术家，曾在林顿处做学徒。本卡只记来源所述。',[
 F('name_original','Walter Crane',[('S0087','瓦尔特·克兰（Walter Crane, 1845—1915年）')]),
 F('birth_death','1845—1915年',[('S0087','瓦尔特·克兰（Walter Crane, 1845—1915年）')]),
 F('professional_roles','书籍插画家',[('S0087','为之绘制插图的玩具书')]),
 F('training','还是孩童时就在著名木刻家威廉·吉姆斯·林顿那里做学徒',[('S0087','还是孩童时，克兰就在著名木刻家威廉·吉姆斯·林顿（W. J. Linton）那里做学徒。')]),
 F('major_works','《仙船》',[('S0087','《仙船》（The Fairy Ship, 1869年）')]),
 F('research_boundary','本卡只记其学徒、玩具书与日本版画关系，不记全部作品',[('S0087','克兰为伊文斯设计并绘制了大量玩具书')],'inferred','来源只作概述'),
],'来源以《仙船》说明其与日本版画的密切关系。'))

U_.append(U('work','graphic','context','work-fairy-ship-ch10','《仙船》',
'克兰1869年玩具书，以强烈不对称构图和大胆用色显示与日本版画关系。本卡只记来源所述。',[
 F('object_type','玩具书插图',[('S0087','《仙船》（The Fairy Ship, 1869年）')]),
 F('title_original','The Fairy Ship',[('S0087','《仙船》（The Fairy Ship, 1869年）')]),
 F('designers','瓦尔特·克兰',[('S0087','克兰为伊文斯设计并绘制了大量玩具书')]),
 F('design_date','1869年',[('S0087','《仙船》（The Fairy Ship, 1869年）')]),
 F('markings','以强烈的不对称构图和大胆的用色',[('S0087','《仙船》（The Fairy Ship, 1869年）以强烈的不对称构图和大胆的用色显示出其与日本版画的密切关系（彩图33）')]),
 F('instance_boundary','本卡指该书插图设计，不推及克兰其他玩具书',[('S0087','大量玩具书，包括各种启蒙书、童话故事以及他自己所写的故事。')],'inferred','来源指其中一种'),
 F('research_boundary','本卡只记年份与构图用色，不记全书文本',[('S0087','尤其是男子服装上绘有鸟和动物的风俗画')],'inferred','来源只作比较'),
],'来源特别提到与国芳《吉原的麻雀》的关系。'))

U_.append(U('person','designer','context','person-kate-greenaway-ch10','凯特·格林纳威',
'儿童书籍插图师，其日本影响较微妙。本卡只记来源所述。',[
 F('name_original','Kate Greenaway',[('S0088','凯特·格林纳威（Kate Greenaway, 1846—1901年）')]),
 F('birth_death','1846—1901年',[('S0088','凯特·格林纳威（Kate Greenaway, 1846—1901年）')]),
 F('professional_roles','儿童书籍插图师',[('S0088','在其他儿童书籍插图师那里也同样明显，如凯特·格林纳威')]),
 F('major_works','《凯特·格林纳威的生日书》',[('S0088','《凯特·格林纳威的生日书》（Kate Greenaway\'s Birthday Book）')]),
 F('research_boundary','本卡只记其插图身份与来源所述日本影响，不记全部作品',[('S0088','从 她组织人物形象的方式、给其所描绘的小女孩们设计的长礼服以及樱花盛开的插图中依然可以看得出来。')],'inferred','来源只作影响说明'),
],'来源把她与凯迪克并列为受伊文斯技术优势影响的插图师。'))

U_.append(U('person','designer','subject','person-beardsley-ch10','奥博利·比亚兹莱',
'英国插图家，为书籍、文学期刊及明信片作画，是19世纪70年代新色情的典型。本卡只记来源所述。',[
 F('name_original','Aubrey Beardsley',[('S0089','奥博利·比亚兹莱（Aubrey Beardsley, 1872—1898年）')]),
 F('birth_death','1872—1898年',[('S0089','奥博利·比亚兹莱（Aubrey Beardsley, 1872—1898年）')]),
 F('professional_roles','英国插图家',[('S0089','另一位英国插图家奥博利·比亚兹莱')]),
 F('major_works','《亚瑟王之死》插图；《莎乐美》插图',[('S0090','为托马斯·马洛礼爵士（Sir Tomas Malory）的中世纪传说《亚瑟王之死》（Le Morte d\'Arthur）所绘制的插图'),('S0091','奥斯卡·王尔德（Oscar Wilde）的剧作《莎乐美》（Salome）中与人合作，他负责绘制插图')]),
 F('research_boundary','本卡只记其插图身份与两件委托，不记其全部插图',[('S0089','日本印刷品中修长的女性形象同样刺激了')],'inferred','来源只作影响说明'),
],'来源把日本印刷品中修长女性形象视为其风格刺激。'))

U_.append(U('work','graphic','subject','work-salome-illustrations-ch10','《莎乐美》插图',
'比亚兹莱为王尔德剧作绘制的插图，反映其对日本版画与惠斯勒艺术的关注。本卡只记来源所述。',[
 F('object_type','书籍插图',[('S0091','他负责绘制插图')]),
 F('designers','奥博利·比亚兹莱',[('S0091','第二年，比亚兹莱在一个更为成功的项目')]),
 F('title_original','Salome',[('S0091','奥斯卡·王尔德（Oscar Wilde）的剧作《莎乐美》（Salome）')]),
 F('design_date','1894 年',[('S0094','奥斯卡·王尔德，《莎乐美》，1894 年。')]),
 F('markings','“莎乐美与施洗者约翰的头颅”',[('S0094','“莎乐美与施洗者约翰的头颅”')]),
 F('design_rationale','他的纤弱女性形象反映出他对日 本版画的兴趣以及他对惠斯勒艺术的密切关注',[('S0091','相对于之前的作品，他的纤弱女性形象反映出他对日 本版画的兴趣以及他对惠斯勒艺术的密切关注。')]),
 F('instance_boundary','本卡指该剧插图，不推及比亚兹莱其他插图',[('S0091','他负责绘制插图')],'inferred','来源指单剧'),
 F('research_boundary','本卡只记年份、题材与风格来源，不记全部插图',[('S0091','在与扉页相配的插图中，他还作了一次情色展示')],'inferred','来源只作评价'),
],'来源称该项目比亚兹莱此前作品更为成功。'))

# 来源未记材料的 work 一律显式标 not_found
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
    p=f'sources/{DOC}/extract/batch-03.json'
    json.dump({'doc_id':DOC,'batch':'batch-03','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

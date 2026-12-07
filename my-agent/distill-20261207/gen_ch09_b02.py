import json, sys, re, os
sys.path.insert(0,'tools')
from pipeline import norm_text

DOC='2026-design-history-ch09-exhibition-britain'
B={json.loads(l)['id']:json.loads(l)['text'] for l in open(f'sources/{DOC}/blocks.jsonl',encoding='utf-8') if l.strip()}

def F(key,value,quotes,state='stated',basis=None,scope=None,conflict=None,trigger=None):
    d={'key':key,'value':value,'state':state}
    if basis: d['basis']=basis
    if scope: d['scope']=scope
    if conflict: d['conflict']=conflict
    if trigger: d['trigger']=trigger
    d['evidence']=[{'block':b,'quote':q} for b,q in quotes]
    return d

def U(t,st,role,id,title,desc,fields,sig='',q=''):
    return {'admission':{'a1':True,'a2':True,'a3':True,'a4':True},'type':t,'sub_type':st,'role':role,
            'id':id,'title':title,'description':desc,'fields':fields,'relations':[],
            'significance':sig,'questions':q}

U_=[]

# 1 普金
U_.append(U('person','designer','subject','person-pugin-ch09','A. W. N. 普金',
'提倡哥特风格整体回归的建筑师，强调结构与装饰的整体关系。本卡只记来源所述。',[
 F('name_original','Augustus Welby Northmore Pugin',[('S0024','奥古斯塔斯·威尔比·诺斯摩尔·普金（Augustus Welby Northmore Pugin, 1812—1852年）')]),
 F('birth_death','1812—1852年',[('S0024','奥古斯塔斯·威尔比·诺斯摩尔·普金（Augustus Welby Northmore Pugin, 1812—1852年）')]),
 F('professional_roles','建筑师',[('S0024','建筑师奥古斯塔斯·威尔比·诺斯摩尔·普金')]),
 F('major_works','《对照》；《尖顶或基督教建筑的真正原理》；议会大厦的内外装饰',[('S0028','1836年，普金出版了一本蚀刻版画合集《对 照》（Contrasts）'),('S0028','在普金1841年出版的《尖顶或基督教建筑的真正原理》'),('S0030','查尔斯·巴里爵士（Sir Charles Barry）与普金合作设计了哥特复兴风格的议会大厦')]),
 F('training','来源未记师承，只记其加入天主教',[],'not_found',scope='来源本段未给教育经历'),
 F('research_boundary','本卡只记其哥特复兴主张与代表作品，不记全部作品目录',[('S0030','即普金辞世之后。')],'inferred','来源只作时间说明'),
],'来源强调其影响更在装饰与结构整体关系，而非复兴哥特风格本身。'))

# 2 哥特复兴
U_.append(U('culture','revival','subject','culture-gothic-revival-ch09','哥特风格复兴',
'普金提倡的哥特风格整体回归，强调从中世纪教堂形式中提炼精神内涵。本条只记来源所述。',[
 F('culture_type','哥特风格的整体回归',[('S0024','却提倡哥特风格的整体回归')]),
 F('period_range','来源未给运动起止，只记普金1835年加入天主教后穷尽职业生涯',[('S0027','1835年，普金加入天主教，他穷尽其职业生涯致力于创造出能够表达出中世纪般强烈信念的设计')],'inferred','来源按其职业生涯陈述，未给运动起止'),
 F('defining_traits','从高耸的哥特式天主教堂提炼出的建筑形式蕴藏着精神内涵；强调建筑结构的重要性，装饰应被用来丰富结构',[('S0024','原因是他认为从高耸的哥特式天主教堂提炼出的建筑形式蕴藏着精神内涵'),('S0027','普金强调的是建筑结构的重要性，并且主张装饰应被用来丰富结构而不是简单充当装饰的功能。')]),
 F('key_participants','普金',[('S0024','建筑师奥古斯塔斯·威尔比·诺斯摩尔·普金')]),
 F('geographic_scope','英国',[('S0024','制造商们倾向于以装饰的手法使用复兴风格')],'inferred','来源以英国制造商为对照'),
 F('research_boundary','本条只记来源所述的普金主张，不推及其他哥特复兴实践',[('S0027','这与贺瑞斯·沃普尔（Horace Walpole）早期的观点相左')],'inferred','来源只作观点对照'),
],'来源把它与 Manufacturer 们仅把复兴风格当作装饰的手法相对照。'))

# 3 贺瑞斯·沃普尔
U_.append(U('person','designer','context','person-walpole-ch09','贺瑞斯·沃普尔',
'其宅邸草莓山庄充斥着对哥特样式的仿制，被来源作为普金早期观点的对照。本卡只记来源所述。',[
 F('name_original','Horace Walpole',[('S0027','贺瑞斯·沃普尔（Horace Walpole）')]),
 F('professional_roles','来源未明记职业，只记其宅邸的哥特样式仿制',[],'not_found',scope='来源本段只作观点对照'),
 F('major_works','草莓山庄',[('S0027','后者的宅邸草莓山庄（Strawberry Hill）就充斥着对哥特样式的仿制。')]),
 F('research_boundary','本卡只记其宅邸与早期观点，不记其著作',[('S0027','这与贺瑞斯·沃普尔（Horace Walpole）早期的观点相左')],'inferred','来源只作对照'),
],'来源以草莓山庄说明早期哥特样式仿制与普金主张的差异。'))

# 4 《对照》
U_.append(U('publication','book','subject','publication-contrasts-ch09','《对照》',
'普金1836年出版的蚀刻版画合集，对比中世纪城镇与现代工业城市。本卡只记来源所述。',[
 F('title_original','《对 照》（Contrasts）',[('S0028','1836年，普金出版了一本蚀刻版画合集《对 照》（Contrasts）')]),
 F('publication_type','蚀刻版画合集',[('S0028','普金出版了一本蚀刻版画合集')]),
 F('year_range','1836年',[('S0028','1836年，普金出版了一本蚀刻版画合集《对 照》（Contrasts）')]),
 F('authors_editors','普金',[('S0028','普金出版了一本蚀刻版画合集')]),
 F('contents','对中世纪城镇与现代工业城市的优点进行了对比',[('S0028','对中世纪城镇与现代工业城市的优点进行了对比。')]),
 F('illustrations','将现代教堂、门庭、圣坛、纪念碑甚至公共喷水池存在的缺陷，与中世纪作品的优势进行了对比',[('S0028','他将他所认为的现代教堂、门庭、圣坛、纪念碑甚至公共喷水池存在的缺陷，与中世纪作品的优势进行了对比')]),
 F('research_boundary','本卡只记出版年、形式与对比主题，不记各图细节',[('S0028','在一系列的图片展示中')],'inferred','来源只作概述'),
],'来源把它作为普金建筑观的早期出版。'))

# 5 《真正原理》
U_.append(U('publication','book','subject','publication-true-principles-ch09','《尖顶或基督教建筑的真正原理》',
'普金1841年出版，主张以中世纪形式为当代建筑与装饰艺术源泉。本卡只记来源所述。',[
 F('title_original','《尖顶或基督教建筑的真正原理》（The True Principles of Pointed or Christian Architecture）',[('S0028','《尖顶或基督教建筑的真正原理》（The True Principles of Pointed or Christian Architecture）')]),
 F('publication_type','书',[('S0028','在普金1841年出版的《尖顶或基督教建筑的真正原理》')],'inferred','依来源所述出版形式'),
 F('year_range','1841年',[('S0028','在普金1841年出版的《尖顶或基督教建筑的真正原理》')]),
 F('authors_editors','普金',[('S0028','他清楚地表明了将中世纪的形式作为当代建筑和装饰艺术源泉的主张')]),
 F('editorial_stance','将中世纪的形式作为当代建筑和装饰艺术源泉的主张',[('S0028','他清楚地表明了将中世纪的形式作为当代建筑和装饰艺术源泉的主张。')]),
 F('contents','提倡的几点原则得到了其他维多利亚时代的设计评论家的支持',[('S0028','他在书中提倡的几点原则也得到了其他维多利亚时代的设计评论家的支持')]),
 F('research_boundary','本卡只记出版年与主张，不记全书章节',[('S0028','事实上，普金认为，通过哥特式的建筑和物品才能充分体现设计的完整性')],'inferred','来源只作观点补充'),
],'来源指出该书并未明确提倡哥特式建筑的回归。'))

# 6 普金的结构装饰观
U_.append(U('idea','principle','context','idea-pugin-structural-ornament-ch09','普金的结构装饰观',
'装饰应丰富结构而非充作表面装饰，建筑内外形态应与目的相一致。本条只记来源所述。',[
 F('idea_statement','装饰应被用来丰富结构而不是简单充当装饰的功能',[('S0027','并且主张装饰应被用来丰富结构而不是简单充当装饰的功能。')]),
 F('proponents','普金',[('S0027','普金强调的是建筑结构的重要性')]),
 F('arguments','建筑室内设计和外观形态应该与建筑的目的相一致',[('S0028','他相信，建筑室内设计和外观形态应该与建筑的目的相一致。')]),
 F('applications','这种理念除了被应用到教堂设计中，还被应用到了普通建筑和内饰设计上',[('S0028','这种理念除了被应用到教堂设计中，还被应用到了普通建筑和内饰设计上。')]),
 F('research_boundary','本条只记该观念在来源中的表述，不记其神学根据',[('S0024','这种形式与内涵之间的联系很早就存在，且至今不变。')],'inferred','来源只作背景'),
],'来源以议会大厦内饰作为这一观念的应用例。'))

# 7 约翰·哈德曼
U_.append(U('person','craftsman','context','person-hardman-ch09','约翰·哈德曼',
'与普金合伙开办面向普通大众销售的金属工艺品加工厂。本卡只记来源所述。',[
 F('name_original','John Hardman',[('S0029','约翰·哈德曼（John Hardman）')]),
 F('professional_roles','金属工艺品加工厂的合伙人',[('S0029','他与约翰·哈德曼（John Hardman）合伙开办了一家面向普通大众销售的金属工艺品加工厂')],'inferred','依来源所述合伙事业'),
 F('major_works','面向普通大众销售的金属工艺品加工厂',[('S0029','合伙开办了一家面向普通大众销售的金属工艺品加工厂')]),
 F('research_boundary','本卡只记该合伙事业，不记其个人其他作品',[('S0029','合伙开办了一家面向普通大众销售的金属工艺品加工厂')],'inferred','来源只作合伙陈述'),
],'来源以该厂说明普金把设计推广到普通大众的产品。'))

# 8 J. G. 克瑞斯
U_.append(U('person','designer','context','person-crace-ch09','J. G. 克瑞斯',
'与普金共同设计墙纸、纺织品和家具并合作装潢设计生意。本卡只记来源所述。',[
 F('name_original','J.G.Crace',[('S0029','J.G.克瑞斯（J.G.Crace）')]),
 F('professional_roles','与普金合作的设计者',[('S0029','与J.G.克瑞斯（J.G.Crace）共同设计墙纸、纺织品和家具等产品')],'inferred','依来源所述合作'),
 F('major_works','墙纸、纺织品和家具；合作完成装潢设计生意',[('S0029','与J.G.克瑞斯（J.G.Crace）共同设计墙纸、纺织品和家具等产品，并且合作完成装潢设计生意。')]),
 F('research_boundary','本卡只记与普金的合作，不记其独立作品',[('S0029','与J.G.克瑞斯（J.G.Crace）共同设计墙纸、纺织品和家具等产品')],'inferred','来源只作合作陈述'),
],'来源把他列为普金跨媒介合作的伙伴。'))

# 9 议会大厦
U_.append(U('building','office','subject','building-houses-of-parliament-ch09','议会大厦',
'巴里与普金合作设计的哥特复兴风格建筑，1837年始建、1860年完工。本卡只记来源所述。',[
 F('building_type','哥特复兴风格的议会大厦',[('S0030','查尔斯·巴里爵士（Sir Charles Barry）与普金合作设计了哥特复兴风格的议会大厦（Houses of Parliament）')]),
 F('location','来源未给地点',[],'not_found',scope='来源本段未记所在城市'),
 F('original_name','Houses of Parliament',[('S0030','议会大厦（Houses of Parliament）')]),
 F('design_period','始建于1837年，但直到1860年才完工',[('S0030','议会大厦始建于1837年，但直到1860年才完工，即普金辞世之后。')]),
 F('designers','查尔斯·巴里爵士与普金',[('S0030','查尔斯·巴里爵士（Sir Charles Barry）与普金合作设计了哥特复兴风格的议会大厦')]),
 F('spatial_program','建筑正面的哥特式装潢，以及上议院的室内装修部分',[('S0030','当年普金所负责的部分很可能是建筑正面的哥特式装潢，以及上议院的室内装修部分')]),
 F('research_boundary','本卡只记始建完工年、设计者与普金负责部分，不记全部建筑史',[('S0030','从华丽的宝座到彩色玻璃窗户都蕴含着丰富绝伦的细节刻画。')],'inferred','来源只作内饰描述'),
],'来源称它充分展示普金如何把设计理念应用到建筑内外装饰。'))

# 10 查尔斯·巴里
U_.append(U('person','designer','context','person-barry-ch09','查尔斯·巴里爵士',
'与普金合作设计议会大厦的建筑师，也是世博会展览委员会成员。本卡只记来源所述。',[
 F('name_original','Sir Charles Barry',[('S0030','查尔斯·巴里爵士（Sir Charles Barry）')]),
 F('professional_roles','建筑师',[('S0038','展览委员会的成员包括有：设计了议会大厦的建筑师查尔斯·巴里')]),
 F('major_works','议会大厦',[('S0030','查尔斯·巴里爵士（Sir Charles Barry）与普金合作设计了哥特复兴风格的议会大厦')]),
 F('research_boundary','本卡只记议会大厦合作与世博会委员会身份，不记全部作品',[('S0038','展览委员会的成员包括有：设计了议会大厦的建筑师查尔斯·巴里')],'inferred','来源另段记委员会身份'),
],'来源把他同时列在议会大厦与世博会委员会两处。'))

# 11 《设计与制造学报》
U_.append(U('publication','journal','subject','publication-journal-of-design-manufactures-ch09','《设计与制造学报》',
'科尔1849年创办的设计杂志，瑞德格瑞福主编，发行三年。本卡只记来源所述。',[
 F('title_original','《设计与制造学报》（Journal of Design and Manufactures）',[('S0032','《设计与制造学报》（Journal of Design and Manufactures）')]),
 F('publication_type','设计杂志',[('S0032','他在1849年创办了一份设计杂志')]),
 F('year_range','1849年创办，发行三年',[('S0032','他在1849年创办了一份设计杂志')]),
 F('authors_editors','理查德·瑞德格瑞福',[('S0032','艺术家理查德·瑞德格瑞福作为杂志主编')]),
 F('editorial_stance','倡导了一种美学，目的是扭转当时英国大多数产品呈现出的历史折中主义以及视觉夸张混乱的状态',[('S0032','在其有力领导下，杂志发行了三年，在此期间倡导了一种美学，目的是扭转当时英国大多数产品呈现出的历史折中主义以及视觉夸张混乱的状态。')]),
 F('contents','普金和约翰·拉斯金等作者为英国刚刚萌芽的设计评论传统做出了贡献',[('S0032','普金和约翰·拉斯金等作者为英国刚刚萌芽的设计评论传统做出了贡献。')]),
 F('research_boundary','本卡只记创办、主编与美学取向，不记各期目录',[('S0032','《设计与制造学报》实际上是一份艺术评论期刊')],'inferred','来源只作性质说明'),
],'来源把它视为英国设计评论传统的早期阵地。'))

# 12 装饰次于被装饰对象
U_.append(U('idea','principle','context','idea-ornament-subordinate-ch09','装饰次于被装饰对象',
'《设计与制造学报》主张装饰的重要性仅次于被装饰对象，并提倡平面图案。本条只记来源所述。',[
 F('idea_statement','装饰的重要性应当排在仅次于被装饰对象的地位',[('S0033','作者们表示装饰的重要性应当排在仅次于被装饰对象的地位。')]),
 F('proponents','《设计与制造学报》的作者们',[('S0033','这份杂志关注的核心是装饰品方面的问题，作者们表示')]),
 F('applications','在挂毯或墙纸上应用平面化的图案来替换当时流行的浮雕样式或者立体图形',[('S0033','杂志还主张在挂毯或墙纸上应用平面化的图案来替换当时流行的浮雕样式或者立体图形。')]),
 F('critiques','普金追求的哥特风格却遭到《设计与制造学报》的批评',[('S0033','但是普金追求的哥特风格却遭到《设计与制造学报》的批评')]),
 F('research_boundary','本条只记该刊主张，不记批评的全部理由',[('S0037','不适合于现代产品。')],'inferred','来源理由跨块'),
],'来源指出编辑们一方面遵从普金对视觉完整性的呼吁，一方面批评其哥特风格。'))

# 13 维多利亚式设计特点
U_.append(U('culture','style','context','culture-victorian-design-ch09','维多利亚式设计特点',
'来源概括的展品与目录册中的典型维多利亚式设计特征。本条只记来源所述。',[
 F('culture_type','维多利亚式设计特点',[('S0040','展览和目录册中的很多展品带有典型维多利亚式设计的特点')]),
 F('period_range','来源未给明确起止',[],'not_found',scope='来源只作特征概括，未给年代区间'),
 F('defining_traits','过度繁杂的装饰或装修、经不起推敲和蹩脚的仿古风格、很多展品运用廉价材料以及在产品中套用人物形象强调叙事情节的手法',[('S0040','过度繁杂的装饰或装修、经不起推敲和蹩脚的仿古风格、很多展品运用廉价材料以及在产品中套用人物形象强调叙事情节的手法。')]),
 F('key_objects','燃气水晶吊灯；仿伊丽莎白时代风格的立式钢琴；“空想家”扶手椅；加拉德敞口水壶',[('S0040','科尼利厄斯（Cornelius）的燃气水晶吊灯'),('S0040','他们将伊丽莎白时代的装饰风格运用在一架立式钢琴上'),('S0040','“空想家”（Daydreamer）扶手椅'),('S0040','加拉德公司（Garrard，译者注：英国著名的王室珠宝商）为俄国沙皇制作的敞口水壶')]),
 F('research_boundary','本条只记来源列出的展品特征，不推及全部维多利亚设计',[('S0040','而维多利亚风格则缺乏想象力')],'inferred','来源另作评价'),
],'来源把它放在水晶宫展品与目录册的观察中。'))

# 14 燃气水晶吊灯
U_.append(U('work','metalware','context','work-gas-chandelier-ch09','燃气水晶吊灯',
'科尼利厄斯设计的吊灯，展示外部装饰细节融入基本结构的方式。本卡只记来源所述。',[
 F('object_type','燃气水晶吊灯',[('S0040','科尼利厄斯（Cornelius）的燃气水晶吊灯（Gas Chandelier）')]),
 F('title_original','Gas Chandelier',[('S0040','燃气水晶吊灯（Gas Chandelier）')]),
 F('designers','科尼利厄斯',[('S0040','科尼利厄斯（Cornelius）的燃气水晶吊灯')]),
 F('structure_joint','承重柱和基座向外延伸出很多装饰性部分',[('S0040','承重柱和基座向外延伸出很多装饰性部分')]),
 F('design_rationale','展示了一种将产品的外部装饰细节融入其基本结构的方式',[('S0040','展示了一种将产品的外部装饰细节融入其基本结构的方式')]),
 F('materials','来源未给材料',[],'not_found',scope='来源本段只记结构与装饰方式'),
 F('instance_boundary','本卡指该吊灯设计，不推及同类灯具',[('S0040','科尼利厄斯（Cornelius）的燃气水晶吊灯')],'inferred','来源指单件展品'),
 F('research_boundary','本卡只记结构与装饰方式，不记照明性能',[('S0040','而这种方式曾遭到普金和《设计与制造学报》的反对。')],'inferred','来源只作评价对照'),
],'来源以它作为装饰融入结构方式的实例，虽然此方式曾受批评。'))

# 15 “空想家”扶手椅
U_.append(U('work','furniture','context','work-daydreamer-armchair-ch09','“空想家”扶手椅',
'H.菲茨·库克为詹宁和贝特里奇公司设计的纸浆混凝纸扶手椅。本卡只记来源所述。',[
 F('object_type','扶手椅',[('S0040','“空想家”（Daydreamer）扶手椅')]),
 F('title_original','Daydreamer',[('S0040','“空想家”（Daydreamer）扶手椅')]),
 F('designers','H.菲茨·库克',[('S0040','H.菲茨·库克（H.Fitz Cook）为詹宁和贝特里奇（Jennens & Bettridge）公司设计的')]),
 F('manufacturers','詹宁和贝特里奇公司',[('S0040','H.菲茨·库克（H.Fitz Cook）为詹宁和贝特里奇（Jennens & Bettridge）公司设计的')]),
 F('materials','按压成模的纸浆混凝纸',[('S0040','它采用一种按压成模的纸浆混凝纸制作而成')]),
 F('production_method','这种材料曾被用于制作小纸盒等小型产品，但是被用于诸如椅子这类大型产品的制作中，这还是第一次',[('S0040','这种材料曾被用于制作小纸盒等小型产品，但是被用于诸如椅子这类大型产品的制作中，这还是第一次。')]),
 F('instance_boundary','本卡指该扶手椅设计，不推及该公司其他产品',[('S0040','“空想家”（Daydreamer）扶手椅')],'inferred','来源指单件展品'),
 F('research_boundary','本卡只记设计者、材料与首次用于大型产品，不记量产数量',[('S0040','扶手椅则完全不同，它采用一种按压成模的纸浆混凝纸制作而成')],'inferred','来源只作对比'),
],'来源强调该材料首次用于椅子这类大型产品。'))

# 16 加拉德敞口水壶
U_.append(U('work','metalware','context','work-garrard-hercules-jug-ch09','加拉德敞口水壶',
'加拉德公司为俄国沙皇制作、刻绘赫拉克勒斯第八项任务故事的水壶。本卡只记来源所述。',[
 F('object_type','敞口水壶',[('S0040','为俄国沙皇制作的敞口水壶')]),
 F('manufacturers','加拉德公司',[('S0040','加拉德公司（Garrard，译者注：英国著名的王室珠宝商）为俄国沙皇制作的敞口水壶')]),
 F('client','俄国沙皇',[('S0040','为俄国沙皇制作的敞口水壶')]),
 F('markings','上面刻绘着大力神赫拉克勒斯（Hercules）的第八项任务的故事，包括大量微型人物和动物形象',[('S0040','上面刻绘着大力神赫拉克勒斯（Hercules）的第八项任务的故事，包括大量微型人物和动物形象。')]),
 F('materials','来源未给材料',[],'not_found',scope='来源本段只记委托方与题材'),
 F('instance_boundary','本卡指该件为俄国沙皇制作的水壶，不推及公司其他产品',[('S0040','为俄国沙皇制作的敞口水壶')],'inferred','来源指单件'),
 F('research_boundary','本卡只记委托、题材与装饰手法，不记尺寸与重量',[('S0040','例如，加拉德公司')],'inferred','来源只作举例'),
],'来源以它说明维多利亚风格在描述场景或故事的装饰物品上的运用。'))

# 17 固特异橡胶产品
U_.append(U('work','product','context','work-goodyear-rubber-ch09','固特异橡胶产品',
'水晶宫展览上赢得英国公众关注的美国橡胶产品。本卡只记来源所述。',[
 F('object_type','橡胶产品',[('S0041','固特异（Goodyear）公司的橡胶产品')]),
 F('manufacturers','固特异公司',[('S0041','固特异（Goodyear）公司的橡胶产品')]),
 F('materials','橡胶',[('S0041','固特异（Goodyear）公司的橡胶产品')],'inferred','依来源所述品类'),
 F('exhibition_history','水晶宫展览上脱颖而出且赢得英国公众关注',[('S0041','其中脱颖而出且赢得英国公众关注的产品有：固特异（Goodyear）公司的橡胶产品')]),
 F('instance_boundary','本卡指来源点名的该公司产品类别，不推及其全部产品',[('S0041','固特异（Goodyear）公司的橡胶产品')],'inferred','来源只列品类'),
 F('research_boundary','本卡只记品类与参展关注，不记制造工艺',[('S0041','水晶宫展览也使得欧洲第一次关注到来自美国制造体系的一系列产品')],'inferred','来源只作总述'),
],'来源把它列为欧洲第一次关注美国制造体系的产品之一。'))

# 18 柯尔特左轮手枪
U_.append(U('work','product','context','work-colt-revolver-ch09','柯尔特左轮手枪',
'水晶宫展览上赢得英国公众关注的美国产品。本卡只记来源所述。',[
 F('object_type','左轮手枪',[('S0041','萨缪尔·柯尔特的左轮手枪')]),
 F('designers','萨缪尔·柯尔特',[('S0041','萨缪尔·柯尔特的左轮手枪')]),
 F('exhibition_history','水晶宫展览上脱颖而出且赢得英国公众关注',[('S0041','其中脱颖而出且赢得英国公众关注的产品有：')]),
 F('materials','来源未给材料',[],'not_found',scope='来源本段只列产品名'),
 F('instance_boundary','本卡指来源点名的左轮手枪产品，不推及公司其他枪械',[('S0041','萨缪尔·柯尔特的左轮手枪')],'inferred','来源只列品类'),
 F('research_boundary','本卡只记名称与参展情况，不记机械结构',[('S0041','其中脱颖而出且赢得英国公众关注的产品有：')],'inferred','来源只作列举'),
],'来源把它列为赢得英国公众关注的三项美国产品之一。'))

# 19 麦克尔米克收割机
U_.append(U('work','tool','context','work-mccormick-reaper-ch09','麦克尔米克收割机',
'水晶宫展品，起初被《泰晤士报》嘲弄后改称为了不起的产品。本卡只记来源所述。',[
 F('object_type','收割机',[('S0041','赛勒斯·麦克尔米克的收割机')]),
 F('designers','赛勒斯·麦克尔米克',[('S0041','赛勒斯·麦克尔米克的收割机')]),
 F('exhibition_history','起初它被《泰晤士报》嘲弄为“一个装在旋转机器上的叉子，一架有轮子的搬运车和一辆阿斯特里古董车”，但是随后这份报纸改称这架收割机是一件了不起的产品',[('S0041','起初它被《泰晤士报》嘲弄为“一个装在旋转机器上的叉子，一架有轮子的搬运车和一辆阿斯特里古董车”，但是随后这份报纸改称这架收割机是一件了不起的产品。')]),
 F('materials','来源未给材料',[],'not_found',scope='来源本段只列产品与评价'),
 F('instance_boundary','本卡指来源点名的收割机展品，不推及后续型号',[('S0041','赛勒斯·麦克尔米克的收割机')],'inferred','来源只列展品'),
 F('research_boundary','本卡只记参展评价，不记机械构造',[('S0041','其中脱颖而出且赢得英国公众关注的产品有：')],'inferred','来源只作总述'),
],'来源以《泰晤士报》前后评价的变化说明美国产品的接受过程。'))

# 20 美国制造体系观念
U_.append(U('idea','theory','context','idea-american-manufacturing-system-ch09','美国制造体系的观念',
'来源所述美国与英国在接纳工业技术上的差异。本条只记来源所述。',[
 F('idea_statement','美国接纳所有工业技术，包括机械化的产品制造；相对于欧洲，美国更少地受到传统工艺的束缚，因而在制造领域中具有更高的效率，在新机械产品的发明上取得了更高的成就',[('S0041','美国接纳所有工业技术，包括机械化的产品制造。相对于欧洲，美国更少地受到传统工艺的束缚，因而在制造领域中具有更高的效率，在新机械产品的发明上取得了更高的成就。')]),
 F('context','水晶宫展览使得欧洲第一次关注到来自美国制造体系的一系列产品；如展会目录中所提到的那样',[('S0041','水晶宫展览也使得欧洲第一次关注到来自美国制造体系的一系列产品'),('S0041','如展会目录中所提到的那样')]),
 F('research_boundary','本条只记来源所述的美德差异，不把这一判断推广为普遍规律',[('S0041','美国和英国之间的一个不同之处在于')],'inferred','来源只作比较陈述'),
],'来源把这一差异归于美国较少受传统工艺束缚。'))

# 21 南肯辛顿博物馆
U_.append(U('institution','museum','subject','institution-south-kensington-museum-ch09','南肯辛顿博物馆',
'科尔在世博会后建成、1857年改名的产品博物馆。本卡只记来源所述。',[
 F('official_name','南肯辛顿博物馆',[('S0044','1857年改称为南肯辛顿博物馆')]),
 F('founded','1857年',[('S0044','在那里，科尔建成了产品博物馆，1857年改称为南肯辛顿博物馆')]),
 F('founders','亨利·科尔',[('S0044','在那里，科尔建成了产品博物馆')]),
 F('locations','南肯辛顿',[('S0044','购入南肯辛顿（SouthKensington）的一块土地')]),
 F('holdings','历史上各个时期的优秀产品设计',[('S0044','博物馆希望通过展示历史上各个时期的优秀产品设计来改善英国的“装饰艺术制造业”。')]),
 F('research_boundary','本卡只记创立、改名与展示宗旨，不记藏品目录',[('S0044','后改称“维多利亚和阿尔伯特博物馆”')],'inferred','来源只作译注'),
],'来源把它与设计学校改建计划并列为科尔的三项规划。'))

# 22 博物馆提升公众品位
U_.append(U('idea','principle','context','idea-museum-public-taste-ch09','博物馆双向提升制造商与公众品位',
'科尔对博物馆价值的辩护：既说服制造商改进产品，也激发公众需求。本条只记来源所述。',[
 F('idea_statement','一方面，博物馆展览意在说服制造商们改进其产品以扩大英国的出口份额；另一方面，科尔也希望激发英国公众对于优秀设计产品的需求，希望公众品位的提高能够反过来向制造商施加压力',[('S0045','一方面，博物馆展览意在说服制造商们改进其产品以扩大英国的出口份额；另一方面，科尔也希望激发英国公众对于优秀设计产品的需求，希望公众品位的提高能够反过来向制造商施加压力。')]),
 F('proponents','科尔',[('S0045','科尔从两个方面阐述了它的意义')]),
 F('context','面对政府委员会对博物馆实际价值的质疑',[('S0045','面对政府委员会对博物馆实际价值的质疑')]),
 F('research_boundary','本条只记科尔的两点辩护，不记委员会质疑的具体内容',[('S0045','面对政府委员会对博物馆实际价值的质疑')],'inferred','来源只作背景'),
],'来源把这一双向机制作为博物馆公共价值的论据。'))

# 23 艺术学校规模
U_.append(U('institution','school','context','institution-art-schools-1864-ch09','1864年时的艺术学校',
'来源记科尔出席1864年特选委员会时艺术学校的规模与课程。本卡只记来源所述。',[
 F('official_name','艺术学校',[('S0046','艺术学校的规模已经达到90所')]),
 F('founded','来源未给创办年份',[],'not_found',scope='来源本段只记1864年时的规模'),
 F('workforce','90所，培养约16,000名学生，同时专为贫困人群提供艺术教育的学校也接收了70,000名儿童',[('S0046','艺术学校的规模已经达到90所，培养约16,000名学生，同时专为贫困人群提供艺术教育的学校也接收了70,000名儿童。')]),
 F('locations','来源未给校址',[],'not_found',scope='来源本段只记规模'),
 F('research_boundary','本卡只记1864年时的规模与课程，不记各校沿革',[('S0046','当他出席1864年的特选委员会时')],'inferred','来源以该时点陈述'),
],'来源把规模数据放在科尔连任至1873年的叙述中。'))

# 24 工业技术进入课程
U_.append(U('idea','principle','context','idea-industrial-technical-curriculum-ch09','工业技术进入设计课程',
'来源所述 geometrical 与装饰图案取代人物绘画、并尝试教授工业化技术的课程改革。本条只记来源所述。',[
 F('idea_statement','课程设置上，几何学与装饰图案的学习取代了人物绘画，而通过尝试教授工业化技术、图形创造和机械应用',[('S0046','课程设置上，几何学与装饰图案的学习取代了人物绘画，而通过尝试教授工业化技术、图形创造和机械应用')]),
 F('proponents','科尔',[('S0046','科尔对于工业制造工作环境的认识更加深入。')]),
 F('critiques','他在与英国制造商的交涉中陷入困境，因为他们拒绝接受设计教育的创新，坚持认为所有的科技培训都必须在他们自己的工厂中完成',[('S0046','他在与英国制造商的交涉中陷入困境，因为他们拒绝接受设计教育的创新，坚持认为所有的科技培训都必须在他们自己的工厂中完成。')]),
 F('influence','这导致了课程设置单一闭塞，学生们整天花费大量精力却只学到如何精确仿制产品，在工艺和工业技术上则一无所获',[('S0046','这导致了课程设置单一闭塞，学生们整天花费大量精力却只学到如何精确仿制产品，在工艺和工业技术上则一无所获。')]),
 F('research_boundary','本条只记该课程改革及制造商的反对，不记全部课程表',[('S0046','几何学与装饰图案的学习取代了人物绘画')],'inferred','来源只作课程概述'),
],'来源把课程单一闭塞归因于制造商拒绝创新。'))

# 本地校验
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
    p=f'sources/{DOC}/extract/batch-02.json'
    os.makedirs(os.path.dirname(p),exist_ok=True)
    json.dump({'doc_id':DOC,'batch':'batch-02','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

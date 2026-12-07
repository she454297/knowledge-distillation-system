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

U_.append(U('event','exhibition','context','event-dresden-international-exhibition-1897-ch12','德累斯顿国际博览会',
'1897年宾与麦耶-格拉非展示凡·德·维尔德家具的展览，开启其在德国的事业。本卡只记来源所述。',[
 F('event_type','国际博览会',[('S0181','在1897年的德累斯顿国际博览会（Dresden International Exhibition）上')]),
 F('date_range','1897年',[('S0181','在1897年的德累斯顿国际博览会（Dresden International Exhibition）上')]),
 F('organizers','希格菲尔德·宾和朱尔斯·麦耶-格拉非',[('S0181','希格菲尔德·宾和朱尔斯·麦耶-格拉非，当时他们都以巴黎为基地')]),
 F('process','展示了亨利·凡·维尔德为宾在巴黎的商店“新艺术之家”所独创的家具和他的其他一些新设计',[('S0181','展示了亨利·凡·维尔德为宾在巴黎的商店“新艺术之家”所独创的家具和他的其他一些新设计')]),
 F('outputs','这次展览开启了他在德国的事业',[('S0181','这次展览开启了他在德国的事业')]),
 F('research_boundary','本卡只记该次展览与凡·德·维尔德的展出，不记博览会全部展品',[('S0181','凡·德·维尔德在德累斯顿的存在对于维护作为一种未来设计倾向的一体化室内设计的重要性很有影响')],'inferred','来源只作影响评价'),
],'来源以其为一体化室内设计进入德国的节点。'))

U_.append(U('publication','journal','context','publication-dekorative-kunst-ch12','《装饰艺术》（Dekorative Kunst）',
'麦耶-格拉非在慕尼黑开办的新艺术传播杂志。本卡只记来源所述。',[
 F('title_original','Dekorative Kunst',[('S0182','一份重要杂志——《装饰艺术》（Dekorative Kunst）')]),
 F('publication_type','杂志',[('S0182','麦耶-格拉非在慕尼黑开办了一份重要杂志——《装饰艺术》（Dekorative Kunst）')]),
 F('year_range','1897年',[('S0192','出版商亚历山大·科赫于1897年成立了“德国艺术与装饰”（Deutsche Kunst und Dekoration），同一年，麦耶-格拉非开始在慕尼黑发行《装饰艺术》。')]),
 F('authors_editors','麦耶-格拉非',[('S0182','同一年，麦耶-格拉非在慕尼黑开办了一份重要杂志——《装饰艺术》（Dekorative Kunst）')]),
 F('editorial_stance','成为关于来自于德国及国外的新艺术方面文章的传播媒介',[('S0182','该杂志成为关于来自于德国及国外的新艺术方面文章的传播媒介')]),
 F('research_boundary','本卡只记刊名、创办与传播作用，不记各期目录',[('S0182','在这份杂志里，麦耶-格拉非发表了由宾所写的一篇含有三个主要部分的文章')],'inferred','来源另记所刊文章'),
],'来源以其为德国新艺术理论的发表平台。'))

U_.append(U('idea','principle','context','idea-bing-structure-before-ornament-ch12','结构先于装饰的主张',
'来源所述宾在《装饰艺术》撰文主张先解决对象结构与制造可能性、再考虑外部装饰。本条只记来源所述。',[
 F('idea_statement','一个对象的结构和它的制造可能性一定要在考虑外部装饰之前解决掉',[('S0182','宾在文章中认为一个对象的结构和它的制造可能性一定要在考虑外部装饰之前解决掉')]),
 F('proponents','希格菲尔德·宾',[('S0182','麦耶-格拉非发表了由宾所写的一篇含有三个主要部分的文章')]),
 F('context','发表于麦耶-格拉非在慕尼黑开办的《装饰艺术》',[('S0182','在这份杂志里，麦耶-格拉非发表了由宾所写的一篇含有三个主要部分的文章')]),
 F('influence','为一种冷静的美学建立了基础',[('S0182','该文的重要性在于，它为一种冷静的美学建立了基础')]),
 F('research_boundary','本条只记该文主张，不写成宾全部设计理论',[('S0182','这种想法属于“为艺术而艺术”而不是“实用艺术”的类别')],'inferred','来源只作类别辨析'),
],'来源以其为德国冷静美学的理论起点。'))

U_.append(U('person','designer','actor','person-herman-obrist-ch12','赫曼·奥布里斯特',
'以被称为“新应用艺术的诞生”的刺绣闻名的艺术家，参与创建工作室联合会与德布茨学校。本卡只记来源所述。',[
 F('name_original','Herman Obrist',[('S0183','艺术家赫曼·奥布里斯特（Herman Obrist,')]),
 F('birth_death','1862—1927年',[('S0184','1862—1927年）在慕尼黑展示了一系列被一些人宣称是')]),
 F('professional_roles','刺绣与装饰艺术家；应用艺术学校共同创办人',[('S0184','在慕尼黑展示了一系列被一些人宣称是“新应用艺术的诞生”的刺绣'),('S0191','1902年，奥布里斯特与一位教育家威廉·凡·德布茨（Wilhelm von Debschitz, 1871—1948年）一起成立了一所应用艺术学校')]),
 F('major_works','被称为“新应用艺术的诞生”的刺绣；共同创办应用艺术学校',[('S0184','在慕尼黑展示了一系列被一些人宣称是“新应用艺术的诞生”的刺绣'),('S0191','奥布里斯特与一位教育家威廉·凡·德布茨（Wilhelm von Debschitz, 1871—1948年）一起成立了一所应用艺术学校')]),
 F('research_boundary','本卡只记来源所述刺绣与办校活动，不记全部设计作品',[('S0184','他就像其他艺术家，如法国的埃米尔·盖勒那样孜孜不倦地研究自然，从中获取了对于装饰的理解')],'inferred','来源只作方法说明'),
],'来源以其为慕尼黑新应用艺术的开端。'))

U_.append(U('person','designer','actor','person-august-endell-ch12','奥古斯特·恩代尔',
'设计艾薇拉工作室建筑外观与室内的艺术家，其作品被归入“为艺术而艺术”。本卡只记来源所述。',[
 F('name_original','August Endell',[('S0184','奥古斯特·恩代尔（August Endell, 1871—1925年）')]),
 F('birth_death','1871—1925年',[('S0184','奥古斯特·恩代尔（August Endell, 1871—1925年）')]),
 F('professional_roles','艺术家；建筑外观与室内设计者',[('S0184','他在认识奥布里斯特之后放弃了学术研究而变成一名艺术家'),('S0184','恩代尔为一个慕尼黑摄影师的工作室“艾薇拉工作室”（Atelier Elvira）设计的建筑外观和室内设计')]),
 F('major_works','艾薇拉工作室的建筑外观和室内设计',[('S0184','恩代尔为一个慕尼黑摄影师的工作室“艾薇拉工作室”（Atelier Elvira）设计的建筑外观和室内设计')]),
 F('research_boundary','本卡只记来源所述艾薇拉工作室，不记全部建筑作品',[('S0184','当时的批评家指责建筑外观上变幻不定的石膏“龙”装饰与支撑它的朴素无华的建筑之间缺乏关联')],'inferred','来源另记批评意见'),
],'来源以其为“为艺术而艺术”一类的代表。'))

U_.append(U('building','workshop_building','context','building-atelier-elvira-ch12','艾薇拉工作室',
'恩代尔为慕尼黑摄影师设计的工作室，外观与室内采用变幻的石膏龙装饰与扭曲花卉图案。本卡只记来源所述。',[
 F('building_type','摄影师工作室',[('S0184','恩代尔为一个慕尼黑摄影师的工作室“艾薇拉工作室”（Atelier Elvira）设计的建筑外观和室内设计')]),
 F('location','慕尼黑',[('S0184','在1897至1898年间，恩代尔为一个慕尼黑摄影师的工作室')]),
 F('design_period','1897至1898年间',[('S0184','在1897至1898年间，恩代尔为一个慕尼黑摄影师的工作室')]),
 F('designers','奥古斯特·恩代尔',[('S0184','恩代尔为一个慕尼黑摄影师的工作室“艾薇拉工作室”（Atelier Elvira）设计的建筑外观和室内设计')]),
 F('research_boundary','本卡只记来源所述装饰与室内处理，不记完整建造史',[('S0184','在它的室内里，有着耀眼灯光和扭曲花卉图案的起伏楼梯')],'inferred','来源只作形式描述'),
],'来源以其与宾的冷静实用艺术主张对照。'))

U_.append(U('institution','association','context','institution-vereinigte-werkstatten-ch12','手工艺术工作室联合会',
'1897年成立于慕尼黑、以批量化产品把新装饰艺术带给大众的工作室联合会。本卡只记来源所述。',[
 F('official_name','手工艺术工作室联合会（Vereinigte Werkstätten für Kunst im Handwerk）',[('S0185','奥布里斯特和恩代尔都参与了慕尼黑的“手工艺术工作室联合会”（Vereinigte Werkstätten für Kunst im Handwerk）的创建')]),
 F('founded','1897年',[('S0185','联合会于1897年在该市“玻璃宫”（Glaspalast）的应用艺术展之后成立')]),
 F('founders','奥布里斯特、恩代尔、伯恩斯、潘考克、保罗、瑞莫施密特、玛格丽特·凡·布劳希奇',[('S0185','奥布里斯特和恩代尔都参与了慕尼黑的'),('S0186','除了奥布里斯特和恩代尔，创立成员包括皮特·伯恩斯（Peter Behrens）、伯纳德·潘考克（Bernhard Pankok）、布鲁诺·保罗（Bruno Paul）和理查德·瑞莫施密特（Richard Riemerschmid, 1868—1957年）'),('S0186','玛格丽特·凡·布劳希奇（Margarethe von Brauchitsch，创立者中的一位女性，1865—1957年）掌管着工作室的装饰设计女性工作室')]),
 F('workforce','到1907年，联合会拥有600名雇员',[('S0185','到1907年，联合会拥有600名雇员')]),
 F('production_lines','生产家具、玻璃器、陶瓷、刺绣和其他商品',[('S0185','他们建立了自己的工作室，生产家具、玻璃器、陶瓷、刺绣和其他商品。')]),
 F('research_boundary','本卡只记来源所述宗旨、规模与产品，不记全部成员作品',[('S0185','工作室联合会的目的既是经济的也是民族主义的')],'inferred','来源只作宗旨说明'),
],'来源以其为青年风格转向批量生产的机构。'))

U_.append(U('person','designer','subject','person-richard-riemerschmid-ch12','理查德·瑞莫施密特',
'慕尼黑青年风格功能主义分支的领导者，设计音乐家座椅并提出机器家具。本卡只记来源所述。',[
 F('name_original','Richard Riemerschmid',[('S0186','理查德·瑞莫施密特（Richard Riemerschmid, 1868—1957年）')]),
 F('birth_death','1868—1957年',[('S0186','理查德·瑞莫施密特（Richard Riemerschmid, 1868—1957年）')]),
 F('professional_roles','家具、陶瓷、金属工艺品、玻璃器和纺织品设计者；慕尼黑青年风格功能主义分支的领导者',[('S0187','他设计的家具、陶瓷、金属工艺品、玻璃器和纺织品由“工作室联合会”和在慕尼黑的工厂'),('S0187','他被认为是慕尼黑青年风格艺术的分支“功能主义”的领导者')]),
 F('major_works','音乐家座椅；机器家具',[('S0187','被设计为音乐家的座位的这把椅子'),('S0187','正是瑞莫施密特对“机器家具”(Maschinenmöbel)的想法和设计')]),
 F('research_boundary','本卡只记来源所述家具与生产主张，不记全部建筑作品',[('S0191','瑞莫施密特的看法逐渐成为慕尼黑设计协会的主流')],'inferred','来源另记影响'),
],'来源以其为德国设计从青年风格转向功能主义的关键人物。'))

U_.append(U('work','furniture','context','work-riemerschmid-musician-chair-ch12','瑞莫施密特的音乐家座椅',
'为钢琴制造商音乐室委托、展示家具中简单线形的椅子。本卡只记来源所述。',[
 F('object_type','椅子',[('S0187','1898至1899年设计的椅子（图12.20）展示了他对家具中简单线形的特色')]),
 F('designers','理查德·瑞莫施密特',[('S0187','“工作室联合会”创立者中最为多才多艺的是瑞莫施密特(Riemerschmid)')]),
 F('design_date','1898至1899年',[('S0187','1898至1899年设计的椅子（图12.20）展示了他对家具中简单线形的特色')]),
 F('client','一位钢琴制造商作为音乐室的一部分而委托',[('S0187','被设计为音乐家的座位的这把椅子是被一位钢琴制造商作为音乐室的一部分而委托的')]),
 F('instance_boundary','本卡只记该把为音乐家座位设计的椅子',[('S0187','被设计为音乐家的座位的这把椅子')],'inferred','来源只记该把椅子'),
 F('research_boundary','本卡只记该椅子的设计与委托，不记机器家具全系列',[('S0187','这把椅子最初是由联合会制造，其设计后来被授权给伦敦的“自由协会”生产')],'inferred','来源另记授权生产'),
],'来源以其为瑞莫施密特简单线形的实例。'))

U_.append(U('idea','principle','context','idea-maschinenmoebel-ch12','机器家具（Maschinenmöbel）',
'来源所述瑞莫施密特关于由机器制造、按价格区间出售的成套家具的想法。本条只记来源所述。',[
 F('idea_statement','由机器制造的成套式用于起居室、卧室和厨房的家具，能够以几种不同价格区间出售',[('S0187','由机器制造的成套式用于起居室、卧室和厨房的家具')]),
 F('proponents','瑞莫施密特',[('S0187','正是瑞莫施密特对“机器家具”(Maschinenmöbel)的想法和设计将他对设计简单家具的个人夙愿汇聚到一起')]),
 F('applications','能以合理的价格出售',[('S0187','并能以合理的价格出售')]),
 F('influence','当时的许多批评家因为其简洁性、明确的结构、对材料的真实和适当的价格而把这种做法看作是家具界革命',[('S0187','当时的许多批评家因为其简洁性、明确的结构、对材料的真实和适当的价格而把这种做法看作是家具界革命')]),
 F('research_boundary','本条只记来源所述机器家具主张，不与德累斯顿工作室全部产品混同',[('S0187','由“德累斯顿工作室”（Dresdner Werkstätten）最早的慕尼黑工作室的分支生产的“机器家具”')],'inferred','来源只记生产主体'),
],'来源以其为青年风格向工业化家具的转化。'))

U_.append(U('institution','school','context','institution-debschitz-school-ch12','德布茨学校',
'1902年奥布里斯特与威廉·凡·德布茨成立的应用艺术学校，以初步课程与工作室课程连接艺术和商业。本卡只记来源所述。',[
 F('official_name','应用艺术和美术教学与实验工作室（Lehr-und Versuch Ateliers für Angewandte und Freie Kunst），后称“德布茨学校”（Debschitz School）',[('S0191','后来被称作“德布茨学校”（Debschitz School），虽然它的正式名字是“应用艺术和美术教学与实验工作室”（Lehr-und Versuch Ateliers für Angewandte und Freie Kunst）')]),
 F('founded','1902年',[('S0191','1902年，奥布里斯特与一位教育家威廉·凡·德布茨')]),
 F('founders','赫曼·奥布里斯特；威廉·凡·德布茨',[('S0191','奥布里斯特与一位教育家威廉·凡·德布茨（Wilhelm von Debschitz, 1871—1948年）一起成立了一所应用艺术学校')]),
 F('production_lines','所有学生被要求学习初步课程，然后进入更专业的高级课程',[('S0191','所有学生被要求学习初步课程，然后进入更专业的高级课程')]),
 F('research_boundary','本卡只记来源所述办校目标与课程，不记全部校友',[('S0191','它的目标是建立艺术和商业世界之间的联系')],'inferred','来源只作目标说明'),
],'来源以其为德国质疑专门化专业体系的学校。'))

U_.append(U('institution','association','context','institution-darmstadt-artists-colony-ch12','达姆施塔特艺术家领地',
'大公在马蒂登荷亥邀请艺术家创建的社区，德国人第一次尝试把创建社区作为整体艺术。本卡只记来源所述。',[
 F('official_name','艺术家领地（Kunstler-Kolonie）',[('S0193','在达姆施塔特郊外被称作“马蒂登荷亥”（Matildenhohe）的一块地上创建“艺术家领地”（Kunstler-Kolonie）')]),
 F('founded','1898至1899年间',[('S0193','在1898至1899年间，大公邀请七名艺术家、建筑师和设计师')]),
 F('locations','达姆施塔特郊外马蒂登荷亥',[('S0193','在达姆施塔特郊外被称作“马蒂登荷亥”（Matildenhohe）的一块地上')]),
 F('key_persons','约瑟夫·玛利亚·奥布里兹；皮特·伯恩斯',[('S0193','奥地利建筑师约瑟夫·玛利亚·奥布里兹（Joseph Maria Olbrich, 1867—1908年）被邀请建造一座被称作“婚礼塔”（Hochzeitsturm）的大型展览空间'),('S0193','皮特·伯恩斯被从慕尼黑召唤到达姆施塔特')]),
 F('research_boundary','本卡只记来源所述创建与成员，不写成统一视觉风格',[('S0194','“艺术家领地”没有形成独特的视觉风格')],'inferred','来源明说未形成统一风格'),
],'来源以其为艺术与手工艺理念在德国的整体艺术实验。'))

U_.append(U('person','designer','actor','person-joseph-maria-olbrich-ch12','约瑟夫·玛利亚·奥布里兹',
'为维也纳分离派设计展览馆、在达姆施塔特建造婚礼塔的奥地利建筑师。本卡只记来源所述。',[
 F('name_original','Joseph Maria Olbrich',[('S0193','约瑟夫·玛利亚·奥布里兹（Joseph Maria Olbrich, 1867—1908年）')]),
 F('birth_death','1867—1908年',[('S0193','约瑟夫·玛利亚·奥布里兹（Joseph Maria Olbrich, 1867—1908年）')]),
 F('professional_roles','奥地利建筑师；为维也纳分离派设计展览馆',[('S0193','为“维也纳分离派”（Vienna Secession）设计过展览馆的奥地利建筑师约瑟夫·玛利亚·奥布里兹')]),
 F('major_works','婚礼塔；工作室与大多数艺术家的居室',[('S0193','被邀请建造一座被称作“婚礼塔”（Hochzeitsturm）的大型展览空间以及一个工作室和大多数艺术家的居室')]),
 F('research_boundary','本卡只记来源所述达姆施塔特委托，不记全部维也纳作品',[('S0193','伯恩斯还为房子设计了瓷器和玻璃器')],'inferred','来源另记伯恩斯设计'),
],'来源以其连接维也纳分离派与达姆施塔特艺术家领地。'))

U_.append(U('publication','journal','context','publication-deutsche-kunst-und-dekoration-ch12','《德国艺术与装饰》',
'亚历山大·科赫于1897年成立、推广英国艺术与手工艺与格拉斯哥新艺术趋势的杂志。本卡只记来源所述。',[
 F('title_original','Deutsche Kunst und Dekoration',[('S0192','出版商亚历山大·科赫于1897年成立了“德国艺术与装饰”（Deutsche Kunst und Dekoration）')]),
 F('publication_type','杂志',[('S0192','出版商亚历山大·科赫于1897年成立了“德国艺术与装饰”（Deutsche Kunst und Dekoration），同一年，麦耶-格拉非开始在慕尼黑发行《装饰艺术》。')]),
 F('year_range','1897年成立',[('S0192','出版商亚历山大·科赫于1897年成立了“德国艺术与装饰”（Deutsche Kunst und Dekoration）')]),
 F('authors_editors','出版商亚历山大·科赫',[('S0192','出版商亚历山大·科赫于1897年成立了“德国艺术与装饰”（Deutsche Kunst und Dekoration）')]),
 F('research_boundary','本卡只记刊名、创办与推广取向，不记各期目录',[('S0192','科赫是第一批推广英国艺术与手工艺运动和格拉斯哥新艺术趋势的德国人之一')],'inferred','来源只作推广说明'),
],'来源以其为格拉斯哥新艺术传入德国的渠道。'))

U_.append(U('institution','firm','context','institution-wmf-ch12','符腾堡金属制品厂（WMF）',
'以新艺术与青年风格生产金属制品、雇用约三千人的盖斯林根企业。本卡只记来源所述。',[
 F('official_name','符腾堡金属制品厂（WMF）',[('S0194','的企业符腾堡金属制品厂（Wurttemberg'),('S0195','Metalware Fatory，WMF），该厂以法国和比利时的新艺术风格和德国青年风格生产各种类型的金属制品')]),
 F('workforce','雇用了大约3,000人',[('S0195','这家雇用了大约3,000人的企业用各种纯金属或镀金制造一系列家用产品')]),
 F('production_lines','以法国和比利时的新艺术风格和德国青年风格生产各种类型的金属制品',[('S0195','该厂以法国和比利时的新艺术风格和德国青年风格生产各种类型的金属制品')]),
 F('research_boundary','本卡只记来源所述产品风格与规模，不记全部产品目录',[('S0195','但随后将它几乎所有的产品——葡萄酒壶、高脚杯、餐具、镜子、烛架等转化为流行的新艺术风格')],'inferred','来源另记风格转换'),
],'来源以其为青年风格最成功的商业传播。'))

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
    p=f'sources/{DOC}/extract/batch-08.json'
    json.dump({'doc_id':DOC,'batch':'batch-08','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

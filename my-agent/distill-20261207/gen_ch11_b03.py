import json, sys, re, os
sys.path.insert(0,'tools')
from pipeline import norm_text
DOC='2026-design-history-ch11-exhibition-europe'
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

U_.append(U('institution','association','context','institution-zollverein-ch11','德意志关税同盟',
'1834年由德意志联邦多数州因经济合作组成的关税同盟，成员共同参加水晶宫展览。本卡只记来源所述。',[
 F('official_name','德意志关税同盟（Deutscher Zollverein or Customs Union）',[('S0054','德意志关税同盟（Deutscher Zollverein or Customs Union）')]),
 F('founded','1834年',[('S0054','但1834年，德意志联邦成员的大部分州除奥地利和其他几个州之外，没有政治统一的要求而只是因为经济合作的原因组成了德意志关税同盟')]),
 F('production_lines','经济合作；共同参加水晶宫展览',[('S0054','他们一起在水晶宫进行了展览')]),
 F('research_boundary','本卡只记关税同盟的经济合作与展览角色，不记全部条约史',[('S0054','除了一些加农炮和来自皇家工厂的瓷器外，他们没有什么可以展出。')],'inferred','来源只作展品说明'),
],'来源以其说明德国统一前的经济合作基础。'))

U_.append(U('term','concept','context','term-kunstgewerbe-ch11','实用艺术（Kunstgewerbe）',
'19世纪60年代德国讨论如何在世界市场竞争时广泛使用的术语。本卡只记来源所述。',[
 F('term_original','Kunstgewerbe',[('S0055','“实用艺术”（Kunstgewerbe）这个术语在德国关于如何在世界市场进行有效竞争的讨论中被广泛使用。')]),
 F('term_zh','实用艺术',[('S0055','“实用艺术”（Kunstgewerbe）这个术语')]),
 F('definition','德国关于如何在世界市场有效竞争的讨论中被广泛使用的术语',[('S0055','“实用艺术”（Kunstgewerbe）这个术语在德国关于如何在世界市场进行有效竞争的讨论中被广泛使用。')]),
 F('scope_note','本卡只记来源所述德国语境与竞争讨论，不推及其他语言传统',[('S0055','在德国关于如何在世界市场进行有效竞争的讨论中')],'inferred','来源只作语境限定'),
 F('term_type','概念',[('S0055','“实用艺术”（Kunstgewerbe）这个术语')],'inferred','来源以术语叙述'),
 F('research_boundary','本卡只记词义与使用语境，不写完整概念史',[('S0055','英国 仍然是主要典范')],'inferred','来源另作背景'),
],'来源把它置于德国学习英国设计制度的语境中。'))

U_.append(U('idea','principle','context','idea-german-adoption-british-model-ch11','德国对英国设计制度的吸收',
'来源所述1886年德国研究报告注意英国设计学院、博物馆、竞赛等制度，并视为适合德国国情的举措。本条只记来源所述。',[
 F('idea_statement','英国仍然是主要典范，1886年的一份关于英国发展的研究注意到了国家艺术学校等制度',[('S0055','英国 仍然是主要典范，1886年的一份关于英国发展的研究注意到了国家艺术学校——设计学院的建立')]),
 F('applications','设计学院；南肯辛顿博物馆；边远地区的艺术学校和博物馆；设计奖项与设计竞赛',[('S0055','南肯辛顿博物馆的成立，边远地区的艺术学校和博物馆所具有的创造力，设计奖项和设计竞赛的设立。')]),
 F('influence','所有这些举措看起来都很具实用性',[('S0055','对于德国当时的状况而言，所有这些举措看起来都很具实用性。')]),
 F('research_boundary','本条只记研究所列制度与评价，不写成德国已全部采用',[('S0056','博览会中历史板块的目的是为了收集极大量数的德国过去的物品')],'inferred','来源另记本土展览'),
],'来源以此说明英国范例对德国应用艺术改革的影响。'))

U_.append(U('event','exhibition','subject','event-german-art-industry-1876-ch11','1876年德国艺术与工业博览会',
'巴伐利亚应用艺术协会为改善德国应用艺术状况组织的博览会，以历史板块评估民族风格基础。本条只记来源所述。',[
 F('event_type','博览会',[('S0056','在1876年组织了“德国艺术与工业博览会”（Die Deutsche Kunst und Kunstindustrie-Ausstellung）')]),
 F('date_range','1876年',[('S0056','在1876年组织了“德国艺术与工业博览会”')]),
 F('location','德国',[('S0056','巴伐利亚应用艺术协会（Bayerischer Kunstgewerbeverein）')],'inferred','来源以德国博览会为语境'),
 F('organizers','巴伐利亚应用艺术协会',[('S0056','巴伐利亚应用艺术协会（Bayerischer Kunstgewerbeverein）在1876年组织了')]),
 F('process','历史板块收集极大量德国过去的物品，以评估其与民族风格创造的相关性',[('S0056','博览会中历史板块的目的是为了收集极大量数的德国过去的物品，以评估它们与一种民族风格的创造之间的相关性。')]),
 F('result','一些观察者依据森佩尔理论认为文艺复兴提供良好基础；另一些人认为德国仍无成功引入世界市场的方法',[('S0056','一些观察者依据戈特弗里德·森佩尔（Gottfried Semper）的理论断定：这次博览会提出了一个强有力的观点，即文艺复兴对这一意图提供了良好的基础。'),('S0056','其他人感觉到，这届博览会再一次证明了德国仍然有成功地将其产品引入世界市场的方法。')]),
 F('research_boundary','本条只记博览会目的与评价，不记全部展品',[('S0056','德国板块在同一年的费城百年纪念博览会上的糟糕表现加强了这个观点。')],'inferred','来源另作比较'),
],'来源以其说明德国对民族风格与世界市场竞争的双重关注。'))

U_.append(U('event','lecture_series','context','event-applied-art-conference-1876-ch11','1876年应用艺术大会',
'与德国艺术与工业博览会配合的大会，主张在工业区设艺术学校、办夜校并在主要城市建立应用艺术协会。本条只记来源所述。',[
 F('event_type','配套大会',[('S0057','一次与“德国艺术与工业博览会”（German Art and Industry Exhibition）相配合的大会认为')]),
 F('date_range','1876年',[('S0057','到1876年，应用艺术学校已经在慕尼黑（Munich）和德累斯顿（Dresden）成立')],'inferred','来源以1876年博览会配套叙述'),
 F('process','认为艺术学校应设在所有工业区；提倡为手工艺人开设类似英国技工协会的夜校；应用艺术协会应在德国所有主要城市创建',[('S0057','艺术学校应该设立在所有的工业区里。'),('S0057','与会者提倡为手工艺人开设类似于“英国技工协会”（Mechanics’ Institutes in Britain）的夜校，应 用艺术协会应该在德国所有主要城市中创建')]),
 F('result','到1886年德国应用艺术协会拥有41个成员协会',[('S0057','到1886年时该倡议实现了，“德国应用艺术协会”（Deutsche Kunstgewerbeverein）拥有41个成员协会。')]),
 F('research_boundary','本条只记大会主张与后续组织结果，不记全部议程',[('S0057','以此激励艺术家、工匠及其赞助人。')],'inferred','来源只作目的说明'),
],'来源以大会主张说明德国应用艺术组织化。'))

U_.append(U('institution','museum','subject','institution-german-applied-art-museums-ch11','德国应用艺术博物馆群',
'统一前后在柏林、慕尼黑、莱比锡、科隆等主要城市建立的应用艺术博物馆，仿南肯辛顿博物馆先例。本卡只记来源所述。',[
 F('official_name','德国应用艺术博物馆',[('S0058','遵循着伦敦南肯辛顿博物馆的先例，应用艺术博物馆的建立也在逐步进行。')],'inferred','来源用类别名称'),
 F('locations','柏林；慕尼黑；莱比锡；科隆',[('S0058','包括柏林、慕尼黑、莱比锡和科隆。')]),
 F('founded','从统一之前的19世纪60年代开始建立',[('S0058','从统一之前的19世纪60年代开始，博物馆开始在所有主要城市中建立起来')]),
 F('holdings','19世纪理论家所相信的对于现代设计有范例价值的各种历史文物',[('S0058','他们召集了许多19世纪的理论家，包括森宝（Semper），所相信的对于现代设计有着范例价值的各种历史文物。')]),
 F('research_boundary','本卡只记博物馆群的形成与藏品取向，不逐馆建卡',[('S0058','应用艺术博物馆的影响被几份关于应用艺术的杂志扩大了')],'inferred','来源另记杂志影响'),
],'来源以博物馆群说明德国对英国范例的制度性吸收。'))

U_.append(U('person','scholar','context','person-julius-lessing-ch11','尤利乌斯·莱辛',
'柏林应用艺术博物馆负责人，反对历史经典对现代设计的作用，主张关注现代工业生产流程。本卡只记来源所述。',[
 F('name_original','Julius Lessing',[('S0058','尤利乌斯·莱辛（Julius Lessing, 1843—1908年）')]),
 F('birth_death','1843—1908年',[('S0058','尤利乌斯·莱辛（Julius Lessing, 1843—1908年）')]),
 F('professional_roles','柏林应用艺术博物馆负责人；艺术史学家',[('S0058','德国应用艺术博物馆的负责人，如柏林的艺术史学家尤利乌斯·莱辛')]),
 F('major_works','关于应用艺术现代生产流程取向的主张',[('S0058','莱辛反对历史经典对于现代设计的作用，相反，他坚持认为对于应用艺术家的灵感而言，他们所应当注意的是现代工业生产流程而不是历史。')]),
 F('research_boundary','本卡只记其设计思想，不记博物馆全部藏品史',[('S0058','在德国应用艺术的全国讨论中起着重要作用')],'inferred','来源只作地位说明'),
],'来源引施瓦茨所述，把他与奥地利埃特尔伯格的历史主义立场对照。'))

U_.append(U('publication','journal','context','publication-german-applied-art-journals-ch11','《应用艺术文丛》与《艺术与工业》',
'扩大德国应用艺术博物馆影响的刊物，编辑多数出身博物馆工作人员。本卡只记来源所述。',[
 F('title_original','《应用艺术文丛》（Kunstgewerbeblatt）；《艺术与工业》（Kunst und Gewerbe）',[('S0058','如《应用艺术文丛》（Kunstgewerbeblatt）和《艺术与工业》（Kunst und Gewerbe）')]),
 F('publication_type','期刊',[('S0058','应用艺术博物馆的影响被几份关于应用艺术的杂志扩大了')],'inferred','来源以杂志叙述'),
 F('authors_editors','编辑大部分出身于博物馆工作人员',[('S0058','其编辑大部分出身于博物馆工作人员。')]),
 F('year_range','来源未给创刊年',[],'not_found',scope='来源本段未记创刊年'),
 F('research_boundary','本卡只记刊名与编辑背景，不记全部期号',[('S0058','类似关于产品形式的讨论还来自于与许多博物馆有联系的应用艺术学校。')],'inferred','来源另记学校讨论'),
],'来源以期刊说明博物馆影响的扩散。'))

U_.append(U('institution','firm','subject','institution-siemens-halske-ch11','西门子－哈尔斯克公司',
'1847年成立的德国电机企业，以发电机、电话机、电气铁路和有轨电车等创新著称。本卡只记来源所述。',[
 F('official_name','西门子－哈尔斯克公司（Siemens & Halske）',[('S0061','西门子-哈尔斯 克（Siemens & Halske）公司')]),
 F('founded','1847年',[('S0061','西门子－哈尔斯克公司成立于1847年')]),
 F('founders','维纳·西门子',[('S0061','工程师及创办人之一，维纳·西门子（Werner Siemens, 1816—1892年）')]),
 F('production_lines','电机；发电机；电报电缆铺设船；电话机；电气铁路；有轨电车；电力路灯',[('S0061','1866年，工程师及创办人之一，维纳·西门子（Werner Siemens, 1816—1892年）发明了发电机'),('S0061','1874年，该公司设计了铺设跨大西洋电报电缆的船舶。'),('S0065','到 1878 年，西门子·哈尔斯克已经可以生产差分弧光灯，在接下来的一年，他们在柏林交易会推出了第一条电气铁路。')]),
 F('research_boundary','本卡只记公司创新时间线，不记全部财务史',[('S0061','作为批量化生产的早期拥护者，他们能够每天生产多达200部电话机。')],'inferred','来源只作产量说明'),
],'来源称其与克虏伯在电力设备和武器装备领域建立世界性领导权。'))

U_.append(U('person','engineer','context','person-werner-siemens-ch11','维纳·西门子',
'西门子－哈尔斯克创办人之一，1866年发明发电机，开启廉价电力时代。本卡只记来源所述。',[
 F('name_original','Werner Siemens',[('S0061','维纳·西门子（Werner Siemens, 1816—1892年）')]),
 F('birth_death','1816—1892年',[('S0061','维纳·西门子（Werner Siemens, 1816—1892年）')]),
 F('professional_roles','工程师；公司创办人之一',[('S0061','工程师及创办人之一')]),
 F('major_works','发电机',[('S0061','1866年，工程师及创办人之一，维纳·西门子（Werner Siemens, 1816—1892年）发明了发电机，这开启了廉价电力的时代。')]),
 F('research_boundary','本卡只记其发明与创办角色，不记全部个人经历',[('S0061','这开启了廉价电力的时代')],'inferred','来源只作影响说明'),
],'来源把廉价电力时代与其发明直接关联。'))

U_.append(U('work','product','subject','work-tram-1881-ch11','1881年有轨电车',
'西门子－哈尔斯克1881年建造的第一辆有轨电车，随后在城市电力交通设计中起巨大作用。本卡只记来源所述。',[
 F('object_type','交通工具',[('S0065','1881 年，公司建造了第一辆有轨电车')]),
 F('title_original','有轨电车',[('S0065','1881 年，公司建造了第一辆有轨电车')]),
 F('designers','西门子－哈尔斯克公司',[('S0065','1881 年，公司建造了第一辆有轨电车')],'inferred','来源以公司为设计主体'),
 F('design_rationale','随后在城市电力交通设计方面起到了巨大作用',[('S0065','随后在城市电力交通设计方面起到了巨大作用')]),
 F('materials','来源未给材料',[],'not_found',scope='来源本段未记材料'),
 F('instance_boundary','本卡指该公司首辆有轨电车，不推及后续车型',[('S0065','1881 年，公司建造了第一辆有轨电车')],'inferred','来源以第一辆为对象'),
 F('research_boundary','本卡只记建造年份与交通影响，不记线路细节',[('S0065','他们在灯具领域同样重要，1883 年在柏林安装了第一批电力路灯。')],'inferred','来源另记灯具'),
],'来源把它列为公司电气交通设计的起点。'))

U_.append(U('institution','firm','subject','institution-krupp-ch11','克虏伯公司',
'1812年起于钢铁厂的德国企业，19世纪末成为世界最大武器装备制造商之一，以钢制加农炮与铁路产品著称。本卡只记来源所述。',[
 F('official_name','克虏伯公司',[('S0066','克虏伯公司始于1812年的一家钢铁厂')]),
 F('founded','1812年',[('S0066','克虏伯公司始于1812年的一家钢铁厂')]),
 F('founders','弗里德里克·克虏伯；阿尔弗雷德·克虏伯',[('S0066','在弗里德里克·克虏伯（Friedrich Krupp）去世之后，他的儿子阿尔弗雷德继续着公司的钢铁生意')]),
 F('production_lines','钢制餐具；钢弹簧；机器零件；加农炮；无缝钢火车车轮；钢轴和曲轴；铁路；大炮；攻城加农炮',[('S0066','1843年在维也纳附近开设了一家工厂以生产桌上使用的钢制餐具，开设于埃 森（Essen）的工厂生产钢弹簧和机器零件。'),('S0067','他最成功的产品是无缝钢火车车轮'),('S0068','阿尔弗雷德开始设计能够长距离投射1,000磅炮弹的大型攻城加农炮。')]),
 F('research_boundary','本卡只记公司产品谱系与军备角色，不记全部财务史',[('S0068','在1867年的巴黎世界博览会上，克虏伯展示了一种能发射1,000磅重炮弹的50吨级加农炮。')],'inferred','来源另记展品'),
],'来源称普法战争后几乎全世界国家都在寻找克虏伯武器。'))

U_.append(U('person','entrepreneur','context','person-alfred-krupp-ch11','阿尔弗雷德·克虏伯',
'继承父亲钢铁生意并扩大武器装备生产，主张维持大型研发部门以保持普鲁士武器设计霸权。本卡只记来源所述。',[
 F('name_original','Alfred Krupp',[('S0066','他的儿子阿尔弗雷德继续着公司的钢铁生意')],'inferred','来源未给原文拼写'),
 F('professional_roles','钢铁与武器制造商',[('S0066','他的儿子阿尔弗雷德继续着公司的钢铁生意')]),
 F('major_works','无缝钢火车车轮；加农炮；攻城加农炮；高仰角反汽艇炮',[('S0067','他最成功的产品是无缝钢火车车轮'),('S0068','阿尔弗雷德开始设计能够长距离投射1,000磅炮弹的大型攻城加农炮。'),('S0068','他还开始了关于高仰角反汽艇炮，这成为高射炮的先驱。')]),
 F('research_boundary','本卡只记其产品与研发主张，不记私人生活',[('S0069','克虏伯认为他需要保持一个大型的研究和开发部门，以此保持普鲁士在武器设计上的霸权。')],'inferred','来源只作研发说明'),
],'来源以研发部门说明其武器设计霸权。'))

U_.append(U('work','product','context','work-seamless-steel-wheel-ch11','无缝钢火车车轮',
'克虏伯最成功的产品，比当时现有钢车轮更结实，弥补外部铁轮与内沿焊接不足。本卡只记来源所述。',[
 F('object_type','铁路产品',[('S0067','他最成功的产品是无缝钢火车车轮')]),
 F('title_original','无缝钢火车车轮',[('S0067','他最成功的产品是无缝钢火车车轮')]),
 F('designers','克虏伯公司',[('S0067','克虏伯公司还进入了为蒸汽船生产钢轴和曲轴的领域')],'inferred','来源以公司为生产主体'),
 F('design_rationale','比当时现有的钢车轮更结实，弥补外部铁轮与内沿焊接时的不足',[('S0067','它比当时现有的钢车轮更结实，弥补了外部铁轮与内沿焊接时的不足。')]),
 F('materials','钢',[('S0067','无缝钢火车车轮')]),
 F('instance_boundary','本卡指该产品类型，不逐一记录实物',[('S0067','他最成功的产品是无缝钢火车车轮')],'inferred','来源以产品类型叙述'),
 F('research_boundary','本卡只记性能优势，不记全部生产批量',[('S0067','到1850年，该公司的产品成为世界上的铁路和蒸汽船公司的抢手货。')],'inferred','来源另作市场说明'),
],'来源把它视为克虏伯进入欧洲工业家前列的关键产品。'))

U_.append(U('institution','firm','context','institution-norddeutscher-lloyd-ch11','北部德国劳埃德公司',
'德国跨大西洋船舶公司，向伏尔甘船厂预订德国第一艘大型远洋客轮威廉大王号。本卡只记来源所述。',[
 F('official_name','北部德国劳埃德公司（North German Lloyd）',[('S0070','北部德国劳埃德公司（North German Lloyd）')]),
 F('production_lines','远洋客运',[('S0070','德国两个主要的跨大西洋船舶公司汉堡－美国公司（Hamburg-Amerika Line）和北部德国劳埃德公司')]),
 F('key_persons','约翰·波佩',[('S0071','波佩是北部德国劳埃德远洋公司1881年至1907年间远洋客轮的首席室内设计师')]),
 F('research_boundary','本卡只记该公司与远洋客轮的关系，不记全部航线史',[('S0070','但稳定增长的移民交通和威廉的热情促使北德国劳埃德公司向什切青（Stettin）的伏尔甘船厂（Vulcan Shipyards）预订了德国的第一艘大型远洋客轮。')],'inferred','来源只作订船说明'),
],'来源把它与汉堡－美国公司并列为德国主要跨大西洋船舶公司。'))

U_.append(U('work','vehicle','subject','work-kaiser-wilhelm-der-grosse-ch11','威廉大王号',
'1897年下水的德国第一艘大型远洋客轮，有四个大烟囱并由约翰·波佩设计室内。本卡只记来源所述。',[
 F('object_type','远洋客轮',[('S0070','德国的第一艘大型远洋客轮')]),
 F('title_original','威廉大王号（Kaiser Wilhelm der Grosse）',[('S0070','被命名为威廉大王号（Kaiser Wilhelm der Grosse）')]),
 F('designers','约翰·波佩',[('S0071','由著名建筑师约翰·波佩（Johann Poppe, 1837—1915年）所做的室内设计')]),
 F('design_rationale','四个大烟囱比之前任何船舶都多；一等餐厅置于客船中心并由巨大天窗采光',[('S0071','威廉大王号引人注目的设计特色之一是四 个大烟囱，比之前任何船舶都多'),('S0072','波佩的一个创新是将一等餐厅放置在客船的中心，它的高度大约有两到三层甲板高，借助巨大的天窗采光。')]),
 F('materials','来源未给材料',[],'not_found',scope='来源本段未记材料'),
 F('instance_boundary','本卡指该船设计与室内，不推及同公司其他客轮',[('S0070','当该船在1897年下水时')],'inferred','来源以单船为对象'),
 F('research_boundary','本卡只记设计特色与室内，不记全部航行史',[('S0070','是当时世界上最大最长的船舶')],'inferred','来源只作规模说明'),
],'来源把它作为德国与英国争夺远洋客轮霸权的标志。'))

U_.append(U('person','designer','context','person-johann-poppe-ch11','约翰·波佩',
'北部德国劳埃德远洋公司首席室内设计师，以“不莱梅的巴洛克”风格设计客轮室内。本卡只记来源所述。',[
 F('name_original','Johann Poppe',[('S0071','约翰·波佩（Johann Poppe, 1837—1915年）')]),
 F('birth_death','1837—1915年',[('S0071','约翰·波佩（Johann Poppe, 1837—1915年）')]),
 F('professional_roles','建筑师；远洋客轮室内设计师',[('S0071','波佩是北部德国劳埃德远洋公司1881年至1907年间远洋客轮的首席室内设计师')]),
 F('major_works','1890年西北德国贸易与工艺博览会场馆；威廉大王号室内',[('S0071','他还为1890年的西北德国贸易与工艺博览会（Nordwestdeutsche Gewerbe und Industrieausstellung）设计了场馆建筑'),('S0071','由著名建筑师约翰·波佩（Johann Poppe, 1837—1915年）所做的室内设计')]),
 F('research_boundary','本卡只记其客轮室内与博览会建筑，不记全部公共建筑',[('S0072','他的风格被称作“不莱梅的巴洛克”（Bremen Baroque）')],'inferred','来源只作风格说明'),
],'来源称他是公司第一位非海军的卓越建筑师。'))

U_.append(U('idea','principle','context','idea-bremen-baroque-ch11','不莱梅的巴洛克',
'来源所述波佩的客轮室内风格，以巨大台柱、镀金栏杆和大型雕塑的丰富装饰为特征。本条只记来源所述。',[
 F('idea_statement','他的风格被称作“不莱梅的巴洛克”（Bremen Baroque）',[('S0072','他的风格被称作“不莱梅的巴洛克”（Bremen Baroque）')]),
 F('applications','以充满了丰富装饰的巨大台柱、镀金栏杆和大型雕塑的室内设计为特征',[('S0072','以充满了丰富装饰的巨大台柱、镀金栏杆和大型雕塑的室内设计为特征。')]),
 F('influence','1900年后富有乘客变少，且部分受“青年风格”影响，其室内被看作浮夸并过于华丽',[('S0072','但这些人自1900年后开始变少。'),('S0072','另外，由于部分地受到“青年风格”（Jugend stil）的影响，波佩的室内设计被看作是浮夸并过于华丽了。')]),
 F('research_boundary','本条只记来源所述风格与评价，不写成通用设计理论',[('S0072','尽管他的室内设计最初受到了远洋客船上的富有乘客的欢迎')],'inferred','来源只作时间限定'),
],'来源以该风格说明远洋客轮室内设计的审美转向。'))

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
    p=f'sources/{DOC}/extract/batch-03.json'
    json.dump({'doc_id':DOC,'batch':'batch-03','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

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

U_.append(U('institution','museum','context','institution-budapest-applied-art-ch11','布达佩斯应用艺术博物馆',
'1872年继伦敦、德国、米兰和维也纳博物馆之后成立的匈牙利应用艺术博物馆。本卡只记来源所述。',[
 F('official_name','布达佩斯应用艺术博物馆（Budapest Museum of Applied Art）',[('S0099','布达佩斯应用艺术博物馆（Budapest Museum of Applied Art）成立')]),
 F('founded','1872年',[('S0099','1872年，在伦敦肯辛顿博物馆、德国的许多应用艺术博物馆、米兰皇家工业博物馆、维也纳的奥地利应用艺术博物馆之后')]),
 F('locations','布达佩斯',[('S0099','布达佩斯应用艺术博物馆')],'inferred','来源以馆名标示城市'),
 F('research_boundary','本卡只记成立年与欧洲博物馆序列，不记全部馆藏',[('S0099','在伦敦肯辛顿博物馆、德国的许多应用艺术博物馆、米兰皇家工业博物馆、维也纳的奥地利应用艺术博物馆之后')],'inferred','来源只作序列说明'),
],'来源把它列为欧洲应用艺术博物馆扩散的一环。'))

U_.append(U('institution','school','context','institution-hungarian-arts-crafts-school-ch11','匈牙利国家艺术与手工艺学院',
'1880年成立的学院，课程尽可能融入英国艺术与手工艺运动精神并试图创造现代匈牙利风格。本卡只记来源所述。',[
 F('official_name','国家艺术与手工艺学院（National School of Arts and Crafts）',[('S0099','国家艺术与手工艺学院（National School of Arts and Crafts）（后为应用艺术学院，School of Applied Arts）于1880年成立')]),
 F('founded','1880年',[('S0099','（National School of Arts and Crafts）（后为应用艺术学院，School of Applied Arts）于1880年成立')]),
 F('succession','后更名为应用艺术学院',[('S0099','后为应用艺术学院，School of Applied Arts')]),
 F('research_boundary','本卡只记成立年、课程精神与风格目标，不记全部课程表',[('S0099','开设的课程尽可能多地融入英国艺术与手工艺运动的精神')],'inferred','来源只作课程说明'),
],'来源把其目标表述为创造现代匈牙利风格。'))

U_.append(U('person','administrator','context','person-eotvos-ch11','约塞夫·巴郎·爱奥特沃斯',
'匈牙利作家和政治家，1865年主张学习英法改革艺术教育，1885年主张工艺美感是工业繁荣条件。本卡只记来源所述。',[
 F('name_original','József Baron Eötvös de Vásárosnamény',[('S0100','约塞夫·巴郎·爱奥特沃斯·瓦萨罗斯纳莫尼（József Baron Eötvös de Vásárosnamény, 1813—1871年）')]),
 F('birth_death','1813—1871年',[('S0100','约塞夫·巴郎·爱奥特沃斯·瓦萨罗斯纳莫尼（József Baron Eötvös de Vásárosnamény, 1813—1871年）')]),
 F('professional_roles','作家；政治家',[('S0100','著名作家和政治家')]),
 F('major_works','匈牙利应用艺术协会；《工业中的艺术》杂志',[('S0100','1885年，在匈牙利应用艺术协会（Hungarian Applied Arts Society）的成立中'),('S0100','在协会成立当年创办协会杂志《工业中的艺术》（Müvészi Ipar）')]),
 F('research_boundary','本卡只记其艺术教育改革主张，不记全部政治活动',[('S0100','只有工艺发展出美感的时候工业才能够繁荣')],'inferred','来源只作主张说明'),
],'来源称其在布达佩斯应用艺术博物馆成立中很有影响力。'))

U_.append(U('publication','journal','context','publication-muveszi-ipar-ch11','《工业中的艺术》',
'1885年匈牙利应用艺术协会创办的杂志，目标是把应用艺术与匈牙利本土手工艺结合。本卡只记来源所述。',[
 F('title_original','《工业中的艺术》（Müvészi Ipar）',[('S0100','《工业中的艺术》（Müvészi Ipar）')]),
 F('publication_type','协会杂志',[('S0100','创办协会杂志')]),
 F('year_range','协会1885年成立当年创办，持续9年',[('S0100','1885年，在匈牙利应用艺术协会（Hungarian Applied Arts Society）的成立中'),('S0100','在协会成立当年创办协会杂志'),('S0100','杂志持续了9年')]),
 F('editorial_stance','战略目标是将应用艺术与匈牙利本土手工艺结合起来',[('S0100','杂志的一个战略目标是将应用艺术与匈牙利本土手工艺结合起来。')]),
 F('editions','后被1897年创办的《匈牙利应用艺术》取代',[('S0100','随后被另外一份出版物《匈牙利应用艺术》（Magyar Iparművészvet）取代，该杂志创办于1897年')]),
 F('research_boundary','本卡只记刊名、年份与编辑目标，不记全部期号',[('S0100','在19世纪90年代时，杂志的编辑去英格兰待了一段时间')],'inferred','来源另记编辑经历'),
],'来源以该杂志说明英国应用艺术观念向匈牙利的传播。'))

U_.append(U('institution','firm','subject','institution-ganz-ch11','岗茨公司',
'匈牙利电气公司，在齐博洛夫斯基领导下成为交流电行业开拓者，生产多种电气器具。本卡只记来源所述。',[
 F('official_name','岗茨公司（Ganz & Company）',[('S0101','岗茨公司（Ganz & Company）')]),
 F('production_lines','电熨斗；通风电扇；电钻；地板及鞋子打蜡机；雪茄打火机；烫发钳；烘盘机；厨房用具',[('S0101','生产了各式各样的电气产品，从电熨斗和咖啡店、饭店和住宅中的通风电扇到电钻、地板及鞋子打蜡机、雪茄打火机、烫发钳、烘盘机以及其他厨房用具。')]),
 F('key_persons','卡洛里·齐博洛夫斯基；米科萨·戴瑞；奥托·布莱希；卡曼·坎多',[('S0101','在所有这些活动中起着主要作用的人是卡洛里·齐博洛夫斯基'),('S0102','与另外两位电器工程师米科萨·戴瑞（Miksa Déry, 1854—1938年）和奥托·布莱希（Ottó Bláthy, 1860—1931年）一起'),('S0103','在工程师卡曼·坎多（Kálmán Kándo, 1869—1931年）的指导下')]),
 F('research_boundary','本卡只记公司电气产品与人员，不记全部财务史',[('S0101','在他的领导下，该公司成为匈牙利交流电行业的开拓者。')],'inferred','来源只作定位说明'),
],'来源称其产品许多在匈牙利和其他地方都未曾见过。'))

U_.append(U('person','engineer','subject','person-zipernowsky-ch11','卡洛里·齐博洛夫斯基',
'加入岗茨公司并开创电力部门的电气工程师，参与发明长距离配电变压器并计划高速电力火车。本卡只记来源所述。',[
 F('name_original','Károly Zipernowsky',[('S0101','卡洛里·齐博洛夫斯基（Károly Zipernowsky, 1853—1942年）')]),
 F('birth_death','1853—1942年',[('S0101','卡洛里·齐博洛夫斯基（Károly Zipernowsky, 1853—1942年）')]),
 F('professional_roles','电气工程师',[('S0101','一位约1878年加入到公司并开创电力部门的电气工程师')]),
 F('major_works','长距离配电变压器；电力发热工序专利；高速电力火车计划',[('S0102','齐博洛夫斯基发明了用于长距离配电的变压器。'),('S0102','1890年，齐博洛夫斯基获得了一个电力发热工序的专利。'),('S0103','齐博洛夫斯基展示了一个关于时速达165英里的电力火车计划。')]),
 F('research_boundary','本卡只记其电气发明与产品设计，不记私人生活',[('S0102','但齐博洛夫斯基更感兴趣的是电动地板打蜡机不同寻常的设计与制作')],'inferred','来源只作兴趣说明'),
],'来源以其为公司交流电开拓者的核心人物。'))

U_.append(U('event','commission','context','event-budapest-theatre-electric-1883-ch11','布达佩斯国家大剧院电力照明',
'1883年岗茨为布达佩斯国家大剧院生产的匈牙利第一个交流电白炽灯照明系统。本条只记来源所述。',[
 F('event_type','委托',[('S0101','岗茨为布达佩斯国家大剧院生产出了匈牙利第一个交流电白炽灯照明系统')]),
 F('date_range','1883年',[('S0101','1883年，岗茨为布达佩斯国家大剧院生产出了匈牙利第一个交流电白炽灯照明系统')]),
 F('location','布达佩斯',[('S0101','岗茨为布达佩斯国家大剧院')]),
 F('process','生产交流电白炽灯照明系统并点亮1,000个交流电灯泡',[('S0101','它点亮了1,000个交流电灯泡。')]),
 F('result','该剧院成为当时拥有电力系统的三处剧院之一',[('S0101','该剧院成为当时拥有 电力系统的三处剧院之一，另两处是在伦敦和捷克的布尔诺（Bmo）。')]),
 F('research_boundary','本条只记此次照明系统，不记剧院全部设备史',[('S0101','另两处是在伦敦和捷克的布尔诺（Bmo）')],'inferred','来源只作比较'),
],'来源把它列为匈牙利交流电行业的早期成果。'))

U_.append(U('work','tool','context','work-electric-floor-polisher-ch11','电动地板打蜡机',
'岗茨公司的电气产品，速度高却基本不耗电，刷子可触及家具下面和拐角。本卡只记来源所述。',[
 F('object_type','器具',[('S0102','电动地板打蜡机不同寻常的设计与制作')]),
 F('title_original','电动地板打蜡机',[('S0102','电动地板打蜡机不同寻常的设计与制作')]),
 F('designers','卡洛里·齐博洛夫斯基',[('S0102','但齐博洛夫斯基更感兴趣的是电动地板打蜡机不同寻常的设计与制作')]),
 F('design_rationale','速度很高却基本不怎么用电；刷子适用于家具下面、拐角和难以接近区域',[('S0102','它的速度虽然很高，却基本不怎么用电。'),('S0102','打蜡机上的刷子被设计适用于家具下面、拐角处，并能触及难以接近的区域。')]),
 F('materials','来源未给材料',[],'not_found',scope='来源本段未记材料'),
 F('instance_boundary','本卡指该产品设计，不推及岗茨其他电器',[('S0102','电动地板打蜡机不同寻常的设计与制作')],'inferred','来源以单件产品为对象'),
 F('research_boundary','本卡只记功能设计，不记销售数量',[('S0102','当代批评家赞赏雪茄电力打火机和烘盘机的美学特征')],'inferred','来源另记评论'),
],'来源以齐博洛夫斯基对该产品的偏爱说明功能设计趣味。'))

U_.append(U('idea','theory','context','idea-zipernowsky-high-speed-train-ch11','高速电力火车计划',
'来源所述齐博洛夫斯基1891年提出的时速165英里电力火车计划，因困难未实现，后由岗茨公司在意大利落地。本条只记来源所述。',[
 F('idea_statement','在1891年的一篇文章中，齐博洛夫斯基展示了一个关于时速达165英里的电力火车计划',[('S0103','在1891年的一篇文章中，齐博洛夫斯基展示了一个关于时速达165英里的电力火车计划。')]),
 F('proponents','卡洛里·齐博洛夫斯基',[('S0103','齐博洛夫斯基的好奇心转向了创造飞驰于维也纳和布达佩斯之间的高速电力火车')]),
 F('applications','两个靠近维也纳或布达佩斯的发电厂提供支持电力；画出容纳40名乘客的车厢图纸',[('S0103','位置靠近维也纳或布达佩斯的两个发电厂，将为火车提供支持电力。'),('S0103','他画出了能够容纳40名乘客的车厢的图纸。')]),
 F('influence','计划未实现，但岗茨在坎多指导下于1902年在意大利设计第一条电力铁路',[('S0103','最终，由于各种困难，该计划并未变成现实'),('S0103','1902年在意大利设计了第一条电力铁路。')]),
 F('research_boundary','本条只记计划与后续落地，不把计划写成已建成工程',[('S0103','蒸汽机车的速度限制在约每小时70英里')],'inferred','来源只作速度背景'),
],'来源以其说明工程师对电力交通的设想。'))

U_.append(U('institution','firm','context','institution-skoda-works-ch11','斯柯达厂',
'斯柯达1899年合并机器厂、锻造厂和模具店形成的军备企业，源于比尔森的小机器厂。本卡只记来源所述。',[
 F('official_name','斯柯达厂（Škoda Works）',[('S0105','并将它们合并为斯柯达厂（Škoda Works）')]),
 F('founded','1899年',[('S0105','到1899年，他已经积累起一系列机器厂、锻造厂和模具店')]),
 F('founders','艾米·瑞特·凡·斯柯达',[('S0105','由艾米·瑞特·凡·斯柯达（Emil Ritter von Škoda, 1839—1900年）创办的工厂')]),
 F('production_lines','机枪；军备',[('S0105','在许多其他产品中生产了一种给奥地利陆军的新型机枪')]),
 F('research_boundary','本卡只记合并与军备生产，不记全部企业史',[('S0105','在“一战”和“二战”期间， 该公司是几个主要武器生产商之一。')],'inferred','来源只作时期说明'),
],'来源把它列为捷克民族复兴中最成功的工厂之一。'))

U_.append(U('work','vehicle','subject','work-prasident-car-ch11','“总裁”汽车',
'1898年捷克地区生产的第一台汽车，由苏斯塔拉公司制造，木制车体置于钢架上并沿用马车先例。本卡只记来源所述。',[
 F('object_type','汽车',[('S0109','该地区生产出了它的第一台汽车，“总裁”（Präsident）')]),
 F('title_original','“总裁”（Präsident）',[('S0109','“总裁”（Präsident）')]),
 F('designers','苏斯塔拉公司',[('S0109','制造出“总裁”的苏斯塔拉公司（Šustala and Company）')]),
 F('design_rationale','受卡尔·本茨辉腾汽车启发；木制车体源于马车经验，置于钢架上，车轮遵循马车先例',[('S0109','该车是受到了卡尔·本茨在德国创造的辉腾汽车（Phaeton）的启发。'),('S0109','木制车体，其设计源于公司以前制作木马车厢的经验，放在一个钢架上，而车轮也跟车体一样，遵循着马车的先例。')]),
 F('materials','木；钢',[('S0109','木制车体，其设计源于公司以前制作木马车厢的经验，放在一个钢架上')]),
 F('instance_boundary','本卡指该型号设计，不推及后续泰脱拉车型',[('S0109','该车是受到了卡尔·本茨在德国创造的辉腾汽车（Phaeton）的启发')],'inferred','来源以首台汽车为对象'),
 F('research_boundary','本卡只记来源所述造型来源，不记全部机械参数',[('S0109','是中欧生产的第一辆汽车，也是世界最早的几辆车之一。')],'inferred','来源只作地位说明'),
],'来源称其更像不用马的车而不是汽车。'))

U_.append(U('institution','firm','context','institution-milan-society-arts-crafts-ch11','米兰艺术与手工艺激励协会',
'1851年由米兰制造商成立，提供化学、工业物理、应用力学和丝绸机械化高级技术培训。本卡只记来源所述。',[
 F('official_name','米兰艺术与手工艺激励协会（Società d’Incorragiamento per le Arti e Mestieri di Milano）',[('S0121','“米兰艺术与手工艺激励协会”（Società d’Incorragiamento per le Arti e Mestieri di Milano）')]),
 F('founded','1851年',[('S0121','一群米兰制造商在1851年成立了')]),
 F('founders','米兰制造商',[('S0121','一群米兰制造商在1851年成立了')]),
 F('production_lines','提供高级技术培训；推动高等技术研究院成立',[('S0121','该协会最初目的是提供在化学、工业物理、应用力学以及丝绸机械化生产方面的高级技术培训，这推动了“高等技术研究院”（Advanced Technical Institute）的成立')]),
 F('research_boundary','本卡只记协会成立与培训目标，不记全部课程',[('S0121','它最终成为米兰理工大学（Politecnico di Milano）。')],'inferred','来源只作机构沿革'),
],'来源以该协会说明意大利对工程师短缺的补救。'))

U_.append(U('institution','museum','context','institution-italian-industrial-museums-ch11','意大利工业博物馆群',
'都灵1862年皇家工业博物馆及罗马、那不勒斯后续博物馆，受水晶宫与南肯辛顿模式影响。本卡只记来源所述。',[
 F('official_name','皇家工业博物馆（Royal Industrial Museum）',[('S0122','皇家工业博物馆（Royal Industrial Museum）在都灵建立')]),
 F('locations','都灵；罗马；那不勒斯',[('S0122','皇家工业博物馆（Royal Industrial Museum）在都灵建立'),('S0122','随着1874年在罗马的类似博物馆的开放，一个重要的工业博物馆于1879年在那不勒斯成立')]),
 F('founded','都灵1862年；罗马1874年；那不勒斯1879年',[('S0122','1862年，皇家工业博物馆（Royal Industrial Museum）在都灵建立'),('S0122','1874年在罗马的类似博物馆的开放'),('S0122','1879年在那不勒斯成立')]),
 F('research_boundary','本卡只记博物馆群建立时间与展览讲座，不逐馆列藏品',[('S0122','推出了一系列同时与工程和艺术相关的主题讲座，工业装饰是后者的主题之一。')],'inferred','来源只作活动说明'),
],'来源以博物馆群说明英国设计制度在意大利的扩散。'))

U_.append(U('idea','polemic','context','idea-italy-lack-theory-ch11','意大利应用艺术理论的缺失',
'来源所述意大利中产阶级消费市场增长，但制造业深度不足、缺乏应用艺术实践理论基础。本条只记来源所述。',[
 F('idea_statement','意大利依然没有关于应用艺术实践的理论基础',[('S0125','但意大利依然没有关于应用艺术实践的理论基础。')]),
 F('applications','技术课程、工业博物馆与1881年米兰国家展都是提升手工艺并吸收到工业产品系统的尝试',[('S0125','各种努力比如技术课程的开设、工业博物馆的成立，以及展览如1881年的米兰国家展的推动')]),
 F('influence','1881年米兰国家展展品仍以高度装饰和矫揉造作的物品占优势',[('S0125','在1881年米兰国家展的展品中，人们看到的依然是数量占优势的高度装饰和矫揉造作的物品。')]),
 F('research_boundary','本条只记来源所述结构性判断，不推及全部意大利设计',[('S0125','这个国家所缺乏的是有着足够深度以生产这个阶级所需要的所有舒适而高雅物品的制造业')],'inferred','来源只作市场说明'),
],'来源以此解释意大利与法国、德国工业化路径的差异。'))

U_.append(U('publication','journal','subject','publication-illustrazione-italiana-ch11','《意大利图画》',
'1873年由特乌斯在米兰创办的画报周刊，以意大利中产阶级为读者。本卡只记来源所述。',[
 F('title_original','《意大利图画》（L\'Illustrazione Italiana）',[('S0128','《意大利图画》（L\'Illustrazione Italiana）')]),
 F('publication_type','画报周刊',[('S0127','几份发展迅速的主要画报周刊')],'inferred','来源以画报周刊叙述'),
 F('authors_editors','艾米利·特乌斯',[('S0128','由艾米利·特乌斯（Emilio Treves, 1834—1916年）1873年在米兰创办')]),
 F('year_range','1873年创办',[('S0128','1873年在米兰创办')]),
 F('audience','意大利资产阶级或者说中产阶级',[('S0129','他将意大利资产阶级（borghesia）或者说中产阶级视为他杂志的读者')]),
 F('illustrations','伦基·伯庞德；彼得罗·科佩特；埃托雷·希梅内斯',[('S0129','在杂志上发表作品的艺术家中有伦基·伯庞德（Luigi Bompard, 1879—1953年）'),('S0129','印象派画家彼得罗·科佩特（Pietro Scoppetta, 1863—1920年）'),('S0129','埃托雷·希梅内斯（Ettore Ximenes, 1855—1926年）')]),
 F('research_boundary','本卡只记刊名、创办者与读者定位，不记全部期号',[('S0128','杂志最初被称作《新世界图画》（Nuova')],'inferred','来源另记初名'),
],'来源称其为意大利第一份主要画报周刊。'))

U_.append(U('publication','journal','context','publication-tribuna-illustrata-ch11','《论坛画报》',
'1890年作为《论坛》报副刊在罗马出版的周刊，以彩色平版封面与大量插图为特色。本卡只记来源所述。',[
 F('title_original','《论坛画报》（La Tribuna Illustrata）',[('S0130','《论坛画报》（La Tribuna Illustrata）')]),
 F('publication_type','周刊',[('S0130','在罗马出版的周刊')]),
 F('year_range','1890年',[('S0130','于1890年作为《论坛》报的副刊在罗马出版')]),
 F('illustrations','封面彩色平版印刷和杂志里面无数的插图；阿雷多·特兹与毕沙罗·卡斯切拉等供稿',[('S0130','以其封面上引人注目的彩色平版印刷和杂志里面无数的插图为特色。'),('S0130','在这些人中，有阿雷多·特兹（Aleardo Terzi, 1870—1943年）'),('S0130','其他人包括毕沙罗·卡斯切拉（Basilio Cascella, 1860—1950年）')]),
 F('research_boundary','本卡只记刊名、年份与视觉特色，不记全部期号',[('S0130','它的许多图画供稿人是在插图方面很有天分的画家。')],'inferred','来源只作供稿说明'),
],'来源以封面彩色平版与插图说明其视觉特色。'))

U_.append(U('publication','journal','context','publication-domenica-del-corriere-ch11','《星期天邮报》',
'1899年创刊的《夜晚邮报》周日副刊，以戏剧性封面插图闻名，主要由贝尔特拉姆绘制。本卡只记来源所述。',[
 F('title_original','《星期天邮报》（La Domenica del Corriere）',[('S0131','《星期天邮报》（La Domenica del Corriere）')]),
 F('publication_type','周日副刊',[('S0131','米兰的《夜晚邮报》（Corriere della Sera）的周日副刊')]),
 F('year_range','1899年创刊，发行90年',[('S0131','创刊于1899年，发行了90年。')]),
 F('illustrations','戏剧性封面插图，40多年里主要由阿奇·贝尔特拉姆绘制',[('S0131','该副刊以其戏剧性的封面插图而尤其为人注意，这些插图在40多年里主要是由画家阿奇·贝尔特拉姆（Achille Beltrame, 1871—1945年）绘制')]),
 F('research_boundary','本卡只记刊名、年份与封面作者，不记全部期号',[('S0131','他同阿雷多·特兹一样，也曾在“办公室图画记录”公司做一名海报艺术家')],'inferred','来源另记作者背景'),
],'来源称其为19世纪后期第三份主要画报杂志。'))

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
    p=f'sources/{DOC}/extract/batch-05.json'
    json.dump({'doc_id':DOC,'batch':'batch-05','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

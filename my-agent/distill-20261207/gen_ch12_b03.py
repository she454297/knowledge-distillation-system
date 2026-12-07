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

U_.append(U('idea','principle','context','idea-french-art-nouveau-elitist-ch12','法国新艺术的精英取向',
'来源所述法国新艺术推动者旨在提升装饰艺术地位而非民主化，服务于中上层，中心在巴黎和南锡。本条只记来源所述。',[
 F('idea_statement','法国的新艺术推动者试图提升装饰艺术的地位而不是使其民主化',[('S0060','法国的新艺术推动者试图提升装饰艺术的地位而不是使其民主化')]),
 F('applications','设计重点服务于中产阶级上层和富有阶层而不是劳动阶级；中心为巴黎和南锡',[('S0060','其设计重点是服务于中产阶级上层和富有阶层而不是劳动阶级。'),('S0060','在法国有两个新艺术中心：巴黎和南希。')]),
 F('research_boundary','本条只记来源所述法国与比利时的对比，不写成全部法国设计史',[('S0060','在比利时，与社会主义政治相联系的设计师 和建筑师领导了应用艺术改革。')],'inferred','来源只作对照'),
],'来源以精英取向对比比利时的社会主义政治联系。'))

U_.append(U('person','merchant','subject','person-siegfried-bing-ch12','希格菲尔德·宾',
'德国艺术品商人，巴黎新艺术最强力推动者，日本艺术品进口商，1895年开设“新艺术”商店。本卡只记来源所述。',[
 F('name_original','Siegfried Bing',[('S0062','希格菲尔德·宾（Siegfried Bing, 1838—1905年）')]),
 F('birth_death','1838—1905年',[('S0062','希格菲尔德·宾（Siegfried Bing, 1838—1905年）')]),
 F('professional_roles','艺术品商人；日本艺术品进口商',[('S0062','德国艺术品商人希格菲尔德·宾'),('S0062','他成为一名成功的日本艺术品进口商')]),
 F('major_works','《风雅日本》；“新艺术”商店；美国应用艺术报告；宾工作室',[('S0062','1888年他发行了一本名为《风雅日本》（Le Japon Artistique）的杂志'),('S0064','他1895年所开的店铺，他称之为“新艺术”（L\'Art Nouveau）'),('S0063','他的题为《美国的艺术文化》（La Culture Artistique en Amerique）的报告在随后一年得以出版'),('S0067','1898年， 他建起了一个设计家具和装饰艺术的工作室')]),
 F('research_boundary','本卡只记其推动新艺术的活动，不记全部商业经营',[('S0062','他反对传统中法国对艺术进行等级分层的观点')],'inferred','来源另作立场说明'),
],'来源称其为巴黎新艺术最强有力的推动者。'))

U_.append(U('publication','journal','context','publication-le-japon-artistique-ch12','《风雅日本》',
'宾1888年发行的杂志，把日本艺术介绍给法国广大公众。本卡只记来源所述。',[
 F('title_original','《风雅日本》（Le Japon Artistique）',[('S0062','《风雅日本》（Le Japon Artistique）')]),
 F('publication_type','杂志',[('S0062','发行了一本名为《风雅日本》（Le Japon Artistique）的杂志')]),
 F('authors_editors','希格菲尔德·宾',[('S0062','他成为一名成功的日本艺术品进口商，1888年他发行了一本')]),
 F('year_range','1888年',[('S0062','1888年他发行了一本名为《风雅日本》（Le Japon Artistique）的杂志')]),
 F('editorial_stance','把日本艺术介绍给法国的广大公众',[('S0062','把日本艺术介绍给法国的广大公众。')]),
 F('research_boundary','本卡只记刊名、年份与宗旨，不记全部期号',[('S0062','通过在巴黎和国外的一系列展览，宾试图建立亚洲艺术与欧洲艺术之间的联系。')],'inferred','来源另记展览'),
],'来源以该刊说明日本艺术向法国的传播。'))

U_.append(U('publication','book','context','publication-culture-artistique-en-amerique-ch12','《美国的艺术文化》',
'宾1894年赴美研究应用艺术后出版的报告，称赞美国工业艺术创新并要求法国忘记对过去的迷恋。本卡只记来源所述。',[
 F('title_original','《美国的艺术文化》（La Culture Artistique en Amerique）',[('S0063','《美国的艺术文化》（La Culture Artistique en Amerique）')]),
 F('publication_type','报告',[('S0063','他的题为《美国的艺术文化》（La Culture Artistique en Amerique）的报告')]),
 F('authors_editors','希格菲尔德·宾',[('S0063','法国政府派遣宾去美国研究应用艺术')]),
 F('year_range','1894年受派遣，随后一年出版',[('S0063','1894年，法国政府派遣宾去美国研究应用艺术'),('S0063','他的题为《美国的艺术文化》（La Culture Artistique en Amerique）的报告在随后一年得以出版')]),
 F('editorial_stance','称赞美国人在工业艺术领域的创新，要求法国忘记对过去的迷恋',[('S0063','宾称赞了美国人在工业艺术领域中的创新，要求法国忘记对过去的迷恋。')]),
 F('research_boundary','本卡只记报告主旨与背景，不记全文',[('S0063','在美国，他发现了路易斯·康福特·蒂芙尼（Louis Comfort Tiffany）的工作室')],'inferred','来源另记蒂芙尼'),
],'来源以其为宾反对历史主义的理论依据。'))

U_.append(U('institution','firm','subject','institution-lart-nouveau-shop-ch12','“新艺术”商店',
'宾1895年在巴黎开设的店铺，出售绘画、雕塑、家具与装饰品，其名称使“新艺术”一词广泛传播。本卡只记来源所述。',[
 F('official_name','新艺术（L\'Art Nouveau）',[('S0064','他1895年所开的店铺，他称之为“新艺术”（L\'Art Nouveau）')]),
 F('founded','1895年',[('S0064','他1895年所开的店铺')]),
 F('locations','巴黎',[('S0004','德国艺术品商人希格弗里德·宾（Siegfried Bing）将它作为他在巴黎的一家门店的名字')]),
 F('production_lines','绘画、雕塑、家具和其他装饰品；欧洲与美国装饰艺术品',[('S0004','他在这里出售绘画、雕塑、家具和其他装饰品。'),('S0067','宾继续展示欧洲和美国的装饰艺术品。')]),
 F('research_boundary','本卡只记店铺开设与名称传播，不记全部库存',[('S0064','这个词汇与宾的商店的结合导致了对于这个词汇广泛的应用')],'inferred','来源只作命名影响'),
],'来源以其为“新艺术”一词获得广泛传播的契机。'))

U_.append(U('event','exhibition','context','event-bing-1896-three-rooms-ch12','宾委任凡·德·维尔德设计三间房',
'1896年宾邀请凡·德·维尔德为“新艺术”商店设计吸烟室、餐厅和研究室。本条只记来源所述。',[
 F('event_type','委托',[('S0065','宾邀请凡·德·维尔德为他的商店设计三个房间')]),
 F('date_range','1896年',[('S0065','1896年，宾和梅耶-格拉非在比利时于克勒的“居住的房子”的家中拜访了亨利·凡·德·维尔德')]),
 F('location','巴黎',[('S0065','宾邀请凡·德·维尔德为他的商店设计三个房间')],'inferred','来源以宾在巴黎的商店为语境'),
 F('participants','希格菲尔德·宾；朱尔斯·麦耶-格拉非；亨利·凡·德·维尔德',[('S0065','朱尔斯·麦耶-格拉非（Julius Meier-Graefe, 1867—1935年）'),('S0065','宾邀请凡·德·维尔德为他的商店设计三个房间')]),
 F('process','吸烟室、餐厅和研究室',[('S0065','吸烟室、餐厅和研究室。')]),
 F('research_boundary','本条只记这次委托，不记商店全部陈列',[('S0066','凡·德·维尔德的室内被大量来自于欧洲和美国设计师的装饰物所包围')],'inferred','来源另记陈列'),
],'来源以该委托说明比利时设计进入巴黎商业空间。'))

U_.append(U('institution','firm','context','institution-bing-workshop-ch12','宾工作室',
'宾1898年建立的设计家具和装饰艺术工作室，由卡拉那、德·弗赫和盖拉德任首席设计师。本卡只记来源所述。',[
 F('official_name','宾工作室',[('S0067','他建起了一个设计家具和装饰艺术的工作室')],'inferred','来源用描述性名称'),
 F('founded','1898年',[('S0067','1898年， 他建起了一个设计家具和装饰艺术的工作室')]),
 F('production_lines','地毯、纺织品、挂毯和陶瓷；家具；首饰；玻璃器；彩绘玻璃',[('S0067','门类包括地毯、纺织品、挂毯和陶瓷。'),('S0068','卡拉那和德·弗赫除家具之外还设计首饰、玻璃器、纺织品、陶瓷和彩绘玻璃')]),
 F('key_persons','爱多尔德·卡拉那；乔治·德·弗赫；欧仁·盖拉德',[('S0068','宾工作室中的三位首席设计师是曾在纽约为蒂芙尼工作的爱多尔德·卡拉那')]),
 F('research_boundary','本卡只记工作室门类与设计师，不记全部产品',[('S0068','由宾所推动并被他的设计师所遵循的设计语言由只有细微历史主义痕迹的简单形式所组成。')],'inferred','来源另作风格说明'),
],'来源称其设计语言由只有细微历史主义痕迹的简单形式组成。'))

U_.append(U('person','designer','context','person-eugene-gaillard-ch12','欧仁·盖拉德',
'宾工作室首席设计师之一，法国家具制造商，只关注家具并突出功能与材料的严格关系。本卡只记来源所述。',[
 F('name_original','Eugène Gaillard',[('S0068','欧仁·盖拉德（Eugène Gaillard, 1862—1933年）')]),
 F('birth_death','1862—1933年',[('S0068','欧仁·盖拉德（Eugène Gaillard, 1862—1933年）')]),
 F('professional_roles','家具制造商',[('S0068','他是法国的一名家具制造商')]),
 F('major_works','宾1900年巴黎国际博览会新艺术之家展厅家具',[('S0069','这些家具是为了在宾1900年巴黎国际博览会上的新艺术之家展厅中展示的')],'inferred','来源以宾工作室设计师整体叙述'),
 F('research_boundary','本卡只记其家具取向，不记全部作品',[('S0068','盖拉德只关注于家具，突出功能和材料之间的严格关系，这表现了他对历史主义风格的厌恶。')],'inferred','来源只作取向说明'),
],'来源以功能与材料的严格关系概括其厌恶历史主义的立场。'))

U_.append(U('institution','firm','context','institution-maison-moderne-ch12','现代之家（La Maison Moderne）',
'麦耶-格拉非循宾和慕尼黑联合工作室先例成立的家具工作室，外观由凡·德·维尔德设计。本卡只记来源所述。',[
 F('official_name','现代之家（La Maison Moderne）',[('S0073','“现代之家”（La Maison Moderne）')]),
 F('founders','朱尔斯·麦耶-格拉非',[('S0073','麦耶-格拉非也成立了一个家具工作室作为他零售店的一部分')]),
 F('production_lines','家具',[('S0073','麦耶-格拉非也成立了一个家具工作室')]),
 F('key_persons','亨利·凡·德·维尔德',[('S0073','其外观是由亨利·凡·德·维尔德用他的抽象线形风格所设计的。')]),
 F('research_boundary','本卡只记工作室性质与外观，不记全部产品',[('S0073','循着宾和慕尼黑联合工作室（United Workshops）的先例')],'inferred','来源只作先例说明'),
],'来源以其说明宾与慕尼黑工作室模式在巴黎的扩散。'))

U_.append(U('person','designer','subject','person-guimard-ch12','赫克托·吉玛德',
'法国建筑师，1895年旅比时结识霍塔，以“抽象自然主义”和地铁入口将鞭形线推广至巴黎公共空间。本卡只记来源所述。',[
 F('name_original','Hector Guimard',[('S0073','赫克托·吉玛德（Hector Guimard, 1867—1942年）')]),
 F('birth_death','1867—1942年',[('S0073','赫克托·吉玛德（Hector Guimard, 1867—1942年）')]),
 F('professional_roles','建筑师',[('S0073','正是建筑师赫克托·吉玛德')]),
 F('major_works','贝郎榭公寓；巴黎地铁入口；大都会标志字体',[('S0075','贝郎榭公寓，是吉玛德于1895年至1898年间在巴黎设计的豪华公寓'),('S0076','使鞭形线在巴黎人中流行起来的是吉玛德为巴黎地铁公司（Paris Métro）设计的地铁入口'),('S0076','吉玛德为大都会（Métropolitan）标志所设计的黄色背景上的绿色曲线形字体')]),
 F('research_boundary','本卡只记其新艺术代表作品，不记全部建筑',[('S0074','他偏好于采用一种表达着生命的充沛活力而不是模仿自然形式的“抽象自然主义”。')],'inferred','来源另作风格说明'),
],'来源称其对鞭形线的运用最大程度体现法国家具及应用艺术的新艺术风格。'))

U_.append(U('building','residence','context','building-castel-beranger-ch12','贝郎榭公寓',
'吉玛德1895至1898年在巴黎设计的豪华公寓，涵盖建筑之外全部家具与装饰元素。本卡只记来源所述。',[
 F('original_name','贝郎榭公寓',[('S0075','贝郎榭公寓，是吉玛德于1895年至1898年间在巴黎设计的豪华公寓')]),
 F('building_type','公寓',[('S0075','在巴黎设计的豪华公寓')]),
 F('location','巴黎',[('S0075','在巴黎设计的豪华公寓')]),
 F('designers','赫克托·吉玛德',[('S0075','是吉玛德于1895年至1898年间在巴黎设计的豪华公寓')]),
 F('design_period','1895至1898年',[('S0075','吉玛德于1895年至1898年间在巴黎设计')]),
 F('spatial_program','门和由弯曲铁铜线条组成的阳台；铸铁喷泉；边椅、梨木扶手椅及更大型家具',[('S0075','吉玛德所增加的门和由弯曲的铁和铜线条所组成的阳台'),('S0075','他 为建筑庭院所创造的铸铁喷泉设计上'),('S0075','吉玛德为贝郎榭公寓和其他建筑设计的家具包括从低调的边椅和梨木扶手椅到更大型家具的各种样式。')]),
 F('research_boundary','本卡只记公寓的整体设计与要素，不记后续产权史',[('S0075','是他想要创造除建筑之外所有家具和一个项目中所有装饰元素的一个范例。')],'inferred','来源只作设计定位'),
],'来源以该公寓说明吉玛德追求项目内所有装饰元素的整体设计。'))

U_.append(U('idea','principle','subject','idea-guimard-abstract-naturalism-ch12','吉玛德的抽象自然主义',
'来源所述吉玛德以表达生命充沛活力而非模仿自然形式为设计源头，受霍塔与勒·杜克影响。本条只记来源所述。',[
 F('idea_statement','自然成为吉玛德的一种主要设计源头，但他偏好于采用一种表达着生命的充沛活力而不是模仿自然形式的“抽象自然主义”',[('S0074','自然成为吉玛德的一种主要设计源头，但他偏好于采用一种表达着生命的充沛活力而不是模仿自然形式的“抽象自然主义”。')]),
 F('proponents','赫克托·吉玛德',[('S0074','自然成为吉玛德的一种主要设计源头')]),
 F('applications','1895年旅比结识霍塔；作为建筑学生受维欧勒·勒·杜克影响，寻求凭借过去但具现代意味的新风格',[('S0074','1895年在去比利时的旅途中，他结识了维克多·霍塔'),('S0074','作为一名建筑学生，像霍塔一样，吉玛德受到了维欧勒·勒·杜克（Viollet-le-Duc）的影响。'),('S0074','这导致了他对一种凭借过去但仍然具有现代意味新风格的寻求。')]),
 F('research_boundary','本条只记来源所述设计取向，不写成完整建筑理论',[('S0075','吉玛德对于作为一种设计构成部分的“生命活力”的更为肆意的使用')],'inferred','来源另记实例'),
],'来源以其区别于直接模仿自然形式的装饰。'))

U_.append(U('building','exhibition_hall' if False else 'shop','subject','building-paris-metro-entrances-ch12','巴黎地铁入口',
'吉玛德为巴黎地铁公司设计、1900至1913年间安装的模块化预制入口，由铸铁、瓷和玻璃构成。本卡只记来源所述。',[
 F('original_name','巴黎地铁入口',[('S0076','吉玛德为巴黎地铁公司（Paris Métro）设计的地铁入口')]),
 F('building_type','地铁入口',[('S0076','这些入口得以安装')]),
 F('location','巴黎',[('S0076','安装在这座城市的不同地点。')]),
 F('designers','赫克托·吉玛德',[('S0076','吉玛德为巴黎地铁公司（Paris Métro）设计的地铁入口')]),
 F('materials','铸铁；瓷；玻璃',[('S0076','他发展出一套用铸铁、瓷和玻璃制成的模块化预制构件系列')]),
 F('structure_system','模块化预制构件组合成超过140个不同出口',[('S0076','该系列被组合成超过140个不同的出口，安装在这座城市的不同地点。')]),
 F('research_boundary','本卡只记入口的材料与形制，不记全部站点',[('S0076','一些入口用铁和玻璃顶板覆盖，而其他的则只是看起来有着植物一样韧性的巨大铁制拱形茎')],'inferred','来源另记形制变化'),
],'来源称其使鞭形线在巴黎人中流行并成为公共空间设计的早期范例。'))

U_.append(U('work','typeface','subject','work-metropolitaines-type-ch12','大都会体（Metropolitaines）',
'贝尔蒂尔和杜雷公司1905年发布的大写字体，以吉玛德地铁标志字体为基础。本卡只记来源所述。',[
 F('object_type','字体',[('S0086','于1905年发布一种大写字体，被称作大都会体（Metropolitaines）')]),
 F('title_original','Metropolitaines',[('S0086','被称作大都会体（Metropolitaines）')]),
 F('designers','贝尔蒂尔和杜雷公司',[('S0086','巴黎字体铸造厂贝尔蒂尔和杜雷公司（Berthier and Durey）')]),
 F('design_rationale','以吉玛德为大都会标志设计的黄色背景上的绿色曲线形字体为基础',[('S0076','吉玛德为大都会（Métropolitan）标志所设计的黄色背景上的绿色曲线形字体'),('S0086','吉玛德的字体启迪了巴黎字体铸造厂贝尔蒂尔和杜雷公司')]),
 F('materials','来源未给材料',[],'not_found',scope='来源本段未记材料'),
 F('instance_boundary','本卡指该字体，不推及吉玛德其他字体设计',[('S0086','被称作大都会体（Metropolitaines）')],'inferred','来源以单一字体为对象'),
 F('research_boundary','本卡只记字体发布与来源，不记全部字模',[('S0076','他对地铁站的设计形成了一整套建筑元素，但他没有将与这套元素相同的思路带入字体设计')],'inferred','来源另记区别'),
],'来源以其说明吉玛德字体对商业铸字的影响。'))

U_.append(U('idea','principle','context','idea-metro-public-art-ch12','地铁入口与公共空间艺术化',
'来源所述吉玛德地铁入口是艺术原则应用于城市手工物品设计的早期范例，并由收藏家艺术转为公共事业。本条只记来源所述。',[
 F('idea_statement','吉玛德的地铁入口是艺术原则应用于城市手工物品设计的早期范例',[('S0087','吉玛德的地铁入口是艺术原则应用于城市手工物品设计的早期范例。')]),
 F('proponents','赫克托·吉玛德',[('S0087','吉玛德的设计')]),
 F('applications','装饰艺术此前被归于家庭室内设计，吉玛德设计却几乎遍及欧洲所有公共空间',[('S0087','虽然装饰艺术在此之前已经被富有的赞助人归到了家庭室内设计之中，但吉玛德的设计却几乎遍及了欧洲的所有公共空间。')]),
 F('influence','从为有限收藏家受众创造的艺术形式变为适用于分布广泛公共事业的稀有实例',[('S0087','它们还是成为为有限的收藏家受众而创造的艺术形式，但后来却被改变以适用于分布广泛的公共事业的稀有实例。')]),
 F('research_boundary','本条只记来源所述公共性判断，不写成完整公共艺术史',[('S0087','尽管很多人不喜欢他的奇怪形式')],'inferred','来源只作接受说明'),
],'来源以其标志装饰艺术从私人室内走向公共空间。'))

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

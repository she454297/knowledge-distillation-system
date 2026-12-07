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

U_.append(U('person','designer','actor','person-torvald-bindesboll-ch12','托瓦尔·宾德斯波尔',
'创作有着强烈颜色的粗犷旋曲陶器样式、挑战餐具典雅传统的丹麦设计师。本卡只记来源所述。',[
 F('name_original','Torvald Bindesbøll',[('S0261','托瓦尔·宾德斯波尔（Torvald Bindesbøll, 1846—1908年）')]),
 F('birth_death','1846—1908年',[('S0261','托瓦尔·宾德斯波尔（Torvald Bindesbøll, 1846—1908年）')]),
 F('professional_roles','陶器设计师',[('S0261','创作出有着强烈颜色的粗犷旋曲陶器样式')]),
 F('major_works','粗犷旋曲陶器样式；先后在乌特斯莱乌沃曼陶器厂与渥尔比科本哈文·莱沃瑞法布里克工作',[('S0261','创作出有着强烈颜色的粗犷旋曲陶器样式，挑战了餐具的典雅传统'),('S0261','他开始是在乌特斯莱乌（Utterslev）的沃曼陶器厂，后来是在渥尔比（Valby）的科本哈文·莱沃瑞法布里克（København Lervarefabrik）工作')]),
 F('research_boundary','本卡只记来源所述陶器样式与工作厂，不记全部作品',[('S0261','民间文化同样是斯堪的纳维亚民族浪漫主义的基础')],'inferred','来源只作背景'),
],'来源以其为丹麦粗犷陶器的代表。'))

U_.append(U('person','designer','actor','person-georg-jensen-ch12','乔治·杰森',
'以新艺术风格制作首饰、后开办工作室生产银器和餐具的丹麦银匠。本卡只记来源所述。',[
 F('name_original','Georg Jensen',[('S0261','乔治·杰森（Georg Jensen, 1866—1935年）')]),
 F('birth_death','1866—1935年',[('S0261','乔治·杰森（Georg Jensen, 1866—1935年）')]),
 F('professional_roles','丹麦银匠',[('S0261','丹麦银匠乔治·杰森（Georg Jensen, 1866—1935年）')]),
 F('major_works','在哥本哈根1904年开办自己的工作室生产银器和餐具',[('S0261','在哥本哈根1904年开办自己的工作室生产银器和餐具之前，开始用新艺术风格制作首饰')]),
 F('research_boundary','本卡只记来源所述银器活动，不记全部产品目录',[('S0261','杰森的银器广泛运用了雕刻细节做丰富的装饰，其装饰直接根据自然而创造')],'inferred','来源另记装饰特征'),
],'来源以其为斯堪的纳维亚银器新艺术的代表。'))

U_.append(U('building','exhibition_hall','context','building-finnish-pavilion-1900-ch12','1900年巴黎博览会芬兰馆',
'格塞利乌斯、林格伦和沙里宁的建筑公司为1900年法国国际博览会设计的芬兰馆中央大厅。本卡只记来源所述。',[
 F('building_type','博览会芬兰馆中央大厅',[('S0262','的建筑公司为1900年的法国国际博览会所设计的芬兰馆中央大厅中')]),
 F('location','巴黎',[('S0262','“民族浪漫主义”风格在巴黎首次展现于国际观众面前')]),
 F('design_period','1900年',[('S0262','为1900年的法国国际博览会所设计的芬兰馆中央大厅')]),
 F('designers','赫曼·格——塞利乌斯、阿勒玛斯·林格伦、埃利尔·沙里宁的建筑公司',[('S0262','赫曼·格——塞利乌斯（Herman Gesellius, 1874—1916年）、阿勒玛斯·林格伦（Armas Lindgren, 1874—1929年）和埃利尔·沙里宁（Eliel Saarinen, 1873—1950年）的建筑公司')]),
 F('research_boundary','本卡只记来源所述展馆身份与设计者，不记全部室内陈设',[('S0262','在这儿，人们可以看到传统教堂的拱形穹顶上有由艺术家阿克塞利·卡伦-卡勒拉（Akseli Gallen-Kallela, 1865—1931年）所画的受芬兰历史和文化所启发的爱国主义壁画')],'inferred','来源另记壁画'),
],'来源以其为芬兰民族浪漫主义的国际首次展现。'))

U_.append(U('institution','workshop','context','institution-iris-studio-ch12','鸢尾花工作室',
'由斯派尔在芬兰波尔沃成立、运转于1897至1902年、生产简单装饰陶器与家具金属制品的工作室。本卡只记来源所述。',[
 F('official_name','鸢尾花工作室',[('S0262','展馆里的鸢尾花屋（Iris Room）是由鸢尾花工作室搭建的')]),
 F('founded','运转于1897至1902年',[('S0262','运转于1897至1902年的这家工作室')]),
 F('founders','肯特·路易斯·斯派尔',[('S0262','该工作室由瑞典人肯特·路易斯·斯派尔（Count Louis Sparre, 1863—1964年）在芬兰东部小城波尔沃（Porvoo）成立')]),
 F('production_lines','仅生产由威利·芬奇设计的简单装饰的陶器以及家具和金属制品',[('S0262','仅生产由盎格鲁裔比利时设计师威利·芬奇（Willy Finch, 1854—1930年）设计的简单装饰的陶器以及家具和金属制品')]),
 F('research_boundary','本卡只记来源所述创建与产品，不记全部设计委托',[('S0262','之前已经参观过利伯提百货公司和莫里斯红屋的斯派尔把清楚记得的英国装饰艺术运动作为他自己公司的范例')],'inferred','来源另记创办范例'),
],'来源以其为芬兰综合艺术的工艺机构。'))

U_.append(U('building','residence','context','building-hvitrask-ch12','维特拉斯科',
'格塞利乌斯、林格伦和沙里宁1902年在赫尔辛基城外为自己修建的住所和工作室群。本卡只记来源所述。',[
 F('building_type','住所和工作室',[('S0266','被称作“维特拉斯科”（Hvitrask）的复杂住所和工作室中')]),
 F('location','赫尔辛基城外',[('S0266','在他们1902年为自己在赫尔辛基城外修建的')]),
 F('design_period','1902年',[('S0266','在他们1902年为自己在赫尔辛基城外修建的被称作“维特拉斯科”（Hvitrask）的复杂住所和工作室中')]),
 F('designers','格塞利乌斯、林格伦和沙里宁',[('S0266','可以看到格塞利乌斯、林格伦和沙里宁受到了“艺术与手工艺运动”')]),
 F('research_boundary','本卡只记来源所述建筑群与设计取向，不记全部室内设计',[('S0266','他们也设计家具、地毯，以及有一种北欧风格的其他面貌的室内设计')],'inferred','来源另记室内设计'),
],'来源以其为艺术与手工艺工作社区理念的建筑实践。'))

U_.append(U('term','style_name','subject','term-stile-liberty-ch12','自由风格／花风格',
'意大利新艺术风格的几个名字之一，以经营新英国装饰风格的伦敦商店命名。本卡只记来源所述。',[
 F('term_original','Stile Liberty',[('S0268','“自由风格”（Stile Liberty）')]),
 F('term_zh','自由风格',[('S0268','意大利的新艺术风格有几个名字，尤其是“花风格”（Stile Floreale）和“自由风格”（Stile Liberty）')]),
 F('definition','意大利的新艺术风格的名称之一',[('S0268','意大利的新艺术风格有几个名字')]),
 F('scope_note','以经营19世纪晚期英格兰和国外的新英国装饰风格的伦敦商店而命名；另有“花风格”（Stile Floreale）一名',[('S0268','以经营19世纪晚期英格兰和国外的新英国装饰风格的伦敦商店而命名'),('S0268','尤其是“花风格”（Stile Floreale）')]),
 F('term_type','风格名',[('S0268','意大利的新艺术风格')],'inferred','来源以风格命名'),
 F('research_boundary','本卡只记名称与命名来源，不记意大利新艺术全部形态',[('S0268','在发展一种能够指引市场所需产品的设计的现代风格方面，意大利几乎没有什么进步')],'inferred','来源另记发展状况'),
],'来源以其区分意大利新艺术的命名。'))

U_.append(U('publication','journal','context','publication-arte-decorativa-moderna-ch12','《新装饰艺术》',
'恩瑞克·特瓦兹与一群批评家成立、在意大利有着如《工作室》或《青年》地位的杂志。本卡只记来源所述。',[
 F('title_original',"l'Arte Decorativa Moderna",[('S0268','《新装饰艺术》（l\'Arte Decorativa Moderna）')]),
 F('publication_type','杂志',[('S0268','他与一群志同道合的批评家成立了《新装饰艺术》（l\'Arte Decorativa Moderna）')]),
 F('year_range','来源未给刊行年',[],'not_found',scope='来源本段只记创办者、地位与相关展览'),
 F('authors_editors','恩瑞克·特瓦兹与一群志同道合的批评家',[('S0268','他与一群志同道合的批评家成立了《新装饰艺术》（l\'Arte Decorativa Moderna）')]),
 F('research_boundary','本卡只记刊名、创办与地位，不记各期目录',[('S0268','特瓦兹和他的同事们还于1902年在都灵组织了一次重要展览')],'inferred','来源另记展览'),
],'来源以其为意大利新艺术风格的推广平台。'))

U_.append(U('person','designer','actor','person-carlo-bugatti-ch12','卡罗·布加迪',
'以借鉴日本、伊斯兰、罗马与非洲来源的华丽家具著称的意大利设计师。本卡只记来源所述。',[
 F('name_original','Carlo Bugatti',[('S0269','卡罗·布加迪（Carlo Bugatti, 1855—1940年）')]),
 F('birth_death','1855—1940年',[('S0269','卡罗·布加迪（Carlo Bugatti, 1855—1940年）')]),
 F('professional_roles','家具设计师',[('S0269','他精心制作和装饰的华丽家具拥有借鉴了许多来源的原始品质')]),
 F('major_works','华丽家具；蜗牛屋室内设计；为伊斯坦布尔埃及赫迪夫妈妈的夏宫提供家具',[('S0269','他精心制作和装饰的华丽家具拥有借鉴了许多来源的原始品质'),('S0270','布加迪因为他的被称作蜗牛屋（Snail Room）的室内设计赢得了一块金牌'),('S0270','布加迪之前已经在伊斯坦布尔为埃及赫迪夫（Khedive）妈妈的夏宫提供家具')]),
 F('research_boundary','本卡只记来源所述家具与室内设计，不记全部作品',[('S0269','羊皮画、雕绘木材、磨光金属以及将布加迪的家具区别于其他家具的更为严格地遵循历史风格的悬挂流苏')],'inferred','来源另记材料'),
],'来源以其为意大利新艺术家具的个人化代表。'))

U_.append(U('work','exhibition_display','context','work-snail-room-ch12','蜗牛屋',
'布加迪在都灵博览会上赢得金牌的室内设计，结合弧形椅子、循环形状与悬挂流苏。本卡只记来源所述。',[
 F('object_type','室内设计',[('S0270','布加迪因为他的被称作蜗牛屋（Snail Room）的室内设计赢得了一块金牌')]),
 F('designers','卡罗·布加迪',[('S0270','布加迪因为他的被称作蜗牛屋（Snail Room）的室内设计赢得了一块金牌')]),
 F('client','都灵博览会',[('S0270','在都灵博览会上，布加迪因为他的被称作蜗牛屋（Snail Room）的室内设计赢得了一块金牌')]),
 F('instance_boundary','本卡只记都灵博览会上获奖的蜗牛屋室内设计',[('S0270','在都灵博览会上，布加迪因为他的被称作蜗牛屋（Snail Room）的室内设计赢得了一块金牌')],'inferred','来源只记该次展出'),
 F('research_boundary','本卡只记来源所述获奖与形式，不记全部布加迪家具',[('S0270','它结合了弧形椅子、循环形状和散发着苏丹后宫特色的悬挂流苏（图12.30）')],'inferred','来源另记形式'),
],'来源以其为意大利新艺术室内设计的获奖实例。'))

U_.append(U('person','designer','actor','person-adolfo-hohenstein-ch12','阿道夫·海恩斯坦',
'李珂尔蒂绘图工作室艺术指导，为歌剧与社会事件设计大量海报。本卡只记来源所述。',[
 F('name_original','Adolfo Hohenstein',[('S0275','阿道夫·海恩斯坦（Adolfo Hohenstein, 1854—1928年）')]),
 F('birth_death','1854—1928年',[('S0275','阿道夫·海恩斯坦（Adolfo Hohenstein, 1854—1928年）')]),
 F('professional_roles','李珂尔蒂绘图工作室艺术指导；海报设计师',[('S0275','该公司的艺术指导是阿道夫·海恩斯坦（Adolfo Hohenstein, 1854—1928年）'),('S0275','他自己就是一个优秀的海报设计师')]),
 F('major_works','《托斯卡》《福斯塔夫》《波西米亚人》《蝴蝶夫人》等歌剧海报；杂志封面、书籍插图、乐谱封面和明信片',[('S0275','为歌剧作品如《托斯卡》（Tosca）、《福斯塔夫》（Falstaf）、《波西米亚人》（La Bohème）、《蝴蝶夫人》（Madam Butterfly）'),('S0275','指导海报、杂志封面、书籍插图、乐谱封面和明信片的生产')]),
 F('research_boundary','本卡只记来源所述海报与印刷活动，不记全部舞台设计',[('S0275','霍恩斯坦起初是在拉斯卡拉歌剧院（La Scala）和其他剧院做服装和布景设计师')],'inferred','来源另记早期职业'),
],'来源以其为意大利商业平面艺术的代表。'))

U_.append(U('term','style_name','subject','term-modernisme-ch12','加泰罗尼亚现代主义（Modernisme）',
'西班牙新艺术运动在加泰罗尼亚的名称，与对经济与政治力量的主张相联系。本卡只记来源所述。',[
 F('term_original','Modernisme',[('S0278','这种风格被加泰罗尼亚人称作“现代主义”（Modernisme）')]),
 F('term_zh','现代主义',[('S0278','这种风格被加泰罗尼亚人称作“现代主义”（Modernisme）')]),
 F('definition','新艺术风格的西班牙运动在加泰罗尼亚地区的名称',[('S0278','新艺术风格的西班牙运动的所在地是加泰罗尼亚地区（region of Catalonia）')]),
 F('scope_note','西班牙政府在1867年禁用加泰罗尼亚语导致了被称作“文艺复兴”（La Renaixença）的复兴运动',[('S0278','正是西班牙政府在1867年禁用加泰罗尼亚语导致了一场被称作“文艺复兴”（La Renaixença）的复兴运动')]),
 F('term_type','风格名',[('S0278','对于一种现代风格的动力与对经济与政治力量的主张相联系')],'inferred','来源以风格叙述'),
 F('research_boundary','本卡只记名称与政治语言背景，不记全部加泰罗尼亚建筑',[('S0278','尽管“文艺复兴”的动力是为了向加泰罗尼亚的过去回望，但对这个省而言也有兴趣建设一个工业化的未来')],'inferred','来源另记取向'),
],'来源以其区分加泰罗尼亚新艺术的社会动力。'))

U_.append(U('person','designer','subject','person-antoni-gaudi-ch12','安东尼·高迪',
'以多产和兼收并蓄想象力著称、设计戈埃尔公园与圣家族大教堂的加泰罗尼亚建筑师。本卡只记来源所述。',[
 F('name_original','Antoni Gaudí i Cornet',[('S0279','安东尼·高迪·艾·科耐特（Antoni Gaudí i Cornet，1852—1926 年）')]),
 F('birth_death','1852—1926年',[('S0279','安东尼·高迪·艾·科耐特（Antoni Gaudí i Cornet，1852—1926 年）')]),
 F('professional_roles','建筑师',[('S0279','他是建筑师安东尼·高迪·艾·科耐特（Antoni Gaudí i Cornet，1852—1926 年）的主要支持者')]),
 F('major_works','戈埃尔公园；卡萨·文森、卡萨·卡尔文特、卡萨·巴特罗；圣家族大教堂',[('S0279','一个公共公园——戈埃尔公园（Parc Güell）'),('S0279','包括卡萨·文森（Casa Vicens, 1883—1885 年）、卡萨·卡尔文特（Casa Calvet（1898—1900 年）、卡萨·巴特罗（Casa Batlló, 1904—1906 年）'),('S0280','高迪的典范之作是至今仍未完工的圣家族大教堂（Catedral de la Sagrada Familia）')]),
 F('research_boundary','本卡只记来源所述建筑与住宅，不记全部家具设计',[('S0280','高迪与他们相区别的是他的多产和兼收并蓄的想象力')],'inferred','来源只作评价'),
],'来源以其为加泰罗尼亚现代主义的核心建筑师。'))

U_.append(U('person','designer','actor','person-ramon-casas-ch12','拉蒙·卡萨斯·艾·卡波',
'猴子茴香酒海报比赛获奖者、现代主义运动领导者与“四只猫”酒吧联合创办人。本卡只记来源所述。',[
 F('name_original','Ramon Casas i Carbo',[('S0285','拉蒙·卡萨斯·艾·卡波（Ramon Casas i Carbo, 1866—1932年）')]),
 F('birth_death','1866—1932年',[('S0285','拉蒙·卡萨斯·艾·卡波（Ramon Casas i Carbo, 1866—1932年）')]),
 F('professional_roles','海报艺术家；现代主义运动领导者之一',[('S0285','他继续为该公司做了一系列的海报'),('S0285','卡萨斯曾在巴黎学习，像德·瑞克一样，是现代主义运动的领导者之一')]),
 F('major_works','猴子茴香酒海报比赛获奖及为该公司的系列海报；联合创办“四只猫”酒吧；出资支持《刷子与钢笔》',[('S0285','组织了一次海报比赛，获奖者为艺术家拉蒙·卡萨斯·艾·卡波（Ramon Casas i Carbo, 1866—1932年），他继续为该公司做了一系列的海报'),('S0285','卡萨斯自己就是巴塞罗那酒吧“四只猫”（El Quatre Gats）的一名联合创办人'),('S0285','他还出资支持了艺术杂志《刷子与钢笔》（Pèl i Ploma）')]),
 F('research_boundary','本卡只记来源所述海报与出版活动，不记全部绘画作品',[('S0285','他的兄弟联合成立了重要出版公司拉厄温卡（L\'Avenç）')],'inferred','来源另记家族出版'),
],'来源以其为加泰罗尼亚现代主义平面艺术的代表。'))

U_.append(U('event','exhibition','context','event-barcelona-international-exhibition-1888-ch12','巴塞罗那国际博览会',
'1888年举办、展出范例现代主义建筑并促成工匠训练中心的博览会。本卡只记来源所述。',[
 F('event_type','国际博览会',[('S0278','1888年，该市举办了一次国际博览会')]),
 F('date_range','1888年',[('S0278','1888年，该市举办了一次国际博览会')]),
 F('process','现代主义建筑范例在这里展出',[('S0278','现代主义建筑范例在这里展出')]),
 F('outputs','展览的成果之一是提供给工匠和装饰艺术家的一个训练中心',[('S0278','展览的成果之一是提供给工匠和装饰艺术家的一个训练中心')]),
 F('research_boundary','本卡只记该次展览与直接成果，不记训练中心全部课程',[('S0278','但批评家认为该展览缺乏有关于现代工业产品的好例子')],'inferred','来源另记批评'),
],'来源以其为加泰罗尼亚现代主义建筑的公开节点。'))

U_.append(U('person','designer','actor','person-raimondo-daronco-ch12','雷蒙德·达让可',
'综合运用分离派与东方风格、为1902年都灵博览会设计展厅的意大利建筑师。本卡只记来源所述。',[
 F('name_original',"Raimondo D'Aronco",[('S0287',"雷蒙德·达让可（Raimondo D'Aronco, 1857—1932年）")]),
 F('birth_death','1857—1932年',[('S0287',"雷蒙德·达让可（Raimondo D'Aronco, 1857—1932年）")]),
 F('professional_roles','意大利建筑师',[('S0287','的意大利建筑师雷蒙德·达让可')]),
 F('major_works','为1902年都灵博览会设计展厅；伊尔迪兹住所扩建；皇家艺术与手工艺学院；皇家瓷器厂',[('S0287','将要综合运用“分离派”和“东方风格”为1902年都灵博览会设计展厅的意大利建筑师雷蒙德·达让可'),('S0287','如设计苏丹在伊尔迪兹（Yildiz）住所的扩建工程'),('S0287','被要求创建一所新的皇家艺术与手工艺学院（Imperial School of Arts and Crafts）'),('S0287','皇家瓷器厂（Imperial Porcelain Factory, 1894—1895）')]),
 F('research_boundary','本卡只记来源所述土耳其委托，不记全部建筑作品',[('S0287','达让可形成了一种融合西方和伊斯兰的混合形式')],'inferred','来源另记形式'),
],'来源以其为土耳其新艺术与东方风格融合的代表。'))

U_.append(U('person','designer','actor','person-gustave-stickley-ch12','古斯塔夫·斯迪克里',
'创造传教士风格家具、在《工匠》杂志发起新艺术辩论的美国人。本卡只记来源所述。',[
 F('name_original','Gustave Stickley',[('S0290','古斯塔夫·斯迪克里（Gustave Stickley）')]),
 F('professional_roles','家具设计师；《工匠》杂志主办',[('S0290','创造了传教士风格（Mission style）的家具'),('S0290','在他的杂志《工匠》（The Craftsman）1903年的一期中')]),
 F('major_works','传教士风格家具；1903年邀请宾就新艺术辩论作最后陈述',[('S0290','创造了传教士风格（Mission style）的家具'),('S0290','在他的杂志《工匠》（The Craftsman）1903年的一期中，斯迪克里邀请宾就之前几期已经发起的关于新艺术的辩论作最后陈述')]),
 F('research_boundary','本卡只记来源所述家具与杂志活动，不记全部产品目录',[('S0290','作为对英国艺术与手工艺运动的美国回应')],'inferred','来源只作定位'),
],'来源以其为美国对艺术与手工艺运动的回应。'))

U_.append(U('person','designer','subject','person-louis-comfort-tiffany-ch12','路易斯·康福特·蒂芙尼',
'从画家转为室内装饰师、1881年获发光玻璃专利并生产法夫赖尔玻璃的美国设计师。本卡只记来源所述。',[
 F('name_original','Louis Comfort Tiffany',[('S0290','路易斯·康福特·蒂芙尼（Louis Comfort Tiffany, 1843—1933年）')]),
 F('birth_death','1843—1933年',[('S0290','路易斯·康福特·蒂芙尼（Louis Comfort Tiffany, 1843—1933年）')]),
 F('professional_roles','装饰艺术企业家；室内装饰师；玻璃与灯具设计者',[('S0290','装饰艺术企业家路易斯·康福特·蒂芙尼（Louis Comfort Tiffany, 1843—1933年）'),('S0291','首先是通过他的公司（Louis C. Tiffany）和相关艺术家做一个室内装饰师')]),
 F('patents','1881年获得一项被称作是发光玻璃的专门技术专利',[('S0291','1881年，他获得了一项被称作是发光玻璃的专门技术专利')]),
 F('major_works','法夫赖尔玻璃；彩绘玻璃；灯和铜件、铁制品、搪瓷、陶瓷和珠宝',[('S0291','蒂芙尼开始生产他命名为“法夫赖尔玻璃”（favrile glass）的吹制玻璃产品'),('S0291','蒂芙尼的工作室生产灯和铜件、铁制品、搪瓷、陶瓷和珠宝')]),
 F('research_boundary','本卡只记来源所述玻璃与工作室产品，不记全部室内装饰委托',[('S0291','蒂芙尼试图为中产阶级家庭设计制作系列物品')],'inferred','来源另记产品定位'),
],'来源以其为美国新艺术玻璃的代表。'))

U_.append(U('person','designer','actor','person-clara-driscoll-ch12','克拉拉·德里斯科尔',
'1887年起为蒂芙尼工作、组织玻璃切割工作室并设计多款铅釉玻璃灯的美国设计师。本卡只记来源所述。',[
 F('name_original','Clara Driscoll',[('S0291','克拉拉·德里斯科尔（Clara Driscoll, 1861—1944年）')]),
 F('birth_death','1861—1944年',[('S0291','克拉拉·德里斯科尔（Clara Driscoll, 1861—1944年）')]),
 F('professional_roles','蒂芙尼工作室玻璃与灯具设计师',[('S0291','设计了很多蒂芙尼铅釉玻璃灯')]),
 F('employers','1887年起开始为蒂芙尼工作',[('S0291','1887年起开始为蒂芙尼工作')]),
 F('major_works','组织玻璃切割工作室，设计很多蒂芙尼铅釉玻璃灯；1900年因蜻蜓灯在巴黎国际博览会获奖',[('S0291','组织了一个玻璃切割工作室，设计了很多蒂芙尼铅釉玻璃灯'),('S0291','1900年，她因为蜻蜓灯而在巴黎国际博览会上获奖（图12.32）')]),
 F('research_boundary','本卡只记来源所述工作室与获奖，不记全部灯罩图案',[('S0291','到1904年，她成为美国收入最高的女工人之一')],'inferred','来源另记收入地位'),
],'来源以其为蒂芙尼工作室女性设计者的代表。'))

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
    p=f'sources/{DOC}/extract/batch-12.json'
    json.dump({'doc_id':DOC,'batch':'batch-12','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

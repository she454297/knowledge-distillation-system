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

U_.append(U('place','city','context','place-glasgow-ch12','格拉斯哥',
'苏格兰新艺术的中心城市，以煤、纺织品出口与生铁铸造、造船、机车建造、化工制造积累财富。本卡只记来源所述。',[
 F('modern_name','格拉斯哥',[('S0128','新艺术在苏格兰的出现是以格拉斯哥为中心')]),
 F('place_type','工业城市',[('S0128','这是一个自18世纪以来在经济影响方面已经稳定发展的喧闹工业城市')]),
 F('economic_context','商人出口煤、纺织品和其他产品；生铁铸造、造船、机车建造和化工制造在19世纪发展起来',[('S0128','该城市的商人通过出口煤、纺织品和其他产品到国外以获取财富'),('S0128','同时，生铁铸造、造船、机车建造和化工制造在19世纪发展起来')]),
 F('research_boundary','本卡只记与设计生产相关的产业与交通条件，不写成完整城市史',[('S0128','到1900年，格拉斯哥成为世界上最富有的城市之一')],'inferred','来源只作财富地位说明'),
],'来源以工业财富解释格拉斯哥成为新艺术中心。'))

U_.append(U('institution','school','context','institution-glasgow-school-of-art-ch12','格拉斯哥艺术学院',
'英国公立设计院校系统的一部分，后从该系统分离，成为获得国际声誉的新艺术中心。本卡只记来源所述。',[
 F('official_name','格拉斯哥艺术学院（Glasgow School of Art）',[('S0129','该城市的主要文化机构之一是格拉斯哥艺术学院（Glasgow School of Art）')]),
 F('founded','大约成立于1840年',[('S0129','这所学校大约成立于1840年')]),
 F('key_persons','弗朗西斯·纽伯瑞（1885年任校长）',[('S0129','在1885年任该校校长的弗朗西斯·纽伯瑞（Francis Newbery, 1853—1946年）的指导和主持下')]),
 F('research_boundary','本卡只记学校制度身份与声誉，不记全部课程与校友',[('S0129','作为一种新艺术中心的格拉斯哥艺术学院获得了国际声誉')],'inferred','来源只作声誉评价'),
],'来源以该校说明新艺术在苏格兰的制度化。'))

U_.append(U('person','educator','actor','person-francis-newbery-ch12','弗朗西斯·纽伯瑞',
'格拉斯哥艺术学院校长，坚定的社会主义者，坚信艺术和设计的社会角色。本卡只记来源所述。',[
 F('name_original','Francis Newbery',[('S0129','弗朗西斯·纽伯瑞（Francis Newbery, 1853—1946年）')]),
 F('birth_death','1853—1946年',[('S0129','弗朗西斯·纽伯瑞（Francis Newbery, 1853—1946年）')]),
 F('professional_roles','格拉斯哥艺术学院校长；坚定的社会主义者',[('S0129','在1885年任该校校长的弗朗西斯·纽伯瑞'),('S0131','作为一名坚定的社会主义者，纽伯瑞坚信艺术和设计的社会角色')]),
 F('major_works','在其主持下该校从英国系统中分离出来并获得国际声誉',[('S0129','该校从英国系统中分离出来，作为一种新艺术中心的格拉斯哥艺术学院获得了国际声誉。')]),
 F('research_boundary','本卡只记其办学主张与职务，不记全部教育著述',[('S0131','对此他认为应该培养大众的品位而不只是迎合流行需求')],'inferred','来源只作主张说明'),
],'来源以其办学主张解释格拉斯哥女性设计师群体。'))

U_.append(U('term','style_name','subject','term-glasgow-style-ch12','格拉斯哥风格',
'以格拉斯哥为中心的新艺术，被称作“苏格兰-大陆”新艺术，或更通俗地由《工作室》编辑格里森·怀特称作“格拉斯哥风格”。本卡只记来源所述。',[
 F('term_original','格拉斯哥风格',[('S0130','被称作“格拉斯哥风格”。')]),
 F('term_zh','格拉斯哥风格',[('S0130','被称作“格拉斯哥风格”。')]),
 F('definition','以格拉斯哥艺术学院为中心、被称作“苏格兰-大陆”新艺术的一种新艺术',[('S0129','这种新艺术被称作“苏格兰-大陆”新艺术或者更通俗地'),('S0130','被称作“格拉斯哥风格”。')]),
 F('scope_note','名称由《工作室》杂志编辑格里森·怀特作为绰号给出',[('S0129','就像《工作室》杂志的编辑格里森·怀特（Gleeson')]),
 F('term_type','风格名',[('S0130','被称作“格拉斯哥风格”。')],'inferred','来源以风格命名'),
 F('research_boundary','本卡只记名称与命名来源，不记该风格全部形式特征',[('S0143','使格拉斯哥风格如此有特色的原因是对已经被传统地分别看作是男性化和女性化元素的统一')],'inferred','来源另段记特征'),
],'来源以命名史区分苏格兰新艺术与大陆新艺术。'))

U_.append(U('institution','association','context','institution-glasgow-four-ch12','格拉斯哥四人',
'格拉斯哥艺术学院在海外最知名的小组，由两对夫妇组成，格里森·怀特在《工作室》中为之起绰号。本卡只记来源所述。',[
 F('official_name','格拉斯哥四人（Glasgow Four）',[('S0132','给他们起了个“格拉斯哥四人”（Glasgow Four）的绰号。')]),
 F('founders','玛格丽特·麦克唐纳、弗朗西斯·麦克唐纳、查尔斯·雷尼·麦金托什、赫伯特·麦克奈尔',[('S0132','包括玛格丽特 （Margaret, 1865—1933年）和弗朗西斯·麦克唐纳（Frances Macdonald, 1873—1921年），她们嫁给了同窗查尔斯·雷尼·麦金托什（Charles Rennie Mackintosh, 1868—1928年）和赫伯特·麦克奈尔（Herbert MacNair, 1870—1945年）')]),
 F('distribution','作品在欧洲大陆的展览上展出',[('S0132','“四人”的作品在欧洲大陆上的1895年列日（Liège）的“应用艺术展”（L\'Oeuvre Artistique）')]),
 F('research_boundary','本卡只记小组身份与绰号，不记成员各自作品目录',[('S0132','格里森·怀特（Gleeson White）在《工作室》中写过几篇赞许他们的文章')],'inferred','来源只作传播说明'),
],'来源以其说明格拉斯哥新艺术的国际传播。'))

U_.append(U('person','designer','subject','person-charles-rennie-mackintosh-ch12','查尔斯·雷尼·麦金托什',
'以建筑师身份定义自己，设计格拉斯哥艺术学院大楼、希尔住宅与茶馆家具。本卡只记来源所述。',[
 F('name_original','Charles Rennie Mackintosh',[('S0132','查尔斯·雷尼·麦金托什（Charles Rennie Mackintosh, 1868—1928年）')]),
 F('birth_death','1868—1928年',[('S0132','查尔斯·雷尼·麦金托什（Charles Rennie Mackintosh, 1868—1928年）')]),
 F('professional_roles','建筑师；家具与室内设计师',[('S0134','麦金托什开始把自己定义为一名建筑师'),('S0139','麦金托什与玛格丽特一起，为室内设计了家具')]),
 F('major_works','格拉斯哥艺术学院大楼；希尔住宅；柳茶茶馆家具；艺术爱好者之家竞赛方案',[('S0134','在成功获得新格拉斯哥艺术学院大楼的设计项目后'),('S0139','麦金托什为出版商瓦尔特·布兰奇（Walter Blackie）设计的“希尔住宅”（Hill House）'),('S0144','她委托麦金托什设计了四个公共茶馆'),('S0138','在1901年的竞赛项目“艺术爱好者之家”（Haus eines Kunstfreundes）中')]),
 F('research_boundary','本卡只记来源所述建筑与家具活动，不记晚年绘画',[('S0144','尽管他和玛格丽特继续从事绘画，并为纺织品做过一些设计')],'inferred','来源另记离开格拉斯哥后的活动'),
],'来源以其为格拉斯哥风格最主要的建筑与家具代表。'))

U_.append(U('person','designer','actor','person-margaret-macdonald-ch12','玛格丽特·麦克唐纳',
'格拉斯哥四人之一，与麦金托什合作室内，作品显示更神秘和折中的情感。本卡只记来源所述。',[
 F('name_original','Margaret Macdonald',[('S0131','玛格丽特·麦克唐纳（Margaret Macdonald）')]),
 F('birth_death','1865—1933年',[('S0132','玛格丽特 （Margaret, 1865—1933年）')]),
 F('professional_roles','海报、绣花板、铅条镶嵌窗玻璃和浮雕金属工艺制品设计者',[('S0131','在那里，她们设计生产海报、绣花板、铅条镶嵌窗玻璃和浮雕金属工艺制品。')]),
 F('major_works','与麦金托什合作希尔住宅室内；柳茶茶馆石膏板',[('S0139','麦金托什与玛格丽特一起，为室内设计了家具'),('S0144','包括玛格丽特·麦克唐纳受英国艺术家但丁·迦百利·罗 塞蒂的十四行诗所启发的石膏板')]),
 F('research_boundary','本卡只记来源所述合作与作品，不记全部个人创作',[('S0138','在她的作品中显示出了一种更为神秘和折中的情感')],'inferred','来源只作风格描述'),
],'来源以其说明格拉斯哥风格中的另一种情感取向。'))

U_.append(U('person','designer','actor','person-frances-macdonald-ch12','弗朗西斯·麦克唐纳',
'格拉斯哥四人之一，与姊妹玛格丽特在格拉斯哥拥有自己的工作室。本卡只记来源所述。',[
 F('name_original','Frances Macdonald',[('S0132','弗朗西斯·麦克唐纳（Frances Macdonald, 1873—1921年）')]),
 F('birth_death','1873—1921年',[('S0132','弗朗西斯·麦克唐纳（Frances Macdonald, 1873—1921年）')]),
 F('professional_roles','与玛格丽特共同拥有工作室，设计生产海报、绣花板、铅条镶嵌窗玻璃和浮雕金属工艺制品',[('S0131','玛格丽特·麦克唐纳（Margaret Macdonald）和她的姊妹弗朗西斯（Frances）于1896年至1899年间在格拉斯哥拥有自己的工作室'),('S0131','在那里，她们设计生产海报、绣花板、铅条镶嵌窗玻璃和浮雕金属工艺制品。')]),
 F('major_works','1896年格拉斯哥美术学院展览海报',[('S0143','格拉斯哥美术学院1896年展览所设计的海报中也很明显')]),
 F('research_boundary','本卡只记来源所述工作室与展览海报，不记全部作品',[('S0132','她们嫁给了同窗查尔斯·雷尼·麦金托什（Charles Rennie Mackintosh, 1868—1928年）和赫伯特·麦克奈尔（Herbert MacNair, 1870—1945年）')],'inferred','来源只作成员关系说明'),
],'来源以其为格拉斯哥四人中女性设计活动的代表。'))

U_.append(U('building','school_building','context','building-glasgow-school-of-art-building-ch12','格拉斯哥艺术学院大楼',
'麦金托什获得设计项目的新校舍，正面为不对称石块群与成排高大工作室窗户。本卡只记来源所述。',[
 F('building_type','艺术学院校舍',[('S0134','在成功获得新格拉斯哥艺术学院大楼的设计项目后')]),
 F('location','格拉斯哥',[('S0128','新艺术在苏格兰的出现是以格拉斯哥为中心')]),
 F('design_period','1896年获得项目，阳台设计持续到1909年',[('S0134','1896 年，在成功获得新格拉斯哥艺术学院大楼的设计项目后'),('S0134','他负责这个项目的阳台设计一直到 1909 年')]),
 F('designers','查尔斯·雷尼·麦金托什',[('S0134','麦金托什开始把自己定义为一名建筑师')]),
 F('research_boundary','本卡只记来源所述的立面与装饰处理，不记完整建筑施工史',[('S0134','建筑正面不对称的石块群，成排的高大工作室窗户')],'inferred','来源只作形式描述'),
],'来源以其说明麦金托什与大陆新艺术不同的节制装饰。'))

U_.append(U('idea','principle','context','idea-mackintosh-ornament-ch12','麦金托什的装饰从属结构主张',
'来源所述麦金托什把装饰严格从属于建筑乃至家具结构的设计主张。本条只记来源所述。',[
 F('idea_statement','对于麦金托什而言，装饰是有节制的，严格从属于建筑甚至是一件家具的结构',[('S0134','对于麦金托什而言，装饰是有节制的，严格从属于建筑甚至是一件家具的结构。')]),
 F('proponents','麦金托什与纽伯瑞',[('S0134','在他为格拉斯哥艺术学院所做的设计中，麦金托什和纽伯瑞')]),
 F('applications','尝试使有限数量的装饰主题在金属工艺制品、家具，甚至是图书馆照明设施中实现一致',[('S0134','尝试使有限数量的装饰主题在金属工艺制品、家具，甚至是图书馆照明设施中实现一致。')]),
 F('research_boundary','本条只记装饰与结构关系的主张，不与格拉斯哥风格的性别融合主张混同',[('S0134','引入了一种与大陆上的新艺术有着极大不同的情感')],'inferred','来源另段记风格特征'),
],'来源以其区分格拉斯哥与大陆新艺术的装饰观。'))

U_.append(U('building','residence','context','building-hill-house-ch12','希尔住宅',
'麦金托什为出版商瓦尔特·布兰奇设计的住宅，与玛格丽特共同设计室内家具。本卡只记来源所述。',[
 F('building_type','住宅',[('S0139','麦金托什为出版商瓦尔特·布兰奇（Walter Blackie）设计的“希尔住宅”（Hill House）')]),
 F('location','来源未给地点',[],'not_found',scope='来源本段只记外观、类型与室内，不记所在地'),
 F('designers','麦金托什；玛格丽特·麦克唐纳',[('S0139','麦金托什与玛格丽特一起，为室内设计了家具')]),
 F('clients','出版商瓦尔特·布兰奇',[('S0139','麦金托什为出版商瓦尔特·布兰奇（Walter Blackie）设计的“希尔住宅”（Hill House）')]),
 F('research_boundary','本卡只记来源所述外观类型与室内家具，不记完整建造过程',[('S0139','尽管作为一种类型，它与苏格兰贵族密集的传统城堡的惯例有着强烈联系')],'inferred','来源只作类型比较'),
],'来源以其说明艺术爱好者之家方案元素的转化。'))

U_.append(U('work','furniture','context','work-hill-house-ladder-back-chair-ch12','希尔住宅网格梯背椅',
'麦金托什为希尔住宅卧室设计的梯背椅。本卡只记来源所述。',[
 F('object_type','梯背椅',[('S0139','包括卧室的网格梯背椅（图12.15）')]),
 F('designers','查尔斯·雷尼·麦金托什',[('S0141','图 12.15：查尔斯·雷尼·麦金托什，梯背椅，希尔住宅，1904 年。')]),
 F('instance_boundary','本卡只记希尔住宅卧室的网格梯背椅这一实例',[('S0139','包括卧室的网格梯背椅（图12.15）')],'inferred','来源只记该处实例'),
 F('research_boundary','本卡只记器物身份与归属，不记全部茶馆家具',[('S0139','以及装饰性墙壁嵌板、窗帘，甚至包括一个大厅钟')],'inferred','来源另列其他室内元素'),
],'来源以其为希尔住宅室内家具的具体实例。'))

U_.append(U('event','competition','context','event-art-lover-house-competition-ch12','“艺术爱好者之家”竞赛',
'由《室内设计杂志》出版商亚历山大·科赫发起的设计竞赛，麦金托什的方案结合两种情感。本卡只记来源所述。',[
 F('event_type','竞赛项目',[('S0138','在1901年的竞赛项目“艺术爱好者之家”（Haus eines Kunstfreundes）中')]),
 F('date_range','1901年',[('S0138','在1901年的竞赛项目“艺术爱好者之家”（Haus eines Kunstfreundes）中')]),
 F('organizers','出版商亚历山大·科赫发起',[('S0138','该项目由达姆施塔特（Darmstadt）的德国装饰艺术杂志《室内设计杂志》（Zeitschrift für Innendekoration）的出版商亚历山大·科赫（Alexander Koch, 186C—1939年）发起。')]),
 F('process','麦金托什对于两种情感的结合在竞赛项目中很明显；音乐室的建议平衡直线型垂直元素的强烈理性与拉长的曲线形象',[('S0138','麦金托什对于这两种情感的结合很明显'),('S0138','对于音乐室的建议平衡了直线型垂直元素的强烈理性')]),
 F('research_boundary','本卡只记竞赛的发起与麦金托什方案，不写成全部参赛方案史',[('S0138','玫瑰图案被嵌入照明灯具中，并以其他形式分布于房间总体设计中。')],'inferred','来源只作方案细部描述'),
],'来源以其说明格拉斯哥风格向德国传播的节点。'))

U_.append(U('person','patron','actor','person-catherine-cranston-ch12','凯瑟琳·克兰斯顿',
'格拉斯哥女性赞助人的领头人物，委托麦金托什设计公共茶馆。本卡只记来源所述。',[
 F('name_original','Catherine Cranston',[('S0144','凯瑟琳·克兰斯顿（Catherine Cranston, 1849—1934年）')]),
 F('birth_death','1849—1934年',[('S0144','凯瑟琳·克兰斯顿（Catherine Cranston, 1849—1934年）')]),
 F('professional_roles','委托麦金托什设计公共茶馆的赞助人',[('S0144','她委托麦金托什设计了四个公共茶馆')]),
 F('major_works','委托麦金托什设计四个公共茶馆，其中包括柳茶茶馆',[('S0144','在1901至1917年间，她委托麦金托什设计了四个公共茶馆'),('S0144','在柳茶茶馆（Willow Tea Rooms）中')]),
 F('research_boundary','本卡只记其赞助与委托关系，不记茶馆经营史',[('S0144','在格拉斯哥，女性作为赞助人同样对设计产生了影响')],'inferred','来源只作群体背景说明'),
],'来源以其说明女性赞助人格拉斯哥设计的影响。'))

U_.append(U('idea','principle','context','idea-glasgow-style-gender-ch12','格拉斯哥风格的性别元素统一',
'来源所述格拉斯哥风格以男性化与女性化元素的统一为特色，源于艺术学院中更为开放的性别关系。本条只记来源所述。',[
 F('idea_statement','使格拉斯哥风格如此有特色的原因是对已经被传统地分别看作是男性化和女性化元素的统一',[('S0143','使格拉斯哥风格如此有特色的原因是对已经被传统地分别看作是男性化和女性化元素的统一。')]),
 F('context','格拉斯哥艺术学院中男性与女性之间更为开放关系的结果',[('S0143','这种结合是格拉斯哥艺术学院中男性与女性之间更为开放关系的结果')]),
 F('applications','1896年格拉斯哥美术学院展览海报中流畅的性别认同融合',[('S0143','格拉斯哥美术学院1896年展览所设计的海报中也很明显')]),
 F('research_boundary','本条只记来源所述结合及其制度条件，不写成普遍的女性设计史',[('S0143','这与欧洲大陆设计师中盛行的男权观念形成了鲜明的对比')],'inferred','来源只作对比'),
],'来源以其区分格拉斯哥风格与大陆新艺术。'))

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
    p=f'sources/{DOC}/extract/batch-06.json'
    json.dump({'doc_id':DOC,'batch':'batch-06','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

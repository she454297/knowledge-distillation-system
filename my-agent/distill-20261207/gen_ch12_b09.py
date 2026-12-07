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

U_.append(U('institution','association','subject','institution-vienna-secession-ch12','维也纳分离派',
'1897年起义后组成的新展览组织，格言为“每个时代有它自己的艺术，艺术有它的自由”。本卡只记来源所述。',[
 F('official_name','分离派（Secession）',[('S0198','并称之为“分离派”（Secession）。')]),
 F('founded','1897年',[('S0198','一群艺术家、建筑师和设计师“维也纳美术家协会”（Genossenschaft bildener Künstler Wiens）成员在1897年进行了一次起义')]),
 F('founders','古斯塔夫·克里姆特、约瑟夫·玛利亚·奥布里兹、约瑟夫·霍夫曼、卡拉曼·穆萨',[('S0198','起义是由画家古斯塔夫·克里姆特（Gustav Klimt, 1862—1918年）领导的，该组织的关键成员是建筑师约瑟夫·玛利亚·奥布里兹（Joseph Maria Olbrich），约瑟夫·霍夫曼（Joseph Hofmann, 1870—1956年）以及艺术家卡拉曼·穆萨（Koloman Moser, 1868—1918年）')]),
 F('production_lines','组织国内外艺术、建筑和设计的展览',[('S0202','在1898至1905年间，“分离派”组织了超过20场展览')]),
 F('research_boundary','本卡只记组织身份、成员与展览活动，不记全部成员作品',[('S0198','它的格言是“每个时代有它自己的艺术，艺术有它的自由”（Der Zeit ihre Kunst-der Kunst ihre Freiheit）。')],'inferred','来源另记格言'),
],'来源以其为维也纳新艺术获得声名的组织。'))

U_.append(U('event','disruption','context','event-vienna-secession-uprising-1897-ch12','维也纳分离派起义',
'1897年因执行委员会拒绝外国艺术家参展而引发的起义，占领艺术家博物馆。本卡只记来源所述。',[
 F('event_type','起义',[('S0198','成员在1897年进行了一次起义')]),
 F('date_range','1897年',[('S0198','一群艺术家、建筑师和设计师“维也纳美术家协会”（Genossenschaft bildener Künstler Wiens）成员在1897年进行了一次起义')]),
 F('cause','执行委员会拒绝外国艺术家在该组织的展览中展出',[('S0198','尽管这次起义是由于执行委员会拒绝外国艺术家在该组织的展览中展出所引发的')]),
 F('process','占领维也纳唯一的现代艺术展览场所——“艺术家博物馆”（Künstlerhaus）',[('S0198','占领维也纳唯一的现代艺术展览场所——“艺术家博物馆”（Künstlerhaus）')]),
 F('participants','古斯塔夫·克里姆特领导',[('S0198','起义是由画家古斯塔夫·克里姆特（Gustav Klimt, 1862—1918年）领导的')]),
 F('research_boundary','本卡只记起义本身与直接起因，不记后续全部展览',[('S0198','它象征了年青一代艺术家对老一辈的孤立、传统观念的挫败')],'inferred','来源只作象征解释'),
],'来源以其为分离派成立的直接事件。'))

U_.append(U('person','designer','actor','person-gustav-klimt-ch12','古斯塔夫·克里姆特',
'领导1897年分离派起义的画家，作第一届分离派展览海报与斯托克雷特宫马赛克壁画。本卡只记来源所述。',[
 F('name_original','Gustav Klimt',[('S0198','古斯塔夫·克里姆特（Gustav Klimt, 1862—1918年）')]),
 F('birth_death','1862—1918年',[('S0198','古斯塔夫·克里姆特（Gustav Klimt, 1862—1918年）')]),
 F('professional_roles','画家；分离派起义领导者',[('S0198','起义是由画家古斯塔夫·克里姆特（Gustav Klimt, 1862—1918年）领导的')]),
 F('major_works','第一届分离派展览海报；斯托克雷特宫餐厅马赛克壁画',[('S0229','古斯塔夫·克里姆特为第一届“分离派”展览所做的海报描绘了'),('S0224','但是餐厅里古斯塔夫·克里姆特的马赛克壁画')]),
 F('research_boundary','本卡只记来源所述分离派与壁画活动，不记全部绘画作品',[('S0229','特修斯要杀掉米诺陶罗斯，而艺术的保护神雅典娜则旁观')],'inferred','来源另记海报题材'),
],'来源以其为分离派的核心人物。'))

U_.append(U('person','designer','actor','person-otto-wagner-ch12','奥托·瓦格纳',
'维也纳美术学院建筑系主任，为城市铁路系统设计车站并著《现代建筑》。本卡只记来源所述。',[
 F('name_original','Otto Wagner',[('S0199','奥托·瓦格纳（Otto Wagner, 1841—1918）')]),
 F('birth_death','1841—1918',[('S0199','奥托·瓦格纳（Otto Wagner, 1841—1918）')]),
 F('professional_roles','维也纳美术学院建筑系主任；建筑师',[('S0199','奥布里兹和霍夫曼都曾是维也纳美术学院建筑系主任奥托·瓦格纳（Otto Wagner, 1841—1918）的学生和宠儿')]),
 F('major_works','维也纳城市铁路系统车站；《现代建筑》',[('S0200','他为维也纳新的城市铁路系统设计了超过30座车站'),('S0201','瓦格纳1895年的书籍《现代建筑》（Moderne Architektur）')]),
 F('research_boundary','本卡只记来源所述建筑与教学影响，不记全部建筑作品',[('S0200','瓦格纳或许是第一位从令人倒胃口的历史主义中跳出来的维也纳建筑师')],'inferred','来源只作评价'),
],'来源以其为维也纳现代建筑的理论先驱。'))

U_.append(U('publication','book','context','publication-moderne-architektur-ch12','《现代建筑》（Moderne Architektur）',
'瓦格纳1895年的书籍，与美术学院教学共同影响随后一代建筑师。本卡只记来源所述。',[
 F('title_original','Moderne Architektur',[('S0201','瓦格纳1895年的书籍《现代建筑》（Moderne Architektur）')]),
 F('publication_type','书籍',[('S0201','瓦格纳1895年的书籍《现代建筑》（Moderne Architektur）')]),
 F('year_range','1895年',[('S0201','瓦格纳1895年的书籍《现代建筑》（Moderne Architektur）')]),
 F('authors_editors','奥托·瓦格纳',[('S0201','瓦格纳1895年的书籍《现代建筑》（Moderne Architektur）')]),
 F('research_boundary','本卡只记书名、年份与影响，不记全书内容',[('S0201','以及他在美术学院的教学对随后一代建筑师产生了强大的影响')],'inferred','来源只作影响说明'),
],'来源以其为维也纳新建筑观念的文本。'))

U_.append(U('person','designer','subject','person-josef-hoffmann-ch12','约瑟夫·霍夫曼',
'分离派关键成员、应用艺术学院教授与维也纳工作室艺术指导，设计普科斯多夫疗养院与斯托克雷特宫。本卡只记来源所述。',[
 F('name_original','Joseph Hofmann',[('S0198','约瑟夫·霍夫曼（Joseph Hofmann, 1870—1956年）')]),
 F('birth_death','1870—1956年',[('S0198','约瑟夫·霍夫曼（Joseph Hofmann, 1870—1956年）')]),
 F('professional_roles','建筑师；维也纳工作室艺术指导；应用艺术学院教授',[('S0198','该组织的关键成员是建筑师约瑟夫·玛利亚·奥布里兹（Joseph Maria Olbrich），约瑟夫·霍夫曼（Joseph Hofmann, 1870—1956年）'),('S0208','在早期时候，霍夫曼和穆萨是艺术指导'),('S0203','到1900年，霍夫曼和穆萨两人被任命为应用艺术学院（Kunstgewerbeschule）的教授')]),
 F('major_works','普科斯多夫疗养院；斯托克雷特宫；金属片小篮子、托盘和容器；坐的机器',[('S0213','其中的第一个是普科斯多夫疗养院（Purkersdorf Sanatorium）'),('S0220','一座由霍夫曼设计“维也纳工作室”在1904至1911年间着手布置'),('S0208','能够更容易获得的设计是霍夫曼的用金属片做的小篮子、托盘和容器'),('S0219','包括他的“坐的机器”（Sitzmachine）')]),
 F('research_boundary','本卡只记来源所述建筑与工作室活动，不记全部官方委托',[('S0226','霍夫曼继续受到官方委托的支持')],'inferred','来源另记后期委托'),
],'来源以其为维也纳工作室整体艺术的核心。'))

U_.append(U('person','designer','actor','person-koloman-moser-ch12','卡拉曼·穆萨',
'分离派关键成员、应用艺术学院教授与维也纳工作室艺术指导。本卡只记来源所述。',[
 F('name_original','Koloman Moser',[('S0198','艺术家卡拉曼·穆萨（Koloman Moser, 1868—1918年）')]),
 F('birth_death','1868—1918年',[('S0198','艺术家卡拉曼·穆萨（Koloman Moser, 1868—1918年）')]),
 F('professional_roles','艺术家；维也纳工作室艺术指导；应用艺术学院教授',[('S0198','以及艺术家卡拉曼·穆萨（Koloman Moser, 1868—1918年）'),('S0208','在早期时候，霍夫曼和穆萨是艺术指导'),('S0203','到1900年，霍夫曼和穆萨两人被任命为应用艺术学院（Kunstgewerbeschule）的教授')]),
 F('major_works','金钟柏扶手椅；赖内·玛利亚·里尔克诗插图',[('S0216','图 12.23: 卡拉曼·穆萨，金钟柏扶手椅，镶嵌椴木和黄铜，1903 年。'),('S0233','图 12.26：卡拉曼·穆萨，赖内·玛利亚·里尔克诗插图')]),
 F('research_boundary','本卡只记来源所述职务与作品，不记全部平面作品',[('S0204','由霍夫曼和穆萨以及他们的富有顾客弗里茨·威尔恩多佛')],'inferred','来源另记工作室创建'),
],'来源以其为维也纳工作室的共同主持者。'))

U_.append(U('building','exhibition_hall','context','building-secession-building-ch12','分离派展览馆',
'奥布里兹设计、1898年开放的分离派专用展览建筑，顶部为巨大金属球。本卡只记来源所述。',[
 F('building_type','分离派展览建筑',[('S0201','奥布里奇设计了一座专门用于“分离派”展览的建筑')]),
 F('location','维也纳',[('S0206','图 12.21：约瑟夫·玛利亚·奥布里兹，分离派建筑，维也纳，1898 年。')]),
 F('design_period','1898年开放',[('S0201','这座建筑开放于1898年')]),
 F('designers','约瑟夫·玛利亚·奥布里兹',[('S0201','奥布里奇设计了一座专门用于“分离派”展览的建筑')]),
 F('research_boundary','本卡只记来源所述建筑身份与形式，不记全部展览',[('S0202','维也纳人开玩笑地把它称作卷心菜')],'inferred','来源只作绰号'),
],'来源以其为分离派展览的物质载体。'))

U_.append(U('event','exhibition','context','event-eighth-secession-exhibition-1900-ch12','第八届分离派展览',
'1900年秋天举办、以欧洲其他地区新艺术典型作品为特色的展览。本卡只记来源所述。',[
 F('event_type','分离派展览',[('S0202','最值得纪念的是1900年秋天举办的第八届分离派展览')]),
 F('date_range','1900年秋天',[('S0202','最值得纪念的是1900年秋天举办的第八届分离派展览')]),
 F('process','以欧洲其他地区新艺术的典型作品为特色',[('S0202','这次展览以欧洲其他地区新艺术的典型作品为特色')]),
 F('outputs','“现代之家”物品；阿什比“英国手工艺协会”物品；凡·德·维尔德作品；格拉斯哥四人“苏格兰屋”',[('S0202','这次展品包括来自于麦耶-格拉非以巴黎为基础的商店“现代之家”（La Maison Moderne）的物品；查尔斯·罗伯特·阿什比的“英国手工艺协会”的物品；亨利·凡·德·维尔德的作品；和“格拉斯哥四人”的“苏格兰屋”（Scottish Room）')]),
 F('research_boundary','本卡只记该届展览与展品来源，不记全部二十余场展览',[('S0203','麦金托什和麦克唐纳访问了维也纳，受到了“分离派”成员的追捧')],'inferred','来源另记访问'),
],'来源以其为英国艺术与手工艺进入维也纳的渠道。'))

U_.append(U('institution','workshop','subject','institution-wiener-werkstatte-ch12','维也纳工作室',
'1903年由霍夫曼、穆萨与弗里茨·威尔恩多佛创建的工作室，为富有客户设计优雅家居物品。本卡只记来源所述。',[
 F('official_name','维也纳工作室（Wiener Werkstätte）',[('S0204','很有可能应该归功于“维也纳工作室”（Wiener Werkstätte）的想法')]),
 F('founded','1903年创建',[('S0204','由霍夫曼和穆萨以及他们的富有顾客弗里茨·威尔恩多佛（Fritz Wärndorfer, 1868—1939年）于1903年创建')]),
 F('founders','霍夫曼、穆萨、弗里茨·威尔恩多佛',[('S0204','由霍夫曼和穆萨以及他们的富有顾客弗里茨·威尔恩多佛（Fritz Wärndorfer, 1868—1939年）于1903年创建')]),
 F('workforce','一度雇用了大约100名工人，其中包括37名大师',[('S0208','他们一度雇用了大约100名工人，其中包括37名大师')]),
 F('production_lines','书籍装帧、纺织品、皮革制品、家具、金属制品、搪瓷、珠宝和服装',[('S0208','工作室的产品包括书籍装帧、纺织品、皮革制品、家具、金属制品、搪瓷、珠宝和服装')]),
 F('research_boundary','本卡只记来源所述创建、规模与产品，不记全部委托',[('S0204','他们也比英国先行者更少谈及为大众生产美')],'inferred','来源只作取向比较'),
],'来源以其为维也纳整体艺术的生产机构。'))

U_.append(U('procedure','finishing','context','procedure-gitterwerk-ch12','格子架（Gitterwerk）',
'在金属片上切割方形形成格子、用于小篮子托盘容器的技术。本卡只记来源所述。',[
 F('action_name','格子架（Gitterwerk）',[('S0208','他们用于这些物品的技术被称作“格子架”（Gitterwerk）')]),
 F('purpose','在金属片上形成格子',[('S0208','这起因于有着因为切割方形金属而形成的格子的金属片（图12.22）')]),
 F('inputs','金属片',[('S0208','能够更容易获得的设计是霍夫曼的用金属片做的小篮子、托盘和容器')]),
 F('steps','切割方形金属形成格子',[('S0208','因为切割方形金属而形成的格子的金属片')]),
 F('outputs','小篮子、托盘和容器',[('S0208','霍夫曼的用金属片做的小篮子、托盘和容器')]),
 F('research_boundary','本卡只记来源所述该技术的做法与产品，不记工作室全部工艺',[('S0208','霍夫曼将方块作为一种装饰图案的做法无疑是受麦金托什启发')],'inferred','来源另记图案来源'),
],'来源以其说明方形网格装饰的工艺基础。'))

U_.append(U('building','residence','context','building-purkersdorf-sanatorium-ch12','普科斯多夫疗养院',
'霍夫曼把建筑实践与工作室融合的第一个作品，位于维也纳市郊。本卡只记来源所述。',[
 F('building_type','疗养院',[('S0213','一个在维也纳市郊的提供给遭受精神刺激或神经紧张的富有市民的疗养院')]),
 F('location','维也纳市郊',[('S0213','一个在维也纳市郊的提供给遭受精神刺激或神经紧张的富有市民的疗养院')]),
 F('designers','约瑟夫·霍夫曼',[('S0214','包括由霍夫曼设计、“维也纳工作室”生产的家具和照明设备')]),
 F('research_boundary','本卡只记来源所述建筑与室内处理，不记疗养院运营史',[('S0214','霍夫曼在对称式长方形连体建筑上的可调节窗户表现出了他对格子的喜好')],'inferred','来源只作形式描述'),
],'来源以其为霍夫曼整体艺术实践的开端。'))

U_.append(U('building','residence','context','building-stoclet-palace-ch12','斯托克雷特宫',
'霍夫曼设计、维也纳工作室于1904至1911年间在布鲁塞尔着手布置的豪华别墅。本卡只记来源所述。',[
 F('building_type','豪华别墅',[('S0220','一座由霍夫曼设计“维也纳工作室”在1904至1911年间着手布置，位于布鲁塞尔的豪华别墅')]),
 F('location','布鲁塞尔',[('S0220','位于布鲁塞尔的豪华别墅')]),
 F('design_period','1904至1911年间',[('S0220','一座由霍夫曼设计“维也纳工作室”在1904至1911年间着手布置')]),
 F('designers','约瑟夫·霍夫曼；维也纳工作室',[('S0220','一座由霍夫曼设计“维也纳工作室”在1904至1911年间着手布置')]),
 F('clients','比利时商人阿道夫·斯特克利特',[('S0220','该主顾是一个名叫阿道夫·斯特克利特（Adolphe Stoclet）的比利时商人')]),
 F('research_boundary','本卡只记来源所述建筑身份与材料，不记全部室内陈设',[('S0224','墙是用各类大理石建成的，家具包含着像蔷薇木这样的稀有材料')],'inferred','来源另记材料'),
],'来源以其为比利时新艺术结束的标志。'))

U_.append(U('person','designer','actor','person-adolf-loos-ch12','阿道夫·卢斯',
'反对分离派整体艺术观念的维也纳建筑师与记者，主张质朴并借鉴索耐特曲木形式。本卡只记来源所述。',[
 F('name_original','Adolf Loos',[('S0225','阿道夫·卢斯（Adolf Loos, 1870—1933年）')]),
 F('birth_death','1870—1933年',[('S0225','阿道夫·卢斯（Adolf Loos, 1870—1933年）')]),
 F('professional_roles','维也纳建筑师；记者',[('S0225','卢斯是一位维也纳建筑师，在返回奥地利之前曾在美国待过三年'),('S0225','作为一名才华横溢的记者')]),
 F('major_works','美国酒吧；古德曼与萨拉齐男士用品店；斯坦纳住宅；咖啡博物馆椅；寓言“可怜的小富翁”',[('S0226','在为 1907 年的美国酒吧（American Bar）和 1910 年的古德曼与萨拉齐（Goldman & Salatsch）男士用品店所做的室内设计中'),('S0226','在他 1910 年的“斯坦纳住宅”（Steiner House）中'),('S0226','他于 1899 年为咖啡博物馆（Café Museum）设计的椅子'),('S0225','在他的寓言“可怜的小富翁”（The Poor Little Rich Man）中')]),
 F('research_boundary','本卡只记来源所述建筑、家具与论辩，不记全部著述',[('S0226','对于家具，卢斯喜欢索耐特椅的线性形式')],'inferred','来源另记家具趣味'),
],'来源以其为维也纳反对装饰的批评者。'))

U_.append(U('idea','polemic','context','idea-loos-anti-ornament-ch12','卢斯反对整体艺术与装饰',
'来源所述卢斯反对分离派整体性艺术观念、并以“可怜的小富翁”讽刺霍夫曼掌控室内美学的论辩。本条只记来源所述。',[
 F('idea_statement','卢斯不喜欢艺术性的做作，尤其反对“分离派”所信奉的整体性艺术观念',[('S0225','卢斯不喜欢艺术性的做作，尤其反对“分离派”所信奉的整体性艺术观念')]),
 F('proponents','阿道夫·卢斯',[('S0225','被霍夫曼的对手阿道夫·卢斯（Adolf Loos, 1870—1933年）所讽刺')]),
 F('arguments','通过描述富人买拖鞋却因与装饰冲突而不被建筑师允许穿，嘲笑霍夫曼掌控室内整个美学氛围的想法',[('S0225','卢斯通过描述一个富人买了一双拖鞋却不被建筑师允许穿，因为它们与他的装饰相冲突，嘲笑了霍夫曼想要掌控室内整个美学氛围的想法')]),
 F('influence','卢斯反对装饰的论辩为他在国外赢得了比在国内更多的拥护者',[('S0226','最终，卢斯反对装饰的论辩为他在国外赢得了比在国内更多的拥护者')]),
 F('research_boundary','本条只记来源所述论辩，不与后世“装饰与罪恶”文本混同',[('S0226','在他 1910 年的“斯坦纳住宅”（Steiner House）中，他试图将质朴的信念应用于实践之中')],'inferred','来源另记实践'),
],'来源以其呈现维也纳内部对整体艺术的批评。'))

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
    p=f'sources/{DOC}/extract/batch-09.json'
    json.dump({'doc_id':DOC,'batch':'batch-09','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

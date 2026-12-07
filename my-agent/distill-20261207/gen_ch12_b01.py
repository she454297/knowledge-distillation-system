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

U_.append(U('term','concept','subject','term-art-nouveau-ch12','新艺术运动（Art Nouveau）',
'19世纪晚期遍及欧洲、以赋予装饰艺术新生命为目的的多种运动的通称，非统一风格。本卡只记来源所述。',[
 F('term_original','Art Nouveau',[('S0004','“新艺术运动”（Art Nouveau）')]),
 F('term_zh','新艺术运动',[('S0004','以赋予装饰艺术新生命为目的的各种不同运动经常被放在常见的标题——“新艺术运动”（Art Nouveau）下进行认识')]),
 F('definition','19世纪晚期涌现、遍及欧洲、以赋予装饰艺术新生命为目的的各种不同运动',[('S0004','在19世纪晚期涌现出来的，遍及欧洲的以赋予装饰艺术新生命为目的的各种不同运动经常被放在常见的标题')]),
 F('scope_note','该名词1895年因宾的巴黎门店获得广泛传播，更早1884年慕斯等人已自用；它从未形成统一风格',[('S0004','该名词首次获得广泛传播是在1895年'),('S0004','更早的使用是在1884年，比利时艺术推动者奥克特瓦·慕斯'),('S0005','引发一种新艺术的动力从来没有形成一种统一的风格。')]),
 F('term_type','概念',[('S0004','“新艺术运动”（Art Nouveau）')],'inferred','来源以运动名叙述'),
 F('first_attested','1884年慕斯等人自称为Art Nouveau追随者',[('S0004','更早的使用是在1884年，比利时艺术推动者奥克特瓦·慕斯（Octave Maus）和其他合作者将他们自己称作“Art Nouveau”的追随者')]),
 F('research_boundary','本卡只记术语来历与范围，不列举全部国别变体',[('S0009','它本质上是一个欧洲现象')],'inferred','来源另作地域说明'),
],'来源强调它并非统一风格而是多种运动的共同标题。'))

U_.append(U('idea','principle','context','idea-art-nouveau-cultural-modernity-ch12','新艺术与文化现代性',
'来源所述新艺术以成为自己时代主宰为共同诉求，是文化现代性的早期表现与现代设计第一次展现。本条只记来源所述。',[
 F('idea_statement','他们共同具备的是对于一种成为自己 时代主宰而不是传统的传送者的渴求',[('S0006','然而，他们共同具备的是对于一种成为自己 时代主宰而不是传统的传送者的渴求。')]),
 F('proponents','波德莱尔',[('S0006','法国诗人查尔斯·波德莱尔（Charles Baudelaire）在其1863年颇有影响的文章《现代时期的画家》')]),
 F('applications','不意味完全拒绝传统形式，而暗示对现状而非过往的承诺；美可以从“时代、时装、道德和品位”中得出',[('S0006','这并不意味着对于传统形式和风格的完全拒绝，它暗示着一种对于现状而不是过往的承诺。'),('S0006','通过论证美也是特定环境下的一种产物，可以从“时代、时装、道德和品位”中得出')]),
 F('influence','19世纪晚期的新装饰艺术成为现代设计的第一次展现',[('S0009','19世纪晚期的新装饰艺术有着上述所有文化现代性的特征，因此使其成为现代设计的第一次展现。')]),
 F('research_boundary','本条只记来源所述现代性判断，不写成完整美学史',[('S0006','波德莱尔是最早的几个为当代艺术品辩护的批评家之一')],'inferred','来源只作评价'),
],'来源以波德莱尔1859/1863年的当代性论证说明其美学基础。'))

U_.append(U('idea','theory','context','idea-art-nouveau-subjectivity-ch12','新艺术的主观性与原创性',
'来源所述文化现代性的第二特征：艺术身份由原创能力而非风格技术证实，并关联象征主义的内心体验。本条只记来源所述。',[
 F('idea_statement','文化现代性的第二个特征是作为美术或者是装饰艺术基础的主观性的产生',[('S0007','除了对当代性的反映外，文化现代性的第二个特征是作为美术或者是装饰艺术基础的主观性的产生。')]),
 F('proponents','司汤达；罗伯特·哥德瓦尔特',[('S0007','如法国小说家司汤达（Stendhal）'),('S0008','如艺术史家罗伯特·哥德瓦尔特（Robert Goldwater）')]),
 F('applications','艺术主观性与原创性联系，意味着对过去表现的摈弃；象征主义突出内心体验，来自表达“内心不可见世界”的冲动',[('S0007','艺术的主观性因此而与原创性联系起来，它意味着对过去表现的摈弃。'),('S0008','始于19世纪80年代的象征主义运动突出了作为艺术基础的内心体验。'),('S0008','象征主义来自于表达“内心不可见世界”的冲动。')]),
 F('influence','艺术家创造的艺术、文学或装饰品是过去经验所没有准备好去理解的',[('S0007','他们所创造出来的艺术、文学或装饰品是过去的经验所没有准备好去理解的。')]),
 F('research_boundary','本条只记来源所述主观性论点，不推及全部现代艺术',[('S0007','想要转变现代一些艺术家已有的对美学的观念，可能要冒着震惊公众的风险。')],'inferred','来源只作引述'),
],'来源把原创性视为新艺术区别于传统工艺的关键。'))

U_.append(U('idea','polemic','context','idea-art-nouveau-debate-ch12','关于新艺术作为设计现象的争论',
'来源所述部分学者因其手工与精英属性不接受新艺术为设计现象，但其复杂形式构想最终转化为批量产品。本条只记来源所述。',[
 F('idea_statement','一些历史学者不怎么接受作为一种设计现象的新艺术，因为他们认为很多物品是由工匠而非机器生产的，是为社会上层而非批量化生产的',[('S0010','一些历史学者不怎么接受作为一种设计现象的新艺术，因为他们认为很多物品是由工匠而非机器生产的，是为社会上层而非批量化生产的。')]),
 F('applications','新艺术表现出形式与装饰设计的快速提升；大部分物品属于装饰艺术而非批量化机械设备',[('S0010','新艺术也表现出了在形式与装饰设计方面的快速提升。'),('S0010','尽管大部分新艺术物品属于装饰艺术而不属于批量化生产的机械设备')]),
 F('influence','复杂形式构想最终将同样被转化为批量化生产的物品',[('S0010','它们背后的复杂形式构想最终将同样被转化为批量化生产的物品。')]),
 F('research_boundary','本条只记来源所述争论，不判定二者孰是',[('S0010','但就像机械生产技术在19世纪晚期的美国加速发展')],'inferred','来源只作类比'),
],'来源以其说明新艺术与工业生产的复杂关系。'))

U_.append(U('idea','principle','context','idea-art-nouveau-arts-crafts-legacy-ch12','新艺术与艺术与手工艺运动的关系',
'来源所述新艺术成员深受英国艺术与手工艺运动影响，但不取其怀旧与回到前工业化生活的面向。本条只记来源所述。',[
 F('idea_statement','新艺术的许多成员，不同方式地深受英国艺术与手工艺运动的影响',[('S0011','新艺术的许多成员，不同方式地深受英国艺术与手工艺运动的影响')]),
 F('applications','强调民主社会议程；形成能生产高质量物品的小工作室；摈弃美术与装饰艺术之间的等级',[('S0011','对于民主社会议程的强调；能够生产高质量物品的小工作室的形成；对于美术和装饰艺术之间等级的摈弃。')]),
 F('research_boundary','本条只记来源所述取舍，不写成两个运动的完整比较',[('S0011','他们对于怀旧的、渴望回到前工业化时期的生活方式不太感兴趣')],'inferred','来源只作区别说明'),
],'来源以其说明新艺术对英国运动的选择性继承。'))

U_.append(U('idea','principle','context','idea-art-nouveau-source-diversity-ch12','新艺术的多元形式来源',
'来源所述新艺术并不只有鞭形线和植物卷须，设计师也借鉴历史范例并以多种方式探索视觉形式。本条只记来源所述。',[
 F('idea_statement','设计师借鉴了不同的来源，包括历史上的范例，比如法国18世纪的家具师或者细木家',[('S0012','事实上，设计师借鉴了不同的来源。'),('S0012','这包括历史上的范例，比如法国18世纪的家具师或者细木家')]),
 F('applications','诸如霍塔的鞭形线、麦金托什的方格子等彼此差异极大的形式',[('S0005','这些作品包含了从比利时建筑师维克多·霍塔（Victor Horta）的塔赛尔饭店（Tassel House）上扭曲的铁制植物卷须到苏格兰建筑师查尔斯·雷尼·麦金托什（Charles Rennie Mackintosh）椅子上整洁的方格子。')]),
 F('influence','凡·德·维尔德、吉玛德、麦金托什和霍夫曼从历史主义根源中提炼形式语言',[('S0013','建筑师和设计师，如亨利·凡·德·维尔德（Henry van de Velde）、赫克多·吉玛德（Hector Guimard）、查尔斯·雷尼·麦金托什（Charles Rennie Mackintosh）以及约瑟夫·霍夫曼（Joseph Hofmann）从历史主义根源中提炼出一种形式语言')]),
 F('research_boundary','本条只记来源所述多元来源，不把自然形式写作唯一来源',[('S0012','尤其是表现为鞭形线的植物卷须，这经常被认为是新艺术美学的特征')],'inferred','来源只作常见看法'),
],'来源以多元来源反驳将新艺术等同于单一鞭形线的看法。'))

U_.append(U('person','critic','subject','person-octave-maus-ch12','奥克托瓦·麦斯',
'比利时律师与艺术推动者，1881年创办《现代艺术》，任“二十人”秘书并推动应用艺术展览。本卡只记来源所述。',[
 F('name_original','Octave Maus',[('S0015','奥克托瓦·麦斯（Octave Maus, 1856—1919年）')]),
 F('birth_death','1856—1919年',[('S0015','奥克托瓦·麦斯（Octave Maus, 1856—1919年）')]),
 F('professional_roles','律师；艺术推动者',[('S0015','这项事业中心人物是律师奥克托瓦·麦斯'),('S0004','比利时艺术推动者奥克特瓦·慕斯')]),
 F('major_works','《现代艺术》；二十人；自由美学',[('S0015','他于1881年创办了评论《现代艺术》（L\'Arte Moderne）'),('S0015','麦斯成为一个新艺术家组织“二十人”（Société les Vingt，也被称作Les Vingt）的秘书'),('S0016','当 “二十人” 转变为一个新组织 “自由美学”（La Libre Esthétique）的时候')]),
 F('research_boundary','本卡只记其艺术组织与评论活动，不记法律职业细节',[('S0015','他倡导艺 术对生活各个层面的渗透，就像威廉·莫里斯所做的那样。')],'inferred','来源只作主张说明'),
],'来源以其为比利时新艺术事业的中心人物。'))

U_.append(U('institution','association','subject','institution-les-vingt-ch12','二十人（Les Vingt）',
'1884年由20位比利时艺术家组成的团体，将自身作品与国外象征主义和后印象派作品一同展出。本卡只记来源所述。',[
 F('official_name','二十人（Société les Vingt，也被称作Les Vingt）',[('S0015','一个新艺术家组织“二十人”（Société les Vingt，也被称作Les Vingt）')]),
 F('founded','来源记麦斯1881年创办评论、1888年凡德维尔德加入；未给团体成立年',[('S0015','他于1881年创办了评论《现代艺术》（L\'Arte Moderne）'),('S0015','1888年，亨利·凡·德·维尔德（Henry van de Velde, 1863—1957年）加入了这个团体。')],'not_found',scope='来源本段未给二十人成立年'),
 F('founders','麦斯任秘书',[('S0015','麦斯成为一个新艺术家组织“二十人”（Société les Vingt，也被称作Les Vingt）的秘书')]),
 F('production_lines','将自身作品与勒东、修拉、劳特累克、塞尚和凡高等艺术家的作品一起展示',[('S0015','他们将自己的作品与著名象征主义艺术家和国外后印象派艺术家如勒东（Redon）、修拉（Seurat）、图鲁斯·劳特累克（Toulouse-Lautrec）、塞尚（Cézanne）和凡·高（Van Gogh）的作品一起展示。')]),
 F('succession','1894年转变为“自由美学”',[('S0016','到 1894 年，当 “二十人” 转变为一个新组织 “自由美学”（La Libre Esthétique）的时候')]),
 F('research_boundary','本卡只记成员构成与展览取向，不记每届展览目录',[('S0015','随后，他们也开始展览应用艺术。')],'inferred','来源只作展览扩展'),
],'来源以其说明比利时接受国际现代艺术的机制。'))

U_.append(U('publication','journal','context','publication-larte-moderne-ch12','《现代艺术》（L\'Arte Moderne）',
'麦斯1881年创办的评论，倡导艺术对生活各层面的渗透。本卡只记来源所述。',[
 F('title_original','《现代艺术》（L\'Arte Moderne）',[('S0015','《现代艺术》（L\'Arte Moderne）')]),
 F('publication_type','评论',[('S0015','他于1881年创办了评论')]),
 F('authors_editors','奥克托瓦·麦斯',[('S0015','律师奥克托瓦·麦斯（Octave Maus, 1856—1919年），他于1881年创办')]),
 F('year_range','1881年创办',[('S0015','他于1881年创办了评论')]),
 F('editorial_stance','倡导艺术对生活各个层面的渗透，就像威廉·莫里斯所做的那样',[('S0015','在这本杂志里，他倡导艺 术对生活各个层面的渗透，就像威廉·莫里斯所做的那样。')]),
 F('research_boundary','本卡只记创办年与主张，不记全部期号',[('S0015','在这本杂志里')],'inferred','来源只作载体说明'),
],'来源把它列为比利时新美术事业的起点。'))

U_.append(U('institution','association','subject','institution-libre-esthetique-ch12','自由美学（La Libre Esthétique）',
'1894年由“二十人”转变而来的比利时组织，强化对应用艺术的强调并举办英国想象基础的展览。本卡只记来源所述。',[
 F('official_name','自由美学（La Libre Esthétique）',[('S0016','“自由美学”（La Libre Esthétique）')]),
 F('founded','1894年',[('S0016','到 1894 年，当 “二十人” 转变为一个新组织 “自由美学”（La Libre Esthétique）的时候')]),
 F('succession','由“二十人”转变而来',[('S0016','当 “二十人” 转变为一个新组织 “自由美学”')]),
 F('production_lines','成为英国艺术与手工艺设计的强力倡导者，举办以英国想象为基础、主张乡村风格画面里家庭生活的展览',[('S0016','它已成为一个英国艺术与手工艺设计的强力倡导者'),('S0016','“自由美学” 加强了 “二十人” 对应用艺术的强调，举办了一系列以一种英国想象为基础，主张乡村风格画面里的家庭生活的展览。')]),
 F('key_persons','凡·德·罗；瑟瑞·博威；维克多·霍塔',[('S0016','也是凡·德·罗、古斯塔夫·色瑞·博威（Gustave Serrurier-Bovy, 1858—1910 年）和维克多·霍塔（1861—1947 年）作品的推动者')]),
 F('research_boundary','本卡只记组织转变与展览取向，不记全部展次',[('S0017','在1894年的第一次“自由美学”展上')],'inferred','来源另记展览'),
],'来源称其为比利时新艺术领导人物的推动者。'))

U_.append(U('person','designer','subject','person-serrurier-bovy-ch12','古斯塔夫·瑟瑞·博威',
'比利时建筑师与家具设计师，1884年访英后引入自由行会产品，并在列日建立家具工作室。本卡只记来源所述。',[
 F('name_original','Gustave Serrurier-Bovy',[('S0016','古斯塔夫·色瑞·博威（Gustave Serrurier-Bovy, 1858—1910 年）')]),
 F('birth_death','1858—1910年',[('S0016','古斯塔夫·色瑞·博威（Gustave Serrurier-Bovy, 1858—1910 年）')]),
 F('professional_roles','建筑师；家具设计师',[('S0017','建筑师与家具设计师瑟瑞·博威')]),
 F('major_works','列日商店；1894年全套家具；下一年“工匠之家”；1905年劳动者家庭模型',[('S0017','他在列日（Liège）开了一家商店，出售来自伦敦的 自由行会的产品'),('S0017','在1894年的第一次“自由美学”展上，瑟瑞·博威展出了一项全套家具'),('S0017','在下一年里，在“自由美学”展中所展出的“工匠之家”（Chambre d\'Artisan）'),('S0018','引导他在1905年创造了一个劳动者家庭的模型。')]),
 F('research_boundary','本卡只记其家具与展览活动，不记全部作品',[('S0019','他还引入了一些原创性的形式创新，尤其是在对边柜及相关物品的设计中')],'inferred','来源另记形式创新'),
],'来源以他说明英国艺术与手工艺美学在比利时的传播。'))

U_.append(U('idea','principle','context','idea-serrurier-bovy-social-art-ch12','瑟瑞·博威的艺术面向所有阶层',
'来源所述瑟瑞·博威认为只有新艺术对所有阶层开放才会开花结果，并持续为劳动者设计。本条只记来源所述。',[
 F('idea_statement','瑟瑞·博威注意到只有新艺术对所有阶层都开放，新艺术才可以开花结果',[('S0018','瑟瑞·博威注意到只有新艺术对所有阶层都开放，新艺术才可以开花结果。')]),
 F('proponents','古斯塔夫·瑟瑞·博威',[('S0018','瑟瑞·博威注意到')]),
 F('applications','为劳动者而设计；1905年创造劳动者家庭模型',[('S0018','在这次展览十年之后，为劳动者而设计对他而言依然很重要'),('S0018','引导他在1905年创造了一个劳动者家庭的模型。')]),
 F('research_boundary','本条只记来源所述社会主张，不写成完整政治立场',[('S0019','他继续为劳动阶级设计家具')],'inferred','来源另作说明'),
],'来源以其连接比利时社会主义语境与设计民主化。'))

U_.append(U('event','exhibition','context','event-oeuvre-artistique-1895-ch12','1895年“艺术品”展',
'瑟瑞·博威组织的列日展览，展现比利时精英对欧洲现代艺术的国际性态度。本条只记来源所述。',[
 F('event_type','展览',[('S0019','涵盖面更为广泛的展览“艺术品”（L\'Oeuvre Artistique）')]),
 F('date_range','1895年',[('S0019','该展览1895年在列日开幕')]),
 F('location','列日',[('S0019','该展览1895年在列日开幕')]),
 F('organizers','古斯塔夫·瑟瑞·博威',[('S0019','瑟瑞－博威还是涵盖面更为广泛的展览“艺术品”（L\'Oeuvre Artistique）的组织者')]),
 F('process','展出比利时、法国、荷兰和英国艺术家的插图版书籍、海报、壁纸、陶器、金属器和建筑项目',[('S0019','展览展出的主要装饰艺术是比利时、法国、荷兰和英国艺术家的作品，包括插图版书籍、海报、壁纸、陶器、金属器和建筑项目。')]),
 F('result','1896年瑟瑞·博威宣称已从艺术与手工艺运动的形式影响中解放出来',[('S0019','但到1896年时，他宣称已经从运动的形式影响中解放了出来')]),
 F('research_boundary','本条只记展览定位与展品门类，不记全部参展者',[('S0019','展现了比利时精英对欧洲现代艺术的国际性态度。')],'inferred','来源只作定位说明'),
],'来源以该展说明比利时从英国影响到国际现代艺术的转向。'))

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
    p=f'sources/{DOC}/extract/batch-01.json'
    json.dump({'doc_id':DOC,'batch':'batch-01','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

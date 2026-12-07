import json, sys, re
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

# 1 万国工业博览会
U_.append(U('event','exhibition','subject','event-great-exhibition-1851-ch09','万国工业博览会',
'1851年5月在伦敦水晶宫开幕的第一届世界博览会，由英国改革者策划以推动出口。本条只记来源所述。',[
 F('event_type','万国工业博览会',[('S0004','万国工业博览会（The Great Exhibition of the Works of Industry of All Nations）')]),
 F('date_range','1851年5月',[('S0004','1851年5月，万国工业博览会')]),
 F('location','伦敦的水晶宫',[('S0004','在位于伦敦的水晶宫开幕')]),
 F('organizers','英国官员亨利·科尔以及维多利亚女王的丈夫阿尔伯特亲王领头的改革者',[('S0006','这次博览会由一批设计学科领域的改革者策划组织，领头人是英国官员亨利·科尔（Henry Cole）以及维多利亚女王的丈夫阿尔伯特（Albert）亲王。')]),
 F('cause','将本国产品推入世界市场',[('S0006','他们将这次世博会看作将本国产品推入世界市场的一条渠道。')]),
 F('process','由一批设计学科领域的改革者策划组织',[('S0006','这次博览会由一批设计学科领域的改革者策划组织')]),
 F('result','在位于伦敦的水晶宫开幕',[('S0004','在位于伦敦的水晶宫开幕')]),
 F('research_boundary','本条只记开幕、组织者与动因，不记全部展品与各国展区',[('S0004','1851年5月，万国工业博览会')],'inferred','来源本段只作总述'),
],'来源把它放在英国工业强国与出口扩张的语境中叙述。'))

# 2 水晶宫
U_.append(U('building','exhibition_hall','subject','building-crystal-palace-ch09','水晶宫',
'第一届世界博览会的主场馆，采用玻璃和钢铁建成。本卡只记来源所述的材料与设计者。',[
 F('building_type','第一届世界博览会的主场馆',[('S0006','“水晶宫”是第一届世界博览会的主场馆')]),
 F('location','伦敦',[('S0004','在位于伦敦的水晶宫开幕')]),
 F('original_name','水晶宫',[('S0006','“水晶宫”是第一届世界博览会的主场馆')]),
 F('materials','玻璃和钢铁',[('S0004','采用玻璃和钢铁材质建成的建筑')]),
 F('designers','约瑟夫·帕克斯顿',[('S0006','对于约瑟夫·帕克斯顿（Joseph Paxton）所设计的这座怪异工业建筑')]),
 F('research_boundary','本卡只记场馆的材料与设计者，不记全部建造过程',[('S0038','水晶宫的建造历时九个月')],'inferred','来源另段才述建造'),
],'来源指出其名称来自《Punch》编辑的讽刺评论。'))

# 3 约瑟夫·帕克斯顿
U_.append(U('person','designer','subject','person-paxton-ch09','约瑟夫·帕克斯顿',
'设计水晶宫的英国造园师，曾设计温室。本卡只记来源所述。',[
 F('name_original','Joseph Paxton',[('S0006','约瑟夫·帕克斯顿（Joseph Paxton）')]),
 F('birth_death','1801—1865年',[('S0038','约瑟夫·帕克斯顿（1801—1865年）')]),
 F('professional_roles','造园师',[('S0038','由曾经设计过温室的造园师约瑟夫·帕克斯顿（1801—1865年）设计')]),
 F('major_works','水晶宫',[('S0006','对于约瑟夫·帕克斯顿（Joseph Paxton）所设计的这座怪异工业建筑')]),
 F('research_boundary','本卡只记其水晶宫方案与温室经验，不记全部作品',[('S0038','帕克斯顿基于早年的温室设计经验提出由铁与玻璃材质构成的建筑方案得以实施。')],'inferred','来源只作方案衔接'),
],'来源把他的温室经验视为水晶宫方案得以实施的条件。'))

# 4 亨利·科尔
U_.append(U('person','administrator','subject','person-henry-cole-ch09','亨利·科尔',
'英国公务员、设计改革者，世博会与设计学校的主要推动人。本卡只记来源所述。',[
 F('name_original','Henry Cole',[('S0006','亨利·科尔（Henry Cole）')]),
 F('birth_death','1808—1882年',[('S0014','英国公务员亨利·科尔（1808—1882年）')]),
 F('professional_roles','英国公务员；设计改革者',[('S0014','英国公务员亨利·科尔（1808—1882年）'),('S0014','科尔在设计史上所扮演的角色是改革者')]),
 F('major_works','日用茶具；萨默利艺术产品公司',[('S0019','他在1846年为参加艺术协会（Society of Arts）举办的竞赛而设计的日用茶具'),('S0020','1847年，科尔创建了英国最早的设计公司之一——萨默利艺术产品公司')]),
 F('employers','档案局',[('S0014','曾就职于档案局，并在此开始他的行政生涯')]),
 F('name_variants','费列克斯·萨默利',[('S0015','他化名费列克斯·萨默利（Felix Summerly）')]),
 F('research_boundary','本卡只记其改革角色与代表性作为，不记全部公务经历',[('S0014','他完全接受英国皇室的任命，并严格按照相关要求执行管理权力。')],'inferred','来源只作角色说明'),
],'来源以他为核心串起设计学校、学报与博览会三件事。'))

# 5 阿尔伯特亲王
U_.append(U('person','patron','actor','person-prince-albert-ch09','阿尔伯特亲王',
'维多利亚女王的丈夫，与科尔共同领衔世博会策划。本卡只记来源所述。',[
 F('name_original','Albert',[('S0006','维多利亚女王的丈夫阿尔伯特（Albert）亲王')]),
 F('professional_roles','维多利亚女王的丈夫',[('S0006','维多利亚女王的丈夫阿尔伯特（Albert）亲王')]),
 F('major_works','领衔策划万国工业博览会',[('S0006','领头人是英国官员亨利·科尔（Henry Cole）以及维多利亚女王的丈夫阿尔伯特（Albert）亲王。')]),
 F('research_boundary','本卡只记其在世博会策划中的角色，不记其全部公共活动',[('S0006','领头人是英国官员亨利·科尔（Henry Cole）以及维多利亚女王的丈夫阿尔伯特（Albert）亲王。')],'inferred','来源只作领衔陈述'),
],'来源把他与科尔并列为博览会改革者群体的领头人。'))

# 6 以科技转化资源的观念
U_.append(U('idea','theory','context','idea-industrial-resource-conversion-ch09','以科技转化资源的工业观念',
'来源对英国工业产量增长方式的解释：不靠消耗更多自然资源，而靠科技与机械转化资源。本条只记来源所述。',[
 F('idea_statement','这些产量并不是以消耗更多的自然资源实现的，而是运用先进的科学技术和机械设备将所掌握的资源转化为可用的材料和产品',[('S0004','这些产量并不是以消耗更多的自然资源实现的，而是运用先进的科学技术和机械设备将所掌握的资源转化为可用的材料和产品。')]),
 F('context','英国已经成为世界领先的工业强国',[('S0004','当时，英国已经成为世界领先的工业强国')]),
 F('research_boundary','本条只记来源对增长方式的解释，不把这一解释推广为普遍规律',[('S0004','仅考虑原材料一项，就消耗了世界三分之二的煤炭')],'inferred','来源只作英国个案陈述'),
],'来源把这一观念与英国的资源消耗数据并列陈述。'))

# 7 燃煤污染
U_.append(U('event','disruption','context','event-coal-smog-pollution-ch09','燃煤引发的严重城市污染',
'来源所述英国城市因燃煤蒸汽动力而出现的严重空气污染。本条只记来源所述。',[
 F('event_type','燃煤引发的严重城市空气污染',[('S0004','从而引发了严重污染。')]),
 F('date_range','来源未给明确起止',[],'not_found',scope='来源本段只描述污染状态，未给起止年月'),
 F('cause','煤炭燃烧产生的煤烟被排放到城市空气中',[('S0004','煤炭燃烧产生的煤烟被排放到城市空气中')]),
 F('process','工厂运营所需的蒸汽动力来自于燃煤烧水',[('S0004','工厂运营所需的蒸汽动力来自于燃煤烧水')]),
 F('result','家庭和工厂的烟囱吐出浓烟，遮挡住很多城市上空的阳光',[('S0004','家庭和工厂的烟囱吐出浓烟，遮挡住很多城市上空的阳光')]),
 F('research_boundary','本条只记来源所述的污染成因与现象，不记治理措施',[('S0004','英国几乎没有采取任何环保措施')],'inferred','来源只作状态陈述'),
],'来源把污染与英国工业领先并列陈述，未作因果判断。'))

# 8 艺术与制造特选委员会
U_.append(U('institution','agency','context','institution-select-committee-ch09','艺术与制造特选委员会',
'1835年英国政府为应对法国出口产品威胁而成立，调查英国设计问题。本卡只记来源所述。',[
 F('official_name','艺术与制造特选委员会（Select Committee on Arts and Manufactures）',[('S0008','成立了艺术与制造特选委员会（Select Committee on Arts and Manufactures）')]),
 F('founded','1835年',[('S0008','1849年提请召开世界博览会的决议实际要追溯到1835年，当时的英国政府感受到法国出口产品对于本国经济的威胁，于是成立了艺术与制造特选委员会')]),
 F('founders','英国政府',[('S0008','当时的英国政府感受到法国出口产品对于本国经济的威胁，于是成立了艺术与制造特选委员会')]),
 F('key_persons','来源未列委员名单',[],'not_found',scope='来源本段只记成立缘由与宗旨'),
 F('research_boundary','本卡只记成立缘由与宗旨，不记全部调查记录',[('S0008','希望“在本国的民众（特别是制造业群体）中征询传播艺术知识和设计原则的最佳方法”')],'inferred','来源只引宗旨'),
],'来源把1849年的世博会决议追溯到该委员会。'))

# 9 设计学校
U_.append(U('institution','school','subject','institution-design-schools-ch09','设计学校',
'特选委员会建议所促成的新式学校，培养设计师而非艺术家。本卡只记来源所述。',[
 F('official_name','设计学校',[('S0010','设计学校的成立也许是特选委员会调查与建议所能实现的最重要成就')]),
 F('founded','1837年',[('S0010','1837年，第一所设计学校建成开班')]),
 F('founders','特选委员会',[('S0010','设计学校的成立也许是特选委员会调查与建议所能实现的最重要成就')]),
 F('locations','伦敦',[('S0010','他明确强调其位于伦敦的学校把重点放在装饰设计上')]),
 F('research_boundary','本卡只记首校成立与教学取向，不记各分校沿革',[('S0010','主要教授绘画课程')],'inferred','来源另段才述分校'),
],'来源称其为特选委员会最重要的成就。'))

# 10 装饰品艺术
U_.append(U('term','concept','context','term-ornamental-art-ch09','装饰品艺术',
'学院派对设计的命名，来源记其与室内艺术的区分之争。本条只记来源所述。',[
 F('term_original','ornamental art',[('S0010','（ornamental art）')]),
 F('term_zh','装饰品艺术',[('S0010','“装饰品艺术”（ornamental art）')]),
 F('definition','学院派对于设计的命名',[('S0010','“装饰品艺术”（ornamental art）这一学院派对于设计的命名')]),
 F('scope_note','与传统室内艺术区分开来',[('S0010','关于如何将“装饰品艺术”（ornamental art）这一学院派对于设计的命名与传统的室内艺术区分开来')]),
 F('term_type','concept',[('S0010','这一学院派对于设计的命名')],'inferred','依来源所述类别'),
 F('research_boundary','本条只记词义与区分问题，不记争论全程',[('S0010','他们进行过长时间的讨论。')],'inferred','来源只作概述'),
],'来源把这场命名争论放在设计学校课程设计的语境中。'))

# 11 装饰规则
U_.append(U('term','concept','context','term-grammar-of-ornament-ch09','装饰规则',
'设计学校辩论中产生的概念，指可用于产品设计的装饰性元素合集。本条只记来源所述。',[
 F('term_original','grammar of ornament',[('S0010','（grammar of ornament）')]),
 F('term_zh','装饰规则',[('S0010','“装饰规则”（grammar of ornament）')]),
 F('definition','一系列可用于产品设计的装饰性元素的合集',[('S0010','它指的是一系列可用于产品设计的装饰性元素的合集。')]),
 F('scope_note','与欧文·琼斯的《装饰法则》书名区分：此处指辩论中产生的概念',[('S0010','这场辩论中产生了“装饰规则”（grammar of ornament）的概念')],'inferred','来源两处分别叙述概念与书名'),
 F('term_type','concept',[('S0010','这场辩论中产生了“装饰规则”（grammar of ornament）的概念')],'inferred','依来源所述类别'),
 F('research_boundary','本条只记概念在来源中的定义，不推及后世用法',[('S0010','如果设计师在这个概念下进行产品和艺术创造，那么就会被称作装饰设计师。')],'inferred','来源只作派生称谓'),
],'来源把它与“装饰设计师”的称谓联系起来。'))

# 12 威廉·戴斯
U_.append(U('person','educator','actor','person-dyce-ch09','威廉·戴斯',
'伦敦设计学校的著名教师与艺术家，强调装饰设计。本卡只记来源所述。',[
 F('name_original','William Dyce',[('S0010','威廉·戴斯（William Dyce, 1806—1864年）')]),
 F('birth_death','1806—1864年',[('S0010','威廉·戴斯（William Dyce, 1806—1864年）')]),
 F('professional_roles','著名教师和艺术家',[('S0010','威廉·戴斯（William Dyce, 1806—1864年）是一位著名教师和艺术家')]),
 F('major_works','其伦敦学校把重点放在装饰设计上',[('S0010','他明确强调其位于伦敦的学校把重点放在装饰设计上，而非其他。')]),
 F('teaching','伦敦的设计学校',[('S0010','他明确强调其位于伦敦的学校把重点放在装饰设计上')]),
 F('research_boundary','本卡只记其教学取向，不记全部作品',[('S0020','联系了一批广受尊敬的学院派画家和雕塑家，如威廉·戴斯')],'inferred','来源另段只列名'),
],'来源以他说明设计学校的教学重点。'))

# 13 女子设计学校
U_.append(U('institution','school','subject','institution-female-school-of-design-ch09','女子设计学校',
'1843年在伦敦开学的政府下设女子设计学校。本卡只记来源所述。',[
 F('official_name','女子设计学校',[('S0011','一所政府下设的女子设计学校于 1843 年在伦敦开学')]),
 F('founded','1843年',[('S0011','一所政府下设的女子设计学校于 1843 年在伦敦开学')]),
 F('locations','伦敦',[('S0011','一所政府下设的女子设计学校于 1843 年在伦敦开学')]),
 F('key_persons','范尼·麦克兰',[('S0011','校长是艺术家范尼·麦克兰（Fanny Mclan, 1814—1897 年）')]),
 F('workforce','45 位来自英国中上流社会的年轻女性',[('S0011','45 位来自英国中上流社会的年轻女性在一间教室中工作和学习。')]),
 F('research_boundary','本卡只记开办、校长与学生构成，不记后续校史',[('S0011','此后两年，这里变成了中产及以上阶 层妇女的私立学校')],'inferred','来源只作后续简述'),
],'来源把它与学生谋求谋生手艺的愿望联系起来。'))

# 14 范尼·麦克兰
U_.append(U('person','educator','actor','person-fanny-mclan-ch09','范尼·麦克兰',
'女子设计学校校长、艺术家，1857年被迫离职。本卡只记来源所述。',[
 F('name_original','Fanny Mclan',[('S0011','范尼·麦克兰（Fanny Mclan, 1814—1897 年）')]),
 F('birth_death','1814—1897 年',[('S0011','范尼·麦克兰（Fanny Mclan, 1814—1897 年）')]),
 F('professional_roles','艺术家',[('S0011','校长是艺术家范尼·麦克兰')]),
 F('major_works','担任女子设计学校校长',[('S0011','直到 1857 年疑似被迫离职之前，麦克兰一直担任校长职位。')]),
 F('employers','女子设计学校',[('S0011','校长是艺术家范尼·麦克兰')]),
 F('research_boundary','本卡只记其校长身份与离职，不记其艺术作品',[('S0011','直到 1857 年疑似被迫离职之前')],'inferred','来源只作任职陈述'),
],'来源对其离职用了“疑似被迫”的限定，本卡照录。'))

# 15 公办设计学校分校
U_.append(U('institution','school','subject','institution-design-school-branches-ch09','公办设计学校分校',
'1842至1852年间在工业城市设立的分校网络。本卡只记来源所述。',[
 F('official_name','公办分校',[('S0012','总共有 21 家公办分校')]),
 F('founded','1842 到 1852 年间',[('S0012','1842 到 1852 年间，总共有 21 家公办分校')]),
 F('locations','曼彻斯特、伯明翰、谢菲尔德、纽卡斯尔、考文垂、利兹和其他城市',[('S0012','在曼彻斯特（Manchester）、伯明翰（Birmingham）、谢菲尔德（Sheffield）、纽卡斯尔（Newcastle）、考文垂（Coventry）、利兹（Leeds）和其他城市创立或捐建成立')]),
 F('workforce','21 家',[('S0012','总共有 21 家公办分校')]),
 F('research_boundary','本卡只记分校数量、城市与学生构成，不记各校单独沿革',[('S0012','这些学校的学生包括了夜校工人以及他们的孩子。')],'inferred','来源只作总体陈述'),
],'来源指出女生参加课程时经常遭到男性歧视。'))

# 16 理查德·瑞德格瑞福
U_.append(U('person','designer','actor','person-redgrave-ch09','理查德·瑞德格瑞福',
'学院派画家，参与萨默利艺术产品公司并设计马克杯。本卡只记来源所述。',[
 F('name_original','Richard Redgrave',[('S0020','理查德·瑞德格瑞福（Richard Redgrave, 1804—1888年）')]),
 F('birth_death','1804—1888年',[('S0020','理查德·瑞德格瑞福（Richard Redgrave, 1804—1888年）')]),
 F('professional_roles','学院派画家',[('S0020','联系了一批广受尊敬的学院派画家和雕塑家，如威廉·戴斯、理查德·瑞德格瑞福（Richard Redgrave, 1804—1888年）')]),
 F('major_works','为萨默利艺术产品公司设计马克杯；负责洗礼仪式杯具原创图纸',[('S0022','瑞德格瑞福1848年为萨默利艺术产品公司设计的马克杯'),('S0021','理查德·瑞德格瑞福负责原创图纸的绘制。')]),
 F('research_boundary','本卡只记其为公司所做的两类工作，不记全部作品',[('S0032','艺术家理查德·瑞德格瑞福作为杂志主编')],'inferred','来源另段才述主编身份'),
],'来源以他说明艺术家与制造商合作的两种方式。'))

# 17 约翰·考克特·霍斯利
U_.append(U('person','designer','actor','person-horsley-ch09','约翰·考克特·霍斯利',
'为第一张圣诞节贺卡设计插图的艺术家。本卡只记来源所述。',[
 F('name_original','John Callcott Horsley',[('S0015','约翰·考克特·霍斯利（John Callcott Horsley, 1817—1903年）')]),
 F('birth_death','1817—1903年',[('S0015','约翰·考克特·霍斯利（John Callcott Horsley, 1817—1903年）')]),
 F('professional_roles','艺术家',[('S0015','并由艺术家约翰·考克特·霍斯利（John Callcott Horsley, 1817—1903年）设计插图。')]),
 F('major_works','第一张圣诞节贺卡的插图',[('S0015','他还制作了第一张圣诞节贺卡，并由艺术家约翰·考克特·霍斯利（John Callcott Horsley, 1817—1903年）设计插图。')]),
 F('research_boundary','本卡只记这张贺卡的插图工作，不记其全部作品',[('S0015','引发了一些争议。')],'inferred','来源只作争议陈述'),
],'来源指出插图因儿童喝酒画面引发争议。'))

# 18 第一张圣诞贺卡
U_.append(U('work','graphic','subject','work-first-christmas-card-ch09','第一张圣诞节贺卡',
'科尔化名制作的贺卡，由霍斯利设计插图。本卡只记来源所述。',[
 F('object_type','圣诞节贺卡',[('S0015','他还制作了第一张圣诞节贺卡')]),
 F('designers','约翰·考克特·霍斯利',[('S0015','并由艺术家约翰·考克特·霍斯利（John Callcott Horsley, 1817—1903年）设计插图')]),
 F('title_original','来源未给题名',[],'not_found',scope='来源本段只记制作与插图者'),
 F('materials','来源未给材料',[],'not_found',scope='来源本段只记制作与插图者'),
 F('instance_boundary','本卡指来源所述的第一张圣诞节贺卡这一设计对象，不推及后续贺卡',[('S0015','他还制作了第一张圣诞节贺卡')],'inferred','来源用“第一张”限定'),
 F('research_boundary','本卡只记制作者、插图者及插图争议，不记存世情况',[('S0015','由于插图展示了一个儿童喝酒的画面，引发了一些争议。')],'inferred','来源只作争议陈述'),
],'来源把它与科尔不满儿童书籍质量一事并列叙述。'))

# 19 科尔茶具
U_.append(U('work','ceramic','subject','work-cole-tea-service-ch09','科尔日用茶具',
'科尔1846年为艺术协会竞赛设计的素白骨瓷茶具，由明顿生产。本卡只记来源所述。',[
 F('object_type','日用茶具',[('S0019','他在1846年为参加艺术协会（Society of Arts）举办的竞赛而设计的日用茶具')]),
 F('materials','素白色骨瓷',[('S0019','在对茶壶、碗、杯子、碟子和奶壶的素白色骨瓷设计上')]),
 F('designers','亨利·科尔',[('S0019','科尔唯一的作品是他在1846年为参加艺术协会（Society of Arts）举办的竞赛而设计的日用茶具')]),
 F('design_date','1846年',[('S0019','他在1846年为参加艺术协会（Society of Arts）举办的竞赛而设计的日用茶具')]),
 F('manufacturers','明顿',[('S0019','科尔说服了著名的瓷器制造商明顿（Minton）以他为名生产这套茶具')]),
 F('design_rationale','体现出他崇尚简约的理念和风格',[('S0019','体现出他崇尚简约的理念和风格。')]),
 F('markings','作为茶壶把手的公羊羊头造型以及作为壶嘴的另一种动物头造型',[('S0019','茶具的主要装饰元素是，作为茶壶把手的公羊羊头造型以及作为壶嘴的另一种动物头造型。')]),
 F('instance_boundary','本卡指科尔设计的这套茶具，不推及明顿其他产品',[('S0019','科尔说服了著名的瓷器制造商明顿（Minton）以他为名生产这套茶具')],'inferred','来源指单套设计'),
 F('research_boundary','本卡只记材料、年份、制造商与装饰，不记烧制工艺',[('S0019','科尔在装饰艺术上没有接受过训练')],'inferred','来源只作背景说明'),
],'来源以它作为科尔在艺术制造领域唯一的作品。'))

# 20 萨默利艺术产品公司
U_.append(U('institution','firm','subject','institution-summerly-art-manufactures-ch09','萨默利艺术产品公司',
'1847年科尔创建的英国最早的设计公司之一，聚集艺术家与制造商。本卡只记来源所述。',[
 F('official_name','萨默利艺术产品公司（Summerly\'s Art Manufactures）',[('S0020','萨默利艺术产品公司（Summerly\'s Art Manufactures）')]),
 F('founded','1847年',[('S0020','1847年，科尔创建了英国最早的设计公司之一')]),
 F('founders','亨利·科尔',[('S0020','1847年，科尔创建了英国最早的设计公司之一——萨默利艺术产品公司')]),
 F('key_persons','威廉·戴斯、理查德·瑞德格瑞福以及约翰·贝尔',[('S0020','联系了一批广受尊敬的学院派画家和雕塑家，如威廉·戴斯、理查德·瑞德格瑞福（Richard Redgrave, 1804—1888年）以及约翰·贝尔（John')]),
 F('production_lines','花瓶、陶土罐、盛面包的盘子、面包切片刀、台灯、衣帽架、洗礼仪式杯具以及书信架、刷握盒与墨水台',[('S0021','生产出了花瓶、陶土罐、盛面包的盘子、面包切片刀、台灯、衣帽架、洗礼仪式杯具以及书信架、刷握盒与墨水台等用具。')]),
 F('research_boundary','本卡只记创办、参与者与产品类别，不记公司经营数据',[('S0022','相较于制造商身份，他更像是一个设计推动者。')],'inferred','来源只作角色判断'),
],'来源把科尔定位为中间人而非制造商。'))

# 21 简约设计 against 历史折中
U_.append(U('idea','polemic','context','idea-simple-design-vs-historicism-ch09','简约设计反对历史风格混搭',
'科尔倾向简约设计，反对同时代制造商混搭历史风格的花哨设计。本条只记来源所述。',[
 F('idea_statement','倾向于进行简约的设计，而非当时的大多数制造商混搭杂糅的埃及风格、哥特式、文艺复兴风格、巴洛克或洛可可风格的花哨设计',[('S0022','他倾向于进行简约的设计，而非当时的大多数制造商混搭杂糅的埃及风格、哥特式、文艺复兴风格、巴洛克或洛可可风格的花哨设计。')]),
 F('proponents','科尔',[('S0022','科尔遵循了18世纪的英国制造商的开明传统')]),
 F('context','科尔遵循了18世纪的英国制造商的开明传统',[('S0022','科尔遵循了18世纪的英国制造商的开明传统')]),
 F('research_boundary','本条只记来源所述的取向，不记其理论化表述',[('S0022','深知必须生产有品位的产品来与对手们竞争。')],'inferred','来源只作动机陈述'),
],'来源把这一取向与出口竞争联系起来。'))

# 22 瑞德格瑞福马克杯
U_.append(U('work','ceramic','subject','work-redgrave-mug-ch09','瑞德格瑞福马克杯',
'瑞德格瑞福1848年为萨默利公司设计的马克杯，1865年才投入生产。本卡只记来源所述。',[
 F('object_type','马克杯',[('S0022','瑞德格瑞福1848年为萨默利艺术产品公司设计的马克杯')]),
 F('designers','理查德·瑞德格瑞福',[('S0022','瑞德格瑞福1848年为萨默利艺术产品公司设计的马克杯')]),
 F('design_date','1848年',[('S0022','瑞德格瑞福1848年为萨默利艺术产品公司设计的马克杯')]),
 F('manufacturers','萨默利艺术产品公司',[('S0022','瑞德格瑞福1848年为萨默利艺术产品公司设计的马克杯')]),
 F('production_method','在1865年才投入生产',[('S0022','在1865年才投入生产')]),
 F('markings','浮雕天使的装饰元素',[('S0022','加入了浮雕天使的装饰元素')]),
 F('materials','来源未给材料',[],'not_found',scope='来源本段只记设计、生产与装饰'),
 F('instance_boundary','本卡指该设计版本，不推及实际投产的各件实物',[('S0022','这件产品很可能只是他设计出的版本之一。')],'inferred','来源用“版本之一”限定'),
 F('research_boundary','本卡只记设计年份、投产年份与装饰，不记销售情况',[('S0022','这与科尔所欣赏的简约设计理念相违背')],'inferred','来源只作观念对照'),
],'来源用它说明瑞德格瑞福自己的装饰观念与科尔不同。'))

# 23 装饰是结构的一部分
U_.append(U('idea','principle','context','idea-ornament-as-structure-ch09','装饰是产品结构的一部分',
'瑞德格瑞福的装饰观念：装饰应是产品结构的一部分而非附属物。本条只记来源所述。',[
 F('idea_statement','装饰应当是产品结构的一部分，而非它的附属物',[('S0022','他认为装饰应当是产品结构的一部分，而非它的附属物。')]),
 F('proponents','理查德·瑞德格瑞福',[('S0022','瑞德格瑞福1848年为萨默利艺术产品公司设计的马克杯')]),
 F('critiques','这与科尔所欣赏的简约设计理念相违背',[('S0022','这与科尔所欣赏的简约设计理念相违背')]),
 F('research_boundary','本条只记该观念在来源中的表述，不记其后续影响',[('S0022','也与瑞德格瑞福自己的装饰观念不一致')],'inferred','来源只作观念对照'),
],'来源以马克杯的浮雕天使装饰作为这一观念的对照案例。'))

# 24 艺术协会竞赛
U_.append(U('event','competition','context','event-society-of-arts-competition-ch09','艺术协会竞赛',
'1846年艺术协会举办、科尔以茶具参赛的竞赛。本条只记来源所述。',[
 F('event_type','艺术协会举办的竞赛',[('S0019','艺术协会（Society of Arts）举办的竞赛')]),
 F('date_range','1846年',[('S0019','他在1846年为参加艺术协会（Society of Arts）举办的竞赛而设计的日用茶具')]),
 F('participants','亨利·科尔',[('S0019','科尔唯一的作品是他在1846年为参加艺术协会（Society of Arts）举办的竞赛而设计的日用茶具')]),
 F('process','为参加艺术协会举办的竞赛而设计的日用茶具',[('S0019','为参加艺术协会（Society of Arts）举办的竞赛而设计的日用茶具')]),
 F('outputs','日用茶具',[('S0019','为参加艺术协会（Society of Arts）举办的竞赛而设计的日用茶具')]),
 F('research_boundary','本条只记参赛事实与产物，不记评奖结果',[('S0019','后来的销售情况非常理想。')],'inferred','来源另述销售'),
],'来源把它作为科尔在艺术制造领域唯一作品的由来。'))

# 25 工业品质危机
U_.append(U('event','disruption','context','event-industrial-quality-crisis-ch09','行会没落后的工业品质危机',
'来源所述18世纪中叶行会没落后英国制造业品质下降的状况。本条只记来源所述。',[
 F('event_type','行会没落给英国产业管理留下真空',[('S0008','18世纪中叶，行会的没落给英国产业管理留下了一片真空')]),
 F('date_range','18世纪中叶',[('S0008','18世纪中叶，行会的没落给英国产业管理留下了一片真空')]),
 F('cause','行会的没落',[('S0008','18世纪中叶，行会的没落给英国产业管理留下了一片真空')]),
 F('process','制造商们抛弃了对产品的质量保证，追求在尽可能短的时间内实现更高的产量',[('S0008','制造商们抛弃了对产品的质量保证，追求在尽可能短的时间内实现更高的产量。')]),
 F('result','英国产能过快的增长已经难以保证工业制造具备传统工匠手工制品所独有的品质',[('S0009','英国产能过快的增长已经难以保证工业制造具备传统工匠手工制品所独有的品质。')]),
 F('research_boundary','本条只记来源所述的品质危机，不记行会制度全貌',[('S0009','例如，手 工制造的陶瓷、银器或家具中文雅精致的品位就很难在工厂制造中实现。')],'inferred','来源只作举例'),
],'来源用它解释特选委员会成立的背景。'))

# 26 设计教育培养设计师
U_.append(U('idea','principle','context','idea-design-education-for-designers-ch09','设计学校培养设计师而非艺术家',
'来源所述设计学校的培养目标与教学方式。本条只记来源所述。',[
 F('idea_statement','设计学校的成立目的在于培养设计师，而不是像传统艺术学院一样培养艺术家',[('S0010','其目的在于培养设计师，而不是像传统艺术学院一样培养艺术家。')]),
 F('proponents','特选委员会',[('S0010','设计学校的成立也许是特选委员会调查与建议所能实现的最重要成就')]),
 F('applications','老师们也尽量选取具有一定历史价值的产品代替传统的人体模特进行教学',[('S0010','老师们也尽量选取具有一定历史价值的产品代替传统的人体模特进行教学。')]),
 F('research_boundary','本条只记来源所述的培养目标和教学方式，不记课程设置全貌',[('S0010','主要教授绘画课程')],'inferred','来源只作课程概述'),
],'来源把培养目标与选用历史产品作教具并列陈述。'))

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
    import os
    p=f'sources/{DOC}/extract/batch-01.json'
    os.makedirs(os.path.dirname(p),exist_ok=True)
    json.dump({'doc_id':DOC,'batch':'batch-01','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

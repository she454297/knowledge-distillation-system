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

# 1 约翰·肯普·斯塔里
U_.append(U('person','designer','subject','person-starley-ch09','约翰·肯普·斯塔里',
'现代自行车原型“漫游者”的设计者。本卡只记来源所述。',[
 F('name_original','John Kemp Starley',[('S0069','约翰·肯普·斯塔里（John Kemp Starley, 1854—1901 年）')]),
 F('birth_death','1854—1901 年',[('S0069','约翰·肯普·斯塔里（John Kemp Starley, 1854—1901 年）')]),
 F('professional_roles','现代自行车原型的设计者',[('S0069','现代自行车的原型，由约翰·肯普·斯塔里（John Kemp Starley, 1854—1901 年）设计的“漫游者”（the Rover）')],'inferred','依来源所述设计行为'),
 F('major_works','“漫游者”；“安全漫游者”',[('S0069','由约翰·肯普·斯塔里（John Kemp Starley, 1854—1901 年）设计的“漫游者”（the Rover）'),('S0069','在 1885 年推出“安全漫游者”自行车（the Rover Safety）取代了“便士法辛车”')]),
 F('research_boundary','本卡只记其与自行车原型相关的设计，不记其全部产品',[('S0069','小型工坊中独立的机械师是不能算作设计师的')],'inferred','来源只作身份讨论'),
],'来源把他设计的“漫游者”称为现代自行车的原型。'))

# 2 约翰·斯塔里
U_.append(U('person','entrepreneur','context','person-john-starley-ch09','约翰·斯塔里',
'纺织机械制造商，1876年申请第一辆三轮车专利并投入生产。本卡只记来源所述。',[
 F('name_original','John Starley',[('S0069','他的叔叔约翰·斯塔里（John Starley，生卒年不详）')]),
 F('professional_roles','纺织机械制造商',[('S0069','他的叔叔约翰·斯塔里（John Starley，生卒年不详）是一位纺织机械制造商')]),
 F('major_works','1876年申请第一辆三轮车的专利并投入生产',[('S0069','在 1876 年申请了第一辆三轮车的专利并投入生产。')]),
 F('research_boundary','本卡只记其三轮车专利与制造身份，不记其亲属关系详情',[('S0069','他的叔叔约翰·斯塔里')],'inferred','来源只作亲属说明'),
],'来源以他说明高轮车之前的三轮车尝试。'))

# 3 便士法辛车
U_.append(U('work','vehicle','context','work-penny-farthing-ch09','便士法辛车',
'斯塔里制造的前轮较大的两轮车，因轮子像便士与法辛硬币并置而得名。本卡只记来源所述。',[
 F('object_type','两轮车',[('S0069','所以他开始制造一种比高轮车更安全的两轮车')]),
 F('title_original','penny farthing',[('S0069','“便士法辛车”（penny farthing）')]),
 F('structure_joint','虽说新设计中前轮还是比后轮大，但前后轮的尺寸已经趋于一致；脚踏板被焊在车子的前轮上',[('S0069','虽说新设计中前轮还是比后轮大，但前后轮的尺寸已经趋于一致。'),('S0069','脚踏板被焊在车子的前轮上')]),
 F('design_rationale','由于高轮车巨大的前轮和高座椅使得骑行非常不安全',[('S0069','由于高轮车巨大的前轮和高座椅使得骑行非常不安全')]),
 F('instance_boundary','本卡指该车型设计，不推及后续各型号',[('S0069','这就是人们所知的“便士法辛车”')],'inferred','来源指车型'),
 F('research_boundary','本卡只记来源所述的结构与安全动机，不记全部机械细节',[('S0069','它的轮子看起来就像是英国硬币“便士”（penny）和“法辛”（farthing）被放在一起')],'inferred','来源只作名称解释'),
],'来源把它作为从高轮车到安全自行车之间的过渡车型。'))

# 4 安全漫游者自行车
U_.append(U('work','vehicle','subject','work-rover-safety-bicycle-ch09','“安全漫游者”自行车',
'斯塔里与萨顿公司1885年推出的自行车，以相似轮子、靠背座椅、车把和铰链为特点。本卡只记来源所述。',[
 F('object_type','自行车',[('S0069','在 1885 年推出“安全漫游者”自行车（the Rover Safety）')]),
 F('title_original','the Rover Safety',[('S0069','“安全漫游者”自行车（the Rover Safety）')]),
 F('designers','约翰·肯普·斯塔里',[('S0069','现代自行车的原型，由约翰·肯普·斯塔里（John Kemp Starley, 1854—1901 年）设计的“漫游者”（the Rover）')],'inferred','来源把两款车同归于其设计'),
 F('manufacturers','斯塔里与萨顿公司',[('S0069','坐落在考文垂的斯塔里与萨顿公司（Starley & Sutton）在 1885 年推出“安全漫游者”自行车')]),
 F('design_date','1885 年',[('S0069','在 1885 年推出“安全漫游者”自行车（the Rover Safety）')]),
 F('structure_joint','前后相似的轮子、靠背座椅、车把以及一根连接了前后轮的铰链',[('S0069','新车的代表性特点主要有：前后相似的轮子、靠背座椅、车把以及一根连接了前后轮的铰链（图 9.05）。')]),
 F('design_rationale','取代了“便士法辛车”',[('S0069','在 1885 年推出“安全漫游者”自行车（the Rover Safety）取代了“便士法辛车”。')]),
 F('instance_boundary','本卡指该车型设计，不推及其广告或后续改型',[('S0069','在 1885 年推出“安全漫游者”自行车（the Rover Safety）')],'inferred','来源指车型'),
 F('research_boundary','本卡只记推出年、厂商与结构特点，不记销售数据',[('S0069','新车的代表性特点主要有：')],'inferred','来源只列特点'),
],'来源以它取代“便士法辛车”说明安全车型的确立。'))

# 5 邓禄普充气轮胎
U_.append(U('work','product','context','work-dunlop-pneumatic-tyre-ch09','邓禄普充气轮胎',
'1888年贝尔法斯特的J. B. 邓禄普发明的充气轮胎。本卡只记来源所述。',[
 F('object_type','充气轮胎',[('S0069','J. B. 邓禄普（J. B. Dunlop, 1840—1921 年）发明的充气轮胎。')]),
 F('designers','J. B. 邓禄普',[('S0069','1888 年贝尔法斯特（Belfast）的 J. B. 邓禄普（J. B. Dunlop, 1840—1921 年）发明的充气轮胎。')]),
 F('design_date','1888 年',[('S0069','1888 年贝尔法斯特（Belfast）的 J. B. 邓禄普')]),
 F('materials','来源未给材料',[],'not_found',scope='来源本段只记发明者与年份'),
 F('instance_boundary','本卡指该项发明，不推及其后续产品',[('S0069','后来的改进还包括轻质车架以及')],'inferred','来源把它列为后续改进'),
 F('research_boundary','本卡只记发明者、年份与地点，不记轮胎构造',[('S0069','贝尔法斯特（Belfast）')],'inferred','来源只作地点说明'),
],'来源把它列为自行车的一项后续改进。'))

# 6 斯塔里与萨顿公司
U_.append(U('institution','firm','context','institution-starley-and-sutton-ch09','斯塔里与萨顿公司',
'坐落在考文垂的自行车制造商，1885年推出“安全漫游者”。本卡只记来源所述。',[
 F('official_name','斯塔里与萨顿公司（Starley & Sutton）',[('S0069','斯塔里与萨顿公司（Starley & Sutton）')]),
 F('locations','考文垂',[('S0069','坐落在考文垂的斯塔里与萨顿公司')]),
 F('founded','来源未给成立年份',[],'not_found',scope='来源本段只记其推出车型'),
 F('production_lines','自行车',[('S0069','在 1885 年推出“安全漫游者”自行车（the Rover Safety）')]),
 F('research_boundary','本卡只记地点与推出车型，不记公司沿革',[('S0069','在 1885 年推出')],'inferred','来源只作单次推出陈述'),
],'来源把它与诺丁汉的雷利公司并列为竞争厂商。'))

# 7 “安全漫游者”广告
U_.append(U('work','graphic','context','work-rover-advertisement-ch09','“安全漫游者”自行车广告',
'1885年“安全漫游者”自行车广告，列出厂商与价目表信息。本卡只记来源所述。',[
 F('object_type','自行车广告',[('S0076','图 9.05: “安全浸游者” 自行车，广告，1885 年。')]),
 F('title_original','Safer than any Tricycle, faster and easier than any Bicycle ever made.',[('S0071','Safer than any Tricycle, faster and easier than any Bicycle ever made.')]),
 F('design_date','1885 年',[('S0076','图 9.05: “安全浸游者” 自行车，广告，1885 年。')]),
 F('markings','MANUFACTURED BY STARLEY & SUTTON, METEOR WORKS, WEST ORCHARD, COVENTRY, ENGLAND.',[('S0073','STARLEY & SUTTON,'),('S0074','METEOR WORKS, WEST ORCHARD, COVENTRY, ENGLAND.')]),
 F('designers','来源未记设计者',[],'not_found',scope='来源只给广告图版文字'),
 F('instance_boundary','本卡指该幅广告图版，不推及车型本身',[('S0076','自行车，广告，1885 年。')],'inferred','来源指单幅广告'),
 F('research_boundary','本卡只记图版可读文字与年份，不记排版设计分析',[('S0075','Price Lists of "Meteer," "Rover," "Deepatch," and "Sociable" Bicycle, and Tricycles, and the "Coventry Chair," Illustrated, free as application')],'inferred','来源只作图版转录'),
],'来源保留了广告中的英文原文与厂商地址。'))

# 8 泰晤士钢铁与造船公司
U_.append(U('institution','firm','subject','institution-thames-ironworks-ch09','泰晤士钢铁与造船公司',
'1857年成立的英国造船厂，设计建造商用船只与皇家海军战船。本卡只记来源所述。',[
 F('official_name','泰晤士钢铁与造船公司（Thames Ironworks and Ship Building Company）',[('S0080','泰晤士钢铁与造船公司（Thames Ironworks and Ship Building Company）')]),
 F('founded','1857年',[('S0080','泰晤士钢铁与造船公司（Thames Ironworks and Ship Building Company）成立于1857年')]),
 F('locations','来源未给厂址',[],'not_found',scope='来源本段未记所在城市'),
 F('production_lines','商用船只以及皇家海军的新式战船',[('S0080','设计建造了很多商用船只以及皇家海军的新式战船。')]),
 F('workforce','大批的木工、接合工、铁匠、画工和船帆索具装配工',[('S0080','由大批的木工、接合工、铁匠、画工和船帆索具装配工相互配合将船只制造出来。')]),
 F('research_boundary','本卡只记成立年、产品与工种分工，不记全部建造记录',[('S0080','船厂的组织类似于大型工厂，由相互独立的不同部门协同工作')],'inferred','来源只作组织概述'),
],'来源以其组织方式说明大型工厂式的造船分工。'))

# 9 勇士号
U_.append(U('work','vehicle','context','work-hms-warrior-ch09','英国皇家海军舰艇“勇士号”',
'1860年海军部下达的首项生产任务，铁制船身的三桅帆船。本卡只记来源所述。',[
 F('object_type','英国皇家海军舰艇',[('S0081','英国皇家海军舰艇“勇士号”（HMS Warrior）')]),
 F('title_original','HMS Warrior',[('S0081','“勇士号”（HMS Warrior）')]),
 F('design_date','1860年',[('S0081','英国海军部对造船厂下达的第一项生产任务是1860年的英国皇家海军舰艇“勇士号”')]),
 F('manufacturers','泰晤士钢铁与造船公司',[('S0081','英国海军部对造船厂下达的第一项生产任务是1860年的英国皇家海军舰艇“勇士号”')],'inferred','来源以“造船厂”承接上段'),
 F('structure_joint','一艘铁制船身的三桅帆船',[('S0081','这是一艘铁制船身的三桅帆船')]),
 F('instance_boundary','本卡指该舰，不推及后续舰艇',[('S0081','英国皇家海军舰艇“勇士号”（HMS Warrior）')],'inferred','来源指单舰'),
 F('research_boundary','本卡只记年份与船体形式，不记服役史',[('S0081','“勇士号”和“牛头人号”的成功引来世界各地的海军舰船订单')],'inferred','来源只作评价'),
],'来源称其成功引来世界各地的海军舰船订单。'))

# 10 牛头人号
U_.append(U('work','vehicle','context','work-hms-minotaur-ch09','英国皇家海军舰艇“牛头人号”',
'1863年的英国皇家海军舰艇，四百英尺长并配备后膛装填加农炮。本卡只记来源所述。',[
 F('object_type','英国皇家海军舰艇',[('S0081','英国皇家海军舰艇“牛头人号”（HMS Minotaur）')]),
 F('title_original','HMS Minotaur',[('S0081','“牛头人号”（HMS Minotaur）')]),
 F('design_date','1863年',[('S0081','紧接着的是1863年的英国皇家海军舰艇“牛头人号”（HMS Minotaur）')]),
 F('dimensions','四百英尺长',[('S0081','这是一艘四百英尺长并且配备了后膛装填加农炮的舰船。')]),
 F('structure_joint','配备了后膛装填加农炮',[('S0081','这是一艘四百英尺长并且配备了后膛装填加农炮的舰船。')]),
 F('instance_boundary','本卡指该舰，不推及同型其他舰',[('S0081','英国皇家海军舰艇“牛头人号”（HMS Minotaur）')],'inferred','来源指单舰'),
 F('research_boundary','本卡只记年份、长度与武备，不记服役史',[('S0081','紧接着的是1863年')],'inferred','来源只作时间衔接'),
],'来源把它与“勇士号”并列为引来海外订单的成功舰艇。'))

# 11 绝伦号
U_.append(U('work','vehicle','context','work-sans-pareil-ch09','“绝伦号”',
'1890年完工的皇家海军舰艇，装配两门111吨16.25英寸炮。本卡只记来源所述。',[
 F('object_type','皇家海军舰艇',[('S0081','1890年完工的“绝伦号”（Sans Pareil）')]),
 F('title_original','Sans Pareil',[('S0081','“绝伦号”（Sans Pareil）')]),
 F('design_date','1890年完工',[('S0081','造船厂还为皇家海军建造了1890年完工的“绝伦号”（Sans Pareil）')]),
 F('structure_joint','装配了跨时代的重型火炮；装载了两门111吨16.25英寸炮',[('S0081','装配了跨时代的重型火炮。“绝伦号”装载了两门111吨16.25英寸炮')]),
 F('instance_boundary','本卡指该舰，不推及其他舰艇',[('S0081','“绝伦号”（Sans Pareil）')],'inferred','来源指单舰'),
 F('research_boundary','本卡只记完工年与火炮口径，不记服役史',[('S0081','直到第一次世界大战结束之前都是英国战船上口径最大的火炮。')],'inferred','来源只作评价'),
],'来源称其火炮在一战结束前都是英国战船上口径最大的。'))

# 12 敷岛号
U_.append(U('work','vehicle','context','work-shikishima-ch09','“敷岛号”',
'泰晤士钢铁公司为日本海军建造的第一艘战列舰，1898年下水。本卡只记来源所述。',[
 F('object_type','战列舰',[('S0081','是日本的第一艘战列舰')]),
 F('title_original','Shikishima',[('S0081','“敷岛号”（Shikishima）')]),
 F('manufacturers','泰晤士钢铁公司',[('S0081','泰晤士钢铁公司还为日本海军建造了多艘战船')]),
 F('design_date','1898年下水',[('S0081','于1898年下水。')]),
 F('instance_boundary','本卡指日本的第一艘战列舰这一艘，不推及后续战舰',[('S0081','“敷岛号”（Shikishima）是日本的第一艘战列舰')],'inferred','来源指单舰'),
 F('research_boundary','本卡只记建造方、下水年与地位，不记技术参数',[('S0081','为日本海军建造了多艘战船')],'inferred','来源只作数量概述'),
],'来源以它说明英国船厂承接的海外海军订单。'))

# 13 阿姆斯特朗公司
U_.append(U('institution','firm','subject','institution-armstrong-ch09','W. G. 阿姆斯特朗公司',
'1847年成立，原为液压机器制造厂，19世纪90年代把海军舰船纳入军备产品。本卡只记来源所述。',[
 F('official_name','W. G. 阿姆斯特朗公司（W. G. Armstrong）',[('S0082','W. G. 阿姆斯特朗公司（W. G. Armstrong）')]),
 F('founded','1847年',[('S0082','该公司成立于1847年，原先是一家生产液压机器的机械制造厂')]),
 F('production_lines','液压机器；海军舰船；从复枪到110吨重战船火炮的军事装备',[('S0082','原先是一家生产液压机器的机械制造厂'),('S0082','在19世纪90年代把海军舰船纳入自己的军备产品生产范围'),('S0085','还推出了从来复枪到110吨重战船火炮等多类型的军事装备产品。')]),
 F('key_persons','来源未记创办人姓名以外的经营者',[],'not_found',scope='来源本段只记公司与产品'),
 F('research_boundary','本卡只记成立年、业务沿革与产品范围，不记公司财务',[('S0082','成立不久即受到英国军队委托改')],'inferred','来源跨块叙述'),
],'来源称它是泰晤士钢铁公司的竞争对手。'))

# 14 阿姆斯特朗后膛装填加农炮
U_.append(U('work','tool','subject','work-armstrong-gun-ch09','阿姆斯特朗后膛装填野战加农炮',
'1859年生产，可从钢制炮筒发射榴霰弹、霰弹或开花弹。本卡只记来源所述。',[
 F('object_type','后膛装填野战加农炮',[('S0085','阿姆斯特朗公司成功生产出一门后膛装填野战加农炮')]),
 F('manufacturers','阿姆斯特朗公司',[('S0085','到1859年，阿姆斯特朗公司成功生产出一门后膛装填野战加农炮')]),
 F('design_date','1859年',[('S0085','到1859年，阿姆斯特朗公司成功生产出一门后膛装填野战加农炮')]),
 F('structure_joint','它可以从钢制炮筒发射榴霰弹、霰弹或开花弹',[('S0085','它可以从钢制炮筒发射榴霰弹、霰弹或开花弹（图9.06）。')]),
 F('distribution','从日本到美国，世界各处的军队竞相购买这种火炮',[('S0085','从日本到美国，世界各处的军队竞相购买这种火炮。')]),
 F('instance_boundary','本卡指该门炮的型号，不推及公司其他军备',[('S0085','成功生产出一门后膛装填野战加农炮')],'inferred','来源用“一门”'),
 F('research_boundary','本卡只记年份、炮筒与弹药类型，不记弹道数据',[('S0085','在19世纪末，该公司在弹道和抛射剂上的深入研究为其赢得了声誉')],'inferred','来源只作声誉说明'),
],'来源称美国内战时期南北双方都向其购买军火。'))

# 15 印刷业变革观念
U_.append(U('idea','theory','context','idea-industrial-print-revolution-ch09','工业革命下的印刷业变革',
'来源所述印刷业变革的两个方面：新式设备引进与印刷品需求膨胀。本条只记来源所述。',[
 F('idea_statement','印刷业的变革因素包括两个方面：第一，新式印刷设备的引进；第二，当时对于印刷品的需求巨大',[('S0087','印刷业的变革因素包括两个方面：第一，新式印刷设备的引进'),('S0087','第二，当时对于印刷品的需求巨大，如报纸和期刊、传单和大型墙体海报等。')]),
 F('context','与英国所有的贸易一样，印刷业也深受工业革命的影响',[('S0087','与英国所有的贸易一样，印刷业也深受工业革命的影响')]),
 F('arguments','消费文化在社会服务和制造业商品总量的成熟推动了印刷需求的膨胀；城市生活的扩张支撑了消费文化的发展',[('S0087','消费文化 在社会服务和制造业商品总量的成熟推动了印刷需求的膨胀。'),('S0087','城市生活的扩张则支撑了消费文化的发展')]),
 F('research_boundary','本条只记来源所述的两方面变革，不记印刷技术全史',[('S0087','更广的受教育渠道促进了总体教育水平的提升')],'inferred','来源只作条件补充'),
],'来源把广告视为19世纪下半叶联系商家与消费者的纽带。'))

# 16 斯坦霍普印刷机
U_.append(U('term','object_type','context','term-stanhope-press-ch09','斯坦霍普印刷机',
'来源所列新式印刷设备之一。本条只记来源所述。',[
 F('term_original','斯坦霍普印刷机',[('S0087','特别是斯坦霍普印刷机')]),
 F('term_zh','斯坦霍普印刷机',[('S0087','特别是斯坦霍普印刷机')]),
 F('definition','来源所列的新式印刷设备之一',[('S0087','新式印刷设备的引进，特别是斯坦霍普印刷机')]),
 F('scope_note','与柯尼希团队的蒸汽平版印刷机并列',[('S0087','以及后来柯尼希（Koenig）团队发明的蒸汽平版印刷机')]),
 F('term_type','object_type',[('S0087','新式印刷设备的引进，特别是斯坦霍普印刷机')],'inferred','依来源所述类别'),
 F('research_boundary','本条只记该设备在来源中的定位，不记机器构造',[('S0087','使得短时期完成印刷任务成为可能')],'inferred','来源只作效果陈述'),
],'来源把新式设备与需求并列为印刷业变革的两因素。'))

# 17 纹章字型
U_.append(U('work','typeface','context','work-heraldic-typeface-ch09','纹章字型',
'1881年卡斯隆铸造厂生产、借鉴中世纪字型设计的字型。本卡只记来源所述。',[
 F('object_type','字型',[('S0089','卡斯隆铸造厂生产的纹章（Heraldic）字型')]),
 F('title_original','Heraldic',[('S0089','纹章（Heraldic）字型')]),
 F('manufacturers','卡斯隆铸造厂',[('S0089','1881年卡斯隆铸造厂生产的纹章（Heraldic）字型')]),
 F('design_date','1881年',[('S0089','1881年卡斯隆铸造厂生产的纹章（Heraldic）字型')]),
 F('design_rationale','借鉴了中世纪的字型设计',[('S0089','纹章（Heraldic）字型即借鉴了中世纪的字型设计。')]),
 F('instance_boundary','本卡指该字型设计，不推及卡斯隆其他字型',[('S0089','卡斯隆铸造厂生产的纹章（Heraldic）字型')],'inferred','来源指单款字型'),
 F('research_boundary','本卡只记年份、厂商与借鉴来源，不记字形谱系',[('S0089','这些设计不仅在字体上加入过度的花体字或复杂的装饰')],'inferred','来源只作总体评价'),
],'来源以它说明字型设计中怪异的复古倾向。'))

# 18 威廉·皮克林
U_.append(U('person','entrepreneur','context','person-pickering-ch09','威廉·皮克林',
'19世纪40年代策动卡斯隆古体字复兴运动的出版商。本卡只记来源所述。',[
 F('name_original','William Pickering',[('S0090','威廉·皮克林（William Pickering, 1796—1854年）')]),
 F('birth_death','1796—1854年',[('S0090','威廉·皮克林（William Pickering, 1796—1854年）')]),
 F('professional_roles','出版商',[('S0090','出版商威廉·皮克林（William Pickering, 1796—1854年）')]),
 F('major_works','策动卡斯隆古体字的复兴运动',[('S0090','出版商威廉·皮克林（William Pickering, 1796—1854年）策动了卡斯隆古体字的复兴运动')]),
 F('research_boundary','本卡只记其复古取向，不记其出版目录',[('S0090','并将其广泛应用在宗教书籍中。')],'inferred','来源只作应用说明'),
],'来源以他说明卡斯隆古体字在宗教书籍中的流行。'))

# 19 卡斯隆古体字复兴
U_.append(U('idea','polemic','context','idea-caslon-revival-ch09','卡斯隆古体字复兴运动',
'皮克林策动的古体字复兴，将其应用于宗教书籍与篇章标题。本条只记来源所述。',[
 F('idea_statement','策动了卡斯隆古体字的复兴运动，并将其广泛应用在宗教书籍中',[('S0090','策动了卡斯隆古体字的复兴运动，并将其广泛应用在宗教书籍中。')]),
 F('proponents','威廉·皮克林',[('S0090','出版商威廉·皮克林（William Pickering, 1796—1854年）策动了卡斯隆古体字的复兴运动')]),
 F('applications','将这种字体用到了篇章开头和标题上；其他宗教读物出版商也加入了这个队伍',[('S0090','并将这种字体用到了篇章开头和标题上。其他宗教读物出版商也加入了这个队伍。')]),
 F('research_boundary','本条只记该复兴运动在来源中的陈述，不记全部参与者',[('S0090','在出版量巨大的图书印刷中，卡斯隆古体字是一种流行的字型。')],'inferred','来源只作流行说明'),
],'来源把它与米勒和理查德古都铎黑体字的复古现象并列。'))

# 20 《伦敦新闻画报》
U_.append(U('publication','journal','subject','publication-illustrated-london-news-ch09','《伦敦新闻画报》',
'自1842年开始每周发行的带插图周刊，成为图片新闻业标杆。本卡只记来源所述。',[
 F('title_original','《伦敦新闻画报》（The Illustrated London News）',[('S0091','《伦敦新闻画报》（The Illustrated London News）')]),
 F('publication_type','带插图周刊',[('S0091','《伦敦新闻画报》却无疑是这座城市的第一份带插图周刊')]),
 F('year_range','自1842年开始实现每周发行',[('S0091','自1842年开始实现每周发行（图9.07）。')]),
 F('editorial_stance','采用了一种更为激进的大规模发行方法',[('S0091','《伦敦新闻画报》（The Illustrated London News）采用了一种更为激进的大规模发行方法')]),
 F('illustrations','这是人们第一次深入运用木刻印版和木刻活字技术来印制多幅图片和文字信息',[('S0091','这是人们第一次深入运用木刻印版和木刻活字技术来印制多幅图片和文字信息。')]),
 F('contents','发行初期，主要内容是英国社会生活，但是最终演变成出版社把艺术家们送往世界各地采集的当地新闻',[('S0091','发行初期，《画报》的主要内容是英国社会生活，但是最终演变成出版社把艺术家们送往世界各地采集的当地新闻。')]),
 F('research_boundary','本卡只记刊行、插图技术与内容演变，不记各期目录',[('S0091','就成了研究19世纪伦敦人审视自己、观察世界的一份重要视觉档案。')],'inferred','来源只作评价'),
],'来源称它成为大西洋两岸图片新闻业的标杆。'))

# 21 《泰晤士报》
U_.append(U('publication','journal','context','publication-the-times-ch09','《泰晤士报》',
'来源以它作为采用最新印刷技术却拒绝图片排版的报纸代表。本卡只记来源所述。',[
 F('title_original','《泰晤士报》',[('S0091','在所有报纸中，《泰晤士报》持续领跑整个行业')]),
 F('publication_type','报纸',[('S0091','在所有报纸中')],'inferred','依来源所述类别'),
 F('year_range','来源未给创刊年',[],'not_found',scope='来源本段只记其排版取向'),
 F('editorial_stance','它采用最新的印刷技术，然而其排版方法仍然保守，拒绝在头版和广告中使用图片',[('S0091','它采用最新的印刷技术，然而其排版方法仍然保守，拒绝在头版和广告中使用图片。')]),
 F('research_boundary','本卡只记来源所述的排版取向，不记其历史沿革',[('S0091','持续领跑整个行业')],'inferred','来源只作评价'),
],'来源以它与《伦敦新闻画报》形成保守与激进的对照。'))

# 22 《便士杂志》
U_.append(U('publication','journal','context','publication-penny-magazine-ch09','《便士杂志》',
'1832年至1846年发行的伦敦第一份周刊出版物。本卡只记来源所述。',[
 F('title_original','《便士杂志》（Penny Magazine）',[('S0091','《便士杂志》（Penny Magazine）')]),
 F('publication_type','周刊出版物',[('S0091','伦敦的第一份周刊出版物是发行于1832年至1846年的《便士杂志》')]),
 F('year_range','1832年至1846年',[('S0091','发行于1832年至1846年的《便士杂志》（Penny Magazine）')]),
 F('research_boundary','本卡只记刊行年份与地位，不记内容目录',[('S0091','伦敦的第一份周刊出版物')],'inferred','来源只作地位说明'),
],'来源把它与《伦敦新闻画报》作先后对照。'))

# 23 木刻雕版制作组装线
U_.append(U('procedure','printing','subject','procedure-wood-engraving-assembly-line-ch09','木刻雕版制作组装线',
'由画报对图片的快速需求催生的分工式木刻工序。本条只记来源所述。',[
 F('action_name','木刻雕版制作组装线',[('S0092','这推动了木刻雕版制作组装线的诞生。')]),
 F('purpose','大量的图画需要快速处理并赶在大众市场发行前完成所有工作',[('S0092','大量的图画需要快速处理并赶在大众市场发行前完成所有工作')]),
 F('inputs','大量的图画',[('S0092','大量的图画需要快速处理')]),
 F('steps','木刻工必须深化自己的专业技能，与其他工匠一起合作完成最终产品',[('S0092','他们必须深化自己的专业技能，与其他工匠一起合作完成最终产品。')]),
 F('outputs','最终产品',[('S0092','与其他工匠一起合作完成最终产品。')]),
 F('division_of_labour','木刻工再不能像托马斯·比威克当时那样控制整个绘画与雕刻工序',[('S0092','木刻工再不能像托马斯·比威克当时那样控制整个绘画与雕刻工序')]),
 F('research_boundary','本条只记该工序的成因与分工，不记具体雕刻步骤',[('S0092','图书出版业的情况则不太一样')],'inferred','来源只作行业对照'),
],'来源对比图书出版业有更多时间准备草稿的情况。'))

# 24 艺术总监
U_.append(U('term','professional_role','subject','term-art-director-ch09','艺术总监',
'因每周画报出版需要而出现的、负责整个出版流程的新职位。本条只记来源所述。',[
 F('term_original','艺术总监',[('S0093','这就引出了艺术总监这一需要 负责整个出版流程的新职位。')]),
 F('term_zh','艺术总监',[('S0093','这就引出了艺术总监这一需要 负责整个出版流程的新职位。')]),
 F('definition','需要负责整个出版流程的新职位',[('S0093','这就引出了艺术总监这一需要 负责整个出版流程的新职位。')]),
 F('first_attested','早在1848年，一位匿名英国出版商开始使用“艺术总监”的职位名来招聘全职员工',[('S0093','只知道早在1848年，一位匿名英国出版商开始使用“艺术总监”的职位名来招聘全职员工')]),
 F('scope_note','艺术总监职位是如何演变成一门专业目前仍不清楚',[('S0093','艺术总监职位是如何演变成一门专业目前仍不清楚')]),
 F('term_type','professional_role',[('S0093','这就引出了艺术总监这一需要 负责整个出版流程的新职位。')],'inferred','依来源所述类别'),
 F('research_boundary','本条只记该职位在来源中的定义与最早记载，不记其现代职责',[('S0093','相当数量的杂志将“艺术编辑”（ArtEditor）一职放置在发行人一栏')],'inferred','来源只作别称说明'),
],'来源还提到“艺术编辑”一职及其工作内容未可知。'))

# 25 《十九世纪工业艺术》
U_.append(U('publication','book','context','publication-industrial-art-ch09','《十九世纪工业艺术》',
'怀亚特的两卷作品集，1851至1853年分部出版，收录水晶宫博览会产品图片。本卡只记来源所述。',[
 F('title_original','《十九世纪工业艺术》（The Industrial Art of the Nineteenth Century）',[('S0094','《十九世纪工业艺术》（The Industrial Art of the Nineteenth Century）')]),
 F('publication_type','两卷的作品集',[('S0094','这是一套两卷的作品集')]),
 F('year_range','1851年到1853年被分部出版',[('S0094','这套书在1851年到1853年被分部出版')]),
 F('authors_editors','马修·迪格比·怀亚特',[('S0094','马修·迪格比·怀亚特（Matthew Digby Wyatt）的《十九世纪工业艺术》')]),
 F('contents','收录了水晶宫博览会的产品图片',[('S0094','收录了水晶宫博览会的产品图片。')]),
 F('illustrations','20名艺术家组成的队伍在博览会上绘出展品；平版印刷工解构图画，将其转印到石质平板上后付印',[('S0094','20名艺术家组成的队伍在博览会上绘出展品'),('S0094','之后，平版印刷工解构图画，将其转印到石质平板上后付印。')]),
 F('research_boundary','本卡只记出版年、卷数与图像生产流程，不记各分部目录',[('S0094','成为评估水晶宫博览会展品的一个无价宝库。')],'inferred','来源只作评价'),
],'来源称其彩色雕版比博览会目录的木刻雕版更生动。'))

# 26 马修·迪格比·怀亚特
U_.append(U('person','designer','context','person-wyatt-ch09','马修·迪格比·怀亚特',
'《十九世纪工业艺术》的编者，维持整套出版流程并处理绘图、印刷和排版细节。本卡只记来源所述。',[
 F('name_original','Matthew Digby Wyatt',[('S0094','马修·迪格比·怀亚特（Matthew Digby Wyatt）')]),
 F('professional_roles','维持出版流程并处理绘图、印刷与排版细节者',[('S0094','怀亚特维持着整个生产流程的正常运转，同时也要自己处理绘图、印刷和排版的细节问题。')],'inferred','依来源所述工作'),
 F('major_works','《十九世纪工业艺术》',[('S0094','马修·迪格比·怀亚特（Matthew Digby Wyatt）的《十九世纪工业艺术》')]),
 F('research_boundary','本卡只记该书相关工作，不记其建筑作品',[('S0094','怀亚特使用的彩色雕版在展现产品上更为生动')],'inferred','来源只作图像评价'),
],'来源以他说明艺术总监掌控全程的必要性。'))

# 27 墙体公共展示空间
U_.append(U('idea','principle','context','idea-wall-poster-public-space-ch09','城市墙体作为公共展示空间',
'来源所述城市建筑墙体成为广告海报展示空间的现象。本条只记来源所述。',[
 F('idea_statement','城市建筑的墙体成为新的公共展示空间——上面放置了木刻版、木刻雕版或平版印刷的广告海报来吸引公众购买产品或服务',[('S0120','城市建筑的墙体成为新的公共展示空间——上面放置了木刻版、木刻雕版或平版印刷的广告海报来吸引公众购买产品或服务。')]),
 F('applications','其中一些海报达到了36张单开纸的幅度，人们不得不分块印制，再在墙上拼接组成一幅巨大的图像',[('S0120','其中一些海报达到了36张单开纸的幅度，人们不得不分块印制，再在墙上拼接组成一幅巨大的图像。')]),
 F('key_terms','大型字体由经验丰富的工匠专门制作，或者从特殊的活字铸造厂定制购买',[('S0120','大型字体由经验丰富的工匠专门制作，或者从特殊的活字铸造厂定制购买。')]),
 F('research_boundary','本条只记来源所述的墙体展示现象，不记广告法规',[('S0120','城市建筑的墙体成为新的公共展示空间——上面放置了木刻版、木刻雕版或平版印刷的广告海报来吸引公众购买产品或服务。')],'inferred','来源前文跨块'),
],'来源把它与广告业迎合公众对图片阅读需求相连。'))

# 28 《白衣女郎》海报
U_.append(U('work','graphic','context','work-woman-in-white-poster-ch09','《白衣女郎》木刻雕版海报',
'弗雷德里克·沃克为威尔基·柯林斯改编剧绘制的宣传画，第一份由皇家学院艺术家创作的海报。本卡只记来源所述。',[
 F('object_type','木刻雕版海报',[('S0126','图 9.09：弗雷德里克·沃克，《白衣女郎》，木刻雕版海报，1871 年。')]),
 F('title_original','The Woman in White',[('S0128','《白衣女郎》(The Woman in White)改编剧绘制的宣传画')]),
 F('designers','弗雷德里克·沃克',[('S0128','克·沃克（Frederick Walker, 1840—1875年）是一个例外')]),
 F('design_date','1871 年',[('S0126','木刻雕版海报，1871 年。')]),
 F('manufacturers','另有人制作了海报的木刻雕版',[('S0128','之后另有人制作了海报的木刻雕版。')]),
 F('instance_boundary','本卡指该幅海报，不推及沃克其他作品',[('S0126','《白衣女郎》，木刻雕版海报，1871 年。')],'inferred','来源指单幅'),
 F('research_boundary','本卡只记作者、年份与制作方式，不记全部图像细节',[('S0128','这是第一份由皇家学院（Royal Academy）艺术家创作的海报。')],'inferred','来源只作地位说明'),
],'来源称这是第一份由皇家学院艺术家创作的海报。'))

# 29 皮尔斯肥皂《泡泡》海报
U_.append(U('work','graphic','context','work-pears-soap-bubbles-poster-ch09','皮尔斯肥皂《泡泡》海报',
'皮尔斯公司购入米莱斯绘画《泡泡》后加上公司名制成的宣传海报。本卡只记来源所述。',[
 F('object_type','宣传海报',[('S0129','皮尔斯公司在购入这幅画之后将公司名添加上去制成宣传海报')]),
 F('title_original','Bubbles',[('S0129','绘画《泡泡》（Bubbles）')]),
 F('designers','约翰·埃弗雷特·米莱斯爵士',[('S0129','他们从约翰·埃弗雷特·米莱斯爵士（Sir John Everett Millais）那里购买了一幅内容感性的绘画《泡泡》（Bubbles）')]),
 F('manufacturers','皮尔斯肥皂公司',[('S0129','皮尔斯肥皂（Pears Soap）公司就是这种保守做法的典型代表')]),
 F('design_date','1888 年',[('S0133','图 9.10：约翰·埃弗雷特·米莱斯，《皮尔斯公司的肥皂》，海报，1888 年。')]),
 F('markings','上面绘着一个小男孩拿着一只陶土管吹肥皂泡的场景',[('S0129','上面绘着一个小男孩拿着一只陶土管吹肥皂泡的场景。')]),
 F('instance_boundary','本卡指该幅海报，不推及该画在其他广告中的使用',[('S0129','而且还将这幅画用在广告中，登载于《伦敦新闻画报》上。')],'inferred','来源另述广告使用'),
 F('research_boundary','本卡只记画作来源、加工方式与用途，不记销售效果',[('S0129','这种保守做法的典型代表')],'inferred','来源只作评价'),
],'来源以它说明广告商购买学院派绘画后加上文字的保守做法。'))

# 30 贝格斯塔夫兄弟
U_.append(U('institution','studio','subject','institution-beggarstaff-brothers-ch09','贝格斯塔夫兄弟',
'威廉·尼古尔森与詹姆斯·普莱德组成的画家组合，1894至1899年合作制作简约风格海报。本卡只记来源所述。',[
 F('official_name','贝格斯塔夫兄弟（Beggarstaff Brothers）',[('S0131','“贝格斯塔夫兄弟”（Beggarstaff Brothers）')]),
 F('founded','1894年到1899年的合作期间',[('S0131','从1894年到1899年的合作期间')]),
 F('key_persons','威廉·尼古尔森、詹姆斯·普莱德',[('S0131','威廉·尼古尔森（William Nicholson, 1872—1949年）和他的内弟詹姆斯·普莱德（James Pryde, 1866—1941年')]),
 F('production_lines','为剧场、博览会和商业产品制作各种海报',[('S0131','他们为剧场、博览会和商业产品制作各种海报，但是总量不大。')]),
 F('research_boundary','本卡只记合作期、成员与产品类别，不记每位成员独立作品',[('S0131','虽然贝格斯塔夫兄弟的设计并不是都能付诸印刷')],'inferred','来源只作印刷限定'),
],'来源称其被印刷的作品立即在海内外设计师圈产生巨大影响。'))

# 31 朗特里可可海报
U_.append(U('work','graphic','subject','work-rowntree-cocoa-poster-ch09','朗特里可可海报',
'1895年贝格斯塔夫兄弟为朗特里可可公司设计的海报，已成商业艺术标志。本卡只记来源所述。',[
 F('object_type','海报',[('S0131','贝格斯塔夫兄弟为朗特里可可公司（Rowntree Cocoa）设计的海报')]),
 F('designers','贝格斯塔夫兄弟',[('S0131','后者的代表作是1895年贝格斯塔夫兄弟为朗特里可可公司（Rowntree Cocoa）设计的海报')]),
 F('manufacturers','朗特里可可公司',[('S0131','为朗特里可可公司（Rowntree Cocoa）设计的海报')]),
 F('design_date','1895年',[('S0131','后者的代表作是1895年贝格斯塔夫兄弟为朗特里可可公司（Rowntree Cocoa）设计的海报')]),
 F('markings','其内容是一杯浓热的可可和三位具有上层阶级特征的人形简图',[('S0131','其内容是一杯浓热的可可和三位具有上层阶级特征的人形简图（彩图28）。')]),
 F('design_rationale','三个人形简图中的服饰代表了不同的历史时期，可可和人物之间的关系映射了三 个人对于可可的价值取向，暗示了朗特里公司高质量的传统',[('S0131','三个人形简图中的服饰代表了不同的历史时期，可可和人物之间的关系映射了三 个人对于可可的价值取向，暗示了朗特里公司高质量的传统。')]),
 F('instance_boundary','本卡指该幅海报，不推及兄弟二人其他作品',[('S0131','贝格斯塔夫兄弟为朗特里可可公司（Rowntree Cocoa）设计的海报')],'inferred','来源指单幅'),
 F('research_boundary','本卡只记年份、委托方、画面与寓意，不记印刷数量',[('S0131','它已经成为商业艺术的一个标志')],'inferred','来源只作评价'),
],'来源称其人物简化为图形碎片与素白背景预示了下世纪海报的简洁趋势。'))

# 32 达德利·哈迪
U_.append(U('person','designer','context','person-dudley-hardy-ch09','达德利·哈迪',
'来源提到的海报设计师，其海报在伦敦街头更为常见。本卡只记来源所述。',[
 F('name_original','Dudley Hardy',[('S0131','达德利·哈迪（Dudley Hardy, 1866—1922年）')]),
 F('birth_death','1866—1922年',[('S0131','达德利·哈迪（Dudley Hardy, 1866—1922年）')]),
 F('professional_roles','海报设计师',[('S0131','达德利·哈迪（Dudley Hardy, 1866—1922年）设计的海报在伦敦街头更为常见')],'inferred','依来源所述设计行为'),
 F('major_works','在伦敦街头更为常见的海报',[('S0131','设计的海报在伦敦街头更为常见')]),
 F('research_boundary','本卡只记来源所述的街头常见程度，不记具体作品',[('S0131','但更为流行的是法国海报设计师朱尔斯·谢雷')],'inferred','来源只作流行对照'),
],'来源将其与法国海报设计师谢雷作流行程度对照。'))

# 33 朱尔斯·谢雷
U_.append(U('person','designer','context','person-cheret-ch09','朱尔斯·谢雷',
'来源提到的法国海报设计师。本卡只记来源所述。',[
 F('name_original','Jules Chéret',[('S0131','朱尔斯·谢雷（Jules Chéret）')]),
 F('professional_roles','法国海报设计师',[('S0131','法国海报设计师朱尔斯·谢雷（Jules Chéret）')]),
 F('major_works','来源未记具体作品',[],'not_found',scope='来源本段只记设计师身份与流行程度'),
 F('research_boundary','本卡只记身份与来源所作评价，不记其全部作品',[('S0131','但更为流行的是法国海报设计师朱尔斯·谢雷（Jules Chéret）的蹩脚设计。')],'inferred','来源只作评价'),
],'来源用“蹩脚设计”评价其作品，同时称其更为流行。'))

# 34 沃特·凯恩的海报偏见
U_.append(U('idea','polemic','context','idea-crane-poster-contempt-ch09','沃特·凯恩对海报的偏见',
'来源所述凯恩对海报庸俗特征的评述。本条只记来源所述。',[
 F('idea_statement','除非是形式简单的广告或者经过指导，海报这种事物本身就带有庸俗的特征',[('S0131','他在评述中指出除非是形式简单的广告或者经过指导，海报这种事物本身就带有庸俗的特征')]),
 F('proponents','沃特·凯恩',[('S0131','沃特·凯恩（Walter Crane）是一名活跃的图书插画师')]),
 F('critiques','这可能代表了其他艺术家的普遍观念',[('S0131','这可能代表了其他艺术家的普遍观念。')]),
 F('research_boundary','本条只记该评述及其限定，不记凯恩全部艺术主张',[('S0131','虽然凯恩蔑视海报这种形式')],'inferred','来源只作转折'),
],'来源以贝格斯塔夫兄弟的实践作为这一偏见的对照。'))

# 35 弗里斯《新连衣裙》广告
U_.append(U('work','graphic','context','work-new-frock-advertisement-ch09','《新连衣裙》阳光香皂广告',
'弗里斯学院派画作《新连衣裙》被改制成“阳光香皂”广告。本卡只记来源所述。',[
 F('object_type','广告',[('S0130','它展示了一位年轻女孩炫耀自己新衣服的情形。')]),
 F('title_original','The New Frock',[('S0130','《新连衣裙》（The New Frock）')]),
 F('designers','W.P.弗里斯',[('S0130','另一个实例是W.P.弗里斯（W.P.Frith）的学院派画作《新连衣裙》（The New Frock）')]),
 F('design_rationale','这幅画被重新制作成了“阳光香皂”（Sunlight Soap）的广告，只是在图画上直接加入了一句标语“真干净”（So Clean）',[('S0130','这幅画被重新制作成了“阳光香皂”（Sunlight Soap）的广告，只是在图画上直接加入了一句标语“真干净”（So Clean）。')]),
 F('instance_boundary','本卡指该幅广告，不推及原画其他用途',[('S0130','被重新制作成了“阳光香皂”（Sunlight Soap）的广告')],'inferred','来源指一次改制'),
 F('research_boundary','本卡只记原画、标语与用途，不记销售情况',[('S0130','英国广告商们由于没有意识到海报作为一种图形媒介所具有的美学价值')],'inferred','来源只作评价'),
],'来源以它说明广告商在画作上直接加标语的做法。'))

# 来源未记材料的 work 一律显式标 not_found，不把空白留给契约闸门
_mat = {
 'work-hms-warrior-ch09': ('铁制船身', [('S0081','这是一艘铁制船身的三桅帆船')]),
 'work-armstrong-gun-ch09': ('钢制炮筒', [('S0085','它可以从钢制炮筒发射榴霰弹、霰弹或开花弹')]),
}
for u in U_:
    if u['type']=='work' and not any(f['key']=='materials' for f in u['fields']):
        if u['id'] in _mat:
            v,q = _mat[u['id']]
            u['fields'].append(F('materials',v,q))
        else:
            u['fields'].append(F('materials','来源未给材料',[],'not_found',scope='来源本段未记材料'))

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
    p=f'sources/{DOC}/extract/batch-04.json'
    os.makedirs(os.path.dirname(p),exist_ok=True)
    json.dump({'doc_id':DOC,'batch':'batch-04','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

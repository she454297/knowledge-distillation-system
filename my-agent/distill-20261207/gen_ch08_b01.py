import json, sys, re
sys.path.insert(0,'tools')
from pipeline import norm_text

DOC='2026-design-history-ch08-industrial-revolution'
B={json.loads(l)['id']:json.loads(l)['text'] for l in open(f'sources/{DOC}/blocks.jsonl',encoding='utf-8')}

def F(key,value,quotes,state='stated',basis=None,scope=None):
    d={'key':key,'value':value,'state':state}
    if basis: d['basis']=basis
    if scope: d['scope']=scope
    d['evidence']=[{'block':b,'quote':q} for b,q in quotes]
    return d

def U(t,st,role,id,title,desc,fields,sig='',q=''):
    return {'admission':{'a1':True,'a2':True,'a3':True,'a4':True},'type':t,'sub_type':st,'role':role,
            'id':id,'title':title,'description':desc,'fields':fields,'relations':[],'significance':sig,'questions':q}

U_=[]
# 1 工业革命
U_.append(U('event','disruption','subject','event-industrial-revolution-ch08','工业革命','1760年至约1830年发源于英国的生产体系变革。本条只记来源所述。',[
 F('event_type','生产体系变革',[('S0003','工业革命对于大规模生产体系的建成发挥了重要作用')]),
 F('date_range','1760年至大约1830年',[('S0003','工业革命发源于英国，从1760年延续至大约1830年。')]),
 F('cause','新能源、可工业化应用的发明以及工厂生产系统共同作用',[('S0003','在新能源、可工业化应用的发明以及工厂生产系统的共同作用下，工业革命发源于英国')]),
 F('process','达比在高炉中用焦炭炼铁、煤炭生产与瓦特蒸汽机发明为关键事件',[('S0003','亚布拉罕·达比（Abraham Darby）首次在高炉中使用焦炭提炼铁矿石、煤炭生产以及詹姆斯·瓦特（James Watt）的蒸汽机发明是其间的关键事件。')]),
 F('result','建成大规模生产体系并最终传向世界各地',[('S0003','而这种生产体系最终传向了世界各地。')]),
 F('research_boundary','本条只记来源所述的起因、时段与关键事件，不记全部社会后果',[('S0003','“工业革命”一词的广泛应用源自历史学家阿诺尔德·汤因比（Arnold Toynbee）。')],'inferred','来源只作词源说明'),
]))

# 2 阿诺尔德·汤因比
U_.append(U('person','scholar','subject','person-toynbee-ch08','阿诺尔德·汤因比','“工业革命”一词广泛应用的来源历史学家。本卡只记来源所述。',[
 F('name_original','Arnold Toynbee',[('S0003','历史学家阿诺尔德·汤因比（Arnold Toynbee）')]),
 F('professional_roles','历史学家',[('S0003','“工业革命”一词的广泛应用源自历史学家阿诺尔德·汤因比')]),
 F('major_works','来源只记其为“工业革命”一词广泛应用的来源',[('S0003','“工业革命”一词的广泛应用源自历史学家阿诺尔德·汤因比（Arnold Toynbee）。')]),
 F('research_boundary','本卡只记词源，不记其全部著作',[('S0003','“工业革命”一词的广泛应用')],'inferred','来源只提此事'),
]))

# 3 亚布拉罕·达比
U_.append(U('person','craftsman','subject','person-darby-ch08','亚布拉罕·达比','首次在高炉中使用焦炭提炼铁矿石的英国铁匠。本卡只记来源所述。',[
 F('name_original','Abraham Darby',[('S0003','亚布拉罕·达比（Abraham Darby）首次在高炉中使用焦炭提炼铁矿石')]),
 F('professional_roles','铁匠',[('S0004','英国铁匠达比（1678—1717年）')]),
 F('major_works','首次在高炉中使用焦炭提炼铁矿石',[('S0003','亚布拉罕·达比（Abraham Darby）首次在高炉中使用焦炭提炼铁矿石')]),
 F('birth_death','1678—1717年',[('S0004','英国铁匠达比（1678—1717年）')]),
 F('research_boundary','本卡只记焦炭炼铁，不记其全部产业',[('S0004','1709年，什罗普郡煤溪谷（Coalbrookdale）的英国铁匠达比')],'inferred','来源只提此事'),
]))

# 4 托马斯·纽克曼
U_.append(U('person','engineer','subject','person-newcomen-ch08','托马斯·纽克曼','发明原始抽水机的铁匠和五金商。本卡只记来源所述。',[
 F('name_original','Thomas Newcomen',[('S0008','托马斯·纽克曼（Thomas Newcomen, 1663—1729年）')]),
 F('professional_roles','铁匠；五金商',[('S0008','作为一名铁匠和五金商，托马斯·纽克曼（Thomas Newcomen, 1663—1729年）')]),
 F('major_works','发明一种原始的抽水机',[('S0008','发明了一种原始的抽水机')]),
 F('birth_death','1663—1729年',[('S0008','（Thomas Newcomen, 1663—1729年）')]),
 F('research_boundary','本卡只记其抽水机与身份，不记其全部业务',[('S0008','之后经詹姆斯·瓦特（1736—1819年）改良成为一种性能更好的机器')],'inferred','来源只作改良衔接'),
]))

# 5 詹姆斯·瓦特
U_.append(U('person','engineer','subject','person-watt-ch08','詹姆斯·瓦特','改良纽克曼抽水机并与博尔顿合作推向市场的工程师。本卡只记来源所述。',[
 F('name_original','James Watt',[('S0008','詹姆斯·瓦特（1736—1819年）')]),
 F('professional_roles','蒸汽机改良者',[('S0008','之后经詹姆斯·瓦特（1736—1819年）改良成为一种性能更好的机器')],'inferred','来源述其改良'),
 F('major_works','改良纽克曼抽水机；与马修·博尔顿合作推向市场',[('S0008','之后经詹姆斯·瓦特（1736—1819年）改良成为一种性能更好的机器，并在与企业家马修·博尔顿（Mathew Boulton, 1728—1809年）合作下成功将其推向市场。')]),
 F('birth_death','1736—1819年',[('S0008','（1736—1819年）')]),
 F('research_boundary','本卡只记蒸汽机改良与推广，不记其全部发明',[('S0047','他和詹姆斯·瓦特在1775年成为合作伙伴，并于1782年将所有的精力和资源投入到蒸汽机的改良和销售中。')],'inferred','来源只作合作补述'),
]))

# 6 马修·博尔顿
U_.append(U('person','entrepreneur','subject','person-boulton-ch08','马修·博尔顿','伯明翰金属制品企业家，与瓦特合作推广蒸汽机。本卡只记来源所述。',[
 F('name_original','Mathew Boulton',[('S0008','马修·博尔顿（Mathew Boulton, 1728—1809年）')]),
 F('professional_roles','企业家',[('S0008','并在与企业家马修·博尔顿（Mathew Boulton, 1728—1809年）合作下成功将其推向市场。')]),
 F('major_works','与瓦特合作推广蒸汽机；在伯明翰生产镀金镀银产品；1766年与福瑟吉尔的工厂结合水车机械与劳动分工',[('S0008','并在与企业家马修·博尔顿（Mathew Boulton, 1728—1809年）合作下成功将其推向市场。'),('S0040','马修·博尔顿在伯明翰（Birmingham, 1728—1809年）生产各式镀金或镀银产品的公司'),('S0041','1766年，他与福瑟吉尔所办的工厂将水车驱动的省力机械与劳动分工结合起来，后者组织起600多名工人协同作业并明晰各自的分工。')]),
 F('birth_death','1728—1809年',[('S0008','（Mathew Boulton, 1728—1809年）')]),
 F('research_boundary','本卡只记其生产组织与合作，不记其全部产品线',[('S0042','公司尤其擅长在铜等廉价金属外镀银的工艺。')],'inferred','来源只举工艺'),
]))

# 7 珍妮纺纱机
U_.append(U('work','tool','subject','work-spinning-jenny-ch08','珍妮纺纱机','哈格里夫斯1764年发明、无需机械动力的纺纱机。本卡只记来源所述。',[
 F('object_type','纺纱机',[('S0009','1764年发明的珍妮纺纱机')]),
 F('designers','詹姆斯·哈格里夫斯',[('S0009','詹姆斯·哈格里夫斯（James Hargreave, 1720—1778年）1764年发明的珍妮纺纱机')]),
 F('design_date','1764年',[('S0009','1764年发明的珍妮纺纱机')]),
 F('design_rationale','不需要机械动力就能够让一个工人完成之前数个工人的工作',[('S0009','其意义不仅在于在转轮上添加几根纺锤，更在于它不需要机械动力就能够让一个工人完成之前数个工人的工作（图8.01）。')]),
 F('instance_boundary','本卡指珍妮纺纱机这一机型，不指某台实物',[('S0009','1764年发明的珍妮纺纱机')],'inferred','来源作机型叙述'),
 F('research_boundary','本卡只记发明者、年份与意义，不记机械构造',[('S0009','其意义不仅在于在转轮上添加几根纺锤')],'inferred','来源只作简述'),
]))

# 8 詹姆斯·哈格里夫斯
U_.append(U('person','craftsman','subject','person-hargreaves-ch08','詹姆斯·哈格里夫斯','1764年发明珍妮纺纱机的发明家。本卡只记来源所述。',[
 F('name_original','James Hargreave',[('S0009','詹姆斯·哈格里夫斯（James Hargreave, 1720—1778年）')]),
 F('professional_roles','发明家',[('S0009','数个新发明引发了生产力的一次巨大飞跃。首先是詹姆斯·哈格里夫斯')],'inferred','来源列为发明家'),
 F('major_works','1764年发明珍妮纺纱机',[('S0009','1764年发明的珍妮纺纱机')]),
 F('birth_death','1720—1778年',[('S0009','（James Hargreave, 1720—1778年）')]),
 F('research_boundary','本卡只记其珍妮纺纱机，不记其其他发明',[('S0009','其意义不仅在于在转轮上添加几根纺锤')],'inferred','来源只提此机'),
]))

# 9 理查德·阿克莱特
U_.append(U('person','entrepreneur','subject','person-arkwright-ch08','理查德·阿克莱特','发明水力纺纱机并经营纺织工厂的企业家。本卡只记来源所述。',[
 F('name_original','Richard Arkwright',[('S0009','理查德·阿克莱特（Richard Arkwright, 1732—1792年）')]),
 F('professional_roles','企业家；纺织工厂经营者',[('S0009','通过经营数个纺织工厂来供应各种纺织制品，他在纺织行业占据了龙头地位。')],'inferred','来源述其经营'),
 F('major_works','发明依靠水力驱动的水力纺纱机；经营数个纺织工厂',[('S0009','发明的依靠水力驱动的水力纺纱机更为高效。'),('S0009','通过经营数个纺织工厂来供应各种纺织制品，他在纺织行业占据了龙头地位。')]),
 F('birth_death','1732—1792年',[('S0009','（Richard Arkwright, 1732—1792年）')]),
 F('research_boundary','本卡只记其推广与经营，来源推测其未必是发明人',[('S0009','据推测，阿克莱特很可能不是纺织机械的发明人，但从应用推广上来说他是最成功的。')],'inferred','来源标明推测'),
]))

# 10 水力纺纱机
U_.append(U('work','tool','subject','work-water-frame-ch08','水力纺纱机','阿克莱特发明的依靠水力驱动的纺纱机。本卡只记来源所述。',[
 F('object_type','纺纱机',[('S0009','发明的依靠水力驱动的水力纺纱机更为高效。')]),
 F('designers','理查德·阿克莱特（来源推测其未必是发明人）',[('S0009','理查德·阿克莱特（Richard Arkwright, 1732—1792年）发明的依靠水力驱动的水力纺纱机更为高效。')]),
 F('power_source','水力驱动',[('S0009','依靠水力驱动的水力纺纱机更为高效。')]),
 F('instance_boundary','本卡指水力纺纱机这一机型，不指某台实物',[('S0009','水力纺纱机更为高效。')],'inferred','来源作机型叙述'),
 F('research_boundary','本卡只记动力与效率，不记机械构造',[('S0009','据推测，阿克莱特很可能不是纺织机械的发明人')],'inferred','来源标明推测'),
]))

# 11 威廉·布莱克
U_.append(U('person','critic','subject','person-blake-ch08','威廉·布莱克','对蒸汽动力与工厂持怀疑态度的诗人。本卡只记来源所述。',[
 F('name_original','William Blake',[('S0009','诗人威廉·布莱克（William Blake）')]),
 F('professional_roles','诗人',[('S0009','诗人威廉·布莱克（William Blake）对于新式蒸汽动力和应用该技术的工厂持怀疑态度')]),
 F('major_works','《新耶路撒冷》',[('S0009','他在《新耶路撒冷》（The New Jerusalem）中写道')]),
 F('research_boundary','本卡只记其对蒸汽与工厂的态度，不记其全部诗作',[('S0009','他在《新耶路撒冷》（The New Jerusalem）中写道，“黑暗的磨坊”正在改变“英国绿色怡人的国土”。')],'inferred','来源只引此句'),
]))

# 12 工厂体系
U_.append(U('idea','principle','subject','idea-factory-system-ch08','工厂体系的劳动分工','工厂扩张细化工作范围并降低工人技能要求。本条只记来源所述。',[
 F('idea_statement','工厂扩张不断将工人的工作范围进一步细化，促进人力和机械动力结合；机器替代人力使工人技能要求降低，工厂主产量要求更高',[('S0010','工厂扩张的规模，其不断地将工人的工作范围进一步细化，并促进了人力和机械动力的结合。'),('S0010','这导致工厂对于工人技能要求的降低，因此工作岗位也越发减少；机器为工厂提升了生产效率，工厂主对于产量的要求则变得更高。')]),
 F('research_boundary','本条只记来源所述分工与技能变化，不记各国劳动法',[('S0010','虽然最初劳动法的缺位导致儿童不是被送入学校接受教育，而是作为童工被送进工厂工作')],'inferred','来源只作背景'),
]))

# 13 亚当·斯密与国富论
U_.append(U('person','scholar','subject','person-adam-smith-ch08','亚当·斯密','1776年著《国富论》称自由市场为资本主义核心的政治经济学家。本卡只记来源所述。',[
 F('name_original','Adam Smith',[('S0011','亚当·斯密（Adam Smith）')]),
 F('professional_roles','政治经济学家',[('S0011','在其开创性的政治经济学著作《国富论》（The Wealth of Nations）中')],'inferred','来源述其著作性质'),
 F('major_works','《国富论》',[('S0011','1776年，亚当·斯密（Adam Smith）在其开创性的政治经济学著作《国富论》（The Wealth of Nations）中称赞自由市场是资本主义这一新经济体系的核心。')]),
 F('research_boundary','本卡只记其自由市场主张与基础设施观点，不记全部经济学说',[('S0011','斯密为雄心勃勃的企业化创新背书正名，肯定建设银行、工厂、运河和铁路等基础设施来促进生产和产品分配的必要性。')],'inferred','来源只述此书'),
]))

# 14 国富论
U_.append(U('publication','book','subject','publication-wealth-of-nations-ch08','《国富论》','亚当·斯密1776年的政治经济学著作。本卡只记来源所述。',[
 F('title_original','The Wealth of Nations',[('S0011','《国富论》（The Wealth of Nations）')]),
 F('publication_type','政治经济学著作',[('S0011','其开创性的政治经济学著作《国富论》（The Wealth of Nations）')]),
 F('year_range','1776年',[('S0011','1776年，亚当·斯密（Adam Smith）在其开创性的政治经济学著作《国富论》（The Wealth of Nations）中')]),
 F('contents','称赞自由市场是资本主义新经济体系的核心，肯定建设银行工厂运河铁路等基础设施',[('S0011','称赞自由市场是资本主义这一新经济体系的核心。'),('S0011','斯密为雄心勃勃的企业化创新背书正名，肯定建设银行、工厂、运河和铁路等基础设施来促进生产和产品分配的必要性。')]),
 F('research_boundary','本卡只记来源所述主张，不记全书章节',[('S0011','保持这样一个体系的稳定运行需要教育的进步和农业的重大改革')],'inferred','来源只作概述'),
]))

# 15 消费者市场与中产阶级
U_.append(U('culture','scene','subject','culture-consumer-market-ch08','英国消费者市场','由崛起中组成的消费者市场，品位跟风贵族皇室。本条只记来源所述。',[
 F('culture_type','场景',[('S0012','各种商品供应能力的极大提高与消费者市场的崛起相伴相生')],'inferred','来源以市场叙述'),
 F('period_range','工业化大生产的起始阶段',[('S0012','在工业化大生产的起始阶段，我们可以确定至少有五种类型')]),
 F('defining_traits','由能负担新衣物、家具或装饰物件的人群组成；新消费者群体由崛起的中产阶级组成，品位跟风贵族和皇室',[('S0012','而消费者市场由能够负担得起新衣物、家具或装饰物件的人群组成。'),('S0012','新消费者群体由崛起的中产阶级组成，其品位基本跟风于贵族和皇室。')]),
 F('research_boundary','本条只记市场构成与品位取向，不记消费统计',[('S0012','工厂系统并没有立即取代从中世纪 以来由行会孵育的手工艺生产系统')],'inferred','来源只作背景'),
]))

# 16 五种设计类型
U_.append(U('idea','theory','subject','idea-five-designer-types-ch08','工业化初始的五种设计类型','发明家、工程师、技工、建筑师和艺术家。本条只记来源所述。',[
 F('idea_statement','工业化大生产起始阶段至少有发明家、训练有素的工程师、技工、建筑师和艺术家五种类型；设计由具备不同技能的许多设计师共同完成',[('S0012','这并不是一项单个设计师的工作，而是具备不同技能的许多设计师共同完成各类设计工作。'),('S0012','在工业化大生产的起始阶段，我们可以确定至少有五种类型：发明家、训练有素的工程师、技工、建筑师和艺术家。')]),
 F('research_boundary','本条只记来源所列类型，不记各类型的详细分工',[('S0012','工厂系统并没有立即取代从中世纪 以来由行会孵育的手工艺生产系统')],'inferred','来源只作背景'),
]))

# 17 理查德·特里维西克
U_.append(U('person','engineer','subject','person-trevithick-ch08','理查德·特里维西克','独立发明家，建造世界第一台铁路蒸汽机车头。本卡只记来源所述。',[
 F('name_original','Richard Trevithick',[('S0013','理查德·特里维西克（Richard Trevithick, 1771—1833年）')]),
 F('professional_roles','发明家',[('S0013','独立的发明家是生产创新的关键人物，如理查德·特里维西克')]),
 F('major_works','1803年建造世界第一台铁路蒸汽机车头；1808年设计“谁能抓住我号”引擎',[('S0013','1803年，他在南威尔士的潘尼达伦铁矿场（Penydaren Ironworks）建造了世界上第一台铁路蒸汽机车头'),('S0014','1808 年，特里维西克设计了一种改进型引擎，即曾在伦敦展示的“谁能抓住我号”（the Catch-Me-Who-Can）')]),
 F('birth_death','1771—1833年',[('S0013','（Richard Trevithick, 1771—1833年）')]),
 F('research_boundary','本卡只记其机车与引擎，不记其全部发明',[('S0014','但他之后放弃了蒸汽引擎的研究，原因是当时原始的铸铁轨道需要改进才能支撑其重量。')],'inferred','来源只作转折'),
]))

# 18 高压蒸汽机车
U_.append(U('work','vehicle','subject','work-trevithick-locomotive-ch08','特里维西克蒸汽机车','1803年在潘尼达伦铁矿场建造的世界第一台铁路蒸汽机车头。本卡只记来源所述。',[
 F('object_type','铁路蒸汽机车头',[('S0013','1803年，他在南威尔士的潘尼达伦铁矿场（Penydaren Ironworks）建造了世界上第一台铁路蒸汽机车头')]),
 F('designers','理查德·特里维西克',[('S0013','他在南威尔士的潘尼达伦铁矿场（Penydaren Ironworks）建造了世界上第一台铁路蒸汽机车头')]),
 F('design_date','1803年',[('S0013','1803年，他在南威尔士的潘尼达伦铁矿场（Penydaren Ironworks）建造了世界上第一台铁路蒸汽机车头')]),
 F('design_rationale','在气缸中释放高压蒸汽，建成更小更轻且不损失动能的新式引擎',[('S0013','在气缸中释放高压蒸汽的方式让他建成了一种更小、更轻且不损失动能的新式引擎。')]),
 F('performance','第二年装载10吨钢铁和70名乘客，沿轨道行进十英里',[('S0013','并于第二年装载了10吨钢铁和70名乘客，沿着轨道行进了十英里（图8.02）。')]),
 F('instance_boundary','本卡指1803年这台机车，不推及其他机车',[('S0013','1803年，他在南威尔士的潘尼达伦铁矿场（Penydaren Ironworks）建造了世界上第一台铁路蒸汽机车头')],'inferred','来源指单台'),
 F('research_boundary','本卡只记动力原理与试车，不记机车全形',[('S0014','他更注重机车的技术性能而非其外观。')],'inferred','来源只作评价'),
]))

# 19 乔治·史蒂芬孙
U_.append(U('person','engineer','subject','person-stephenson-ch08','乔治·史蒂芬孙','缺乏正规训练却推动铁路发展的机械师。本卡只记来源所述。',[
 F('name_original','George Stephenson',[('S0013','乔治·史蒂芬孙（George Stephenson, 1781—1848年）')]),
 F('professional_roles','机械师',[('S0018','史蒂芬孙作为首席机械师获准制造了几台实验性的机车。')]),
 F('major_works','1823年成立史蒂芬孙与合伙人公司；1825年建成世界第一条货运客运铁路；1829年推出火箭号',[('S0018','1823年，在皮斯的资金支持下，他们成立了专门的“史蒂芬孙与合伙人公司”（Stephenson and Company）制造蒸汽机车。'),('S0018','1825年，斯托克顿－达灵顿铁路成为世界上第一条货运和客运铁路。'),('S0018','1829年，他和儿子罗伯特（Robert）一起推出了新式机车“火箭号”（Rocket），并以每小时36英里的速度赢得了这条线路的竞争。')]),
 F('birth_death','1781—1848年',[('S0013','（George Stephenson, 1781—1848年）')]),
 F('research_boundary','本卡只记其铁路与机车贡献，不记其全部工程',[('S0019','他忙于铁路建设、桥梁设计和铁路车辆生产问题')],'inferred','来源只作补述'),
]))

# 20 火箭号
U_.append(U('work','vehicle','subject','work-rocket-ch08','火箭号','史蒂芬孙与儿子1829年推出的新式机车。本卡只记来源所述。',[
 F('object_type','铁路机车',[('S0018','1829年，他和儿子罗伯特（Robert）一起推出了新式机车“火箭号”（Rocket）')]),
 F('designers','乔治·史蒂芬孙与罗伯特·史蒂芬孙',[('S0018','他和儿子罗伯特（Robert）一起推出了新式机车“火箭号”（Rocket）')]),
 F('design_date','1829年',[('S0018','1829年，他和儿子罗伯特（Robert）一起推出了新式机车“火箭号”（Rocket）')]),
 F('performance','以每小时36英里的速度赢得线路竞争',[('S0018','并以每小时36英里的速度赢得了这条线路的竞争。')]),
 F('instance_boundary','本卡指火箭号这台机车，不推及其他机车',[('S0018','新式机车“火箭号”（Rocket）')],'inferred','来源指单台'),
 F('research_boundary','本卡只记设计者、年份与速度，不记机械构造',[('S0018','并以每小时36英里的速度赢得了这条线路的竞争。')],'inferred','来源未述构造'),
]))

# 21 斯托克顿－达灵顿铁路
U_.append(U('place','site','subject','place-stockton-darlington-railway-ch08','斯托克顿－达灵顿铁路','1825年世界第一条货运和客运铁路。本卡只记来源所述。',[
 F('modern_name','斯托克顿－达灵顿铁路',[('S0018','1825年，斯托克顿－达灵顿铁路成为世界上第一条货运和客运铁路。')]),
 F('place_type','铁路',[('S0018','斯托克顿－达灵顿铁路')]),
 F('historical_names','斯托克顿（Stockton）和达灵顿（Darlington）之间',[('S0018','爱德华多·皮斯（Edward Pease, 1767—1858年）在斯托克顿（Stockton）和达灵顿（Darlington）之间修建马车铁路的提议引起了他的关注')]),
 F('research_boundary','本卡只记其地位与年份，不记线路全程',[('S0018','1825年，斯托克顿－达灵顿铁路成为世界上第一条货运和客运铁路。')],'inferred','来源只作地位陈述'),
]))

# 22 英国艺术协会
U_.append(U('institution','association','subject','institution-society-of-arts-ch08','英国艺术协会','1754年由威廉·希普利组织成立、以奖励孵化新发明的机构。本卡只记来源所述。',[
 F('official_name','英国艺术协会（the Society of Arts）',[('S0020','威廉·希普利（William Shipley, 1715—1803年）组织成立了英国艺术协会（the Society of Arts）')]),
 F('founded','1754年',[('S0020','早在1754年，威廉·希普利（William Shipley, 1715—1803年）组织成立了英国艺术协会')]),
 F('founders','威廉·希普利',[('S0020','威廉·希普利（William Shipley, 1715—1803年）组织成立了英国艺术协会')]),
 F('purpose','以奖励新点子的方式孵化新发明',[('S0020','并希望以奖励新点子的方式孵化新发明。')]),
 F('research_boundary','本卡只记其成立与奖励机制，不记历届获奖名单',[('S0020','成立的六个委员会分别提名农业、制造业和贸易等不同领域的获奖者。')],'inferred','来源只作概述'),
]))

# 23 威廉·希普利
U_.append(U('person','administrator','subject','person-shipley-ch08','威廉·希普利','组织成立英国艺术协会并办绘画学校的人。本卡只记来源所述。',[
 F('name_original','William Shipley',[('S0020','威廉·希普利（William Shipley, 1715—1803年）')]),
 F('professional_roles','协会组织者；绘画学校创办者',[('S0021','希普利还成立了一个绘画学校')],'inferred','来源述其办学'),
 F('major_works','组织成立英国艺术协会；成立绘画学校',[('S0020','威廉·希普利（William Shipley, 1715—1803年）组织成立了英国艺术协会（the Society of Arts）'),('S0021','希普利还成立了一个绘画学校，他认为学校对于生意和艺术都大有裨益。')]),
 F('birth_death','1715—1803年',[('S0020','（William Shipley, 1715—1803年）')]),
 F('research_boundary','本卡只记其协会与学校，不记其其他活动',[('S0021','在学校里，他希望培育家具贸易方面的年轻人才')],'inferred','来源只作补充'),
]))

# 24 伦敦机械学院
U_.append(U('institution','school','subject','institution-london-mechanics-ch08','伦敦机械学院','1823年末成立、向工人阶层推广机械艺术的机构。本卡只记来源所述。',[
 F('official_name','伦敦机械学院（London Mechanics Institute）',[('S0021','伦敦机械学院（London Mechanics Institute）成立，致力于向工人阶层推广机械艺术')]),
 F('founded','1823年末',[('S0021','1823年末，伦敦机械学院（London Mechanics Institute）成立')]),
 F('purpose','向工人阶层推广机械艺术',[('S0021','致力于向工人阶层推广机械艺术，由此培养出特里维西克和史蒂芬孙所展现的创新精神。')]),
 F('research_boundary','本卡只记其成立与宗旨，不记各分校',[('S0021','到了1841年，英国成立了七百多家类似的机构。')],'inferred','来源只给总数'),
]))

# 25 伊桑巴德·金德姆·布鲁内尔
U_.append(U('person','engineer','subject','person-brunel-ch08','伊桑巴德·金德姆·布鲁内尔','英国铁路领军工程师，引入宽轨铁道并设计多艘蒸汽船。本卡只记来源所述。',[
 F('name_original','Isambard Kingdom Brunel',[('S0022','伊桑巴德·金德姆·布鲁内尔（Isambard Kingdom Brunel, 1806—1859年）')]),
 F('professional_roles','工程师',[('S0022','训练有素的工程师也做出了贡献，例如伊桑巴德·金德姆·布鲁内尔')]),
 F('major_works','1833年引入宽轨铁道；设计大西方号、大不列颠号、大东方号；设计克里夫顿吊桥',[('S0022','1833年，他作为英国大西部铁路线（the Great Britain Western Railway）项目首席工程师引入了宽轨铁道，与史蒂芬孙的窄轨铁道直接展开竞争。'),('S0024','该艘木质桨座船由橡木制成'),('S0025','布鲁内尔设计的克里夫顿吊桥（Clifton Suspension Bridge）是一个特例，其塔楼的灵感来源于埃及纪念性建筑。')]),
 F('birth_death','1806—1859年',[('S0022','（Isambard Kingdom Brunel, 1806—1859年）')]),
 F('training','在父亲马克·伊桑巴德·布鲁内尔指导下接受大部分工程训练，曾在法国短暂进修',[('S0022','小伊桑巴德尽管在法国曾短暂进修过，但他是在父亲的指导下接受了大部分工程训练。')]),
 F('research_boundary','本卡只记其铁路、船舶与桥梁设计，不记全部工程',[('S0022','他在意大利建成两条铁路线，并在澳大利亚维多利亚州铁路线项目和印度东孟加拉邦铁路线项目中任职顾问。')],'inferred','来源只作列举'),
]))

# 26 大西方号
U_.append(U('work','vehicle','subject','work-great-western-ch08','大西方号','布鲁内尔1837年设计建成的木质桨座蒸汽船。本卡只记来源所述。',[
 F('object_type','蒸汽船',[('S0024','这家公司的第一艘船是1837年布鲁内尔设计建成的“大西方号”（the Great Western，图8.03）。')]),
 F('materials','橡木',[('S0024','该艘木质桨座船由橡木制成')]),
 F('designers','伊桑巴德·金德姆·布鲁内尔',[('S0024','1837年布鲁内尔设计建成的“大西方号”（the Great Western，图8.03）')]),
 F('design_date','1837年',[('S0024','1837年布鲁内尔设计建成的“大西方号”')]),
 F('performance','处女航消耗四分之三燃料，接下来8年间横跨大西洋67次',[('S0024','其处女航消耗了四分之三的燃料，并在接下来的8年间横跨大西洋达67次之多。')]),
 F('instance_boundary','本卡指大西方号这艘船，不推及布鲁内尔其他船',[('S0024','这家公司的第一艘船是1837年布鲁内尔设计建成的“大西方号”')],'inferred','来源指单艘'),
 F('research_boundary','本卡只记材料、年份与航行记录，不记船体全形',[('S0024','实际上，他设计的三艘船都分别是当时世界上最大的船只。')],'inferred','来源只作评价'),
]))

# 本地校验
err=[]
for u in U_:
    for f in u['fields']:
        qn=norm_text(''.join(c['quote'] for c in f['evidence']))
        for num in re.findall(r'\d{3,}',f['value']):
            if num not in qn: err.append((u['id'],f['key'],'数字',num))
        for c in f['evidence']:
            if norm_text(c['quote']) not in norm_text(B[c['block']]):
                err.append((u['id'],f['key'],'引文',c['block'],c['quote'][:40]))
print('单元',len(U_),'问题',len(err))
for e in err: print(e)
if not err:
    p=f'sources/{DOC}/extract/batch-01.json'
    json.dump({'doc_id':DOC,'batch':'batch-01','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

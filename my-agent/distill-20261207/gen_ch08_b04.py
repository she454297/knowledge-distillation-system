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
# 1 美国专利法
U_.append(U('event','commission','subject','event-us-patent-law-ch08','1790年美国专利法','美国第一部专利法，保护发明者及其设计。本条只记来源所述。',[
 F('event_type','立法',[('S0304','1790年美国第一部专利法的颁布巩固了这种认识')]),
 F('date_range','1790年',[('S0304','1790年美国第一部专利法的颁布巩固了这种认识')]),
 F('process','新政府重视发明创造作为企业行为的价值，颁布专利法',[('S0304','发明创造作为一种企业行为，其价值受到新政府的重视。'),('S0304','1790年美国第一部专利法的颁布巩固了这种认识，该法的目的就是为了保护发明者及其设计。')]),
 F('result','保护发明者及其设计',[('S0304','该法的目的就是为了保护发明者及其设计。')]),
 F('research_boundary','本条只记该法目的与年代，不记条文',[('S0304','该法的目的就是为了保护发明者及其设计。')],'inferred','来源只作目的说明'),
]))

# 2 伊莱·惠特尼
U_.append(U('person','entrepreneur','subject','person-whitney-ch08','伊莱·惠特尼','代表新发明家群体的美国发明家，发明轧棉机并推行可替换部件。本卡只记来源所述。',[
 F('name_original','Eli Whitney',[('S0304','伊莱·惠特尼（Eli Whitney, 1765—1825年）')]),
 F('professional_roles','发明家；企业家',[('S0304','美国第一批发明家中的伊莱·惠特尼（Eli Whitney, 1765—1825年）代表了新的发明家群体')]),
 F('major_works','1793年发明轧棉机；1798年为美国陆军提供一万支步枪并改良生产体系',[('S0305','惠特尼轧棉机发明于1793年'),('S0310','他在1798年收到了一份两年内为美国陆军提供一万支步枪的大合同。')]),
 F('birth_death','1765—1825年',[('S0304','（Eli Whitney, 1765—1825年）')]),
 F('training','从耶鲁大学毕业后在南方的游历中接触棉花生产技术',[('S0304','在从耶鲁大学毕业后在南方的游历中，惠特尼接触了棉花生产技术。')]),
 F('research_boundary','本卡只记其轧棉机与制造系统，不记其全部业务',[('S0311','与博尔顿和威治伍德相同，惠特尼的设计理念贯穿了整个生产流程')],'inferred','来源只作比较'),
]))

# 3 轧棉机
U_.append(U('work','tool','subject','work-cotton-gin-ch08','轧棉机','惠特尼1793年发明的分离棉纤维与棉籽的机器。本卡只记来源所述。',[
 F('object_type','轧棉机',[('S0305','惠特尼轧棉机发明于1793年，外形如同盒子')]),
 F('designers','伊莱·惠特尼',[('S0305','惠特尼轧棉机发明于1793年')]),
 F('design_date','1793年',[('S0305','惠特尼轧棉机发明于1793年')]),
 F('structure_joint','内含一个带有数百个金属丝弯钩的旋转圆筒，另有带窄槽的金属板用以剥离棉籽',[('S0305','内含一个带有数百个金属丝弯钩的旋转圆筒用以分离棉纤维和棉花籽，同时还有一个带有窄槽的金属板用以在棉纤维通过机器时剥离出棉花籽（图8.20）。')]),
 F('production_method','可依靠人力、水力或蒸汽驱动',[('S0305','这种轧棉机可以依靠人力、水力或蒸汽驱动')]),
 F('materials','',[],'not_found','S0305 只述结构与动力，未写机身材质'),
 F('instance_boundary','本卡指轧棉机这一机型，不指某台实物',[('S0305','惠特尼轧棉机发明于1793年')],'inferred','来源作机型叙述'),
 F('research_boundary','本卡只记结构、动力与效率，不记全部机械细节',[('S0305','轧棉机还是极大地提升了棉花的生产效率')],'inferred','来源只作评价'),
]))

# 4 轧棉机与奴隶制复苏
U_.append(U('event','disruption','subject','event-cotton-slavery-ch08','轧棉机与奴隶制复苏','轧棉机繁荣的棉花经济刺激奴隶制复苏。本条只记来源所述。',[
 F('event_type','社会经济后果',[('S0305','繁荣的棉花经济刺激了奴隶制的复苏')]),
 F('date_range','1793年后',[('S0305','惠特尼轧棉机发明于1793年'),('S0305','并使之作为合理的制度存活到了1865年')]),
 F('process','轧棉机极大提升棉花生产效率，满足美国本土需求并为英国供应四分之三棉花',[('S0305','轧棉机还是极大地提升了棉花的生产效率，最终满足了美国本土的棉花需求，并为英国供应了四分之三的棉花用量。')]),
 F('result','棉花经济刺激奴隶制复苏并存活到1865年',[('S0305','繁荣的棉花经济刺激了奴隶制的复苏，并使之作为合理的制度存活到了1865年，直到美国宪法修正案解放奴隶。')]),
 F('research_boundary','本条只记来源所述的经济与制度后果，不记全部奴隶制史',[('S0305','直到美国宪法修正案解放奴隶。')],'inferred','来源只作结尾'),
]))

# 5 可替换部件
U_.append(U('idea','principle','subject','idea-interchangeable-parts-ch08','可替换部件','惠特尼设计的使非熟练工制造精度可控部件的方法。本条只记来源所述。',[
 F('idea_statement','惠特尼设计机械工具使非熟练工制造精度可控的特定部件；某些部件通用于各式步枪，可在生产和更换中任意替换',[('S0310','他设计了一种机械工具可以使非熟练工制造出精度可控的特定部件。'),('S0310','某些部件的设计是为了通用于各式步枪，这就意味着他们可以在生产和更换过程中任意替换。')]),
 F('research_boundary','本条只记来源所述方法与其局限，不记全部先驱',[('S0310','然而，惠特尼应用的可替代部件数量有限，而且其精度并不是完全一致。')],'inferred','来源标明局限'),
]))

# 6 美国制造系统
U_.append(U('idea','theory','subject','idea-american-system-ch08','美国制造系统','使用通用零部件制造的方法，由亨利·克莱命名。本条只记来源所述。',[
 F('idea_statement','使用通用零部件制造的方法后来被称为“美国制造系统”；该方法把具有相同公共诉求的国民群体的资本和资源集中在一起，建设自上而下的完整产业',[('S0311','这种使用通用 零部件制造的方法后来被称为“美国制造系统”（American system of manufacture）'),('S0311','这种方法把具有相同公共诉求的国民群体的资本和资源集中在一起，去建设一个自上而下的完整产业。')]),
 F('research_boundary','本条只记来源所述定义与内涵，不记其后续演变',[('S0311','而创造该名词的政治家亨利·克莱（Henry Clay）希望词条包含更为广泛的意义。')],'inferred','来源只作命名说明'),
]))

# 7 伊莱·特里
U_.append(U('person','entrepreneur','subject','person-terry-ch08','伊莱·特里','利用可更换部件和机械化技术完善木质座钟生产的美国新英格兰人。本卡只记来源所述。',[
 F('name_original','Eli Terry',[('S0312','伊莱·特里（Eli Terry, 1772—1852年）')]),
 F('professional_roles','钟表制造商',[('S0312','到了1814年，他通过利用可更换部件和机械化技术完善了木质座钟的生产。')],'inferred','来源述其钟表生产'),
 F('major_works','1807年成立合伙企业完成4,000件黄铜钟表订单；1814年完善木质座钟生产',[('S0312','伊莱·特里（Eli Terry, 1772—1852年）在1807年成立了合伙企业来完成一份4,000件黄铜钟表的大订单，并于1810年完成。'),('S0312','到了1814年，他通过利用可更换部件和机械化技术完善了木质座钟的生产。')]),
 F('birth_death','1772—1852年',[('S0312','（Eli Terry, 1772—1852年）')]),
 F('research_boundary','本卡只记其钟表生产，不记其全部业务',[('S0312','最终，他的产量达到了每年10,000至12,000件。')],'inferred','来源只给产量'),
]))

# 8 萨缪尔·柯尔特
U_.append(U('person','entrepreneur','subject','person-colt-ch08','萨缪尔·柯尔特','继续改良通用零部件生产系统的武器制造商。本卡只记来源所述。',[
 F('name_original','Samuel Colt',[('S0313','萨缪尔·柯尔特（Samuel Colt, 1814—1862年）')]),
 F('professional_roles','武器制造商',[('S0313','武器制造商萨缪尔·柯尔特')]),
 F('major_works','改良左轮手枪并建成世界最大私人武器制造厂',[('S0313','他的产品是一种左轮手枪，其弹药转轮在击发后自动旋转（图8.21）。'),('S0313','1855年，他因此建成了世界上最大的私人武器制造厂。')]),
 F('birth_death','1814—1862年',[('S0313','（Samuel Colt, 1814—1862年）')]),
 F('research_boundary','本卡只记其左轮手枪与制造系统，不记其全部业务',[('S0313','其制造流程包含了超过1,400件机械工具的协同运作')],'inferred','来源只作规模说明'),
]))

# 9 柯尔特左轮手枪
U_.append(U('work','tool','subject','work-colt-revolver-ch08','柯尔特左轮手枪','弹药转轮在击发后自动旋转的手枪。本卡只记来源所述。',[
 F('object_type','左轮手枪',[('S0313','他的产品是一种左轮手枪，其弹药转轮在击发后自动旋转（图8.21）。')]),
 F('designers','萨缪尔·柯尔特',[('S0313','武器制造商萨缪尔·柯尔特（Samuel Colt, 1814—1862年）继续对通用零部件生产系统进行改良。')]),
 F('structure_joint','弹药转轮在击发后自动旋转',[('S0313','其弹药转轮在击发后自动旋转（图8.21）。')]),
 F('materials','',[],'not_found','S0313 只述转轮结构与生产，未写枪身材质'),
 F('instance_boundary','本卡指柯尔特左轮手枪这一机型，不指某支实物',[('S0313','他的产品是一种左轮手枪')],'inferred','来源作机型叙述'),
 F('research_boundary','本卡只记结构与应用，不记全部机械细节',[('S0313','左轮手枪在佛罗里达州（Florida）和德克萨斯州（Texas）对抗土著人的战斗中十分有效')],'inferred','来源只作战例'),
]))

# 10 杰斯罗·伍德
U_.append(U('person','designer','subject','person-wood-ch08','杰斯罗·伍德','为使用标准化通用部件制造的铸铁犁申请专利的发明家。本卡只记来源所述。',[
 F('name_original','Jethro Wood',[('S0314','杰斯罗·伍德（Jethro Wood,'),('S0315','1774—1834年）为一种使用标准化通用部件制造的铸铁犁申请了专利')]),
 F('professional_roles','发明家',[('S0314','美国发明家们在农业机械的设计上做出了诸多改良。')],'inferred','来源列为发明家'),
 F('major_works','为使用标准化通用部件制造的铸铁犁申请专利',[('S0315','1774—1834年）为一种使用标准化通用部件制造的铸铁犁申请了专利')]),
 F('birth_death','1774—1834年',[('S0315','1774—1834年）')]),
 F('research_boundary','本卡只记其铸铁犁专利，不记其其他发明',[('S0315','而谷物收割机是一种更为节省劳动力的机器。')],'inferred','来源只作衔接'),
]))

# 11 赛勒斯·麦克尔米克
U_.append(U('person','entrepreneur','subject','person-mccormick-ch08','赛勒斯·麦克尔米克','1834年为收割机申请专利、1847年在芝加哥开厂的发明家。本卡只记来源所述。',[
 F('name_original','Cyrus McCormicj',[('S0315','赛勒斯·麦克尔米克（Cyrus McCormicj, 1809—1884年）')]),
 F('professional_roles','发明家；企业家',[('S0316','麦克尔米克同其他早期企业家一样，他在市场销售和生产方面都是创新者。')]),
 F('major_works','1834年为收割机申请专利；1847年在芝加哥开设工厂',[('S0315','奥贝德·赫西（Obed Hussey, 1792—1860年）和赛勒斯·麦克尔米克（Cyrus McCormicj, 1809—1884年）都分别于1833年和1834年独立生产了相互竞争的收割机产品。'),('S0315','麦克尔米克于次年为自己的收割机型号申请了专利（图8.22）。'),('S0315','1847年，麦克尔米克在芝加哥开设了一间工厂，第一年就卖出了800台收割机。')]),
 F('birth_death','1809—1884年',[('S0315','（Cyrus McCormicj, 1809—1884年）')]),
 F('research_boundary','本卡只记其收割机与销售创新，不记其全部业务',[('S0316','他还利用广告、公共展览、产品保单以及信用拓展等方式来促进销售量增长。')],'inferred','来源只作销售手法'),
]))

# 12 奥贝德·赫西
U_.append(U('person','designer','subject','person-hussey-ch08','奥贝德·赫西','1833年独立生产竞争收割机的发明家。本卡只记来源所述。',[
 F('name_original','Obed Hussey',[('S0315','奥贝德·赫西（Obed Hussey, 1792—1860年）')]),
 F('professional_roles','发明家',[('S0315','奥贝德·赫西（Obed Hussey, 1792—1860年）和赛勒斯·麦克尔米克')],'inferred','来源列为发明家'),
 F('major_works','1833年收割机在俄亥俄州首次试验；发明研磨谷物和压碎甘蔗的机器',[('S0315','1833年，他的收割机在俄亥俄州（Ohio）进行首次试验'),('S0315','在兴趣转向谷物收割机前，赫西发明了用于研磨谷物和压碎甘蔗的机器。')]),
 F('birth_death','1792—1860年',[('S0315','（Obed Hussey, 1792—1860年）')]),
 F('research_boundary','本卡只记其收割机与相关机器，不记其全部发明',[('S0315','赫西则固执己见，不愿意改动设计。')],'inferred','来源只作比较'),
]))

# 13 美国马车
U_.append(U('culture','tradition','subject','culture-american-carriages-ch08','美国马车','19世纪美国西部驿马车、城市公共车辆等多式马车。本条只记来源所述。',[
 F('culture_type','传统',[('S0317','并生产制造出了各式马车：19世纪美国西部的驿马车、城市公共车辆')],'inferred','来源以车辆类型叙述'),
 F('period_range','殖民地时期至19世纪',[('S0317','殖民地时期运输车辆制造起步缓慢，但是这后来发展形成了一个重要产业')]),
 F('defining_traits','驿马车、城市公共车辆、科内斯托加式篷车、私人四轮马车、快速马车和平板车',[('S0317','并生产制造出了各式马车：19世纪美国西部的驿马车、城市公共车辆、科内斯托加式篷车、私人四轮马车、快速马车和平板车等。')]),
 F('research_boundary','本条只记车辆类型与设计取向，不记制造工艺',[('S0317','尽管生产出大量种类不同的标准交通工具，但生产领域相比于机械发明还是更为重视设计。')],'inferred','来源只作评价'),
]))

# 14 约翰公牛号
U_.append(U('work','vehicle','subject','work-john-bull-ch08','约翰公牛号','1831年引进的美国首辆全尺寸蒸汽机车之一。本卡只记来源所述。',[
 F('title_original','John Bull',[('S0321','于1831年引进的著名“约翰公牛号”（John Bull）')]),
 F('object_type','蒸汽机车',[('S0321','美国首辆全尺寸蒸汽机车进口自英国')]),
 F('design_date','1831年引进',[('S0321','包括“史蒂芬孙与合伙人公司”于1831年引进的著名“约翰公牛号”（John Bull）')]),
 F('structure_joint','配备排障器，即架设在火车头前方用于将离群动物从铁轨上推开的设备',[('S0321','该车配备了典型的美国本土化改良——排障器，即架设在火车头前方用于将离群动物从铁轨上推开的设备。')]),
 F('materials','',[],'not_found','S0321 只述引进与排障器，未写车身材质'),
 F('instance_boundary','本卡指约翰公牛号这台机车，不推及其他机车',[('S0321','于1831年引进的著名“约翰公牛号”（John Bull）')],'inferred','来源指单台'),
 F('research_boundary','本卡只记引进年份与排障器，不记全部机械构造',[('S0321','美国首辆全尺寸蒸汽机车进口自英国')],'inferred','来源只作背景'),
]))

# 15 马蒂亚斯·威廉·鲍德温
U_.append(U('person','entrepreneur','subject','person-baldwin-ch08','马蒂亚斯·威廉·鲍德温','美国机车制造业翘楚，创办成功机车制造企业。本卡只记来源所述。',[
 F('name_original','Matthias William Baldwin',[('S0321','马蒂亚斯·威廉·鲍德温（Matthias William Baldwin, 1795—1866年）')]),
 F('professional_roles','机车制造商',[('S0321','是美国机车制造业的翘楚')]),
 F('major_works','为皮尔博物馆制造微型机车订单后创办真正机车制造企业',[('S0321','在为查尔斯·威尔逊·皮尔（Charles Wilson Peale）博物馆制造一种微型机车的订单上，他压上了全部身家，并最终创办了一家制造真正机车的成功企业。')]),
 F('birth_death','1795—1866年',[('S0321','（Matthias William Baldwin, 1795—1866年）')]),
 F('research_boundary','本卡只记其机车创业，不记其全部业务',[('S0321','快速发展的轨道交通为鲍德温机车制造公司、波士顿机车制造厂')],'inferred','来源只作背景'),
]))

# 16 罗斯·怀南思
U_.append(U('person','engineer','subject','person-winans-ch08','罗斯·怀南思','19世纪30年代双轨延长型客车的设计者和建造者。本卡只记来源所述。',[
 F('name_original','Ross Winans',[('S0322','罗斯·怀南思（Ross Winans, 1796—1877年）')]),
 F('professional_roles','机车制造领军人物',[('S0322','其设计者和建造者是巴尔的摩（Baltimore）机车制造领军人物罗斯·怀南思')]),
 F('major_works','设计建造19世纪30年代显著加长的双轨延长型客车',[('S0322','19世纪30年代显著加长的双轨延长型客车是美国的另一项发明，它脱胎于以驿马车为主体架设在货车底架上而成的首节火车车厢。'),('S0322','其设计者和建造者是巴尔的摩（Baltimore）机车制造领军人物罗斯·怀南思（Ross Winans, 1796—1877年）。')]),
 F('birth_death','1796—1877年',[('S0322','（Ross Winans, 1796—1877年）')]),
 F('research_boundary','本卡只记其客车设计，不记其全部工程',[('S0322','它脱胎于以驿马车为主体架设在货车底架上而成的首节火车车厢。')],'inferred','来源只作源流'),
]))

# 17 罗伯特·富尔顿
U_.append(U('person','designer','subject','person-fulton-ch08','罗伯特·富尔顿','1807年成功设计第一艘商用蒸汽轮船的美国艺术家和发明家。本卡只记来源所述。',[
 F('name_original','Robert Fulton',[('S0323','罗伯特·富尔顿（Robert Fulton, 1765—1815年）')]),
 F('professional_roles','艺术家；发明家',[('S0323','美国艺术家和发明家罗伯特·富尔顿')]),
 F('major_works','1807年设计第一艘商用蒸汽轮船“克莱蒙特号”',[('S0323','1807年，即伊桑巴德·金德姆·布鲁内尔在英国以“大西方号”蒸汽船开启海洋航行新时代的30年前，美国艺术家和发明家罗伯特·富尔顿（Robert Fulton, 1765—1815年）成功设计出第一艘商用蒸汽轮船'),('S0323','富尔顿的“克莱蒙特号”（Clermont）从纽约出发，用了32个小时抵达奥尔巴尼（Albany）')]),
 F('birth_death','1765—1815年',[('S0323','（Robert Fulton, 1765—1815年）')]),
 F('research_boundary','本卡只记其蒸汽轮船，不记其潜水艇设计',[('S0323','曾涉足潜水艇 设计的富尔顿在游历英国后对船舶制造产生了兴趣。')],'inferred','来源只作背景'),
]))

# 18 克莱蒙特号
U_.append(U('work','vehicle','subject','work-clermont-ch08','克莱蒙特号','富尔顿的商用蒸汽轮船，32小时从纽约抵达奥尔巴尼。本卡只记来源所述。',[
 F('title_original','Clermont',[('S0323','富尔顿的“克莱蒙特号”（Clermont）从纽约出发')]),
 F('object_type','蒸汽轮船',[('S0323','美国艺术家和发明家罗伯特·富尔顿（Robert Fulton, 1765—1815年）成功设计出第一艘商用蒸汽轮船')]),
 F('designers','罗伯特·富尔顿',[('S0323','富尔顿的“克莱蒙特号”（Clermont）')]),
 F('design_date','1807年',[('S0323','1807年，即伊桑巴德·金德姆·布鲁内尔在英国以“大西方号”蒸汽船开启海洋航行新时代的30年前，美国艺术家和发明家罗伯特·富尔顿（Robert Fulton, 1765—1815年）成功设计出第一艘商用蒸汽轮船')]),
 F('structure_joint','船舷一侧安装明轮，后改良为两侧明轮，使用瓦特和博尔顿制造的大型蒸汽机',[('S0323','他的第一艘船依靠法国制造的蒸汽机驱动，船舷一侧安装明轮，但是他迅速将其改良为两侧明轮，并使用詹姆斯·瓦特和马修·博尔顿制造的大型蒸汽机作为动力输出源（图8.23）。')]),
 F('performance','从纽约出发用32小时抵达奥尔巴尼，比单桅帆船快很多',[('S0323','富尔顿的“克莱蒙特号”（Clermont）从纽约出发，用了32个小时抵达奥尔巴尼（Albany），比单桅帆船航行同样的路程需要四天时间明显快很多。')]),
 F('materials','',[],'not_found','S0323 只述轮桨与动力，未写船体材质'),
 F('instance_boundary','本卡指克莱蒙特号这艘船，不推及其他蒸汽船',[('S0323','富尔顿的“克莱蒙特号”（Clermont）')],'inferred','来源指单艘'),
 F('research_boundary','本卡只记动力、航程与速度，不记船体全形',[('S0323','比单桅帆船航行同样的路程需要四天时间明显快很多。')],'inferred','来源只作比较'),
]))

# 19 约翰·菲奇
U_.append(U('person','designer','subject','person-fitch-ch08','约翰·菲奇','1787年建造蒸汽轮船并在费城试航的美国人。本卡只记来源所述。',[
 F('name_original','John Fitch',[('S0323','约翰·菲奇（John Fitch, 1743—1798年）')]),
 F('professional_roles','发明家',[('S0323','同年，美国人约翰·菲奇（John Fitch, 1743—1798年）建造了一艘蒸汽轮船')],'inferred','来源述其建造'),
 F('major_works','1787年建造蒸汽轮船并在费城试航',[('S0323','1787年，英国发明家威廉·赛明顿（William Symington, 1763—1831年）利用蒸汽机驱动了一艘船。同年，美国人约翰·菲奇（John Fitch, 1743—1798年）建造了一艘蒸汽轮船，并在费城进行了试航。')]),
 F('birth_death','1743—1798年',[('S0323','（John Fitch, 1743—1798年）')]),
 F('research_boundary','本卡只记其蒸汽轮船试航，不记其其他发明',[('S0323','然而，没人有足够的资金将其实验船改造为可供商用的运输工具。')],'inferred','来源只作背景'),
]))

# 20 威廉·赛明顿
U_.append(U('person','designer','subject','person-symington-ch08','威廉·赛明顿','1787年利用蒸汽机驱动船只的英国发明家。本卡只记来源所述。',[
 F('name_original','William Symington',[('S0323','威廉·赛明顿（William Symington, 1763—1831年）')]),
 F('professional_roles','发明家',[('S0323','英国发明家威廉·赛明顿（William Symington, 1763—1831年）利用蒸汽机驱动了一艘船。')],'inferred','来源述其驱动船只'),
 F('major_works','1787年利用蒸汽机驱动一艘船',[('S0323','1787年，英国发明家威廉·赛明顿（William Symington, 1763—1831年）利用蒸汽机驱动了一艘船。')]),
 F('birth_death','1763—1831年',[('S0323','（William Symington, 1763—1831年）')]),
 F('research_boundary','本卡只记其蒸汽船，不记其其他发明',[('S0323','然而，没人有足够的资金将其实验船改造为可供商用的运输工具。')],'inferred','来源只作背景'),
]))

# 21 美国制造商协会
U_.append(U('institution','association','subject','institution-american-society-domestic-manufacture-ch08','美国制造商协会','1816年在纽约成立、促进制造商合作的协会。本卡只记来源所述。',[
 F('official_name','美国制造商协会（American Society of Domestic Manufacture）',[('S0328','1816年，美国制造商协会（American Society of Domestic Manufacture）在纽约成立')]),
 F('founded','1816年',[('S0328','1816年，美国制造商协会（American Society of Domestic Manufacture）在纽约成立')]),
 F('locations','纽约',[('S0328','在纽约成立')]),
 F('research_boundary','本卡只记其成立与宗旨，不记其全部活动',[('S0328','旨在促进制造商、商人、科学家和其他有益美国工业发展群体之间的合作。')],'inferred','来源只作宗旨说明'),
]))

# 22 新英格兰制造与机械艺术促进会
U_.append(U('institution','association','subject','institution-new-england-mechanic-arts-ch08','新英格兰制造与机械艺术促进会','1826年在波士顿成立、为实用发明授奖的协会。本卡只记来源所述。',[
 F('official_name','新英格兰制造与机械艺术促进会（New England Society for the Promotion of Manufactures and the Mechanic Arts）',[('S0328','1826年，新英格兰制造与机械艺术促进会（New England Society for the Promotion of Manufactures and the Mechanic Arts）在波士顿成立')]),
 F('founded','1826年',[('S0328','1826年，新英格兰制造与机械艺术促进会')]),
 F('locations','波士顿',[('S0328','在波士顿成立')]),
 F('key_persons','来源只记其授奖对象，未列具体成员',[('S0328','并为 新型的实用发明、机械设备和科学实验授奖')],'not_found','S0328 未列成员'),
 F('research_boundary','本卡只记其成立与展览授奖，不记其全部活动',[('S0328','举办了一系列展览，并为 新型的实用发明、机械设备和科学实验授奖')],'inferred','来源只作活动概述'),
]))

# 23 威廉·邓拉普
U_.append(U('person','scholar','subject','person-dunlap-ch08','威廉·邓拉普','1834年著《美国设计艺术的起源与发展史》的作者。本卡只记来源所述。',[
 F('name_original','Willian Dunlap',[('S0329','威廉·邓拉普（Willian Dunlap）')]),
 F('professional_roles','作者；艺术史家',[('S0329','在其1834年出版的《美国设计艺术的起源与发展史》')],'inferred','来源述其著述'),
 F('major_works','《美国设计艺术的起源与发展史》',[('S0329','威廉·邓拉普（Willian Dunlap）在其1834年出版的《美国设计艺术的起源与发展史》（History of the Rise and Progress of the Arts of Design in the United States）一书中所宣称的')]),
 F('research_boundary','本卡只记其著作与设计定义，不记其全部作品',[('S0329','画师、雕塑师、雕刻师和建筑师将知晓自己在机械艺术发展的义务')],'inferred','来源只引此句'),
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
    p=f'sources/{DOC}/extract/batch-04.json'
    json.dump({'doc_id':DOC,'batch':'batch-04','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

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
# 1 塞佛尔陶瓷工厂
U_.append(U('institution','workshop','subject','institution-sevres-ch08','塞佛尔陶瓷工厂','1753年路易十五收归所有的法国皇家陶瓷工厂。本卡只记来源所述。',[
 F('official_name','塞佛尔（Sèvres）陶瓷工厂',[('S0240','距凡尔赛不远的塞佛尔（Sèvres）陶瓷工厂是法国产业的支柱之一。')]),
 F('founded','1753年路易十五收为己有',[('S0240','1753年，路易十五将其收为己有，这家工厂也成为最后一家皇家制造工厂。')]),
 F('ownership_form','皇家制造工厂',[('S0240','这家工厂也成为最后一家皇家制造工厂。')]),
 F('production_lines','德累斯顿细瓷器复制品、人物雕塑、西餐具、花瓶',[('S0240','最初生产德累斯顿细瓷器（Dresden china）的复制品。'),('S0241','许多塞佛尔的作品是小型丘比特陶瓷雕塑、牧羊女、宁芙仙女或异域奇鸟。')]),
 F('research_boundary','本卡只记其归属与产品，不记全部器物',[('S0241','塞佛尔作为欧洲龙头瓷器厂的领先地位很大程度上要归功于路易十五的情人蓬巴杜侯爵夫人')],'inferred','来源只作背景'),
]))

# 2 蓬巴杜侯爵夫人
U_.append(U('person','patron','subject','person-pompadour-ch08','蓬巴杜侯爵夫人','塞佛尔工厂的赞助人。本卡只记来源所述。',[
 F('name_original','Mme. de Pompadour',[('S0241','蓬巴杜侯爵夫人（Mme. de Pompadour）')]),
 F('professional_roles','赞助人',[('S0241','她是这家工厂的赞助人。')]),
 F('major_works','促成法国重要艺术家加入塞佛尔工厂',[('S0241','通过她的关系，一些法国举足轻重的艺术家，如洛可可派画师弗朗索瓦·布歇（François Boucher, 1703—1770 年）和 1757 年至 1766 年间的雕塑指导师艾蒂安－莫里斯·法尔科内')]),
 F('research_boundary','本卡只记其对塞佛尔的赞助，不记其全部活动',[('S0241','塞佛尔作为欧洲龙头瓷器厂的领先地位很大程度上要归功于路易十五的情人蓬巴杜侯爵夫人')],'inferred','来源只作此评'),
]))

# 3 弗朗索瓦·布歇
U_.append(U('person','designer','subject','person-boucher-ch08','弗朗索瓦·布歇','受邀加入塞佛尔工厂的洛可可派画师。本卡只记来源所述。',[
 F('name_original','François Boucher',[('S0241','弗朗索瓦·布歇（François Boucher, 1703—1770 年）')]),
 F('professional_roles','洛可可派画师',[('S0241','如洛可可派画师弗朗索瓦·布歇')]),
 F('major_works','受邀加入塞佛尔工厂',[('S0241','通过她的关系，一些法国举足轻重的艺术家，如洛可可派画师弗朗索瓦·布歇（François Boucher, 1703—1770 年）')]),
 F('birth_death','1703—1770年',[('S0241','（François Boucher, 1703—1770 年）')]),
 F('research_boundary','本卡只记其与塞佛尔的关系，不记其全部画作',[('S0241','一些法国举足轻重的艺术家')],'inferred','来源只作列举'),
]))

# 4 法尔科内
U_.append(U('person','designer','subject','person-falconet-ch08','艾蒂安－莫里斯·法尔科内','1757至1766年间塞佛尔工厂的雕塑指导师。本卡只记来源所述。',[
 F('name_original','Étienne-Maurice Falconet',[('S0241','艾蒂安－莫里斯·法尔科内（Étienne-Maurice Falconet, 1716—1791 年）')]),
 F('professional_roles','雕塑指导师',[('S0241','1757 年至 1766 年间的雕塑指导师艾蒂安－莫里斯·法尔科内')]),
 F('birth_death','1716—1791年',[('S0241','（Étienne-Maurice Falconet, 1716—1791 年）')]),
 F('major_works','1757至1766年间任塞佛尔雕塑指导师',[('S0241','1757 年至 1766 年间的雕塑指导师艾蒂安－莫里斯·法尔科内')]),
 F('research_boundary','本卡只记其塞佛尔职务，不记其全部作品',[('S0241','都曾受邀加入这家企业。')],'inferred','来源只作此述'),
]))

# 5 法国洛可可家具
U_.append(U('culture','style','subject','culture-french-rococo-furniture-ch08','法国洛可可家具','路易十五时期华丽装饰技艺的家具风格。本条只记来源所述。',[
 F('culture_type','风格',[('S0242','路易十五时期的家具是法国洛可可风格的典型。')]),
 F('period_range','路易十五时期',[('S0242','路易十五时期的家具是法国洛可可风格的典型。')]),
 F('defining_traits','展示世间绝无仅有的华丽装饰技艺；选用郁金香、柠檬木和紫罗兰等异域材料，将珍珠母和象牙应用于镶嵌',[('S0242','它们展示了世间绝无仅有的华丽装饰技艺（图8.14）。'),('S0242','工匠们选用郁金香、柠檬木和紫罗兰等异域材料，并将珍珠母和象牙应用于镶嵌。')]),
 F('research_boundary','本条只记材料与装饰，不记全部器类',[('S0243','图案设计体现了各种奇思妙想，古怪的动物和外域植物占据了装饰表面。')],'inferred','来源只作概述'),
]))

# 6 新古典主义取代洛可可
U_.append(U('event','disruption','subject','event-neoclassicism-france-ch08','新古典主义取代洛可可','路易十五末期法国风格由洛可可转向新古典主义。本条只记来源所述。',[
 F('event_type','风格转变',[('S0243','洛可可风格逐渐被新古典主义风格所取代')]),
 F('date_range','路易十五统治末期',[('S0243','到了路易十五统治末期，洛可可风格逐渐被新古典主义风格所取代')]),
 F('cause','一部分受赫库兰尼姆和庞贝古城发掘影响，另一部分是法国启蒙运动中伏尔泰、狄德罗等提倡的理性和淳朴思想',[('S0243','其原因一部分是受赫库兰尼姆（Herculaneum）和庞贝（Pompeii）古城发掘的影响，另一部分 是法国启蒙运动中伏尔泰（Voltaire）、德尼·狄德罗（Denis Diderot）等哲学家所提倡的理性和淳朴思想的影响。')]),
 F('research_boundary','本条只记来源所列原因，不记全部社会背景',[('S0243','图案设计体现了各种奇思妙想')],'inferred','来源只作对照'),
]))

# 7 亚当·维斯维勒
U_.append(U('person','craftsman','subject','person-weisweiler-ch08','亚当·维斯维勒','法国路易十六时期知名细木工匠。本卡只记来源所述。',[
 F('name_original','Adam Weisweiler',[('S0247','亚当·维斯维勒（Adam Weisweiler, 1744—1820年）')]),
 F('professional_roles','细木工匠',[('S0247','亚当·维斯维勒（Adam Weisweiler, 1744—1820年）是法国路易十六时期的知名细木工匠')]),
 F('major_works','在作品中使用精致的贴面板和涂漆',[('S0247','维斯维勒在自己的作品中使用了精致的贴面板和涂漆。')]),
 F('birth_death','1744—1820年',[('S0247','（Adam Weisweiler, 1744—1820年）')]),
 F('research_boundary','本卡只记其工艺取向，不记其全部作品',[('S0247','与奢华的洛可可风格相比，他的家具设计理念更看重强烈的铰接形式而非装饰元素。')],'inferred','来源只作比较'),
]))

# 8 法国大革命时期工业博览会
U_.append(U('event','exhibition','subject','event-french-industrial-exhibition-ch08','1798年法国工业博览会','法国1798年举办的第一届官方工业博览会。本条只记来源所述。',[
 F('event_type','工业博览会',[('S0248','并于1798年举办了第一届官方工业博览会')]),
 F('date_range','1798年',[('S0248','并于1798年举办了第一届官方工业博览会')]),
 F('process','法国大革命期间工业实力迅速恢复后举办，并设计建造工业圣殿',[('S0248','尽管法国工业在大革命时期受到冲击，但是其工业实力得以迅速恢复，并于1798年举办了第一届官方工业博览会，还为此设计建造了一座“工业圣殿”（Temple of Industry）。')]),
 F('result','设置设计和工艺的评审团奖项，为随后一系列国家会展树立典范',[('S0248','此次博览会设置了设计和工艺的评审团奖项，为随后一系列的国家会展树立了典范。')]),
 F('research_boundary','本条只记该届博览会，不记后续各届',[('S0248','1849年，法国放弃了将博览会规模扩大到世界规模的建议')],'inferred','来源只作对照'),
]))

# 9 尼古拉斯·约瑟夫·古诺
U_.append(U('person','engineer','subject','person-cugnot-ch08','尼古拉斯·约瑟夫·古诺','制造被认为是第一辆真正机动车的法国军事工程师。本卡只记来源所述。',[
 F('name_original','Nicolas-Joseph Cugnot',[('S0249','尼古拉斯·约瑟夫·古诺（Nicolas-Joseph Cugnot, 1725—1804 年）')]),
 F('professional_roles','法国军事工程师',[('S0249','尼古拉斯·约瑟夫·古诺（Nicolas-Joseph Cugnot, 1725—1804 年）是一位法国军事工程师')]),
 F('major_works','1769和1770年设计制造两台用于牵引火炮的蒸汽牵引机',[('S0249','古诺在 1769 年和 1770 年设计制造的两台用于牵引火炮的蒸汽牵引机内含纽克曼和瓦特独立设计的双缸蒸汽机。')]),
 F('birth_death','1725—1804年',[('S0249','（Nicolas-Joseph Cugnot, 1725—1804 年）')]),
 F('research_boundary','本卡只记其蒸汽牵引机，不记其全部工程',[('S0249','尽管其缺点不少，古诺的三轮车还是展现了使用蒸汽驱动交通工具的可行性。')],'inferred','来源只作评价'),
]))

# 10 古诺蒸汽三轮车
U_.append(U('work','vehicle','subject','work-cugnot-tricycle-ch08','古诺蒸汽三轮车','被认为第一辆真正机动车的蒸汽三轮车。本卡只记来源所述。',[
 F('object_type','蒸汽三轮车',[('S0249','他制造了被认为是第一辆真正机动车的蒸汽三轮车（图 8.15）。')]),
 F('designers','尼古拉斯·约瑟夫·古诺',[('S0249','他制造了被认为是第一辆真正机动车的蒸汽三轮车')]),
 F('design_date','1769和1770年',[('S0249','古诺在 1769 年和 1770 年设计制造的两台用于牵引火炮的蒸汽牵引机')]),
 F('structure_joint','炮架置于三轮车上，单独的前轮可用于控制转向和驾驶',[('S0249','炮架置于三轮车上，单独的前轮可以用来控制转向和驾驶功能。')]),
 F('materials','',[],'not_found','S0249 只述结构与动力，未写车身材质'),
 F('instance_boundary','本卡指古诺的蒸汽三轮车这一类，不指单台',[('S0249','他制造了被认为是第一辆真正机动车的蒸汽三轮车')],'inferred','来源作类别叙述'),
 F('research_boundary','本卡只记动力与转向，不记全部机械构造',[('S0249','内含纽克曼和瓦特独立设计的双缸蒸汽机')],'inferred','来源只作简述'),
]))

# 11 马克·赛甘
U_.append(U('person','engineer','subject','person-seguin-ch08','马克·赛甘','发明悬索桥并设计更高效锅炉的工程师。本卡只记来源所述。',[
 F('name_original','Marc Seguin Sr.',[('S0250','马克·赛甘（Marc Seguin Sr., 1786—1875年）')]),
 F('professional_roles','工程师',[('S0250','另一位发明了悬索桥的工程师马克·赛甘')]),
 F('major_works','设计比英国人效率更高的锅炉；1824至1833年与兄弟建造法国第一条铁路',[('S0250','设计了一 种比英国人用在火车头上效率更高的锅炉。'),('S0250','赛甘和其兄弟卡米尔（Camille）在1824年到1833年间共同负责建造了从圣埃蒂安（Saint-Étienne）到里昂（Lyon）的法国第一条铁路。')]),
 F('birth_death','1786—1875年',[('S0250','（Marc Seguin Sr., 1786—1875年）')]),
 F('research_boundary','本卡只记其锅炉与铁路，不记全部工程',[('S0250','乔治·史蒂芬孙将其用到了自己的“火箭号”火车头上')],'inferred','来源只作衔接'),
]))

# 12 路易斯·勒内·吕斯
U_.append(U('person','craftsman','subject','person-luce-ch08','路易斯·勒内·吕斯','研究皇家罗马体铅字的皇家凸模雕刻工。本卡只记来源所述。',[
 F('name_original','Louis René Luce',[('S0256','路易斯·勒内·吕斯（Louis René Luce, 1695—1774年）')]),
 F('professional_roles','皇家凸模雕刻工',[('S0256','三名研究菲利普·格朗让的皇家罗马体铅字的皇家凸模雕刻工中，路易斯·勒内·吕斯')]),
 F('major_works','引入法国第一种长体罗马铅字；1771年将字体和装饰记录成《论新式排版》',[('S0256','另外据说他引入了法国第一种长体罗马铅字。'),('S0256','1771年，他将这些资料作为字体和装饰设计师的成就记录成册，命名为《论新式排版》')]),
 F('birth_death','1695—1774年',[('S0256','（Louis René Luce, 1695—1774年）')]),
 F('research_boundary','本卡只记其字体与装饰，不记其全部作品',[('S0256','他的设计简单而精致，字形修长而有张力，迅速流行于诗歌排版中')],'inferred','来源只作风格描述'),
]))

# 13 诗歌体
U_.append(U('work','typeface','subject','work-types-poetiques-ch08','诗歌体','吕斯设计的修长张力字体。本卡只记来源所述。',[
 F('title_original','Types Poétiques',[('S0256','并在法国得名“诗歌体”（Types Poétiques）。')]),
 F('object_type','字体',[('S0256','并在法国得名“诗歌体”（Types Poétiques）。')]),
 F('designers','路易斯·勒内·吕斯',[('S0256','他的字体设计相比格朗让的皇家罗马字体更为细长')]),
 F('design_rationale','设计简单精致，字形修长而有张力，流行于诗歌排版',[('S0256','他的设计简单而精致，字形修长而有张力，迅速流行于诗歌排版中')]),
 F('materials','',[],'not_found','S0256 只述字体风格，未写字模材质'),
 F('instance_boundary','本卡指诗歌体这一字体，不指某套字模',[('S0256','并在法国得名“诗歌体”（Types Poétiques）。')],'inferred','来源作字体叙述'),
 F('research_boundary','本卡只记风格与得名，不记各字号',[('S0256','他的字体设计相比格朗让的皇家罗马字体更为细长')],'inferred','来源只作比较'),
]))

# 14 皮埃尔·西蒙·富尼尔·勒·热纳
U_.append(U('person','craftsman','subject','person-fournier-ch08','皮埃尔·西蒙·富尼尔·勒·热纳','发明洛可可装饰字体并统一字号标准的排版设计师。本卡只记来源所述。',[
 F('name_original','Pierre Simon Fournier le Jeune',[('S0259','皮埃尔·西蒙·富尼尔·勒·热纳（Pierre Simon Fournier le Jeune, 1712—1768 年）')]),
 F('professional_roles','排版设计师',[('S0259','生于一个排版设计师家庭')]),
 F('major_works','发明洛可可风格装饰性字体；统一字号大小标准；1764年出版《排版指南》',[('S0259','他不仅发明了一系列洛可可风格的装饰性字体，还前瞻性地统一了字号的大小标准'),('S0259','其巅峰代表作是1764年出版的《排版指南》（Manuel Typographique，图8.16）')]),
 F('birth_death','1712—1768年',[('S0259','（Pierre Simon Fournier le Jeune, 1712—1768 年）')]),
 F('research_boundary','本卡只记其字体与字号标准，不记其全部作品',[('S0259','作为一名装饰设计师，他的作品常用于做精细的花边，尤其是用在扉页的设计上。')],'inferred','来源只作补述'),
]))

# 15 排版指南（富尼尔）
U_.append(U('publication','manual','subject','publication-manuel-typographique-fournier-ch08','《排版指南》（富尼尔）','富尼尔1764年出版的排版著作。本卡只记来源所述。',[
 F('title_original','Manuel Typographique',[('S0259','1764年出版的《排版指南》（Manuel Typographique，图8.16）')]),
 F('publication_type','排版著作',[('S0259','其巅峰代表作是1764年出版的《排版指南》')]),
 F('year_range','1764年',[('S0259','1764年出版的《排版指南》（Manuel Typographique，图8.16）')]),
 F('publisher','皮埃尔·西蒙·富尼尔·勒·热纳',[('S0259','其巅峰代表作是1764年出版的《排版指南》')]),
 F('research_boundary','本卡只记其出版与地位，不记各卷内容',[('S0259','原本是一套四本，然而作者只完成了前两本')],'inferred','来源只作书目说明'),
]))

# 16 迪多家族
U_.append(U('family','family_firm','subject','family-didot-ch08','迪多家族','对法国排版和图书设计施加深远影响的印刷家族。本卡只记来源所述。',[
 F('family_name','迪多',[('S0263','迪多家族的字体和书籍设计与富尼尔·勒·热纳的洛可可风格倾向相反。')]),
 F('lineage_basis','弗朗西斯·迪多1713年建立巴黎印刷和图书销售生意',[('S0263','该家族在弗朗西斯·迪多（François Didot, 1689—1757年）1713年建立巴黎印刷和图书销售生意后')]),
 F('members','弗朗西斯·迪多、弗朗西斯·安布鲁瓦兹、皮埃尔·莱内、费明',[('S0263','其子弗朗西斯·安布鲁瓦兹（François-Ambroise, 1730—1804年）也取得了一系列成就。'),('S0264','弗朗西斯·安布罗西有两个儿子。一个儿子皮埃尔·莱内'),('S0268','接管其父铸字厂的费明在印刷业中更为活跃。')]),
 F('notable_works','引入光滑编织纸张；改良版式测量与点制系统',[('S0263','他为法国印刷业引入了一种光滑的编织纸张'),('S0263','他还改良了富尼尔·勒·热纳的版式测量系统和点制系统（point system）')]),
 F('research_boundary','本卡只记来源所述家族成员与贡献，不记全部谱系',[('S0263','点制系统最终被世界各地的铸字工人所采用并进一步完善。')],'inferred','来源只作影响'),
]))

# 17 点制系统
U_.append(U('term','concept','subject','term-point-system-ch08','点制系统','用点测量确认字体的系统。本条只记来源所述。',[
 F('term_original','point system',[('S0263','点制系统（point system）')]),
 F('term_zh','点制系统',[('S0263','点制系统（point system）')]),
 F('definition','改良自富尼尔的版式测量系统，用点来测量确认字体而非用传统大小区分字号',[('S0263','他还改良了富尼尔·勒·热纳的版式测量系统和点制系统（point system），这样就可以用点来测量确认字体，而非用传统上的“大、小”（petit-romain，小罗马体；gros-romain，大罗马体）来区分字号。')]),
 F('scope_note','本条指迪多改良的点制系统，不推及其他度量体系',[('S0263','点制系统最终被世界各地的铸字工人所采用并进一步完善。')],'inferred','来源特指此系统'),
 F('term_type','concept',[('S0263','点制系统（point system）')],'inferred','依来源所述类别'),
 F('research_boundary','本条只记测量功能，不记具体点数',[('S0263','点制系统最终被世界各地的铸字工人所采用并进一步完善。')],'inferred','来源未给点数'),
]))

# 18 路易斯·布莱叶
U_.append(U('person','designer','subject','person-braille-ch08','路易斯·布莱叶','1824年发明盲人文字系统的国立盲童学校学生。本卡只记来源所述。',[
 F('name_original','Louis Braille',[('S0269','路易斯·布莱叶（Louis Braille, 1809—1852年）')]),
 F('professional_roles','盲人文字系统发明者',[('S0269','路易斯·布莱叶（Louis Braille, 1809—1852年）在1824年就读于国立盲童学校时发明了这套体系。')],'inferred','来源述其发明'),
 F('major_works','1824年发明盲人文字系统',[('S0269','路易斯·布莱叶（Louis Braille, 1809—1852年）在1824年就读于国立盲童学校时发明了这套体系。')]),
 F('birth_death','1809—1852年',[('S0269','（Louis Braille, 1809—1852年）')]),
 F('research_boundary','本卡只记其文字系统，不记其生平',[('S0269','面向 英语读者的通用布莱叶文直到1932年才开始使用')],'inferred','来源只作传播补述'),
]))

# 19 布莱叶文
U_.append(U('work','graphic','subject','work-braille-ch08','布莱叶文','由一到六个点构成的盲人文字系统。本卡只记来源所述。',[
 F('object_type','盲人文字系统',[('S0269','布莱叶发明的一套被普遍采用的盲人文字系统也是法国对于读写方面所做出的重要贡献。')]),
 F('designers','路易斯·布莱叶',[('S0269','在1824年就读于国立盲童学校时发明了这套体系。')]),
 F('design_date','1824年',[('S0269','在1824年就读于国立盲童学校时发明了这套体系。')]),
 F('structure_joint','包含63个字符，每一字符由一到六个点构成，凸起点印制在纸张横线上',[('S0269','这一文字系统包含了63个字符，每一字符由一到六个点来构成。'),('S0269','这些凸起点印制在纸张横线上，并依靠手指在布莱叶文本上的滑动触摸来阅读文字（图8.17）。')]),
 F('materials','',[],'not_found','S0269 只述字符结构，未写纸张之外的材质'),
 F('instance_boundary','本卡指布莱叶文字系统，不指某本图书',[('S0269','一套被普遍采用的盲人文字系统')],'inferred','来源作系统叙述'),
 F('research_boundary','本卡只记字符结构与阅读方式，不记全部语言版本',[('S0269','而布莱叶文发展到今天已经兼容了英法双语之外的很多语言。')],'inferred','来源只作补述'),
]))

# 20 比德迈厄风格
U_.append(U('culture','style','subject','culture-biedermeier-ch08','比德迈厄风格','1815至1848年间本土家具风格，体现日耳曼节制克己品格。本条只记来源所述。',[
 F('culture_type','风格',[('S0273','在面向中产阶级的家具中有一种比德迈厄风格')]),
 F('period_range','1815年至1848年',[('S0273','这种风格多见于1815年至1848年间生产的本土家具。')]),
 F('defining_traits','第一阶段1815至1830式样最为朴素，第二阶段1830至1848装饰性元素更丰富；体现日耳曼民族节制克己的品格',[('S0273','1815年至1830年第一阶段生产的式样最为朴素；1830年至1848年第二阶段的式样设计中装饰性元素则更为丰富。'),('S0273','它体现了日耳曼民族节制克己的品格。')]),
 F('research_boundary','本条只记阶段与品格，不记全部器类',[('S0273','虽然第一阶段的朴素还是让人想起了希腊家具结构的精干，但并未受到希腊装饰的影响')],'inferred','来源只作比较'),
]))

# 21 丹豪瑟家具厂
U_.append(U('institution','workshop','subject','institution-danhauser-ch08','丹豪瑟家具厂','维也纳产量最高的比德迈厄家具制造商。本卡只记来源所述。',[
 F('official_name','丹豪瑟家具厂',[('S0274','维也纳产量最高的比德迈厄家具制造商是丹豪瑟家具厂')]),
 F('founders','约瑟夫·丹豪瑟',[('S0274','约瑟夫·丹豪瑟（Joseph Danhauser, 1780—1829年）是厂主。')]),
 F('locations','维也纳',[('S0274','维也纳产量最高的比德迈厄家具制造商是丹豪瑟家具厂')]),
 F('production_lines','衣柜、书架、柜台、书桌、沙发、扶手椅、脚凳、镜子、台球桌、床、摇篮和枝形吊灯等',[('S0274','丹豪瑟工厂生产的家具种类很多，如衣柜、书架、柜台、书桌、床头柜、沙发、扶手椅、无扶手单人椅、残疾人专用椅、脚凳、镜子、台球桌、床、摇篮和枝形吊灯等。')]),
 F('research_boundary','本卡只记其家具生产线与设计图稿，不记全部作品',[('S0274','其非凡的多样性体现于现存的2500余张设计图稿中。')],'inferred','来源只给图稿数'),
]))

# 22 约瑟夫·丹豪瑟
U_.append(U('person','designer','subject','person-danhauser-ch08','约瑟夫·丹豪瑟','19世纪早期移民维也纳的德国雕塑家和家具工匠，丹豪瑟家具厂厂主。本卡只记来源所述。',[
 F('name_original','Joseph Danhauser',[('S0274','约瑟夫·丹豪瑟（Joseph Danhauser, 1780—1829年）')]),
 F('professional_roles','雕塑家；家具工匠',[('S0274','他是19世纪早期移民维也纳的德国雕塑家和家具工匠。')]),
 F('major_works','设计一条完整的、具有独特视觉风格的家具生产线',[('S0274','丹豪瑟设计了一条完整的、具有独特视觉风格的家具生产线')]),
 F('birth_death','1780—1829年',[('S0274','（Joseph Danhauser, 1780—1829年）')]),
 F('research_boundary','本卡只记其生产线，不记其全部设计',[('S0274','他的工厂仅生产自己设计的家具')],'inferred','来源只作概述'),
]))

# 23 瓦尔鲍姆字体
U_.append(U('work','typeface','subject','work-walbaum-ch08','瓦尔鲍姆字体','19世纪德国主流字体之一，借鉴古典主义。本卡只记来源所述。',[
 F('title_original','Walbaum',[('S0276','略早的瓦尔鲍姆（Walbaum）字体设计跟比德迈厄风格一样都借鉴了古典主义')]),
 F('object_type','字体',[('S0276','该字体可能是19世纪德国的主流字体。')]),
 F('designers','贾斯特斯·埃里希·瓦尔鲍姆',[('S0276','它是铸字工贾斯特斯·埃里希·瓦尔鲍姆（Justus Erich Walbaum, 1768—1837年）设计的')]),
 F('variants','1803年左右受迪多和博多尼影响的罗马体；1828年前投产的德文尖角体',[('S0276','一是1803年左右受迪多和博多尼字体影响而创造的罗马体；二是1828年前投产的德文尖角体。')]),
 F('materials','',[],'not_found','S0276 只述字体风格与版本，未写字模材质'),
 F('instance_boundary','本卡指瓦尔鲍姆字体这一类，不指某套字模',[('S0276','略早的瓦尔鲍姆（Walbaum）字体设计')],'inferred','来源作字体叙述'),
 F('research_boundary','本卡只记版本与风格，不记各字号',[('S0276','瓦尔鲍姆罗马体是一种庄重的字体，其粗细笔画间差异分明且曲线转笔平缓。')],'inferred','来源只作风格描述'),
]))

# 24 贾巴蒂斯塔·博多尼
U_.append(U('person','craftsman','subject','person-bodoni-ch08','贾巴蒂斯塔·博多尼','18世纪意大利最著名印刷匠，发展出摒除装饰的简明设计风格。本卡只记来源所述。',[
 F('name_original','Giambattista Bodoni',[('S0279','贾巴蒂斯塔·博多尼（Giambattista Bodoni, 1740—1813年）')]),
 F('professional_roles','印刷匠',[('S0279','18世纪意大利最著名的印刷匠贾巴蒂斯塔·博多尼')]),
 F('major_works','设计约300种字体；1790年左右以名字命名的罗马字体；1818年出版《排版指南》',[('S0280','博多尼设计了约300种字体，其中最出名的是1790年左右以其名字命名的罗马字体。'),('S0280','博多尼的遗孀和员工在其去世后于1818年将其遗作以两卷本形式出版，命名为《排版指南》（图8.18）')]),
 F('birth_death','1740—1813年',[('S0279','（Giambattista Bodoni, 1740—1813年）')]),
 F('research_boundary','本卡只记其字体与印刷风格，不记全部委托',[('S0279','博多尼当时对洛可可式传统风格持反对态度，并且发展出了一种摒除所有装饰元素、布局简明的设计风格。')],'inferred','来源只作风格定位'),
]))

# 25 博多尼字体
U_.append(U('work','typeface','subject','work-bodoni-ch08','博多尼字体','1790年左右以博多尼名字命名的罗马字体。本卡只记来源所述。',[
 F('title_original','Bodoni',[('S0280','其中最出名的是1790年左右以其名字命名的罗马字体。')]),
 F('object_type','字体',[('S0280','1790年左右以其名字命名的罗马字体')]),
 F('designers','贾巴蒂斯塔·博多尼',[('S0280','博多尼设计了约300种字体')]),
 F('design_date','1790年左右',[('S0280','其中最出名的是1790年左右以其名字命名的罗马字体。')]),
 F('design_rationale','采用极为明显的粗细笔画反差，衬线细如发丝；压缩字体呈现立体感，拉伸字母上下行部分',[('S0280','跟随 巴斯克维尔的脚步，他也在字体中采用了极为明显的粗细笔画反差设计，较细的笔画形如字体的衬线细如发丝。'),('S0280','他还压缩字体以呈现出一种立体感，并且拉伸了字母的上下行部分')]),
 F('materials','',[],'not_found','S0280 只述字体形态，未写字模材质'),
 F('instance_boundary','本卡指博多尼罗马字体这一类，不指某套字模',[('S0280','1790年左右以其名字命名的罗马字体')],'inferred','来源作字体叙述'),
 F('research_boundary','本卡只记形态特征，不记各字号',[('S0280','以博多尼命名的字体预示着现代字体发展的新纪元。')],'inferred','来源只作评价'),
]))

# 26 彼得大帝
U_.append(U('person','administrator','subject','person-peter-the-great-ch08','彼得大帝','1689年开始统治俄罗斯、推动国家工业化的沙皇。本卡只记来源所述。',[
 F('name_original','Peter the Great',[('S0284','彼得大帝（Peter the Great, 1672—1725年）')]),
 F('professional_roles','俄罗斯沙皇',[('S0284','1689年彼得大帝（Peter the Great, 1672—1725年）开始了对俄罗斯的统治')]),
 F('major_works','1697年游历西欧学习造船；发展冶金工业建立军工厂；1700年引入简化国民字母表；1703年创办《新闻》报',[('S0284','1697年游历西欧期间，他熟悉了更为先进的西欧国家情况。'),('S0285','为了供应军备，他集中力量发展冶金工业。'),('S0293','1700年，彼得大帝引入一种简化的“国民字母表”替代古教会斯拉夫语的早期宗教文字'),('S0294','彼得大帝在1703年创建并编辑了第一份不配插图的俄文报纸《新闻》（Vedomosti）。')]),
 F('birth_death','1672—1725年',[('S0284','（Peter the Great, 1672—1725年）')]),
 F('research_boundary','本卡只记其工业化与出版举措，不记全部军政',[('S0295','他在第一个目标上相当成功，而对于第二个目标，尽管他试图将政府控制的制造业逐渐还给私人企业，但这在他逝世之前并无太大进展。')],'inferred','来源只作评价'),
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
    p=f'sources/{DOC}/extract/batch-03.json'
    json.dump({'doc_id':DOC,'batch':'batch-03','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

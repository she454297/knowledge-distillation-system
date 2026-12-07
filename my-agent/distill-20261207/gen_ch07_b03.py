import json, sys, re
sys.path.insert(0,'tools')
from pipeline import norm_text

DOC='2026-design-history-ch07-cultural-encounters'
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
# 1 明代官窑陶瓷
U_.append(U('institution','workshop','subject','institution-ming-kilns-ch07','明代官窑','服务于宫廷的明代陶瓷生产机构。本卡只记来源所述。',[
 F('official_name','明代官窑',[('S0177','明代的官窑陶瓷生产更多服务于宫廷，较少进入贸易流通领域。')]),
 F('production_lines','陶瓷',[('S0177','尤其是陶瓷，受到了君王的慷慨支持。')]),
 F('research_boundary','本卡只记其服务对象与产品取向，不记窑址沿革',[('S0177','陶瓷工匠则谙熟于装饰艺术以迎合宫廷趣味，因而摒弃了宋代的单色瓷。')],'inferred','来源只述取向'),
]))

# 2 青花瓷
U_.append(U('work','ceramic','subject','work-blue-white-porcelain-ch07','青花瓷','结合釉下钴蓝装饰的中国瓷器。本卡只记来源所述。',[
 F('object_type','瓷器',[('S0178','中国瓷器尤其是“青花瓷”开始广泛流行于欧洲。')]),
 F('materials','蓝色颜料（多来自波斯）',[('S0178','用于釉的蓝色颜料多来自于波斯，中国“青花瓷”的发明一定程度上受到波斯陶瓷风格的影响。')]),
 F('design_rationale','最流行的装饰需要结合釉，形成青花风格',[('S0177','最流行的装饰需要结合釉，这也最终形成了为后世西方所知的“青花”风格（图7.16）。')]),
 F('instance_boundary','本卡指青花瓷这一类，不指某件藏品',[('S0178','中国“青花瓷”的发明一定程度上受到波斯陶瓷风格的影响。')],'inferred','来源作类别叙述'),
 F('research_boundary','本卡只记颜料来源与风格形成，不记纹样谱系',[('S0178','1644年清朝建立之后，中国瓷器尤其是“青花瓷”开始广泛流行于欧洲。')],'inferred','来源只述流行'),
]))

# 3 景德镇
U_.append(U('place','city','subject','place-jingdezhen-ch07','景德镇','当时中国最大的瓷器生产地。本卡只记来源所述。',[
 F('modern_name','景德镇',[('S0179','位于江西省东北部的景德镇是当时中国最大的瓷器生产地')]),
 F('place_type','城市',[('S0179','位于江西省东北部的景德镇')]),
 F('note','生产了数量巨大并在日后被世界统称为“china”的瓷器',[('S0179','这里生产了数量巨大并在日后被世界统称为“china”的瓷器。')]),
 F('research_boundary','本卡只记其制瓷地位，不记城市沿革',[('S0179','受益于模块化的生产工艺，中国人将海量的瓷器卖向欧洲')],'inferred','来源只述生产'),
]))

# 4 景德镇模块化生产
U_.append(U('procedure','manufacturing','subject','procedure-jingdezhen-production-ch07','景德镇瓷器模块化生产','以分工方式制作瓷器的工艺组织。本条只记来源所述。',[
 F('action_name','瓷器模块化生产',[('S0179','受益于模块化的生产工艺，中国人将海量的瓷器卖向欧洲')]),
 F('purpose','以细分分工大量生产瓷器供应欧洲',[('S0179','受益于模块化的生产工艺，中国人将海量的瓷器卖向欧洲，欧洲人也第一次见识到中国的系列产品。')]),
 F('inputs','瓷泥、釉、 Blue颜料（来源另见青花瓷卡）',[('S0178','用于釉的蓝色颜料多来自于波斯')],'inferred','来源分散在两块'),
 F('steps','制作一件瓷器的工匠多达70人，每个人仅负责流程中的一小部分',[('S0179','制作一件瓷器的工匠多达70人，每个人仅负责流程中的一小部分，这种分工比同时期的欧洲要细致得多。')]),
 F('outputs','成组瓷器',[('S0179','欧洲人也第一次见识到中国的系列产品。')]),
 F('research_boundary','本条只记分工人数与产出，不记具体工序',[('S0183','景德镇完成瓷器制作后，大部分的装饰交由专业工坊中的艺术家完成。')],'inferred','来源未列工序'),
]))

# 5 瓷器装饰工坊
U_.append(U('institution','workshop','subject','institution-jingdezhen-decor-ch07','景德镇瓷器装饰工坊','完成瓷器后承担装饰的专业工坊。本卡只记来源所述。',[
 F('official_name','景德镇瓷器装饰工坊',[('S0183','景德镇完成瓷器制作后，大部分的装饰交由专业工坊中的艺术家完成。')]),
 F('workforce','专业工坊中的艺术家',[('S0183','大部分的装饰交由专业工坊中的艺术家完成。')]),
 F('production_lines','树木、花草、亭阁、钓鱼、渔船或飞鸟等装饰题材',[('S0183','装饰处于瓷器的正中位置，内容的选择相对有限，如树木、花草、亭阁、钓鱼、渔船或飞鸟。')]),
 F('research_boundary','本卡只记装饰分工与题材，不记各工坊沿革',[('S0183','工匠把装饰模块用不同方式组合在一起，印于盘子、碗和杯子上')],'inferred','来源只述组合方式'),
]))

# 6 官帽椅
U_.append(U('work','furniture','subject','work-guanmao-chair-ch07','官帽椅','明清家具代表作，靠背横杆形似明代官帽两翼。本卡只记来源所述。',[
 F('object_type','椅子',[('S0188','明清时代家具的杰出代表作是一种“官帽椅”')]),
 F('structure_joint','水平的木制座位，竖直的椅脚，带略微弧度的靠背以及扶手',[('S0188','椅子有水平的木制座位，竖直的椅脚，带有略微弧度的靠背以及扶手。')]),
 F('design_rationale','靠背上沿水平横杆形似明代官员帽子的两翼，并因此得名',[('S0188','它的靠背上沿水平的横杆形似于明代官员帽子的两翼，并因此得名（图7.17）。')]),
 F('instance_boundary','本卡指官帽椅这一类，不指某件藏品',[('S0188','明清时代家具的杰出代表作是一种“官帽椅”')],'inferred','来源作类别叙述'),
 F('research_boundary','本卡只记得名与结构，不记各流派变体',[('S0188','还有一种类似的椅子，靠背换成了圆形的曲 面。')],'inferred','来源只补一句'),
]))

# 7 李渔
U_.append(U('person','critic','subject','person-li-yu-ch07','李渔','明清时期代表文人室内装饰与家具态度的作者。本卡只记来源所述。',[
 F('name_original','李渔',[('S0190','明清时期，李渔（1611—1680年）最能代表当时文人对于室内装饰和家具的态度。')]),
 F('professional_roles','文人；室内装饰作者',[('S0190','他辞官转而追求美的哲学，另外在园艺、织物和家具制作上也有相当丰富的经验。')],'inferred','来源述其经历'),
 F('major_works','《闲情偶寄》',[('S0190','在作品《闲情偶寄》中，他对室内装饰表达了自己的看法。')]),
 F('birth_death','1611—1680年',[('S0190','（1611—1680年）')]),
 F('research_boundary','本卡只记其装饰主张与著作，不记其全部作品',[('S0190','他认为自然是美的源头。')],'inferred','来源只述观点'),
]))

# 8 暖椅
U_.append(U('work','furniture','subject','work-warm-chair-ch07','暖椅','李渔设想的书桌椅子组合，可保暖并兼作轿子。本卡只记来源所述。',[
 F('object_type','桌椅组合',[('S0191','他设想了一种由书桌和椅子组合成的“暖椅”')]),
 F('designers','李渔',[('S0191','李渔也提倡实用性，他设想了一种由书桌和椅子组合成的“暖椅”')]),
 F('design_rationale','提倡实用性：书桌下置火盆或炭盘取暖，侧面小门方便书童添炭，串上横杆可变成轿子',[('S0191','书桌下面有火盆或者可以放置炭火的金属盘，这样用几块炭火就可以保暖；桌子的侧面有小门，方便书童添加木炭；这种组合还被用于床铺，椅子串上两根横杆还能变成一顶轿子。')]),
 F('instance_boundary','本卡指李渔设想的暖椅，不推及实物存世',[('S0191','他设想了一种由书桌和椅子组合成的“暖椅”')],'inferred','来源用「设想」'),
 F('research_boundary','本卡只记结构与用途，不记其实物制作',[('S0191','李渔在有关室内装饰的一部研究著作中写道')],'inferred','来源只引文字'),
]))

# 9 足利尊氏
U_.append(U('person','administrator','subject','person-ashikaga-takauji-ch07','足利尊氏','开启室町幕府时代的将军。本卡只记来源所述。',[
 F('name_original','Ashikaga Takauji',[('S0193','足利尊氏（Ashikaga Takauji）')]),
 F('professional_roles','将军',[('S0194','将军在1338年开启了新的幕府时代——室町（Muromachi）时代')],'inferred','来源以将军续述'),
 F('major_works','1338年开启室町幕府时代',[('S0194','将军在1338年开启了新的幕府时代——室町（Muromachi）时代，皇室地位最终消失')]),
 F('research_boundary','本卡只记其开启幕府，不记其全部战役',[('S0194','权力的转移伴随着手工技艺、金属加工工艺的外流')],'inferred','来源重在工艺外流'),
]))

# 10 日本行会（座）
U_.append(U('institution','association','subject','institution-za-ch07','座（日本行会）','寺院发起、名门保护的手艺人行会。本卡只记来源所述。',[
 F('official_name','座',[('S0195','商人和手艺人很多都成立了行会，人们称之为“ $^{2}$ ”（译者注：座，英文音“za”，中文意“同业组合”）')]),
 F('founders','寺院发起',[('S0195','它们由寺院发起成立，还有一些名门望族为其提供保护以换取利益。')]),
 F('research_boundary','本卡只记其性质与地位，不记各行会名册',[('S0195','日本的“ $^{2}$ ”与欧洲行会有一些相似之处，而两者的主要不同在于日本的行会不像欧洲行会那样能够获取官方认证或批准。')],'inferred','来源只作比较'),
]))

# 11 织田信长
U_.append(U('person','administrator','subject','person-oda-nobunaga-ch07','织田信长','战国时代末期掌控大部分国土并开启统一进程的大名。本卡只记来源所述。',[
 F('name_original','Oda Nobunaga',[('S0196','织田信长（Oda Nobunaga, 1534—1582年）')]),
 F('professional_roles','大名；军事统领',[('S0196','一位势力强大的大名织田信长')]),
 F('major_works','重整经济推行自由市场；第一次将火器用于战事；下令建造六艘铁甲安宅船',[('S0196','他着力重整日本经济，将重心从农业转向了商业，发布了刺激商业发展的政策，推行自由 的市场体制来取代之前强大而刻板的专业协会和行会组织。'),('S0196','作为军事统领，织田信长改变了日本战争的形式，他第一次将火器应用于战事'),('S0197','1576年，织田信长下令建造六艘铁甲安宅船，这是历史上的第一艘铁甲战船。')]),
 F('birth_death','1534—1582年',[('S0196','（Oda Nobunaga, 1534—1582年）')]),
 F('research_boundary','本卡只记其经济、火器与造船举措，不记全部战役',[('S0196','他的继位人丰臣秀吉（Toyotomi Hideyoshi, 约1537—1598年）在1590年完成了统一大业。')],'inferred','来源只补统一'),
]))

# 12 安宅船
U_.append(U('work','vehicle','subject','work-atakebune-ch07','安宅船','战国时代最大的船只，织田信长建造铁甲版本。本卡只记来源所述。',[
 F('title_original','Atakebune',[('S0197','其中最大的船只叫作“安宅船”（Atakebune）。')]),
 F('object_type','战船',[('S0197','1576年，织田信长下令建造六艘铁甲安宅船，这是历史上的第一艘铁甲战船。')]),
 F('materials','铁甲（铁甲船）',[('S0197','由于它们巨大的吨位，这些船在日本被称作“tekkosen（大铁甲船）”，相比战船来说，它们更像是漂浮的堡垒。')]),
 F('design_date','1576年下令建造六艘铁甲安宅船',[('S0197','1576年，织田信长下令建造六艘铁甲安宅船，这是历史上的第一艘铁甲战船。')]),
 F('structure_joint','不能靠帆驱动，只能依靠划桨手提供动力',[('S0197','这样的庞然大物已经不能靠帆驱动，只能依靠划桨手提供动力。')]),
 F('instance_boundary','本卡指织田信长所造铁甲安宅船，不推及所有安宅船',[('S0197','1576年，织田信长下令建造六艘铁甲安宅船')],'inferred','来源特指此批'),
 F('research_boundary','本卡只记吨位、装甲与动力，不记建造细节',[('S0197','装备上火炮和大口径步枪之后，织田信长的战船击败了敌方的木质船。')],'inferred','来源只述战果'),
]))

# 13 朱印船
U_.append(U('work','vehicle','subject','work-red-seal-ship-ch07','朱印船','经德川幕府授予朱印经营海外贸易的武装船只。本卡只记来源所述。',[
 F('title_original','Red Seal',[('S0198','如带有武装的朱印（Red Seal）船经德川幕府授予朱印，可以经营海外贸易。')]),
 F('object_type','武装贸易船',[('S0198','如带有武装的朱印（Red Seal）船经德川幕府授予朱印，可以经营海外贸易。')]),
 F('design_rationale','结合了西方、日本和中国的船舶设计',[('S0198','朱印船比葡萄牙克拉克商船稍小，它结合了西方、日本和中国的船舶设计。')]),
 F('instance_boundary','本卡指朱印船这一类，不指单艘',[('S0198','朱印船比葡萄牙克拉克商船稍小')],'inferred','来源作类别叙述'),
 F('research_boundary','本卡只记授权、尺度与设计来源，不记各船航次',[('S0198','他们不断从暹罗的大城府（Ayutthaya）订购新的船只')],'inferred','来源只提订购地'),
]))

# 14 火绳枪
U_.append(U('work','tool','subject','work-musket-ch07','火绳枪','1543年由葡萄牙船只引入日本的步枪。本卡只记来源所述。',[
 F('object_type','步枪（火绳枪）',[('S0202','步枪（又称火绳枪）被引入日本')]),
 F('design_date','1543年引入；1550年日本工厂开始大规模生产',[('S0202','1543年，一艘葡萄牙船只偶然在日本主岛外的一个岛上登陆，步枪（又称火绳枪）被引入日本'),('S0202','到了1550年，日本工厂开始大规模生产这种枪支')]),
 F('research_boundary','本卡只记引入与生产时间，不记枪械形制',[('S0202','织田信长率先将其应用于战争。')],'inferred','来源未述形制'),
]))

# 15 加藤景正
U_.append(U('person','craftsman','subject','person-kato-shirozaemon-ch07','加藤景正','约1227年赴中国学习陶瓷技术、后在濑户设厂的日本陶工。本卡只记来源所述。',[
 F('name_original','Kato Shirozaemon',[('S0204','日本陶工加藤景正（Kato Shirozaemon，生卒年不详，亦称Toshiro）')]),
 F('name_variants','Toshiro',[('S0204','亦称Toshiro')]),
 F('professional_roles','陶工',[('S0204','日本陶工加藤景正')]),
 F('major_works','约1227年抵达中国学习陶瓷技术；返回后在濑户成立制造工厂',[('S0204','大约于1227年抵达中国学习陶瓷技术。'),('S0204','数年之后，他返回日本，在濑户（Seto）成立了一间制造工厂。')]),
 F('birth_death','生卒年不详',[('S0204','（Kato Shirozaemon，生卒年不详，亦称Toshiro）')]),
 F('research_boundary','本卡只记其学艺与设厂，不记其全部作品',[('S0204','不久，这一地区出现了200多座窑炉，烧制了大量陶器。')],'inferred','来源只述地区后果'),
]))

# 16 千利休
U_.append(U('person','craftsman','subject','person-sen-rikyu-ch07','千利休','16世纪茶道大师，为茶道带来美学改良。本卡只记来源所述。',[
 F('name_original','Sen Rikyu',[('S0205','千利休（Sen Rikyu，约1521—1591年）是16世纪时的茶道大师')]),
 F('professional_roles','茶道大师',[('S0205','千利休（Sen Rikyu，约1521—1591年）是16世纪时的茶道大师')]),
 F('major_works','构想独立茶室；以极简不对称器具替代中国茶具',[('S0206','千利休构想了一种独立的茶室，其中的一个房间可用来清洗茶具。'),('S0206','他放弃了之前中国的茶具设计，创造了具有极简风格的器具，用不对称的设计来消解完美主义。')]),
 F('birth_death','约1521—1591年',[('S0205','（Sen Rikyu，约1521—1591年）')]),
 F('research_boundary','本卡只记其茶室与器具设计，不记其全部茶事',[('S0205','他起先为织田信长和丰臣秀吉服务')],'inferred','来源只提服务对象'),
]))

# 17 乐烧
U_.append(U('work','ceramic','subject','work-raku-ware-ch07','乐烧','朝次郎制作的手造茶碗样式。本卡只记来源所述。',[
 F('title_original','Raku ware',[('S0206','名曰“乐烧”器（Raku ware），其中“Raku”意为“欣赏、放松”。')]),
 F('object_type','茶碗',[('S0206','朝次郎用红色或黑色的陶土制作出的茶碗样式粗犷，名曰“乐烧”器（Raku ware）')]),
 F('materials','红色或黑色的陶土',[('S0206','朝次郎用红色或黑色的陶土制作出的茶碗样式粗犷')]),
 F('designers','朝次郎（Chojiro）',[('S0206','千利休还请了制瓦师朝次郎（Chojiro, 1516—约1592年）制作了特殊的手造茶碗。')]),
 F('production_method','高温烧制至通红时取出，放在露天或特制容器中冷却，形成带铅的光泽',[('S0206','每个碗都用高温烧制，在窑炉中烧制得通红时取出，放在露天或特制的容器中冷却，形成带有铅的光泽。')]),
 F('instance_boundary','本卡指乐烧这一类茶碗，不指单件',[('S0206','名曰“乐烧”器（Raku ware）')],'inferred','来源作类别叙述'),
 F('research_boundary','本卡只记材料与烧制，不记各代传承',[('S0206','朝次郎发明的特殊烧制技术流传到了后世，形成了日本陶瓷生产的独特风格。')],'inferred','来源只作结论'),
]))

# 18 家纹
U_.append(U('term','concept','subject','term-mon-ch07','家纹','日本家族或部落的单色纹饰。本条只记来源所述。',[
 F('term_original','mon',[('S0207','家纹（mon，亦作“kamon”“monsho”）是日本历史上一个家族或部落的纹饰，和欧洲的纹章盾类似。')]),
 F('term_zh','家纹',[('S0207','家纹（mon，亦作“kamon”“monsho”）')]),
 F('definition','日本历史上家族或部落的单色图标纹饰，类似欧洲纹章盾',[('S0207','家纹（mon，亦作“kamon”“monsho”）是日本历史上一个家族或部落的纹饰，和欧洲的纹章盾类似。'),('S0207','它是一种单色的图标，如以一朵花、一只鸟或是一支箭、一只水轮、一个风扇等物件封缩在圆形边框里面。')]),
 F('scope_note','本条指日本家纹，不推及其他纹章体系',[('S0207','和欧洲的纹章盾类似。')],'inferred','来源以欧洲作比'),
 F('term_type','concept',[('S0207','是日本历史上一个家族或部落的纹饰')],'inferred','依来源所述类别'),
 F('research_boundary','本条只记形制与使用范围，不记全部纹样谱',[('S0207','15世纪出版的一本家纹书籍收纳了超过250种不同的家纹。')],'inferred','来源只给总数'),
]))

# 19 耶稣会长崎印刷
U_.append(U('institution','publisher','subject','institution-jesuit-nagasaki-ch07','耶稣会长崎印刷所','1590年在长崎设立、引入欧洲印刷机的印刷机构。本卡只记来源所述。',[
 F('official_name','耶稣会印刷所',[('S0211','1590年，耶稣会在长崎（Nagasaki）获得了一块封地，他们从欧洲带过来一台印刷机，并迅速刻出了一版日语铅字。')]),
 F('locations','长崎',[('S0211','耶稣会在长崎（Nagasaki）获得了一块封地')]),
 F('production_lines','日语铅字印刷；出版《平家物语》部分章节、汉日双语字典及日语词典语法',[('S0211','耶稣会出版社还出版了第一份日本文学作品《平家物语》（Heike monogatari）的部分章节、一部汉日双语字典，以及葡萄牙耶稣会教父诺昂·罗德格斯（João Rodrigues）的日语词典和语法著作。')]),
 F('research_boundary','本卡只记其设立与出版物，不记传教全过程',[('S0211','第一版图书的读者是传教士及其学生')],'inferred','来源只述读者'),
]))

# 20 后阳成天皇与皇家版本
U_.append(U('event','commission','subject','event-imperial-editions-ch07','皇家版本的刊印','丰臣秀吉抢夺朝鲜印刷部门后，1593年日本利用朝鲜活字印制第一批书籍。本条只记来源所述。',[
 F('event_type','委托刊印',[('S0212','未来的幕府将军丰臣秀吉抢夺了朝鲜印刷部门，带回了印刷设备和活字印刷术。')]),
 F('date_range','1593年',[('S0212','1593年，日本利用朝鲜的活字印刷印制了第一批书籍')]),
 F('process','丰臣秀吉抢夺朝鲜印刷部门并把设备献给后阳成天皇；1593年用朝鲜活字印制第一批书籍，天皇启用日语字型',[('S0212','这些战利品献给了后阳成（Go-Yozei）天皇，并立即投入了使用。'),('S0212','1593年，日本利用朝鲜的活字印刷印制了第一批书籍，后阳成天皇启用了一套日语字型，他和继承者用此印刷的一系列书籍被后世称为“皇家版本”。')]),
 F('research_boundary','本条只记印刷来源与书名，不记全部版本',[('S0212','这批图书大部分是中文，但还有一部分是公元8世纪编辑的日本早期编年史。')],'inferred','来源只述构成'),
]))

# 21 德川家康
U_.append(U('person','administrator','subject','person-tokugawa-ieyasu-ch07','德川家康','1603年开启德川幕府时代并重视印刷的统治者。本卡只记来源所述。',[
 F('name_original','Tokugawa Ieyasu',[('S0213','德川家康在1603年开启了德川幕府时代')],'inferred','来源以中文名叙述，原名据卡名标注'),
 F('professional_roles','幕府将军',[('S0213','德川家康在1603年开启了德川幕府时代，他对印刷也很感兴趣。')],'inferred','来源述其开启幕府'),
 F('major_works','1600年前拥有十万片木制雕版；1599年至1606年间印制以中文著作为主的大批书籍',[('S0213','1600年之前，他拥有十万片木制雕版，在1599年到1606年之间印制了以中文著作为主的大批书籍。')]),
 F('research_boundary','本卡只记其印刷活动，不记其政治功业',[('S0213','德川家康在1603年开启了德川幕府时代')],'inferred','来源只作时点'),
]))

# 22 本阿弥光悦
U_.append(U('person','craftsman','subject','person-honami-koetsu-ch07','本阿弥光悦','著名书法家、茶道陶艺创始人和漆器制作师。本卡只记来源所述。',[
 F('name_original','Hon’ami Koetsu',[('S0213','本阿弥光悦（Hon’ami '),('S0214','Koetsu, 1558—1637年）')]),
 F('professional_roles','书法家；茶道陶艺创始人；漆器制作师',[('S0214','本阿弥光悦是一位著名的书法家、茶道陶艺的创始人和漆器制作师')]),
 F('major_works','与角仓素庵联合成立报刊；以书法技艺制作印刷雕版并负责《伊势物语》艺术指导',[('S0213','他认为，印刷业中贡献最大的是本阿弥光悦（Hon’ami '),('S0214','Koetsu, 1558—1637年）和角仓素庵（Simunokura Soan, 1571—1632年）联合成立的报刊。'),('S0214','本阿弥光悦很可能是以书法技艺制作印刷雕版，并负责书籍的艺术指导。')]),
 F('birth_death','1558—1637年',[('S0214','（Simunokura Soan, 1571—1632年）'),('S0214','Koetsu, 1558—1637年）')]),
 F('research_boundary','本卡只记其印刷与工艺身份，不记其全部作品',[('S0214','他们的书籍根据印刷所在地命名，即京都的左贺区（Saga）。')],'inferred','来源只作补述'),
]))

# 23 伊势物语
U_.append(U('publication','book','subject','publication-ise-monogatari-ch07','《伊势物语》','本阿弥光悦与角仓素庵印制的高水平活字文学作品。本卡只记来源所述。',[
 F('title_original','Ise monogatari',[('S0214','如《伊势物语》（Ise monogatari，图7.19）。')]),
 F('publication_type','文学作品',[('S0214','内容主要是为小众的鉴赏家欣赏的文学作品，如《伊势物语》（Ise monogatari，图7.19）。')]),
 F('year_range','1608年（图注）',[('S0220','图7.19：本阿弥光悦、角仓素庵，《伊势物语》，1608年。')]),
 F('contents','为小众鉴赏家欣赏的文学作品',[('S0214','大部分书籍使用了日语而非中文，内容主要是为小众的鉴赏家欣赏的文学作品')]),
 F('research_boundary','本卡只记其刊印者与美学地位，不记全文',[('S0215','《伊势物语》是活字印刷可以制作出高水平美学作品的例证')],'inferred','来源只作评价'),
]))

# 24 木刻印刷工序
U_.append(U('procedure','printing','subject','procedure-japan-woodblock-ch07','日本木刻印刷工序','德川幕府时代分工匠负责的木刻印刷流程。本条只记来源所述。',[
 F('action_name','木刻印刷',[('S0216','在德川幕府时代，木刻印刷被分成了一系列工序，每道工序有专门的工匠负责')]),
 F('purpose','以分工方式印制书籍与插图',[('S0216','插图也越来越普遍')]),
 F('inputs','木刻雕版',[('S0215','印刷商更愿意重复使用木刻雕版来印刷新书，而不用重新设置活字。')]),
 F('steps','雕版刻工、印刷工和装订工分工负责',[('S0216','如雕版刻工、印刷工和装订工。')]),
 F('outputs','带插图的书籍',[('S0216','插图也越来越普遍')]),
 F('research_boundary','本条只记分工名称，不记各工序技术细节',[('S0216','插图也越来越普遍，一些')],'inferred','来源在此处截断'),
]))

# 25 朝鲜金属活字
U_.append(U('term','technique_name','subject','term-korean-type-ch07','朝鲜金属活字','朝鲜13世纪早期开始使用的金属活字。本条只记来源所述。',[
 F('term_original','金属活字',[('S0225','朝鲜的活字印刷始于13世纪早期。')]),
 F('term_zh','金属活字',[('S0225','朝鲜采用了金属材料制作活字进行弥补。')]),
 F('definition','因缺少硬木而改用金属材料制作的活字',[('S0225','中国的活字使用硬木制作而成，在缺少这类资源的情况下，朝鲜采用了金属材料制作活字进行弥补。')]),
 F('scope_note','本条指朝鲜的金属活字，不推及其他地区',[('S0225','由于在铜质钟、雕像和造币上的经验与成就，朝鲜在金属活字制作技术上也有其优势。')],'inferred','来源特指朝鲜'),
 F('term_type','technique_name',[('S0225','朝鲜采用了金属材料制作活字')],'inferred','依来源所述技术'),
 F('research_boundary','本条只记材料选择与优势，不记字模形制',[('S0226','朝鲜的活字印刷早于德国，这标志着排版印刷术源于东亚。')],'inferred','来源只作论断'),
]))

# 26 世宗大王与训民正音
U_.append(U('work','graphic','subject','work-hangul-ch07','朝鲜语字母表书写符','1446年世宗大王推广的拼音字母。本卡只记来源所述。',[
 F('title_original','Hangul',[('S0227','1446年，他推广了一种被称为“朝鲜语字母表书写符”（Hangul）的拼音字母。')]),
 F('object_type','拼音字母',[('S0227','1446年，他推广了一种被称为“朝鲜语字母表书写符”（Hangul）的拼音字母。')]),
 F('designers','世宗大王召集的学者',[('S0227','1418年至1450年间的统治者世宗大王（Sejong the Great）召集了一众学者研究书写文字的简化。')]),
 F('design_date','1446年推广',[('S0227','1446年，他推广了一种被称为“朝鲜语字母表书写符”（Hangul）的拼音字母。')]),
 F('design_rationale','为提高民众识字率而研究文字简化；以字块集合形成音节',[('S0227','虽然朝鲜使用中国书法作为其书写语言的基础，但为了提高民众的识字率'),('S0227','与希腊和罗马字母不同，朝鲜语字母不是线性书写的，而是以字块集合形成音节。')]),
 F('instance_boundary','本卡指这套拼音字母，不推及全部朝鲜文字',[('S0227','1446年，他推广了一种被称为“朝鲜语字母表书写符”（Hangul）的拼音字母。')],'inferred','来源指此套字母'),
 F('research_boundary','本卡只记推广目的与结构，不记字母表全表',[('S0227','这种拼音其后进入大众文化领域，在妇女和通俗小说作家中使用得更多。')],'inferred','来源只述传播'),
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

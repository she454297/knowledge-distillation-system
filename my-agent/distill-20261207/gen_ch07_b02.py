import json, sys, re
sys.path.insert(0, 'tools')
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
# 1 安东尼奥·德·埃斯皮诺萨
U_.append(U('person','craftsman','subject','person-espinoza-ch07','安东尼奥·德·埃斯皮诺萨','来自塞维利亚、在墨西哥真正制造铅字的铸字工。本卡只记来源所述。',[
 F('name_original','Antonio de Espinosa',[('S0053','安东尼奥·德·埃斯皮诺萨（Antonio de Espinosa, 生年不详—1630 年）')]),
 F('professional_roles','铸字工',[('S0053','来自塞维利亚的铸字工安东尼奥·德·埃斯皮诺萨')]),
 F('major_works','为胡安·帕布洛设计新字样，后自立出版社',[('S0053','他为胡安·帕布洛设计了新的字样，帮助他提高了第一批出版物的质量。'),('S0053','埃斯皮诺萨最终开始了自己的出版社生意，在出版物设计和发行量方面都超过了之前供职的公司。')]),
 F('birth_death','生年不详—1630年',[('S0053','（Antonio de Espinosa, 生年不详—1630 年）')]),
 F('research_boundary','本卡只记其铸字与设计，不记其全部出版物',[('S0053','期间值得一提的是阿隆索·德·莫利纳（Alonso de Molina）1571 年的《西墨双语词典》')],'inferred','来源只举此例'),
]))

# 2 安东尼奥·里卡多
U_.append(U('person','craftsman','subject','person-ricardo-ch07','安东尼奥·里卡多','在利马成立南美洲第一家出版社的印刷商。本卡只记来源所述。',[
 F('name_original','Antonio Ricardo',[('S0054','安东尼奥·里卡多（Antonio Ricardo, 1532—约1605/1606年）')]),
 F('professional_roles','印刷商',[('S0054','印刷商是意大利都灵的安东尼奥·里卡多')]),
 F('major_works','1584年在利马成立南美洲第一家出版社',[('S0054','1584年，南美洲的第一家出版社成立于秘鲁的利马（Lima），印刷商是意大利都灵的安东尼奥·里卡多')]),
 F('birth_death','1532—约1605/1606年',[('S0054','（Antonio Ricardo, 1532—约1605/1606年）')]),
 F('research_boundary','本卡只记其设厂与首份出版物，不记其全部书目',[('S0054','其第一份出版物很有可能是一则有关历法修订的皇家公告')],'inferred','来源用「很有可能」'),
]))

# 3 丰塞卡
U_.append(U('person','craftsman','subject','person-fonseca-ch07','安东尼奥·伊西多尔·达·丰塞卡','1747年在里约热内卢成立巴西第一个有据可查出版机构的葡萄牙印刷商。本卡只记来源所述。',[
 F('name_original','Antônio Izidoro da Fonseca',[('S0056','安东尼奥·伊西多尔·达·丰塞卡（Antônio Izidoro da Fonseca, 1728—约1760年）')]),
 F('professional_roles','葡萄牙印刷商',[('S0056','葡萄牙印刷商安东尼奥·伊西多尔·达·丰塞卡')]),
 F('major_works','1747年在里约热内卢成立印刷社',[('S0056','1747年，葡萄牙印刷商安东尼奥·伊西多尔·达·丰塞卡（Antônio Izidoro da Fonseca, 1728—约1760年）在里约热内卢成立了一家印刷社，它是巴西第一个有据可查的出版机构。')]),
 F('birth_death','1728—约1760年',[('S0056','（Antônio Izidoro da Fonseca, 1728—约1760年）')]),
 F('research_boundary','本卡只记其设厂，不记巴西此前无名的印刷厂',[('S0056','巴西的第一座印刷厂设在北部的累西腓（Recife），然而印刷商的名字已无从考证')],'inferred','来源区分有据与无名'),
]))

# 4 卡洛斯·哈布雷
U_.append(U('person','craftsman','subject','person-habre-ch07','卡洛斯·哈布雷','古巴第一位可考的印刷商。本卡只记来源所述。',[
 F('name_original','Carlos Habré',[('S0056','卡洛斯·哈布雷（Carlos Habré，生卒年不详）')]),
 F('professional_roles','印刷商',[('S0056','古巴第一位可考的印刷商名叫卡洛斯·哈布雷')]),
 F('major_works','《药物的海关费率》（1723年）为其第一份见载出版物',[('S0056','但是《药物的海关费率》（Tarifa General de Precios de Medicinas, 1723年）是他第一份见载的出版物。')]),
 F('birthplace','佛兰德（今比利时西部地区）',[('S0056','生于佛兰德（Flemish，今比利时西部地区）。')]),
 F('birth_death','生卒年不详',[('S0056','（Carlos Habré，生卒年不详）')]),
 F('research_boundary','本卡只记其身份、出身与首份出版物，不记其全部印本',[('S0056','不同寻常的是，哈布雷印刷厂的字体采用了法国而非西班牙的风格。')],'inferred','来源只补述字体'),
]))

# 5 桦树皮独木舟
U_.append(U('work','vehicle','subject','work-birchbark-canoe-ch07','桦树皮独木舟','北美东北海岸土著用桦树皮制作的独木舟。本卡只记来源所述。',[
 F('object_type','独木舟',[('S0060','可以用来盖房子，还能将其紧密地包裹在木质船架外面制作独木舟。')]),
 F('materials','桦树皮、木质船架、根须、树脂',[('S0060','东北海岸的土著人发现桦树皮既柔韧又防水'),('S0060','当地人用根须把桦树皮缝在一块，再用树脂堵住缝隙。')]),
 F('dimensions','典型长约15英尺（约4.57米）；打仗所用轻舟长达100英尺（约30.48米），可容纳20名桨手',[('S0060','一艘典型的独木舟长约15英尺（约4.57米），可以用来运送货物、猎人和渔夫（图7.07）。'),('S0060','打仗所用的轻舟长达100英尺（约30.48米），可容纳20名桨手。')]),
 F('instance_boundary','本卡指桦树皮独木舟这一类，不指掏空树干而成的另一种独木舟',[('S0060','土著人还有一种独木舟，是用一根长树干掏空而成，它最先出现在美国东南部。')],'inferred','来源区分两类'),
 F('research_boundary','本卡只记材料与尺度，不记各族全部船型',[('S0060','东北部的阿尔冈昆（Algonquin）印第安人最先使用独木舟，西部地区紧随其后。')],'inferred','来源只提先后'),
]))

# 6 圆锥形帐篷
U_.append(U('work','product','subject','work-tipi-ch07','圆锥形帐篷','游牧平原印第安人发明的可携带帐篷。本卡只记来源所述。',[
 F('object_type','圆锥形帐篷',[('S0061','游牧的平原（Plains）印第安人发明了一种轻便可携带以供居住的圆锥形帐篷（图7.08）。')]),
 F('materials','长杆骨架、防水兽皮',[('S0061','帐篷由三四根长杆组成骨架，再用一些杆子搭好，外面蒙上防水的兽皮，可用来抵御草原上的风沙雨水。')]),
 F('structure_joint','顶部开口的圆锥形结构利于中间火炉排烟',[('S0061','这种顶部开口构造的圆锥形结构利于中间的火炉排烟。')]),
 F('design_rationale','可折叠起来用马匹运输，也为运输其他用品提供载体',[('S0061','在迁徙时，帐篷可以折叠起来用马匹运输。如此一来，帐篷也为运输其他用品提供了载体。')]),
 F('instance_boundary','本卡指平原印第安人的圆锥形帐篷，不推及其他帐篷',[('S0061','游牧的平原（Plains）印第安人发明了一种轻便可携带以供居住的圆锥形帐篷')],'inferred','来源特指平原'),
 F('research_boundary','本卡只记结构与迁移功能，不记装饰纹样',[('S0061','墙壁下部和地板周围用内衬围挡起来，生活在里面的人得以免受穿堂风的困扰。')],'inferred','来源未述纹样'),
]))

# 7 马库斯·杰尼根
U_.append(U('person','scholar','subject','person-jernigan-ch07','马库斯·杰尼根','将黑人奴隶工匠与白人主人关系分为四类的研究者。本卡只记来源所述。',[
 F('name_original','Marcus Jernigan',[('S0075','马库斯·杰尼根（Marcus Jernigan）')]),
 F('professional_roles','研究者',[('S0075','马库斯·杰尼根（Marcus Jernigan）将掌握工匠技艺的黑人奴隶及其白人主人的关系分成了四种类型')],'inferred','来源述其分类工作'),
 F('major_works','将奴隶工匠与主人关系分成四种类型',[('S0075','马库斯·杰尼根（Marcus Jernigan）将掌握工匠技艺的黑人奴隶及其白人主人的关系分成了四种类型')]),
 F('research_boundary','本卡只记其四分法，不记其其他研究',[('S0075','第四种是获得自由的黑奴，他们可以自由寻找工作机会。')],'inferred','来源只述此分类'),
]))

# 8 长柄大镰刀
U_.append(U('work','tool','subject','work-scythe-ch07','新英格兰长柄大镰刀','新英格兰农民把欧洲短镰加长加弯而成的收割工具。本卡只记来源所述。',[
 F('object_type','长柄大镰刀',[('S0078','由此，长柄大镰刀自然有利于农民收割，刈痕更整齐，收割面也更大。')]),
 F('design_rationale','加长加弯后能在农田中站得稍直，工作更久也不会疲惫',[('S0078','新英格兰的农民也把欧洲较短的镰刀加长、加弯，这样能在农田中站得稍直，工作更久也不会疲惫。')]),
 F('instance_boundary','本卡指新英格兰改良的长柄大镰刀，不推及其他镰刀',[('S0078','效仿斧子的改进，新英格兰的农民也把欧洲较短的镰刀加长、加弯')],'inferred','来源特指此地'),
 F('research_boundary','本卡只记改良动机与效果，不记制造工艺',[('S0078','刈痕更整齐，收割面也更大。')],'inferred','来源未述工艺'),
]))

# 9 史蒂芬·戴
U_.append(U('person','craftsman','subject','person-stephen-day-ch07','史蒂芬·戴','英国锁匠，在坎布里奇成立印刷厂并印刷殖民地第一本书。本卡只记来源所述。',[
 F('name_original','Stephen Day',[('S0091','英国锁匠史蒂芬·戴（Stephen Day，约 1594—1698 年）')]),
 F('professional_roles','锁匠；印刷商',[('S0091','英国锁匠史蒂芬·戴（Stephen Day，约 1594—1698 年）在马萨诸塞州的坎布里奇（Cambridge）成立了坎布里奇印刷厂')],'inferred','来源述其出身与设厂'),
 F('major_works','成立坎布里奇印刷厂，1640年印刷殖民地第一本书《海湾圣诗》',[('S0091','于 1640 年印刷了殖民地的第一本书《海湾圣诗》（Bay Psalm Book，图 7.11）。')]),
 F('birth_death','约1594—1698年',[('S0091','（Stephen Day，约 1594—1698 年）')]),
 F('research_boundary','本卡只记其设厂与首部书，不记其全部印本',[('S0104','戴和其他同时期的印刷商沿用了欧洲的字体印刷，其中大部分来自英国。')],'inferred','来源只补述字体'),
]))

# 10 海湾圣诗
U_.append(U('publication','book','subject','publication-bay-psalm-book-ch07','《海湾圣诗》','1640年印刷的殖民地第一本书。本卡只记来源所述。',[
 F('title_original','Bay Psalm Book',[('S0091','于 1640 年印刷了殖民地的第一本书《海湾圣诗》（Bay Psalm Book，图 7.11）。')]),
 F('publication_type','书',[('S0091','殖民地的第一本书《海湾圣诗》')]),
 F('year_range','1640年',[('S0091','于 1640 年印刷了殖民地的第一本书《海湾圣诗》（Bay Psalm Book，图 7.11）。')]),
 F('publisher','坎布里奇印刷厂',[('S0091','史蒂芬·戴（Stephen Day，约 1594—1698 年）在马萨诸塞州的坎布里奇（Cambridge）成立了坎布里奇印刷厂')]),
 F('research_boundary','本卡只记其刊印年份与地位，不记正文内容',[('S0091','于 1640 年印刷了殖民地的第一本书')],'inferred','来源只作书目记载'),
]))

# 11 卡斯隆体
U_.append(U('work','typeface','subject','work-caslon-ch07','卡斯隆体','英国雕刻师威廉·卡斯隆设计、主导殖民地印刷的字体。本卡只记来源所述。',[
 F('title_original','卡斯隆体',[('S0104','使用最多的字体是英国雕刻师威廉·卡斯隆设计的卡斯隆体。')]),
 F('object_type','字体',[('S0104','使用最多的字体是英国雕刻师威廉·卡斯隆设计的卡斯隆体。')]),
 F('designers','威廉·卡斯隆（英国雕刻师）',[('S0104','英国雕刻师威廉·卡斯隆设计的卡斯隆体')]),
 F('distribution','直到18世纪仍主导殖民地所有印刷字体，并应用到《独立宣言》',[('S0104','直到18世纪，卡斯隆体仍主导着殖民地所有的印刷字体，并最终应用到了《独立宣言》（Declaration of Independence）上（图7.12）。')]),
 F('instance_boundary','本卡指卡斯隆体在殖民地的使用，不记其全部字号',[('S0104','使用最多的字体是英国雕刻师威廉·卡斯隆设计的卡斯隆体。')],'inferred','来源只述使用'),
 F('research_boundary','本卡只记设计者与流通，不记字模形制',[('S0104','戴和其他同时期的印刷商沿用了欧洲的字体印刷，其中大部分来自英国。')],'inferred','来源未述形制'),
]))

# 12 国内外公共事件报
U_.append(U('publication','journal','subject','publication-publik-occurrences-ch07','《国内外公共事件报》','1690年哈里斯发行的殖民地首份报纸。本卡只记来源所述。',[
 F('title_original','Publik Occurrences Both Foreign and Domestik',[('S0107','本杰明·哈里斯（Benjamin Harris, 1673—1716年）于1690年发行了殖民地首份报纸《国内外公共事件报》（Publik Occurrences Both Foreign and Domestik）。')]),
 F('publication_type','报纸',[('S0107','殖民地首份报纸《国内外公共事件报》')]),
 F('year_range','1690年',[('S0107','于1690年发行了殖民地首份报纸')]),
 F('publisher','本杰明·哈里斯',[('S0107','本杰明·哈里斯（Benjamin Harris, 1673—1716年）于1690年发行了殖民地首份报纸')]),
 F('contents','扩展到四页，留出最后一张空白页供读者发表意见',[('S0107','报纸在早先的活页单张格式的基础上扩展到四页，留出最后一张空白页供读者发表意见。')]),
 F('research_boundary','本卡只记其发行与查封，不记后续各期',[('S0107','因为没有出版许可证，报纸出版了一期之后就遭英国当局查封，哈里斯也被关进了监狱。')],'inferred','来源只出一期'),
]))

# 13 波士顿新闻通报
U_.append(U('publication','journal','subject','publication-boston-news-letter-ch07','《波士顿新闻通报》','1704年约翰·坎贝尔发行的殖民地第一份稳定发行报纸。本卡只记来源所述。',[
 F('title_original','Boston News-Letter',[('S0108','发行了《波士顿新闻通报》（Boston News-Letter），这是殖民地第一份稳定发行的报纸。')]),
 F('publication_type','报纸',[('S0108','这是殖民地第一份稳定发行的报纸。')]),
 F('year_range','1704年',[('S0108','1704年，来自波士顿的书商、邮政局长约翰·坎贝尔（John Campbell，生年不详—1732年）发行了《波士顿新闻通报》')]),
 F('publisher','约翰·坎贝尔',[('S0108','来自波士顿的书商、邮政局长约翰·坎贝尔（John Campbell，生年不详—1732年）')]),
 F('research_boundary','本卡只记发行、版式与改名，不记各期内容',[('S0108','这份报纸采用单页双面印刷，在1776年前曾多次更改名字。')],'inferred','来源只作概述'),
]))

# 14 威廉·布拉德福特
U_.append(U('person','craftsman','subject','person-bradford-ch07','威廉·布拉德福特','1725年创立纽约第一份报纸的英国印刷商。本卡只记来源所述。',[
 F('name_original','William Bradford',[('S0150','英国印刷商威廉·布拉德福特（1663—1752年）在1725年创立。')]),
 F('professional_roles','英国印刷商',[('S0150','由英国印刷商威廉·布拉德福特（1663—1752年）在1725年创立。')]),
 F('major_works','1725年创立《纽约公报》',[('S0150','《纽约公报》（New York Gazette）是纽约的第一份报纸，由英国印刷商威廉·布拉德福特（1663—1752年）在1725年创立。')]),
 F('birth_death','1663—1752年',[('S0150','（1663—1752年）在1725年创立。')]),
 F('research_boundary','本卡只记其创立《纽约公报》，不记其其他印本',[('S0150','《纽约公报》（New York Gazette）是纽约的第一份报纸')],'inferred','来源只提此事'),
]))

# 15 本杰明·富兰克林
U_.append(U('person','craftsman','subject','person-franklin-ch07','本杰明·富兰克林','发明家、科学家、外交家兼印刷商，1729年在费城设厂。本卡只记来源所述。',[
 F('name_original','Benjamin Franklin',[('S0151','本杰明·富兰克林（Benjamin Franklin, 1706—1790年）')]),
 F('professional_roles','发明家、科学家、外交家、印刷商',[('S0151','本杰明·富兰克林（Benjamin Franklin, 1706—1790年）除了发明家、科学家、外交家的身份之外，还是一位印刷商')]),
 F('major_works','1729年在费城成立印刷厂；收购《宾夕法尼亚公报》；政治漫画《加入或灭亡》',[('S0151','他在1729年的费城成立了一家印刷厂。'),('S0151','就在富兰克林成立印刷厂的同年，他收购了一家费城报纸，将其改名为《宾夕法尼亚公报》（Pennsylvania Gazette）。'),('S0151','他还以政治漫画《加入或灭亡》（Join or Die）而闻名。')]),
 F('birth_death','1706—1790年',[('S0151','（Benjamin Franklin, 1706—1790年）')]),
 F('major_works','他把各个广告栏目分开，上下方留白，并加入分隔线',[('S0152','首先，他把各个广告栏目分开，上下方留白，并加入分隔线。')]),
 F('research_boundary','本卡只记其印刷与报业活动，不记其科学发明',[('S0152','他比英国和美国同行都更欢迎图片式广告，他把报纸上的小块空间整合成更适合广告商的半幅或全幅版面')],'inferred','来源集中于印刷'),
]))

# 16 宾夕法尼亚公报
U_.append(U('publication','journal','subject','publication-pennsylvania-gazette-ch07','《宾夕法尼亚公报》','富兰克林收购并革新版式的费城报纸。本卡只记来源所述。',[
 F('title_original','Pennsylvania Gazette',[('S0151','他收购了一家费城报纸，将其改名为《宾夕法尼亚公报》（Pennsylvania Gazette）。')]),
 F('publication_type','报纸',[('S0151','他收购了一家费城报纸')]),
 F('contents','刊载政治漫画《加入或灭亡》',[('S0151','他在1754年创作了此漫画，并将其刊载于《宾夕法尼亚公报》上。')]),
 F('research_boundary','本卡只记其改名、版式革新与刊载漫画，不记各期全文',[('S0151','富兰克林为报纸的版式设计带来了重要革新：加大字号，更加注重油墨质量的改进，采用新行距，留出更多空间。')],'inferred','来源只作概述'),
]))

# 17 加入或灭亡
U_.append(U('work','graphic','subject','work-join-or-die-ch07','《加入或灭亡》','富兰克林1754年创作的政治漫画。本卡只记来源所述。',[
 F('title_original','Join or Die',[('S0151','他还以政治漫画《加入或灭亡》（Join or Die）而闻名。')]),
 F('object_type','政治漫画',[('S0151','他还以政治漫画《加入或灭亡》（Join or Die）而闻名。')]),
 F('design_date','1754年',[('S0151','他在1754年创作了此漫画，并将其刊载于《宾夕法尼亚公报》上。')]),
 F('design_rationale','被切成碎块的蛇象征各殖民地，告诫殖民地团结是反抗英国的关键',[('S0151','这张木刻图像中被切成碎块的蛇象征着各殖民地，作者意在告诫读者：殖民地的团结是反抗英国的关键（图7.13）。')]),
 F('instance_boundary','本卡指这幅漫画，不推及其他政治漫画',[('S0151','这可能是美国的首份政治漫画')],'inferred','来源指单幅'),
 F('research_boundary','本卡只记年代、载体与寓意，不记后续翻印',[('S0151','这可能是美国的首份政治漫画')],'inferred','来源用「可能」'),
]))

# 18 坚达尼
U_.append(U('work','textile','subject','work-jamdani-ch07','坚达尼','穆斯林服饰与莫卧儿宫廷织物。本卡只记来源所述。',[
 F('title_original','jamdani',[('S0159','这在书法和穆斯林服饰坚达尼(jamdani)上体现得尤为明显。')]),
 F('object_type','织物',[('S0159','穆斯林服饰坚达尼(jamdani)')],'inferred','来源作服饰织物叙述'),
 F('decoration','花纹图案设计更精致，带有更浓郁的波斯风格',[('S0161','在众多的织物中，坚达尼的花纹图案设计更精致，带有更浓郁的波斯风格。')]),
 F('instance_boundary','本卡指坚达尼这一类织物，不指单件',[('S0159','穆斯林服饰坚达尼(jamdani)')],'inferred','来源作类别叙述'),
 F('research_boundary','本卡只记其文化来源与纹样取向，不记织造工艺',[('S0159','从8世纪开始，伊斯兰教传播至印度，这为印度的手工艺发展注入了新的灵感')],'inferred','来源未述工艺'),
]))

# 19 阿克巴
U_.append(U('person','patron','subject','person-akbar-ch07','阿克巴','莫卧儿第一代皇帝，包括书法在内的艺术活动的重要资助人。本卡只记来源所述。',[
 F('name_original','Akbar',[('S0160','第一代皇帝阿克巴（Akbar）是包括书法在内的艺术活动的重要资 助人。')]),
 F('professional_roles','莫卧儿皇帝；艺术资助人',[('S0160','第一代皇帝阿克巴（Akbar）是包括书法在内的艺术活动的重要资 助人。')]),
 F('major_works','为画师修建画室，由两位波斯宫廷艺术家管理',[('S0160','他为画师们修建了画室，由两位来自波斯宫廷的艺术家负责管理。')]),
 F('research_boundary','本卡只记其画室与工坊资助，不记其政治功业',[('S0161','除了为艺术家设置宫廷工坊之外，阿克巴及其继承者贾汉吉（Jahangir）、沙贾汗（Shah Jahan）也为纺织品、木器、珠宝、装饰性武器、金属器和玉器的制作设立了专门的工坊。')],'inferred','来源集中于工坊'),
]))

# 20 艾穆孜纳玛
U_.append(U('archive','manuscript','subject','archive-hamzanama-ch07','《艾穆孜纳玛》','阿克巴宫廷工坊的插图手抄本。本卡只记来源所述。',[
 F('title_original','Hamzanama',[('S0160','插图手抄本《艾穆孜纳玛》（Hamzanama）')]),
 F('doc_type','插图手抄本',[('S0160','最雄心勃勃的作品可能就是插图手抄本《艾穆孜纳玛》（Hamzanama）')]),
 F('content_summary','讲述先知穆罕默德的叔叔哈姆扎的冒险故事',[('S0160','该书讲述的是先知穆罕默德的叔叔哈姆扎（Hamza）的冒险故事。')]),
 F('illustrations','1,400幅图画，全书耗时15年',[('S0160','除了大量的手抄文字，该书还有1,400幅图画，全书耗时15年才得以完成（彩图17）。')]),
 F('research_boundary','本卡只记内容、图画数与工期，不记各页全文',[('S0160','在他们的指导下，印度艺术家很快就将波斯细密画改造为更具激情和自然主义色彩的莫卧儿风格。')],'inferred','来源只作概述'),
]))

# 21 穆罕默德·胡赛因·阿克什米尔
U_.append(U('person','craftsman','subject','person-al-kashmiri-ch07','穆罕默德·胡赛因·阿克什米尔','阿克巴宫廷最负盛名的书法家之一。本卡只记来源所述。',[
 F('name_original','Muhammad Husain al-Kashmiri',[('S0160','穆罕默德·胡赛因·阿克什米尔（Muhammad Husain al-Kashmiri, 1560—1611年）')]),
 F('professional_roles','书法家',[('S0160','是阿克巴宫廷中最负盛名的书法家之一')]),
 F('birth_death','1560—1611年',[('S0160','（Muhammad Husain al-Kashmiri, 1560—1611年）')]),
 F('major_works','来源只记其为阿克巴宫廷书法家，未列具体作品',[('S0160','是阿克巴宫廷中最负盛名的书法家之一')],'not_found','S0160 未列其具体作品'),
 F('research_boundary','本卡只记其身份与年代，不记作品',[('S0160','人们有时会将他与纳斯塔利字体（nastaliq script）的传奇创造者米尔·阿里（Mir Ali，出生年不详—1446年）并称。')],'inferred','来源只作并称'),
]))

# 22 沙贾汗
U_.append(U('person','patron','subject','person-shah-jahan-ch07','沙贾汗','莫卧儿宫廷中喜好黄金珠宝与奢侈事物的统治者。本卡只记来源所述。',[
 F('name_original','Shah Jahan',[('S0161','沙贾汗（Shah Jahan）也为纺织品、木器、珠宝、装饰性武器、金属器和玉器的制作设立了专门的工坊。')]),
 F('professional_roles','莫卧儿统治者',[('S0161','在沙贾汗统治时代（1628—1658年），莫卧儿宫廷成了浮华之处')]),
 F('major_works','为第三任妻子修建泰姬陵；设立多类工坊',[('S0161','沙贾汗对精巧奢侈事物的兴趣也在泰姬陵（图7.14）上有着鲜明体现，这座宏伟的陵墓是他于1632至1648年间为其第三任妻子修建的。')]),
 F('research_boundary','本卡只记其工艺资助与泰姬陵，不记全部政治史',[('S0161','国王对于黄金和珠宝制成的贵重宝物的兴趣远远大于阿克巴（Akbar）国王时代发展起来的细密画和书法。')],'inferred','来源集中于趣味'),
]))

# 23 泰姬陵
U_.append(U('building','residence','subject','building-taj-mahal-ch07','泰姬陵','沙贾汗为其第三任妻子修建的莫卧儿陵墓。本卡只记来源所述。',[
 F('building_type','陵墓',[('S0161','这座宏伟的陵墓是他于1632至1648年间为其第三任妻子修建的。')]),
 F('location','印度北方邦阿格拉',[('S0163','图 7.14：泰姬陵，印度北方邦阿格拉（Agra），1632—1653 年。')]),
 F('design_period','1632至1648年间修建（图注记1632—1653年）',[('S0161','这座宏伟的陵墓是他于1632至1648年间为其第三任妻子修建的。'),('S0163','图 7.14：泰姬陵，印度北方邦阿格拉（Agra），1632—1653 年。')]),
 F('clients','沙贾汗',[('S0161','沙贾汗对精巧奢侈事物的兴趣也在泰姬陵（图7.14）上有着鲜明体现')]),
 F('materials','镶嵌着宝石的白色大理石',[('S0165','主楼的建筑材料是镶嵌着宝石的白色大理石。')]),
 F('structure_system','高耸的圆形穹顶，被四座尖塔围绕',[('S0165','具有高耸的圆形穹顶，并被四座尖塔围绕。')]),
 F('research_boundary','本卡只记营建、材料与装饰，不记全部施工档案',[('S0165','这样一座设计卓绝的建筑不仅需要建筑师、工匠和书法家，更要动用成千上万的劳力。')],'inferred','来源只作概述'),
]))

# 24 印欧风格家具
U_.append(U('culture','style','subject','culture-indo-european-furniture-ch07','印欧风格家具','印度工匠仿制欧洲样式形成的混血家具风格。本条只记来源所述。',[
 F('culture_type','风格',[('S0166','在这种交汇下，一种新的印欧风格开始显现，而后又反过来影响了欧洲（图7.15）。')]),
 F('period_range','最初来自葡萄牙和荷兰，直至18世纪英国才对其产生影响',[('S0166','最初，这种新样式来自葡萄牙和荷兰，直至18世纪，英国才对其产生影响。')]),
 F('defining_traits','用嵌骨和象牙装饰乌木或黑木家具；桌子写字台沿用意大利文艺复兴风格',[('S0166','例如用嵌骨和象牙装饰乌木或黑木家具。'),('S0166','桌子和写字台沿用了意大利文艺复兴风格，这也是葡萄牙的主流风格。')]),
 F('research_boundary','本条只记风格来源与装饰手法，不记全部器类',[('S0171','印度工匠精于将新材料应用到已有的设计上，也擅长木制和象牙的装饰性雕刻。')],'inferred','来源只述手法'),
]))

# 25 calico 白棉布
U_.append(U('term','material','subject','term-calico-ch07','calico 白棉布','得名自卡利卡特的印度国产白棉布。本条只记来源所述。',[
 F('term_original','calico',[('S0173','自苏拉特出海，印度制造的船只将一种名叫calico的（得名自印度城市卡利卡特）国产白棉布运送至非洲、中东和东南亚市场。')]),
 F('term_zh','白棉布',[('S0173','国产白棉布运送至非洲、中东和东南亚市场。')]),
 F('definition','得名自印度城市卡利卡特的国产白棉布，经常用于壁挂、床单和礼服',[('S0173','自苏拉特出海，印度制造的船只将一种名叫calico的（得名自印度城市卡利卡特）国产白棉布运送至非洲、中东和东南亚市场。'),('S0173','白棉布经常用于壁挂、床单和礼服。')]),
 F('scope_note','本条指17世纪英印贸易中的白棉布，不推及其他棉织品',[('S0173','17世纪英国与印度贸易关系开始升温，英国也开始进口这种棉织品')],'inferred','来源特指此贸易'),
 F('term_type','material',[('S0173','一种名叫calico的（得名自印度城市卡利卡特）国产白棉布')],'inferred','依来源所述类别'),
 F('research_boundary','本条只记名称、用途与贸易，不记织造工艺',[('S0173','这种布料在英国广为流行，甚至威胁到了它的羊毛纺织业。')],'inferred','来源未述工艺'),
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
    p=f'sources/{DOC}/extract/batch-02.json'
    json.dump({'doc_id':DOC,'batch':'batch-02','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

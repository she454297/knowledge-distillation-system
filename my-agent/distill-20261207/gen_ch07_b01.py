import json, sys, re
sys.path.insert(0, 'tools')
from pipeline import norm_text

B = {json.loads(l)['id']: json.loads(l)['text'] for l in open('sources/2026-design-history-ch07-cultural-encounters/blocks.jsonl', encoding='utf-8')}

def F(key, value, quotes, state='stated', basis=None, scope=None):
    d = {'key': key, 'value': value, 'state': state}
    if basis: d['basis'] = basis
    if scope: d['scope'] = scope
    d['evidence'] = [{'block': b, 'quote': q} for b, q in quotes]
    return d

def U(t, st, role, id, title, desc, fields, sig='', q=''):
    return {'admission': {'a1': True, 'a2': True, 'a3': True, 'a4': True}, 'type': t,
            'sub_type': st, 'role': role, 'id': id, 'title': title, 'description': desc,
            'fields': fields, 'relations': [], 'significance': sig, 'questions': q}

U_ = []
# 1 贝宁王国
U_.append(U('culture','tradition','subject','culture-benin-ch07','贝宁工艺文化','埃多语王国贝宁的宫廷工艺传统。本条只记来源所述。',[
 F('culture_type','传统',[('S0009','其中一个是埃多语（Edo-speaking）王国贝宁，它位于今天的尼日利亚南部地区。')],'inferred','来源以王国工艺传统叙述'),
 F('context','贝宁在西非的政治影响可追溯到10世纪，并延续到19世纪；奥巴掌握国家政权、经济和臣民',[('S0009','贝宁在西非的政治影响可追溯到10世纪，并延续到19世纪。'),('S0009','这个国家的首要政治人物被称为奥巴（Oba），他掌握着国家政权、经济和臣民。')]),
 F('research_boundary','本条只记其宫廷工艺与行会，不记王国全部史',[('S0010','众多贝宁工匠的首要任务是为奥巴和他的扈从们制造工艺品。')],'inferred','来源集中于工匠'),
]))

# 2 奥巴
U_.append(U('term','professional_role','subject','term-oba-ch07','奥巴','贝宁王国首要政治人物的称号。本条只记来源所述。',[
 F('term_original','奥巴（Oba）',[('S0009','这个国家的首要政治人物被称为奥巴（Oba），他掌握着国家政权、经济和臣民。')]),
 F('term_zh','奥巴',[('S0009','这个国家的首要政治人物被称为奥巴（Oba）')]),
 F('definition','贝宁王国的首要政治人物，掌握国家政权、经济和臣民',[('S0009','这个国家的首要政治人物被称为奥巴（Oba），他掌握着国家政权、经济和臣民。')]),
 F('scope_note','本条指贝宁的奥巴称号，不推及其他西非王国',[('S0009','其中一个是埃多语（Edo-speaking）王国贝宁')],'inferred','来源特指贝宁'),
 F('term_type','professional_role',[('S0009','首要政治人物被称为奥巴（Oba）')],'inferred','依来源所述身份'),
 F('research_boundary','本条只记其称号与权力范围，不记历任世系',[('S0009','据传，奥巴王位从伊瓦尔（Ewuare）开始传给他的儿子')],'inferred','来源只举传承'),
]))

# 3 贝宁工匠行会
U_.append(U('institution','workshop','subject','institution-benin-guilds-ch07','贝宁工匠行会','为奥巴制造工艺品的宫廷工匠组织。本卡只记来源所述。',[
 F('official_name','贝宁工匠行会',[('S0010','这些工匠被编入行会，贝宁也因为这些象牙雕工、木雕工、黄铜工、青铜铸工、织工、皮匠和绣工闻名于世。')]),
 F('workforce','象牙雕工、木雕工、黄铜工、青铜铸工、织工、皮匠和绣工',[('S0010','这些工匠被编入行会，贝宁也因为这些象牙雕工、木雕工、黄铜工、青铜铸工、织工、皮匠和绣工闻名于世。')]),
 F('locations','宫殿东侧的专门区域',[('S0010','在伊瓦尔统治期间， 行会的居住和工作场所全都设在宫殿东侧的专门区域内。')]),
 F('research_boundary','本卡只记其工种与位置，不记行会规章',[('S0010','所有的工匠都为奥巴服务，制造出来的工艺品也归奥巴所有。')],'inferred','来源只述归属'),
]))

# 4 阿桑特王国
U_.append(U('culture','tradition','subject','culture-ashanti-ch07','阿桑特王国','17世纪西非加纳的工艺品生产中心。本条只记来源所述。',[
 F('culture_type','传统',[('S0016','王国在当时是工艺品生产的一大中心。')],'inferred','来源以工艺中心叙述'),
 F('context','17世纪的阿桑特王国控制着如今西非加纳的中、南部大部分地区；首都库马西被分成若干城区，其中有部分即作为专门的工艺作坊区',[('S0016','17 世纪的阿桑特王国（the Asenta kingdom）控制着如今西非加纳的中、南部大部分地区，王国在当时是工艺品生产的一大中心。'),('S0016','首都库马西（Kumasi）被分成若干城区，其中有部分即作为专门的工艺作坊区。')]),
 F('research_boundary','本条只记其工艺作坊区与砝码，不记王国政治史',[('S0016','这些黄铜砝码最早的形态是正方形或长方形，一侧刻绘几何图案。')],'inferred','来源集中于砝码'),
]))

# 5 阿桑特黄铜砝码
U_.append(U('work','metalware','subject','work-ashanti-goldweights-ch07','阿桑特黄铜砝码','阿桑特用于贸易与身份标识的黄铜砝码。本卡只记来源所述。',[
 F('object_type','黄铜砝码',[('S0016','这些黄铜砝码最早的形态是正方形或长方形，一侧刻绘几何图案。')]),
 F('materials','黄铜',[('S0016','如黄铜质地的容器和几何形的砝码。')]),
 F('design_rationale','砝码须符合持有者的社会地位或个人品位',[('S0016','所有的贸易参与者，或者像收税人这种置身于经济活动中的人士都拥有或者有渠道获取并挑选一组符合自己社会地位或个人品位的砝码。')]),
 F('instance_boundary','本卡指阿桑特的成组砝码，不推及其他秤具',[('S0016','到了 18 世纪，阿桑特的工匠也开始制作实用器及贵重器物样式的砝码')],'inferred','来源指阿桑特成组砝码'),
 F('research_boundary','本卡只记形态与用途，不记度量衡精度',[('S0016','在这些砝码上还出现了相关谚语中的动物和人物的造型')],'inferred','来源只述造型'),
]))

# 6 头枕
U_.append(U('work','furniture','subject','work-headrest-ch07','非洲头枕','非洲流行家具，枕面不高带弧度以支撑头部。本卡只记来源所述。',[
 F('object_type','头枕',[('S0017','头枕是非洲历史上一件非常流行的家具，它枕面不高，带有一定的弧度以支撑头部。')]),
 F('materials','木（来源未明言，记未找到）',[('S0017','头枕的历史最早可以追溯到11世纪')],'not_found',None,'S0017 只述形制与功能，未写材质'),
 F('design_rationale','兼具宗教或政治功能与避免弄乱精致发型的实用功能',[('S0017','它具有多种功能：一个是宗教或政治功能，使受尊敬的精神领袖或政治首脑的头部免于接触地面；另一个则是其杰出的实用性，用来避免弄乱精致的发型')]),
 F('instance_boundary','本卡指非洲头枕这一类家具，不指某件藏品',[('S0017','头枕是非洲历史上一件非常流行的家具')],'inferred','来源作类别叙述'),
 F('research_boundary','本卡只记功能与形制，不记各地纹样',[('S0017','头枕的历史最早可以追溯到11世纪')],'inferred','来源未展开纹样'),
]))

# 7 编织垫
U_.append(U('work','textile','subject','work-woven-mat-ch07','非洲编织垫','用于用餐、安坐和睡眠的编织垫。本卡只记来源所述。',[
 F('object_type','编织垫',[('S0021','其他的家居品还有用于在其上用餐、安坐和睡眠的编织垫。')]),
 F('materials','芦苇、纸莎草、竹子',[('S0021','垫子通常用芦苇、纸莎草和竹子编织而成，在非洲大陆上的使用颇为广泛。')]),
 F('instance_boundary','本卡指非洲编织垫这一类家居品，不指单件',[('S0021','在非洲大陆上的使用颇为广泛。')],'inferred','来源作类别叙述'),
 F('research_boundary','本卡只记材料与用途，不记编织技法',[('S0021','垫子通常用芦苇、纸莎草和竹子编织而成')],'inferred','来源只列材料'),
]))

# 8 肘椅
U_.append(U('work','furniture','subject','work-elbow-chair-ch07','肘椅','葡萄牙1481年引入加纳的坐具，被非洲仿造。本卡只记来源所述。',[
 F('object_type','坐具（肘椅）',[('S0022','葡萄牙人就把一种叫作“肘椅”（elbow chair）的坐具引入加纳。')]),
 F('design_date','1481年引入加纳',[('S0022','早在1481年，葡萄牙人就把一种叫作“肘椅”（elbow chair）的坐具引入加纳。')]),
 F('materials','黄铜饰钉、木头及皮革',[('S0022','而这种椅子正是改造自一种装饰有黄铜饰钉、木头及皮革制的、具有文艺复兴风格的椅子。')]),
 F('instance_boundary','本卡指引入加纳的肘椅及其非洲仿造，不推及欧洲原型全部',[('S0022','非洲人立刻将其视作名望和权力的象征，并进行大量的仿造。')],'inferred','来源指引入与仿造'),
 F('research_boundary','本卡只记引入、材料与象征，不记各地变体全谱',[('S0022','许多非洲椅子流行于葡萄牙与西班牙，并且在意大利也有其影响')],'inferred','来源一笔带过'),
]))

# 9 埃斯皮孟座椅
U_.append(U('work','furniture','subject','work-asipim-ch07','埃斯皮孟座椅','阿桑特王国特有的座椅。本卡只记来源所述。',[
 F('object_type','座椅',[('S0022','这可能是阿桑特王国特有的埃斯皮孟座椅（asipim）的雏形')]),
 F('title_original','asipim',[('S0022','这可能是阿桑特王国特有的埃斯皮孟座椅（asipim）的雏形')]),
 F('design_rationale','名字含义包含坚固的构造和稳定的政权两层',[('S0022','而埃斯皮孟这个名字的含义包含了坚固的构造和稳定的 政权这两层含义')]),
 F('instance_boundary','本卡指阿桑特埃斯皮孟座椅，来源仅推测其与肘椅的关系',[('S0022','这可能是阿桑特王国特有的埃斯皮孟座椅（asipim）的雏形')],'inferred','来源用「可能」'),
 F('research_boundary','本卡只记名称含义与来源推测，不记实物形制',[('S0022','而埃斯皮孟这个名字的含义包含了坚固的构造和稳定的 政权这两层含义')],'inferred','来源未描述形制'),
]))

# 10 阿兹特克
U_.append(U('culture','tradition','subject','culture-aztec-ch07','阿兹特克','14到16世纪统治墨西哥中部大部分的文明。本条只记来源所述。',[
 F('culture_type','传统',[('S0024','阿兹特克使用的语言是纳瓦特尔语（Nahuatl），它在14到16世纪统治了墨西哥中部的大部分地区。')],'inferred','来源以文明叙述'),
 F('context','阿兹特克使用纳瓦特尔语；1519年科尔蒂斯抵达墨西哥，1521年特诺奇提特兰沦陷后被征服',[('S0024','阿兹特克使用的语言是纳瓦特尔语（Nahuatl），它在14到16世纪统治了墨西哥中部的大部分地区。'),('S0024','1519年，西班牙将领荷南·科尔蒂斯（Hernán Cortés）和他的军队乘船抵达墨西哥。'),('S0024','1521年，在首都特诺奇提特兰城（Tenochtitlan，即后来的墨西哥城）沦陷之后，阿兹特克被西班牙人征服。')]),
 F('research_boundary','本条只记其语言、年代与征服，不记全部宗教',[('S0028','阿兹特克人最早的日常用具由黏土制成。')],'inferred','来源另述器具'),
]))

# 11 印加
U_.append(U('culture','tradition','subject','culture-inca-ch07','印加','12世纪在库斯科建都、15世纪超过1,200万人口的帝国。本条只记来源所述。',[
 F('culture_type','传统',[('S0025','12世纪，印加在现今隶属秘鲁的库斯科（Cuzco）建都。')],'inferred','来源以帝国叙述'),
 F('context','12世纪在库斯科建都；15世纪发展成超过1,200万人口的帝国；1533年被皮萨罗征服',[('S0025','到了15世纪，印加已经发展成为一个超过1,200万人口的帝国。'),('S0025','1533年，它被另一位西班牙探险家弗朗西斯科·皮萨罗（Francisco Pizarro）征服。')]),
 F('research_boundary','本条只记建都、人口与征服，不记全部制度',[('S0030','印加文明中最独特的工具不是由黏土、金属或其他硬质材料制作的')],'inferred','来源另述结绳'),
]))

# 12 弗朗西斯科·皮萨罗
U_.append(U('person','administrator','subject','person-pizarro-ch07','弗朗西斯科·皮萨罗','1533年征服印加的西班牙探险家。本卡只记来源所述。',[
 F('name_original','Francisco Pizarro',[('S0025','弗朗西斯科·皮萨罗（Francisco Pizarro）征服')]),
 F('professional_roles','西班牙探险家',[('S0025','它被另一位西班牙探险家弗朗西斯科·皮萨罗（Francisco Pizarro）征服。')]),
 F('major_works','1533年征服印加',[('S0025','1533年，它被另一位西班牙探险家弗朗西斯科·皮萨罗（Francisco Pizarro）征服。')]),
 F('research_boundary','本卡只记征服印加一事，不记其其他战役',[('S0025','次年，巴西沦为葡萄牙殖民地。')],'inferred','来源只提及此事'),
]))

# 13 太阳石
U_.append(U('work','product','subject','work-sun-stone-ch07','太阳石','阿兹特克刻有历法的圆形玄武岩石料。本卡只记来源所述。',[
 F('object_type','圆形石雕（历法石）',[('S0027','阿兹特克人有一套精密的历法，并将其刻到一块巨大的圆形玄武岩石料上，即现今为人所知的太阳石（the Sun Stone）。')]),
 F('materials','玄武岩',[('S0027','将其刻到一块巨大的圆形玄武岩石料上')]),
 F('design_date','1479年刻成',[('S0027','太阳石刻成于1479年，并在特诺奇提特兰向公众展示。')]),
 F('dimensions','直径12英尺（3.657,6米），重约24吨',[('S0027','太阳石直径12英尺（3.657,6米），重约24吨。')]),
 F('decoration','正中心刻太阳神托纳蒂乌的脸，周围刻代表月份和日期的符号',[('S0027','太阳石正中心刻着阿兹特克人的太阳神托纳蒂乌（Tonatiuh）的脸，周围刻着一些代表月份和日期的符号')]),
 F('instance_boundary','本卡指这块太阳石，不推及其他阿兹特克石雕',[('S0027','即现今为人所知的太阳石（the Sun Stone）')],'inferred','来源指单件'),
 F('research_boundary','本卡只记形制、年代与用途推测，不记历法细节',[('S0027','考古学家目前仍没确定它的具体用途，但最有可能的是用于宗教活动。')],'inferred','来源标明不确定'),
]))

# 14 阿兹特克陶器
U_.append(U('work','ceramic','subject','work-aztec-pottery-ch07','阿兹特克陶器','阿兹特克家庭日常黏土用具。本卡只记来源所述。',[
 F('object_type','陶器（水罐、黏土锅、盘、碗、高脚杯、可可壶）',[('S0028','每个家庭都有几件陶器，最普遍的是水罐和用来煮豆子、泡玉米的黏土锅。')]),
 F('materials','黏土',[('S0028','阿兹特克人最早的日常用具由黏土制成。')]),
 F('procedures','不采用轮制技术',[('S0028','阿兹特克人在制作容器等器物时并不采用轮制这种技术，虽然这种技术在世界各地被广泛使用，但他们对此一无所知。')]),
 F('instance_boundary','本卡指阿兹特克日常陶器这一类，不指某件藏品',[('S0028','每个家庭都有几件陶器')],'inferred','来源作类别叙述'),
 F('research_boundary','本卡只记材料、器类与成形技术，不记纹样谱系',[('S0028','从学徒一点点学起的专家们制作出了精美绝伦的陶器')],'inferred','来源只举一例'),
]))

# 15 Urpu 陶罐
U_.append(U('work','ceramic','subject','work-urpu-ch07','Urpu 陶罐','印加特有的生产、运输玉米啤酒的罐型器。本卡只记来源所述。',[
 F('title_original','Urpu',[('S0029','Urpu是一种印加特有的陶器形式，这种罐型器身大、呈圆形、长颈、低把手。')]),
 F('object_type','印加陶罐',[('S0029','Urpu是一种印加特有的陶器形式')]),
 F('dimensions','器身大、呈圆形、长颈、低把手，瓶子下方是突出的尖底座',[('S0029','这种罐型器身大、呈圆形、长颈、低把手。'),('S0029','瓶子下方是突出的尖底座， 这样放进地面时能够保持稳定。')]),
 F('design_rationale','用于生产、运输Chicba玉米啤酒；尖底座使放进地面时保持稳定',[('S0029','印加人用这种罐子生产、运输一种叫作Chicba的玉米酿造的啤酒。'),('S0029','瓶子下方是突出的尖底座， 这样放进地面时能够保持稳定。')]),
 F('instance_boundary','本卡指Urpu这一类罐型，不指单件',[('S0029','Urpu是一种印加特有的陶器形式')],'inferred','来源作类别叙述'),
 F('research_boundary','本卡只记用途与形制，不记纹样含义',[('S0029','印加人的纺织品经常利用切割小方格形成不同的图案')],'inferred','来源另述图案'),
]))

# 16 Quipu 结绳
U_.append(U('work','tool','subject','work-quipu-ch07','Quipu 结绳记事工具','印加用彩色结绳记录事情的工具。本卡只记来源所述。',[
 F('title_original','Quipu',[('S0030','而是一种叫作Quipu的 结绳记事的记录工具')]),
 F('object_type','结绳记事工具',[('S0030','而是一种叫作Quipu的 结绳记事的记录工具')]),
 F('materials','美洲驼或羊驼的毛或棉纱',[('S0030','它是由美洲驼或羊驼的毛或棉纱捻织出来的彩色结绳。')]),
 F('function','绳结数量代表事情的数量，不同颜色可能代表非数值类信息',[('S0030','绳结的数量代表了事情的数量，而不同的颜色可能代表了非数值类的信息，其含义还需人们进行继续解读。')]),
 F('instance_boundary','本卡指印加Quipu这一类记录工具，不指单件',[('S0030','而是一种叫作Quipu的 结绳记事的记录工具')],'inferred','来源作类别叙述'),
 F('research_boundary','本卡只记材料、编码与用途，不记破译结论',[('S0030','最近有学者提出，绳结可能也包含着语义信息。')],'inferred','来源标明推测'),
]))

# 17 结绳官
U_.append(U('term','professional_role','subject','term-quipucamayoc-ch07','结绳官','编织、解码Quipu的印加专家。本条只记来源所述。',[
 F('term_original','Quipucamayocs',[('S0030','他们被称为“结绳官”（Quipucamayocs）。')]),
 F('term_zh','结绳官',[('S0030','他们被称为“结绳官”（Quipucamayocs）。')]),
 F('definition','编织、解码绳结的专家，记录经济产出并对全国人口统计',[('S0030','编织、解码绳结需要特殊的专家，他们被称为“结绳官”（Quipucamayocs）。'),('S0030','这些专家记录着经济产出，同时也对整个国家的人口进行统计。')]),
 F('scope_note','本条指印加的结绳官，不推及其他记录职官',[('S0030','这些专家记录着经济产出，同时也对整个国家的人口进行统计。')],'inferred','来源特指印加'),
 F('term_type','professional_role',[('S0030','编织、解码绳结需要特殊的专家')],'inferred','依来源所述身份'),
 F('research_boundary','本条只记其职责，不记选任制度',[('S0030','西班牙征服者毁掉了这种记录工具')],'inferred','来源未述选任'),
]))

# 18 玛雅古抄本
U_.append(U('archive','manuscript','subject','archive-maya-codices-ch07','玛雅古抄本','玛雅带插画的折叠书。本卡只记来源所述。',[
 F('title_original','Codices',[('S0036','如今我们称之为古抄本（Codices，图7.04）。')]),
 F('doc_type','带插画的折叠书',[('S0036','玛雅人第一次创造了带插画的折叠书来记录他们的社会')]),
 F('creators','玛雅抄写员',[('S0036','抄写员将插图和象形文字绘在上面。')]),
 F('content_summary','记录社会，绘有插图与象形文字',[('S0036','玛雅人第一次创造了带插画的折叠书来记录他们的社会'),('S0036','抄写员将插图和象形文字绘在上面。')]),
 F('research_boundary','本卡只记其形制与遭遇，不记全部存世本',[('S0036','征服者和教士认为这些古抄本带有异教意味，于是销毁了大多数。')],'inferred','来源只述销毁'),
]))

# 19 Huan 纸
U_.append(U('term','material','subject','term-huan-paper-ch07','Huan 纸','玛雅5世纪左右制造的纸张。本条只记来源所述。',[
 F('term_original','Huan',[('S0036','公元5世纪左右，玛雅人开始制造一种叫作Huan的纸张')]),
 F('term_zh','玛雅纸',[('S0036','玛雅人开始制造一种叫作Huan的纸张')],'inferred','来源未给中文译名'),
 F('definition','玛雅人制造的纸张，抄写员在其上绘插图和象形文字',[('S0036','公元5世纪左右，玛雅人开始制造一种叫作Huan的纸张，抄写员将插图和象形文字绘在上面。')]),
 F('scope_note','本条指玛雅Huan纸，不推及其他中美洲纸张',[('S0036','一些学者称，Huan这种玛雅纸张较罗马纸张更为耐用')],'inferred','来源特指玛雅'),
 F('term_type','material',[('S0036','一种叫作Huan的纸张')],'inferred','依来源所述类别'),
 F('research_boundary','本条只记制造与用途，不记制作工艺',[('S0036','纸面 较埃及莎草纸更适合书写。')],'inferred','来源未述工艺'),
]))

# 20 萨哈贡
U_.append(U('person','scholar','subject','person-sahagun-ch07','贝尔纳迪奥·德·萨哈贡','整理原生墨西哥文化的方济会修士。本卡只记来源所述。',[
 F('name_original','Bernardino de Sahagun',[('S0040','方济会修士贝尔纳迪奥·德·萨哈贡（Bernardino de Sahagun, 1499—1590 年）')]),
 F('professional_roles','方济会修士',[('S0040','方济会修士贝尔纳迪奥·德·萨哈贡')]),
 F('major_works','《新西班牙风物通志》',[('S0040','最终写成《新西班牙风物通志》（La Historia General de las Cosas de Nueva España）。')]),
 F('birth_death','1499—1590年',[('S0040','（Bernardino de Sahagun, 1499—1590 年）')]),
 F('research_boundary','本卡只记其编纂与立场，不记其全部著作',[('S0040','这本书分为 12 个章节，有明显为西班牙入侵辩护的倾向')],'inferred','来源只述此书'),
]))

# 21 新西班牙风物通志
U_.append(U('publication','book','subject','publication-sahagun-history-ch07','《新西班牙风物通志》','萨哈贡编纂的附插图人种学书籍。本卡只记来源所述。',[
 F('title_original','La Historia General de las Cosas de Nueva España',[('S0040','最终写成《新西班牙风物通志》（La Historia General de las Cosas de Nueva España）。')]),
 F('publication_type','人种学书籍',[('S0040','一些天主教教士完成了一项浩大的人种学研究项目，并出版了附有插图的书籍。')]),
 F('contents','分12章，记阿兹特克人的礼仪习俗、经济、文化及自然风貌，含2,000余幅当地艺术家绘制的原版版画',[('S0040','这本书分为 12 个章节，有明显为西班牙入侵辩护的倾向，记录了阿兹特克人的礼仪习俗、经济、文化以及自然风貌。'),('S0040','全书用西班牙语和纳瓦特尔语（Nahautl）手写，包含了 2,000 余幅由当地艺术家绘制的原版版画（图 7.05）。')]),
 F('editorial_stance','明显为西班牙入侵辩护',[('S0040','这本书分为 12 个章节，有明显为西班牙入侵辩护的倾向')]),
 F('research_boundary','本卡只记其章节、内容与立场，不记各章全文',[('S0040','全书用西班牙语和纳瓦特尔语（Nahautl）手写')],'inferred','来源只作概述'),
]))

# 22 古阿曼·波马·德·阿亚拉
U_.append(U('person','scholar','subject','person-guaman-poma-ch07','古阿曼·波马·德·阿亚拉','土生土长的秘鲁人，著《新历史与好政府》批判西班牙统治。本卡只记来源所述。',[
 F('name_original','Guamán Poma de Ayala',[('S0050','Guamán Poma de Ayala，约1535—约1616年）是土生土长的秘鲁人')]),
 F('professional_roles','编年史作者',[('S0050','书中以编年形式记载了安第斯山地区的起源到早期西班牙统治的历史')],'inferred','来源述其著述方式'),
 F('major_works','《新历史与好政府》',[('S0050','他的著作《新历史与好政府》持有不同观点。')]),
 F('birth_death','约1535—约1616年',[('S0050','Guamán Poma de Ayala，约1535—约1616年）')]),
 F('research_boundary','本卡只记其著作与立场，不记其生平细节',[('S0050','他希望能在每页呈现尽量多的内容，因此手稿中使用了小字体。')],'inferred','来源只述版面'),
]))

# 23 新历史与好政府
U_.append(U('archive','manuscript','subject','archive-nueva-coronica-ch07','《新历史与好政府》','古阿曼·波马以编年形式写成、批判西班牙统治的手稿。本卡只记来源所述。',[
 F('title_original','El primer nueva corónica y buen gobierno',[('S0032','图 7.03: Quipu，摘自《新历史与好政府》（El primer nueva corónicay buen gobierno），约 1587 年。')]),
 F('doc_type','手稿',[('S0050','他希望能在每页呈现尽量多的内容，因此手稿中使用了小字体。')]),
 F('creators','古阿曼·波马·德·阿亚拉',[('S0050','Guamán Poma de Ayala，约1535—约1616年）是土生土长的秘鲁人，他的著作《新历史与好政府》持有不同观点。')]),
 F('content_summary','以编年形式记载安第斯地区起源到早期西班牙统治的历史，强烈批判西班牙人虐待殖民地人民',[('S0050','书中以编年形式记载了安第斯山地区的起源到早期西班牙统治的历史，并强烈批判了西班牙人虐待殖民地人民的残酷与正义行径。')]),
 F('research_boundary','本卡只记内容、字数与插图，不记全部文本',[('S0050','作者用西班牙语创作了1,200页的散文，一些章节还使用了印加的盖丘亚语（Quechua）。')],'inferred','来源只作概述'),
]))

# 24 胡安·克伦伯格
U_.append(U('person','entrepreneur','subject','person-juan-cromberger-ch07','胡安·克伦伯格','1538年在墨西哥成立新大陆第一家印刷企业的塞维利亚印刷商。本卡只记来源所述。',[
 F('name_original','Juan Cromberger',[('S0052','塞维利亚的印刷商胡安·克伦伯格（Juan Cromberger）')]),
 F('professional_roles','印刷商',[('S0052','塞维利亚的印刷商胡安·克伦伯格（Juan Cromberger）')]),
 F('major_works','1538年成立墨西哥地区也是新大陆的第一家印刷企业',[('S0052','1538年，塞维利亚的印刷商胡安·克伦伯格（Juan Cromberger）成立了墨西哥地区也是新大陆的第一家印刷企业。')]),
 F('research_boundary','本卡只记其设厂与合约，不记其塞维利亚本店',[('S0052','他和之后改名为胡安·帕布洛（Juan Pablos）的乔瓦尼·佩奥利（Giovanni Paoli）签订了合约一起经营公司。')],'inferred','来源只述墨西哥企业'),
]))

# 25 胡安·帕布洛
U_.append(U('person','craftsman','subject','person-juan-pablos-ch07','胡安·帕布洛','原名乔瓦尼·佩奥利，在墨西哥经营印刷公司并发行第一部书。本卡只记来源所述。',[
 F('name_original','Juan Pablos',[('S0052','之后改名为胡安·帕布洛（Juan Pablos）的乔瓦尼·佩奥利（Giovanni Paoli）')]),
 F('name_variants','乔瓦尼·佩奥利（Giovanni Paoli）',[('S0052','之后改名为胡安·帕布洛（Juan Pablos）的乔瓦尼·佩奥利（Giovanni Paoli）')]),
 F('professional_roles','印刷商',[('S0052','帕布洛于1539年末抵墨，建立了名为卡萨·德·胡安·克伦伯格（Casa de Juan Cromberger，详见第六章）的出版公司')],'inferred','来源述其经营出版公司'),
 F('major_works','1539年末抵墨建立出版公司，次年发行第一部书《成人手艺指南》',[('S0052','帕布洛于1539年末抵墨，建立了名为卡萨·德·胡安·克伦伯格（Casa de Juan Cromberger，详见第六章）的出版公司，并在次年发行了第一部书《成人手艺指南》（Manual de Adultos，图7.06）。')]),
 F('research_boundary','本卡只记其改名、设公司与首部书，不记后续全部书目',[('S0052','克伦伯格于1540年去世，但是帕布洛在1545年前的所有早期出版物上仍沿用了之前的公司名字。')],'inferred','来源只作补述'),
]))

# 本地校验
err = []
for u in U_:
    for f in u['fields']:
        qn = norm_text(''.join(c['quote'] for c in f['evidence']))
        for num in re.findall(r'\d{3,}', f['value']):
            if num not in qn: err.append((u['id'], f['key'], '数字', num))
        for c in f['evidence']:
            if norm_text(c['quote']) not in norm_text(B[c['block']]):
                err.append((u['id'], f['key'], '引文', c['block'], c['quote'][:40]))
print('单元', len(U_), '问题', len(err))
for e in err: print(e)
if not err:
    p = 'sources/2026-design-history-ch07-cultural-encounters/extract/batch-01.json'
    json.dump({'doc_id':'2026-design-history-ch07-cultural-encounters','batch':'batch-01','units':U_}, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p)

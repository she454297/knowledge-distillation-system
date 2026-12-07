import json, sys, re, os
sys.path.insert(0,'tools')
from pipeline import norm_text
DOC='2026-design-history-ch11-exhibition-europe'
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

U_.append(U('term','style_name','subject','term-viking-revival-ch11','维京复兴风格',
'北欧浪漫主义文学孕育的本土历史主义风格，约1850年首次出现在装饰艺术领域。本卡只记来源所述。',[
 F('term_original','Viking Revival, Old Nordic, or Dragon style',[('S0134','被称作维京复兴风格、老北欧式或者龙风格（Viking Revival, Old Nordic, or Dragon style）')]),
 F('term_zh','维京复兴风格；老北欧式；龙风格',[('S0134','被称作维京复兴风格、老北欧式或者龙风格')]),
 F('definition','斯堪的纳维亚发展出的本土化历史主义风格，模仿哥特式、洛可可式和巴洛克式典范',[('S0134','虽然模仿了历史上的典范之作如哥特式、洛可可式和巴洛克式，斯堪的纳维亚仍然发展出了本土化的历史主义风格')]),
 F('scope_note','约1850年首次出现在装饰艺术领域；丹麦最早出现，19世纪70年代在瑞典和挪威落地；芬兰为卡雷利亚风格',[('S0134','这种风格植根于北欧浪漫主义文学，大约在1850年首次出现在装饰艺术领域。'),('S0134','对于早期维京时期装饰物的兴趣最早出现在丹麦'),('S0134','到19世纪70年代，这种风格在瑞典和挪威落地生根。'),('S0134','芬兰所发生的变化被称作卡雷利亚风格（Karelia）')]),
 F('term_type','风格名',[('S0134','被称作维京复兴风格、老北欧式或者龙风格')]),
 F('research_boundary','本卡只记来源所述风格分布，不扩展到全部北欧设计史',[('S0134','它的图案以在卡雷利亚 文化中发现的古老的风格模式为基础。')],'inferred','来源只作图案说明'),
],'来源以其说明斯堪的纳维亚与欧洲历史主义的区别。'))

U_.append(U('event','exhibition','subject','event-nordic-exhibition-1888-ch11','1888年哥本哈根北欧展览',
'在哥本哈根成功举办的“北欧工业、农业和艺术博览会”，主场馆由马丁·厄若普设计。本条只记来源所述。',[
 F('event_type','世界性展览',[('S0138','1888年在哥本哈根成功举办的世界性展览“北欧工业、农业和艺术博览会”')]),
 F('date_range','1888年',[('S0138','1888年在哥本哈根成功举办的世界性展览')]),
 F('location','哥本哈根',[('S0138','1888年在哥本哈根成功举办')]),
 F('organizers','马丁·厄若普',[('S0138','这次博览会的主场馆是由丹麦设计师马丁·厄若普（Martin Nyrop, 1849—1921年）设计')],'inferred','来源只作场馆设计者'),
 F('process','丹麦展出铁和钢制手工工具、蒸汽机、建筑用半成品材料以及农用铸铁机器',[('S0138','丹麦展出的工业产品包括铁和钢材质的手工工具、蒸汽机、建筑用半成品材料，以及农用，尤其是丹麦的新合作式农场所用的铸铁机器。')]),
 F('result','这些物品仍然大量运用历史性装饰，重提造型与装饰如何融合的议题',[('S0138','这些物品仍然大量运用了历史性装饰，在水晶宫展览超过40年之后，提出了同样的关于造型和装饰如何才能成功地融合在一起的议题。')]),
 F('research_boundary','本条只记展览场馆与丹麦展品，不列全部参展国',[('S0138','与当时其他的国际展览一样，也有独立的专为重工业提供的机器展馆。')],'inferred','来源只作场馆说明'),
],'来源以该展览说明北欧工业化与历史装饰并存。'))

U_.append(U('person','designer','context','person-martin-nyrop-ch11','马丁·厄若普',
'1888年哥本哈根北欧展览主场馆设计者，将铁和玻璃等现代元素与老北欧风格融合。本卡只记来源所述。',[
 F('name_original','Martin Nyrop',[('S0138','马丁·厄若普（Martin Nyrop, 1849—1921年）')]),
 F('birth_death','1849—1921年',[('S0138','马丁·厄若普（Martin Nyrop, 1849—1921年）')]),
 F('professional_roles','丹麦设计师',[('S0138','由丹麦设计师马丁·厄若普')]),
 F('major_works','1888年北欧展览主场馆',[('S0138','1888年在哥本哈根成功举办的世界性展览“北欧工业、农业和艺术博览会”'),('S0138','这次博览会的主场馆是由丹麦设计师马丁·厄若普（Martin Nyrop, 1849—1921年）设计')]),
 F('research_boundary','本卡只记其展览场馆设计，不记全部建筑作品',[('S0138','将铁和玻璃这些更为现代的元素与老北欧风格融合在一起。')],'inferred','来源只作风格说明'),
],'来源以其融合现代材料与老北欧风格。'))

U_.append(U('work','tool','subject','work-skrivekugle-ch11','写作球（Skrivekugle）',
'马林·汉森开发的打字机，最早版本始于1870年，用黄铜制造并以凸起字体机械杆打印。本卡只记来源所述。',[
 F('object_type','打字机',[('S0139','通常被认为是最早的打字机')]),
 F('title_original','写作球（Skrivekugle）',[('S0139','“写作球”（Skrivekugle）')]),
 F('designers','马林·汉森',[('S0139','由一位名为马林·汉森的牧师（H. J. R. Malling-Hansen, 1835—1890年）开发')]),
 F('design_rationale','最初为失聪和失明者使用，实际作为适用于所有人的办公室机器广泛出口',[('S0139','最初它是为了给失聪和失明的人用的，实际上则作为一件适用于所有人的办公室机器而广泛出口。')]),
 F('structure_joint','用黄铜制造，包含一堆有着凸起式字体的机械式插入杆，注入墨水并按压时在纸上打印文字',[('S0139','它与精确测量工具相类似，是用黄铜制造的，包含一堆有着凸起式字体的机械式插入杆，在注入墨水并按压时能在纸上打印出文字。')]),
 F('materials','黄铜',[('S0139','是用黄铜制造的')]),
 F('instance_boundary','本卡指1870年以后的写作球类型，不逐台记录实物',[('S0139','该产品的最早版本始于1870年，之后出现了一些其他的样式')],'inferred','来源以类型叙述'),
 F('research_boundary','本卡只记来源所述结构与用途，不记全部型号',[('S0139','尽管在设计上多少有些不同的美国模型更便宜，且优于它')],'inferred','来源另作比较'),
],'来源称其通常被认为是最早的打字机。'))

U_.append(U('institution','firm','context','institution-nassjo-chair-ch11','奈舍制椅厂',
'斯堪的纳维亚最大的纺锤背椅生产商，生产源自温莎椅的伯奇伍德纺锤背椅并出口英国。本卡只记来源所述。',[
 F('official_name','奈舍制椅厂（Nässjö Chair Factory）',[('S0145','奈舍制椅厂（Nässjö Chair Factory）')]),
 F('production_lines','伯奇伍德纺锤背椅；爱贝克斯椅',[('S0145','开始以在英格兰和美国受欢迎的温莎椅为基础生产伯奇伍德纺锤背椅'),('S0145','奈舍的产品以爱贝克斯椅（Ibex Chair）为名出口到了英国。')]),
 F('distribution','首先出口到挪威和丹麦；20世纪中叶以爱贝克斯椅为名出口英国',[('S0145','这些椅子首先出口到挪威和丹麦，在 20 世纪中叶，奈舍的产品以爱贝克斯椅（Ibex Chair）为名出口到了英国。')]),
 F('research_boundary','本卡只记产品与出口，不记工厂全部沿革',[('S0145','被一些人认为是瑞典此类工厂中最古老的哈格夫斯制椅厂')],'inferred','来源另记他厂'),
],'来源以其简洁形式视为后来斯堪的纳维亚家具的原型。'))

U_.append(U('idea','principle','context','idea-spindle-back-prototype-ch11','纺锤背椅与斯堪的纳维亚家具原型',
'来源所述有鞍形座位的纺锤背椅因简洁形式成为后来斯堪的纳维亚家具的原型。本条只记来源所述。',[
 F('idea_statement','有着鞍形座位的纺锤背椅因为简洁的形式成为后来斯堪的纳维亚家具的原型',[('S0146','但有着鞍形座位的纺锤背椅因为简洁的形式成为后来斯堪的纳维亚家具的原型。')]),
 F('applications','以温莎椅为基础生产伯奇伍德纺锤背椅并重新出口到英格兰',[('S0145','开始以在英格兰和美国受欢迎的温莎椅为基础生产伯奇伍德纺锤背椅'),('S0146','尽管吸收了最初的英国范例，然后以一种瑞典面貌重新出口到英格兰')]),
 F('influence','斯堪的纳维亚家具制造商较易避开复兴风格影响',[('S0146','相对于该风格在本国各有其本土源头的法国和德国而言，斯堪的纳维亚家具制造商避开这些风格的影响要容易得多。')]),
 F('research_boundary','本条只记来源所述形式判断，不写成普遍风格理论',[('S0146','在优先采用批量化生产的很少几个丹麦家具工厂中有一家弗里茨·汉森的公司')],'inferred','来源另记企业'),
],'来源以简洁形式解释斯堪的纳维亚家具后来发展。'))

U_.append(U('institution','firm','context','institution-kosta-ch11','科斯塔玻璃公司',
'1838年开始生产刻花玻璃的瑞典公司，拥有几百名雇员。本卡只记来源所述。',[
 F('official_name','科斯塔（Kosta）',[('S0147','瑞典玻璃公司科斯塔（Kosta）')]),
 F('founded','早在1838年开始生产刻花玻璃',[('S0147','早在1838年，瑞典玻璃公司科斯塔（Kosta）开始生产刻花玻璃')]),
 F('production_lines','刻花玻璃',[('S0147','开始生产刻花玻璃，这种器型直到世纪末一直都占据着玻璃产品的主流。')]),
 F('workforce','几百名雇员',[('S0147','科斯塔是一家有着几百名雇员的大公司。')]),
 F('research_boundary','本卡只记生产起点与规模，不记全部产品目录',[('S0147','这种器型直到世纪末一直都占据着玻璃产品的主流。')],'inferred','来源只作器型说明'),
],'来源把它列为斯堪的纳维亚玻璃工业早期代表。'))

U_.append(U('procedure','forming','context','procedure-scandinavian-molded-glass-ch11','斯堪的纳维亚模压玻璃成型',
'来源所述通过向铜或铸铁范里吹气进行工业化玻璃成型，提供便宜的流水线玻璃容器。本条只记来源所述。',[
 F('action_name','向铜或铸铁范里吹气成型玻璃器',[('S0147','通过向铜或铸铁范里吹气的方式进行工业化玻璃成型的技术')]),
 F('purpose','满足公众日常需求并提供便宜的流水线玻璃容器',[('S0147','这满足了公众的日常需求。'),('S0147','因此能够向产业界及家庭提供便宜的流水线玻璃容器产品。')]),
 F('inputs','玻璃；铜范或铸铁范',[('S0147','通过向铜或铸铁范里吹气')]),
 F('tools','铜范；铸铁范',[('S0147','通过向铜或铸铁范里吹气')]),
 F('steps','19世纪20年代已使用范内吹气技术；向铜或铸铁范里吹气；以工业流程生产模压玻璃器',[('S0147','通过向铜或铸铁范里吹气的方式进行工业化玻璃成型的技术早在19世纪20年代就已经使用了'),('S0147','他们以工业流程的方式生产模压 玻璃器')]),
 F('outputs','便宜的流水线玻璃容器产品',[('S0147','因此能够向产业界及家庭提供便宜的流水线玻璃容器产品。')]),
 F('mechanization','工业化玻璃成型',[('S0147','通过向铜或铸铁范里吹气的方式进行工业化玻璃成型的技术')]),
 F('research_boundary','本条只记来源所述成型方式，不编造温度与炉型参数',[('S0147','在19世纪下半叶，70家玻璃企业在瑞典成立')],'inferred','来源另作产业规模说明'),
],'来源以模压玻璃说明大众日用玻璃的工业化。'))

U_.append(U('institution','firm','context','institution-fiskars-ch11','菲斯卡厂',
'芬兰铁器工厂，1832年建起第一家餐具厂，五年后制造出芬兰第一台蒸汽机。本卡只记来源所述。',[
 F('official_name','菲斯卡厂（Fiskars）',[('S0149','其中之一是菲斯卡厂（Fiskars）')]),
 F('production_lines','钉子；刀具；锄头；铁轮；餐具；蒸汽机；犁具',[('S0149','一家最初生产钉子、刀具、锄头、铁轮和其他铁制品的公司'),('S0149','1832年，菲斯卡建起了芬兰第一家餐具厂，除刀具以外，还有餐叉和剪刀。'),('S0149','五年后，它的机器工作室制造出芬兰第一台蒸汽机')]),
 F('research_boundary','本卡只记其产品扩展与农业影响，不记全部企业史',[('S0149','公司的犁具工作室通过所生产的超过一百万副犁具对芬兰农业产生了巨大影响。')],'inferred','来源只作农业影响'),
],'来源以其说明芬兰铁器与农业机械的发展。'))

U_.append(U('institution','firm','subject','institution-ericsson-ch11','爱立信公司',
'瑞典通讯设备企业，1878年开始生产自己的通讯设备，以高标准处理方式和华丽装饰设计区别于竞争者。本卡只记来源所述。',[
 F('official_name','爱立信公司',[('S0153','爱立信公司1878年开始生产它自己的通讯设备。')]),
 F('founded','1878年开始生产通讯设备',[('S0153','爱立信公司1878年开始生产它自己的通讯设备。')]),
 F('founders','拉斯·马格纳斯·爱立信',[('S0153','瑞典人拉斯·马格纳斯·爱立信（Lars Magnus Ericsson, 1846—1926年）')]),
 F('production_lines','电话机；交换机；自动连接交换机；电报；火警设备',[('S0153','他改进了美国贝尔公司和德国西门子-哈尔斯克公司（Siemens & Halske）的电话机'),('S0153','他还促成了早期电话交换机的设计，并与合作者一起开发了一些自动连接交换机')]),
 F('distribution','在英国、俄罗斯建厂，并在拉丁美洲、南非和中国建立早期影响',[('S0154','随着公司产品在本土市场的饱和，它在其他国家包括英国和俄罗斯也建立起工厂，还在拉丁美洲、南非和中国建立起早期影响。')]),
 F('research_boundary','本卡只记公司产品设计与市场，不记全部财务史',[('S0154','到19世纪90年代中期，爱立信公司有大约500名雇员')],'inferred','来源只作规模说明'),
],'来源称其为斯堪的纳维亚电话机主要供货商。'))

U_.append(U('person','engineer','subject','person-lars-ericsson-ch11','拉斯·马格纳斯·爱立信',
'自力更生的设计师，改进贝尔与西门子电话机，坚持产品质量并以民间艺术装饰样机。本卡只记来源所述。',[
 F('name_original','Lars Magnus Ericsson',[('S0153','拉斯·马格纳斯·爱立信（Lars Magnus Ericsson, 1846—1926年）')]),
 F('birth_death','1846—1926年',[('S0153','拉斯·马格纳斯·爱立信（Lars Magnus Ericsson, 1846—1926年）')]),
 F('professional_roles','工程师；设计师',[('S0154','爱立信是一位自力更生的设计师，他解决了电话机的技术和形式两方面的问题。')]),
 F('major_works','电话机；早期电话交换机；自动连接交换机',[('S0153','他改进了美国贝尔公司和德国西门子-哈尔斯克公司（Siemens & Halske）的电话机'),('S0153','他还促成了早期电话交换机的设计，并与合作者一起开发了一些自动连接交换机')]),
 F('research_boundary','本卡只记其电话设计与质量主张，不记私人生活',[('S0154','一些样机的外壳就是以民间艺术的形式进行装饰。')],'inferred','来源只作装饰说明'),
],'来源强调他同时解决电话机技术与形式问题。'))

U_.append(U('work','product','context','work-ericsson-telephone-ch11','爱立信电话机',
'爱立信以高标准处理方式和华丽装饰设计的电话机，被其他公司高度模仿。本卡只记来源所述。',[
 F('object_type','电话机',[('S0153','他改进了美国贝尔公司和德国西门子-哈尔斯克公司（Siemens & Halske）的电话机')]),
 F('title_original','爱立信电话机',[('S0165','图11.15：爱立信电话机，广告传单，1893年。')]),
 F('designers','拉斯·马格纳斯·爱立信',[('S0153','拉斯·马格纳斯·爱立信（Lars Magnus Ericsson, 1846—1926年）')]),
 F('design_rationale','生产出有着高标准处理方式和华丽装饰设计的样机，将他的电话与竞争者区分开来',[('S0153','生产出有着高标准处理方式和华丽装饰设计的样机，该设计将他的电话与其竞争者区分开来')]),
 F('materials','来源未给材料',[],'not_found',scope='来源本段未记材料'),
 F('instance_boundary','本卡指电话机设计，不推及交换机产品',[('S0153','该设计将他的电话与其竞争者区分开来')],'inferred','来源以电话机为对象'),
 F('research_boundary','本卡只记设计特征与模仿情况，不记全部技术参数',[('S0153','事实上，爱立信的设计被其他公司高度模仿。')],'inferred','来源只作模仿说明'),
],'来源称其设计被其他公司高度模仿并用于世界市场竞争。'))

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
    p=f'sources/{DOC}/extract/batch-06.json'
    json.dump({'doc_id':DOC,'batch':'batch-06','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

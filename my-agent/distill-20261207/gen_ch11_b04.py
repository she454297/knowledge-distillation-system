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

U_.append(U('person','craftsman','subject','person-michael-thonet-ch11','迈克尔·索耐特',
'德国出生的细木工，1830年起将木材弯曲用于家具，减少椅子构件并奠定曲木家具生产基础。本卡只记来源所述。',[
 F('name_original','Michael Thonet',[('S0077','迈克尔·索耐特（Michael Thonet, 1796—1871年）')]),
 F('birth_death','1796—1871年',[('S0077','迈克尔·索耐特（Michael Thonet, 1796—1871年）')]),
 F('professional_roles','细木工；家具制造商',[('S0077','作为受训于德国“莱茵之舞”（Bopped-am-Rheine）风格的传统细木工')]),
 F('major_works','曲木椅；1852年弯曲木材方法专利；格布鲁德·索耐特公司',[('S0077','索耐特1830年开始将木材弯成弧形作为切割板材的替代方式。'),('S0080','1852年，他获得了关于弯曲木材方法的专利'),('S0080','下一年里，他创建了一家公司，以他儿子的名字命名为“格布鲁德·索耐特”（Gebrüder Thonet）。')]),
 F('research_boundary','本卡只记其曲木技术与公司创立，不记私人生活',[('S0077','到1842年，他已经将椅子上所需的独立构件从10个减少到了5个')],'inferred','来源只作技术说明'),
],'来源称其为世界家具行业的设计和生产创造新准则。'))

U_.append(U('procedure','forming','subject','procedure-thonet-bentwood-ch11','索耐特曲木工艺',
'来源所述索耐特把木板条放胶中煮沸软化、塑形成弧并减少椅子构件的曲木方法。本条只记来源所述。',[
 F('action_name','将木板条软化并弯曲成家具构件',[('S0077','他开始是将木板条放在胶中煮沸以 软化，由此能够将木条塑造成富有表现力的形式。')]),
 F('purpose','替代切割板材并降低椅子生产成本',[('S0077','索耐特1830年开始将木材弯成弧形作为切割板材的替代方式。'),('S0077','由此降低了椅子的生产成本。')]),
 F('inputs','木板条；胶',[('S0077','他开始是将木板条放在胶中煮沸以 软化')]),
 F('tools','处理和弯曲木材的机器',[('S0086','格布鲁德·索耐特公司用的是自己设计的机器，如那些处理和弯曲木材的机器。')]),
 F('steps','1830年开始将木材弯成弧形；把木板条放在胶中煮沸软化；将木条塑造成富有表现力的形式；1842年将独立构件从10个减至5个',[('S0077','索耐特1830年开始将木材弯成弧形作为切割板材的替代方式。'),('S0077','他开始是将木板条放在胶中煮沸以 软化，由此能够将木条塑造成富有表现力的形式。'),('S0077','到1842年，他已经将椅子上所需的独立构件从10个减少到了5个')]),
 F('outputs','可弯曲成形的椅子构件与曲木椅',[('S0077','由此能够将木条塑造成富有表现力的形式。')]),
 F('mechanization','自设计机器处理与弯曲木材',[('S0086','格布鲁德·索耐特公司用的是自己设计的机器')],'inferred','来源只作机器说明'),
 F('research_boundary','本条只记来源所述曲木步骤，不编造温度与时间参数',[('S0080','1852年，他获得了关于弯曲木材方法的专利')],'inferred','来源只作专利说明'),
],'来源以此说明曲木家具的工业化基础。'))

U_.append(U('institution','firm','subject','institution-gebruder-thonet-ch11','格布鲁德·索耐特公司',
'索耐特1853年以儿子名字创建的曲木家具公司，建立出口生意并推行标准化构件生产。本卡只记来源所述。',[
 F('official_name','格布鲁德·索耐特（Gebrüder Thonet）',[('S0080','以他儿子的名字命名为“格布鲁德·索耐特”（Gebrüder Thonet）')]),
 F('founded','1852年获得专利后的下一年',[('S0080','1852年，他获得了关于弯曲木材方法的专利，下一年里，他创建了一家公司'),('S0080','下一年里，他创建了一家公司，以他儿子的名字命名为“格布鲁德·索耐特”（Gebrüder Thonet）。')]),
 F('founders','迈克尔·索耐特',[('S0080','下一年里，他创建了一家公司')]),
 F('production_lines','曲木椅；家具',[('S0080','在那里，索耐特全心致力于产量巨大的曲木椅产品。')]),
 F('distribution','出口生意；因可拆装构件运输而增加海外订单',[('S0081','格布鲁德·索耐特公司将他们的椅子推向了广大的公众，建立起活跃的出口生意。'),('S0081','由于这些椅子可以以独立构件运输，然后在接收地组装，这些椅子非常适宜于出口。')]),
 F('production_capacity','到1860年最初工厂每年能生产50,000件家具',[('S0086','到1860年，最初的工厂每年能够生产出50,000件家具。')]),
 F('research_boundary','本卡只记公司成立、产能与出口，不记全部分公司史',[('S0088','索耐特通过引进附加设计、用其他材料制作')],'inferred','来源另记竞争应对'),
],'来源称其为公司最大的市场不是家庭而是咖啡馆和饭店。'))

U_.append(U('work','furniture','subject','work-thonet-chair-no14-ch11','第14号椅',
'索耐特1859年目录中的代表产品，由6块弯曲木板、10个螺丝钉和两个垫圈构成。本卡只记来源所述。',[
 F('object_type','椅子',[('S0087','最能代表索耐特设计战略和哲学的是第14号椅')]),
 F('title_original','第14号椅',[('S0087','最能代表索耐特设计战略和哲学的是第14号椅')]),
 F('designers','迈克尔·索耐特；格布鲁德·索耐特公司',[('S0087','在索耐特的作品中被称为“第一把消费者的椅子”')],'inferred','来源以索耐特作品叙述'),
 F('structure_joint','包含6块弯曲木板，10个螺丝钉，以及两个垫圈',[('S0087','它包含有6块弯曲木板，10个螺丝钉，以及两个垫圈')]),
 F('design_rationale','能够很容易生产并以便宜的价格销售',[('S0087','能够很容易生产并以便宜的价格销售。')]),
 F('materials','弯曲木板',[('S0087','它包含有6块弯曲木板')]),
 F('instance_boundary','本卡指第14号椅型号，不逐件记录实物',[('S0087','最能代表索耐特设计战略和哲学的是第14号椅')],'inferred','来源以型号为对象'),
 F('research_boundary','本卡只记结构与销售特征，不记全部仿制版本',[('S0087','到1890年，大约4,000万把这样的椅子被销售了出去。')],'inferred','来源另记销量'),
],'来源称其为“第一把消费者的椅子”。'))

U_.append(U('idea','principle','context','idea-thonet-interchangeable-parts-ch11','索耐特的可互换构件策略',
'来源所述索耐特公司以最少构件类别生产最多样样式，并以拆装构件适应出口。本条只记来源所述。',[
 F('idea_statement','利用可互换构件以最少的构件类别生产最多样式的家具',[('S0087','公司1859年的第一批商品目录展示了其市场战略的另外一面——利用可互换构件以最少的构件类别生产最多样式的家具。')]),
 F('applications','基础类型包括有扶手或无扶手的椅子、长椅或高背长靠椅和桌子；后续包括摇椅、躺椅及为理发师、残疾人和孩子设计的专用椅子',[('S0087','基础类型是有扶手或无扶手的椅子、长椅或者高背长靠椅和桌子。'),('S0087','后续类型包括摇椅、躺椅以及为理发师、残疾人和孩子设计的更为专业的椅子。')]),
 F('influence','椅子以独立构件运输并在接收地组装，适宜出口',[('S0081','由于这些椅子可以以独立构件运输，然后在接收地组装，这些椅子非常适宜于出口。')]),
 F('research_boundary','本条只记来源所述市场与设计策略，不推及全部家具工业化',[('S0086','用许多拧在一起的小构件组装成椅子的思路是家居产品工业化的早期尝试')],'inferred','来源只作历史定位'),
],'来源将其与惠特尼枪械生产类比，视为家居产品工业化早期尝试。'))

U_.append(U('event','exhibition','subject','event-vienna-1873-exposition-ch11','1873年维也纳世界博览会',
'奥地利为与工业国家竞争并与亚洲建立关系而举办的世界博览会，以近东、中东和亚洲国家广泛参与为特色。本条只记来源所述。',[
 F('event_type','世界博览会',[('S0090','政府决定1873年 在维也纳举办一次世界博览会')]),
 F('date_range','1873年',[('S0090','政府决定1873年 在维也纳举办一次世界博览会')]),
 F('location','维也纳',[('S0090','在维也纳举办一次世界博览会')]),
 F('cause','奥地利改变对外政策，转向包含亚洲，并与欧洲工业化国家竞争',[('S0090','1867年建立二元制的一个后果是奥地利选择改变其对外政策，从一个欧洲中心国家转向包含亚洲。')]),
 F('process','除工业主场馆外，还有机械、美术、农业的独立场馆和很多更小场馆',[('S0090','除了工业主场馆之外，还有为机械、美术和农业设立的独立场馆以及很多更小的场馆。')]),
 F('participants','来自近东和中东地区的国家以及亚洲国家',[('S0090','在1873年的展览上，特别值得注意的是有来自近东和中东地区的国家，以及亚洲国家的广泛参与。')]),
 F('research_boundary','本条只记展览背景、场馆与参与者，不列全部展品',[('S0091','博览会举办时恰逢维也纳引人注目的环城大道或环形林荫大道正处于建设之中。')],'inferred','来源另记城市背景'),
],'来源以该展览说明奥地利面向亚洲的外交与贸易转向。'))

U_.append(U('institution','museum','subject','institution-osterreichisches-museum-ch11','奥地利艺术与工业博物馆',
'维也纳环城大道建设时期建立的艺术与工业博物馆，由鲁道夫·埃特尔伯格设计并任首任负责人。本卡只记来源所述。',[
 F('official_name','艺术与工业博物馆（Österreichischen Museum für Kunst und Industrie）',[('S0091','艺术与工业博物馆（Österreichischen Museum für Kunst und Industrie）')]),
 F('locations','维也纳',[('S0091','博览会举办时恰逢维也纳引人注目的环城大道或环形林荫大道正处于建设之中')]),
 F('founders','鲁道夫·埃特尔伯格',[('S0091','后者的建筑师是鲁道夫·埃特尔伯格（Rudolf Eitelberger），欧洲第一批艺术史教授之一，他成为博物馆的最初负责人。')]),
 F('holdings','历史工艺品与示范价值藏品',[('S0092','埃特尔伯格相信将历史上的美术典范作为现代工业艺术的一种资源的重要性。')],'inferred','来源以其理念说明藏品取向'),
 F('research_boundary','本卡只记博物馆的建立、建筑师与负责人，不记全部馆藏',[('S0091','在博物馆建成之后的四年，应用艺术学校（Kunstgewerbeschule）作为它的附属建成。')],'inferred','来源另记附属学校'),
],'来源以该馆说明英国肯辛顿博物馆模式在维也纳的复制。'))

U_.append(U('institution','school','context','institution-kunstgewerbeschule-ch11','维也纳应用艺术学校',
'艺术与工业博物馆建成四年后作为附属成立的应用艺术学校，以英国设计学校为指引来源。本卡只记来源所述。',[
 F('official_name','应用艺术学校（Kunstgewerbeschule）',[('S0091','应用艺术学校（Kunstgewerbeschule）作为它的附属建成。')]),
 F('founded','博物馆建成之后四年',[('S0091','在博物馆建成之后的四年，应用艺术学校（Kunstgewerbeschule）作为它的附属建成。')]),
 F('parent_org','奥地利艺术与工业博物馆',[('S0091','作为它的附属建成')]),
 F('research_boundary','本卡只记学校的隶属与英国影响，不记全部课程',[('S0091','英国的设计学校无疑是维也纳的应用艺术学校的指引来源。')],'inferred','来源只作影响说明'),
],'来源明确把英国设计学校视为其指引来源。'))

U_.append(U('person','scholar','subject','person-eitelberger-ch11','鲁道夫·埃特尔伯格',
'维也纳艺术与工业博物馆建筑师与首任负责人，主张以历史美术典范作为现代工业艺术资源。本卡只记来源所述。',[
 F('name_original','Rudolf Eitelberger',[('S0091','鲁道夫·埃特尔伯格（Rudolf Eitelberger）')]),
 F('professional_roles','艺术史教授；博物馆负责人；建筑师',[('S0091','欧洲第一批艺术史教授之一，他成为博物馆的最初负责人。')]),
 F('major_works','艺术与工业博物馆；关于应用艺术历史典范的主张',[('S0091','后者的建筑师是鲁道夫·埃特尔伯格（Rudolf Eitelberger）'),('S0092','埃特尔伯格相信将历史上的美术典范作为现代工业艺术的一种资源的重要性。')]),
 F('research_boundary','本卡只记其博物馆角色与应用艺术思想，不记全部著作',[('S0092','埃特尔伯格期望艺术史的传统能够指引工业和美术之间建立的新关联。')],'inferred','来源引施瓦茨所述'),
],'来源把他与柏林莱辛的现代生产取向对立呈现。'))

U_.append(U('idea','theory','context','idea-eitelberger-historical-model-ch11','埃特尔伯格的历史典范论',
'来源引施瓦茨所述，埃特尔伯格期望艺术史传统指引工业与美术之间的新关联。本条只记来源所述。',[
 F('idea_statement','埃特尔伯格相信将历史上的美术典范作为现代工业艺术的一种资源的重要性',[('S0092','埃特尔伯格相信将历史上的美术典范作为现代工业艺术的一种资源的重要性。')]),
 F('proponents','鲁道夫·埃特尔伯格；米切尔·施瓦茨',[('S0092','如艺术史学者米切尔·施瓦茨（Mitchell Schwarzer）所注意到的')]),
 F('applications','艺术史传统指引工业和美术之间建立的新关联',[('S0092','埃特尔伯格期望艺术史的传统能够指引工业和美术之间建立的新关联。')]),
 F('research_boundary','本条只记来源所述思想对比，不写成普遍设计理论',[('S0092','与他的对手柏林应用艺术博物馆负责人尤利乌斯·莱辛（Julius Lessing）相比')],'inferred','来源只作对照'),
],'来源以该思想解释罗伯麦玻璃公司的历史主义取向。'))

U_.append(U('institution','firm','subject','institution-lobmeyr-ch11','J. & L. 罗伯麦公司',
'1823年由约瑟夫·罗伯麦成立的维也纳玻璃制造厂，生产玻璃套件、枝形吊灯与雕花玻璃器。本卡只记来源所述。',[
 F('official_name','J. & L. 罗伯麦（J. & L. Lobmeyr）',[('S0093','J. & L. 罗伯麦（J. & L. Lobmeyr）公司')]),
 F('founded','1823年',[('S0093','于1823年成立的玻璃制造厂')]),
 F('founders','约瑟夫·罗伯麦',[('S0093','由天才玻璃设计师约瑟夫·罗伯麦（Josef Lobmeyr, 1792—1855年）于1823年成立')]),
 F('production_lines','玻璃套件；枝形吊灯；玻璃器；雕花玻璃器',[('S0094','生产了大量玻璃套件和独立产品。'),('S0093','开始将玻璃枝形吊灯出口给土耳其、埃及、印度和美国的富有客户。'),('S0094','公司还精心生产了符合传统技术方法的雕花玻璃器')]),
 F('distribution','出口枝形吊灯至土耳其、埃及、印度和美国',[('S0093','开始将玻璃枝形吊灯出口给土耳其、埃及、印度和美国的富有客户。')]),
 F('research_boundary','本卡只记公司成立、产品与出口，不记全部家族史',[('S0093','在他死后，路德维格成为负责人，继续为公司设计玻璃器。')],'inferred','来源只作继承说明'),
],'来源以其为遵循埃特尔伯格历史风格建议的公司实例。'))

U_.append(U('person','designer','context','person-teophilus-hansen-ch11','西奥菲勒斯·汉森',
'为罗伯麦公司工作的丹麦建筑师，奥地利议会大厅设计者，维也纳新文艺复兴历史主义风格代表。本卡只记来源所述。',[
 F('name_original','Teophilus Hansen',[('S0094','西奥菲勒斯·汉森（Teophilus Hansen, 1813—1891 年）')]),
 F('birth_death','1813—1891年',[('S0094','西奥菲勒斯·汉森（Teophilus Hansen, 1813—1891 年）')]),
 F('professional_roles','建筑师；玻璃设计师',[('S0094','在为公司工作的设计师中，有丹麦建筑师西奥菲勒斯·汉森')]),
 F('major_works','奥地利议会大厅；罗伯麦玻璃器',[('S0094','他是位于环城大道上的奥地利议会大厅的设计师。'),('S0094','这可以从大型建筑的外形，室内设计中最小的细节，或者罗伯麦的玻璃器中看到。')]),
 F('research_boundary','本卡只记其建筑与玻璃设计角色，不记全部作品',[('S0094','汉森成为维也纳新文艺复兴历史主义风格的杰出代表')],'inferred','来源只作风格定位'),
],'来源把他列为维也纳风格在建筑与玻璃器上的代表。'))

U_.append(U('term','style_name','context','term-vienna-style-ch11','维也纳风格',
'以汉森为代表的维也纳新文艺复兴历史主义风格，可同时见于建筑外形、室内细节和玻璃器。本卡只记来源所述。',[
 F('term_original','Wiener Stil',[('S0094','这种风格又被称作维也纳风格')],'inferred','来源未给原文拼写'),
 F('term_zh','维也纳风格',[('S0094','这种风格又被称作维也纳风格')]),
 F('definition','维也纳新文艺复兴历史主义风格',[('S0094','汉森成为维也纳新文艺复兴历史主义风格的杰出代表，这种风格又被称作维也纳风格')]),
 F('scope_note','可表现在大型建筑外形、室内设计最小细节和罗伯麦玻璃器中',[('S0094','这可以从大型建筑的外形，室内设计中最小的细节，或者罗伯麦的玻璃器中看到。')]),
 F('term_type','风格名',[('S0094','这种风格又被称作维也纳风格')]),
 F('research_boundary','本卡只记来源所述风格指涉，不写成全部维也纳设计史',[('S0094','公司遵循埃特尔伯格关于依赖于历史风格的建议')],'inferred','来源只作背景'),
],'来源以该风格连接建筑、室内与玻璃器。'))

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
    p=f'sources/{DOC}/extract/batch-04.json'
    json.dump({'doc_id':DOC,'batch':'batch-04','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

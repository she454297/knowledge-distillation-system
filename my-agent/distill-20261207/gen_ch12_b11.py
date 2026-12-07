import json, sys, re, os
sys.path.insert(0,'tools')
from pipeline import norm_text
DOC='2026-design-history-ch12-art-nouveau'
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

U_.append(U('event','exhibition','context','event-bohemian-jubilee-exhibition-1891-ch12','波西米亚王国周年纪念展',
'1891年在布拉格举办、宣传捷克成就的展览。本卡只记来源所述。',[
 F('event_type','周年纪念展',[('S0245','1891年在布拉格举办的波西米亚王国周年纪念展')]),
 F('date_range','1891年',[('S0245','1891年在布拉格举办的波西米亚王国周年纪念展')]),
 F('process','通过大量展厅宣传捷克的成就，包括新专利和发明',[('S0245','这次展览通过大量展厅宣传捷克的成就，包括新专利和发明')]),
 F('result','展览提升了公众在经济和文化领域里的士气',[('S0245','展览提升了公众在经济和文化领域里的士气')]),
 F('research_boundary','本卡只记该次展览与直接效果，不记19世纪90年代另外两场展览',[('S0245','六年前，一所应用艺术学校就 已经在布拉格建立起来')],'inferred','来源另记学校建置'),
],'来源以其为捷克新艺术兴起前的展览背景。'))

U_.append(U('institution','museum','context','institution-topic-salon-ch12','话题沙龙',
'布拉格与出版公司和商店相联系的私人画廊，推销欧洲各类现代艺术品。本卡只记来源所述。',[
 F('official_name','话题沙龙（Topic Salon）',[('S0246','布拉格的一个与出版公司和商店相联系的私人画廊“话题沙龙”（Topic Salon）')]),
 F('founded','从1894年的晚些时候开始',[('S0246','从1894年的晚些时候开始')]),
 F('production_lines','推销来自整个欧洲的各类风格趋势的现代艺术品',[('S0246','开始推销来自整个欧洲的各类风格趋势的现代艺术品')]),
 F('research_boundary','本卡只记来源所述画廊活动，不记全部展览目录',[('S0246','“话题沙龙”展览的刺激使许多艺术家进入了商业平面艺术')],'inferred','来源另记影响'),
],'来源以其为捷克商业平面艺术的刺激源。'))

U_.append(U('institution','association','context','institution-manes-society-ch12','马内斯协会',
'成立于1887年、发行《自由趋势》并组织现代艺术展的捷克组织。本卡只记来源所述。',[
 F('official_name','马内斯协会（Manes Society）',[('S0246','成立于1887年的一个组织“马内斯协会”（Manes Society）')]),
 F('founded','成立于1887年',[('S0246','成立于1887年的一个组织“马内斯协会”（Manes Society）')]),
 F('production_lines','发行《自由趋势》；组织反对传统取向和等级制艺术的艺术展',[('S0246','开始发行一本有着“分离派”精神的杂志，被称作《自由趋势》（Volné Směry），组织反对传统取向和等级制艺术的艺术展')]),
 F('research_boundary','本卡只记来源所述组织活动，不记全部成员作品',[('S0246','取而代之以一种被称作“现代的”（Moderna）新现代捷克风格')],'inferred','来源另记风格命名'),
],'来源以其为捷克现代风格的组织载体。'))

U_.append(U('publication','journal','context','publication-volne-smery-ch12','《自由趋势》（Volné Směry）',
'马内斯协会发行的、有着分离派精神的杂志。本卡只记来源所述。',[
 F('title_original','Volné Směry',[('S0246','被称作《自由趋势》（Volné Směry）')]),
 F('publication_type','有着“分离派”精神的杂志',[('S0246','开始发行一本有着“分离派”精神的杂志，被称作《自由趋势》（Volné Směry）')]),
 F('year_range','来源未给刊行年',[],'not_found',scope='来源本段只记杂志名称与精神取向'),
 F('publisher','马内斯协会',[('S0246','同时，成立于1887年的一个组织“马内斯协会”（Manes Society），开始发行一本有着“分离派”精神的杂志')]),
 F('research_boundary','本卡只记刊名与发行主体，不记各期内容',[('S0246','组织反对传统取向和等级制艺术的艺术展')],'inferred','来源另记展览活动'),
],'来源以其为捷克分离派精神的刊物。'))

U_.append(U('person','designer','actor','person-jan-kotera-ch12','扬·科特拉',
'马内斯协会主要成员、遵循瓦格纳合理结构强调的捷克建筑师。本卡只记来源所述。',[
 F('name_original','Jan Kotěra',[('S0247','扬·科特拉（Jan Kotěra, 1871—1923年）')]),
 F('birth_death','1871—1923年',[('S0247','扬·科特拉（Jan Kotěra, 1871—1923年）')]),
 F('professional_roles','建筑师；应用艺术学院执教',[('S0247','“马内斯协会”的一位主要成员是建筑师扬·科特拉（Jan Kotěra, 1871—1923年）'),('S0247','返回到布拉格后，他在应用艺术学院执教并成为一位重要人物')]),
 F('major_works','皮特卡公寓、摩卡公馆、铁路职员住宅群；餐具、玻璃、家具、室内、地毯、油毡、壁纸装饰；电车车厢和客车车厢',[('S0247','除重要建筑如布拉格的皮特卡公寓（Peterka Apartment Building）、贝西涅的摩卡公馆（Mácha villa in Bechyne）和洛乌尼（Louny）的铁路职员住宅群之外'),('S0247','科特拉还做了很多种设计，包括餐具、玻璃、家具、室内、地毯、油毡、壁纸装饰')]),
 F('research_boundary','本卡只记来源所述建筑与设计门类，不记全部作品',[('S0247','他遵循着瓦格纳对合理结构的强调')],'inferred','来源只作方法说明'),
],'来源以其为捷克现代建筑与装饰艺术的代表。'))

U_.append(U('institution','association','context','institution-artel-cooperative-ch12','艺术合作社',
'1908年在类似于维也纳工作室基础上成立、生产现代室内物品的捷克合作社。本卡只记来源所述。',[
 F('official_name','艺术合作社（Artél Cooperative）',[('S0246','于1908年成立的“艺术合作社”（Artél Cooperative）')]),
 F('founded','于1908年成立',[('S0246','在一个类似于“维也纳工作室”的基础上于1908年成立的“艺术合作社”（Artél Cooperative）')]),
 F('production_lines','家具、玻璃、陶瓷、玩具、珠宝和其他用于现代室内的物品',[('S0246','合作社成员生产家具、玻璃、陶瓷、玩具、珠宝和其他用于现代室内的物品')]),
 F('research_boundary','本卡只记来源所述成立与产品，不记全部成员',[('S0246','这场运动的一个结果是在一个类似于“维也纳工作室”的基础上')],'inferred','来源只作成立背景'),
],'来源以其为捷克现代风格运动的生产组织。'))

U_.append(U('person','designer','actor','person-stanislaw-wyspianski-ch12','斯坦尼斯拉夫·沃斯皮安斯基',
'拥护中世纪手工艺协会理想、为壁画彩绘玻璃书籍与剧院等多媒介工作的波兰艺术家。本卡只记来源所述。',[
 F('name_original','Stanislaw Wyspianski',[('S0249','斯坦尼斯拉夫·沃斯皮安斯基（Stanislaw Wyspianski, 1869—1907年）')]),
 F('birth_death','1869—1907年',[('S0249','斯坦尼斯拉夫·沃斯皮安斯基（Stanislaw Wyspianski, 1869—1907年）')]),
 F('professional_roles','拥护中世纪手工艺协会理想、为多媒介工作的艺术家',[('S0249','沃斯皮安斯基拥护中世纪手工艺协会的理想和对于艺术的综合性的信念'),('S0249','实际上，沃斯皮安斯基为许多媒介工作，包括剧院')]),
 F('major_works','壁画与教堂彩绘玻璃窗；《生活》花卉图案；《荷马史诗》插图；戏剧服装和舞台设计',[('S0249','在他返回到克拉卡夫后，他绘制壁画，为一些教堂设计彩绘玻璃窗'),('S0249','他对书籍艺术的兴趣表现在他为文化杂志《生活》（Zycie）设计的花卉图案以及他的《荷马史诗》（Homer\'s Iliad）插图中'),('S0249','他在那儿为自己的戏剧做服装和舞台设计')]),
 F('research_boundary','本卡只记来源所述多媒介活动，不记全部戏剧作品',[('S0249','同时还鼓励批量化生产的产品能够被良好设计的观点')],'inferred','来源另记主张'),
],'来源以其为克拉卡夫新艺术的核心人物。'))

U_.append(U('publication','journal','context','publication-chimera-ch12','《家庭与幻想》（Zycie and Chimera）',
'成立于1901年、宣扬“为艺术而艺术”而于1907年停刊的华沙小杂志。本卡只记来源所述。',[
 F('title_original','Zycie and Chimera',[('S0250','《家庭与幻想》（Zycie and Chimera）')]),
 F('publication_type','小杂志',[('S0250','这是另一个成立于1901年，出版于华沙的小杂志')]),
 F('year_range','成立于1901年，1907年停刊',[('S0250','这是另一个成立于1901年，出版于华沙的小杂志'),('S0250','而于1907年停刊')]),
 F('place','华沙',[('S0250','出版于华沙的小杂志')]),
 F('editorial_stance','宣扬“为艺术而艺术”哲学',[('S0250','这份宣扬“为艺术而艺术”哲学的杂志')]),
 F('research_boundary','本卡只记刊名、刊期与立场，不记各期目录',[('S0250','因为被看作精英主义的，并与新出现的民族主义观点不一致')],'inferred','来源另记停刊原因'),
],'来源以其为波兰新艺术与民族主义张力的例子。'))

U_.append(U('person','designer','actor','person-jan-bukowski-ch12','让·布考斯基',
'把装饰艺术带入书籍设计和插图、1904年任克拉卡夫大学印刷厂负责人的波兰艺术家。本卡只记来源所述。',[
 F('name_original','Jan Bukowski',[('S0250','让·布考斯基(Jan Bukowski, 1873—1943年)')]),
 F('birth_death','1873—1943年',[('S0250','让·布考斯基(Jan Bukowski, 1873—1943年)')]),
 F('professional_roles','把装饰艺术带入书籍设计和插图；克拉卡夫大学印刷厂负责人',[('S0250','其他将装饰艺术带入书籍设计和插图的艺术家包括让·布考斯基(Jan Bukowski, 1873—1943年)'),('S0250','并于1904年成为克拉卡夫大学印刷厂的负责人')]),
 F('major_works','任克拉卡夫大学印刷厂负责人',[('S0250','并于1904年成为克拉卡夫大学印刷厂的负责人')]),
 F('research_boundary','本卡只记来源所述书籍设计与职务，不记全部作品',[('S0250','他对威廉·莫里斯的作品有着强烈的兴趣')],'inferred','来源只作影响说明'),
],'来源以其为波兰书籍艺术与莫里斯影响的连接。'))

U_.append(U('idea','principle','context','idea-polish-nationalism-art-nouveau-ch12','波兰民族主义与新艺术',
'来源所述民族主义在波兰新艺术出现中的特别重要作用。本条只记来源所述。',[
 F('idea_statement','在波兰，民族主义在一种新艺术的出现中起着特别重要的作用',[('S0249','在波兰，民族主义在一种新艺术的出现中起着特别重要的作用')]),
 F('context','随着一个以华沙为基础的民族主义者的协会在19世纪90年代早期的成立，波兰身份和民族主张的问题成为从事建筑和装饰艺术的波兰人的中心问题',[('S0249','随着一个以华沙为基础的民族主义者的协会在19世纪90年代早期的成立，波兰身份和民族主张的问题成为从事建筑和装饰艺术的波兰人的中心问题')]),
 F('applications','克拉卡夫成为新艺术的中心',[('S0249','由于斯坦尼斯拉夫·普利兹贝斯沃斯基（Stanislaw Przybyszowski, 1868—1927年）和斯坦尼斯拉夫·沃斯皮安斯基（Stanislaw Wyspianski, 1869—1907年）在那儿的出现，克拉卡夫（Cracow）成为新艺术的中心')]),
 F('research_boundary','本条只记来源所述作用，不写成完整波兰设计史',[('S0250','《幻想》杂志还吸引了艺术家如斯坦尼斯拉夫·戴比克')],'inferred','来源另记刊物'),
],'来源以其区分波兰与西欧新艺术的社会动力。'))

U_.append(U('institution','workshop','context','institution-abramtsevo-ch12','阿布拉姆采沃木工工作室',
'1876年萨瓦·马蒙托夫在莫斯科附近庄园成立的木工工作室，训练年轻农民。本卡只记来源所述。',[
 F('official_name','阿布拉姆采沃木工工作室',[('S0256','成立了一个木工工作室“阿布拉姆采沃”（Czas. II 721）')]),
 F('founded','1876年',[('S0256','1876年，萨瓦·马蒙托夫在他莫斯科附近的庄园中成立了一个木工工作室')]),
 F('founders','萨瓦·马蒙托夫',[('S0256','萨瓦·马蒙托夫在他莫斯科附近的庄园中成立了一个木工工作室')]),
 F('locations','莫斯科附近的庄园',[('S0256','在他莫斯科附近的庄园中成立了一个木工工作室')]),
 F('production_lines','以俄罗斯民间艺术的例子为基础设计的一系列新家具',[('S0256','她以俄罗斯民间艺术的例子为基础设计了一系列新家具')]),
 F('research_boundary','本卡只记来源所述成立与产品，不记全部运营史',[('S0256','尽管它运营超过了30年，对历史上的农民设计保持了不变的忠诚')],'inferred','来源另记运营评价'),
],'来源以其为俄罗斯民间工艺复兴的起点。'))

U_.append(U('person','designer','actor','person-elena-polenova-ch12','艾琳娜·泼勒诺娃',
'阿布拉姆采沃工作室负责人，以俄罗斯民间艺术为基础设计新家具。本卡只记来源所述。',[
 F('name_original','Elena Polenova',[('S0256','艾琳娜·泼勒诺娃（Elena Polenova, 1850—1898年）')]),
 F('birth_death','1850—1898年',[('S0256','艾琳娜·泼勒诺娃（Elena Polenova, 1850—1898年）')]),
 F('professional_roles','阿布拉姆采沃工作室负责人；以俄罗斯民间艺术为基础设计新家具',[('S0256','他让艺术家艾琳娜·泼勒诺娃（Elena Polenova, 1850—1898年）加入进来，成为工作室的负责人'),('S0256','她以俄罗斯民间艺术的例子为基础设计了一系列新家具')]),
 F('major_works','以俄罗斯民间艺术的例子为基础的一系列新家具',[('S0256','她以俄罗斯民间艺术的例子为基础设计了一系列新家具')]),
 F('research_boundary','本卡只记来源所述家具设计，不记全部绘画作品',[('S0256','泼勒诺娃自己进入了男性世界的家具设计')],'inferred','来源另记工作室分工'),
],'来源以其为俄罗斯民间艺术转化为家具设计的代表。'))

U_.append(U('institution','workshop','context','institution-talashkino-ch12','塔拉什基诺工作室',
'大约1898年台尼舍娃公主在斯摩棱斯克城外庄园创建、不以盈利为目的的工作室。本卡只记来源所述。',[
 F('official_name','塔拉什基诺（Talashkino）工作室',[('S0257','工作室“塔拉什基诺”（Talashkino）')]),
 F('founded','大约于1898年',[('S0257','大约于1898年在她斯摩棱斯克（Smolensk）城外的庄园中创建')]),
 F('founders','玛利亚·台尼舍娃公主',[('S0257','由玛利亚·台尼舍娃公主（Princess Maria Tenisheva, 1867—1928）大约于1898年在她斯摩棱斯克')]),
 F('production_lines','木工、刺绣和陶瓷工作室以及一个在莫斯科的零售店',[('S0257','塔拉什基诺中有木工、刺绣和陶瓷工作室以及一个在莫斯科的零售店')]),
 F('research_boundary','本卡只记来源所述创建与门类，不记全部产品',[('S0257','塔拉什基诺工作室运营的目的不是为了盈利')],'inferred','来源另记运营动机'),
],'来源以其为俄罗斯浪漫主义与道德化动机的工艺机构。'))

U_.append(U('publication','journal','context','publication-mir-iskusstva-ch12','《世界艺术》（Mir Iskusstva）',
'发行于1898年、以消除美术和应用艺术边界为抱负的俄罗斯新艺术杂志。本卡只记来源所述。',[
 F('title_original','Mir Iskusstva',[('S0258','一份发行于1898年的新艺术杂志《世界艺术》（Mir Iskusstva）')]),
 F('publication_type','新艺术杂志',[('S0258','一份发行于1898年的新艺术杂志《世界艺术》（Mir Iskusstva）')]),
 F('year_range','发行于1898年',[('S0258','一份发行于1898年的新艺术杂志《世界艺术》（Mir Iskusstva）')]),
 F('editorial_stance','消除美术和应用艺术的边界，推动一种俄罗斯式的为艺术而艺术',[('S0258','杂志创办人的抱负是消除美术和应用艺术的边界，推动一种俄罗斯式的为艺术而艺术')]),
 F('research_boundary','本卡只记刊名、年份与抱负，不记各期目录',[('S0258','它的视觉风格凭借的是18世纪的书籍艺术风格')],'inferred','来源另记视觉风格'),
],'来源以其为俄罗斯新艺术与东西方联系的刊物。'))

U_.append(U('person','entrepreneur','actor','person-sergei-diaghilev-ch12','谢尔盖·佳吉列夫',
'《世界艺术》创办人之一，推出并由其公司在巴黎上演芭蕾舞。本卡只记来源所述。',[
 F('name_original','Sergei Diaghilev',[('S0258','谢尔盖·佳吉列夫（Sergei Diaghilev, 1872—1929年）')]),
 F('birth_death','1872—1929年',[('S0258','谢尔盖·佳吉列夫（Sergei Diaghilev, 1872—1929年）')]),
 F('professional_roles','《世界艺术》创办人；推出并由其公司上演芭蕾舞',[('S0258','以亚历山大·贝诺斯（Alexander Benois, 1870—1960年）和谢尔盖·佳吉列夫（Sergei Diaghilev, 1872—1929年）为首的杂志创办人'),('S0259','由谢尔盖·佳吉列夫推出并由他的公司上演的芭蕾舞')]),
 F('major_works','《世界艺术》；1909年在巴黎首演芭蕾舞剧《露西斯》',[('S0258','《世界艺术》（Mir Iskusstva）'),('S0259','当佳吉列夫1909年在巴黎首演芭蕾舞剧《露西斯》（Russes）时')]),
 F('research_boundary','本卡只记来源所述杂志与芭蕾活动，不记全部剧目',[('S0259','他将一种将很快被法国装饰家和时装设计师吸收的异域元素引入法国文化圈中')],'inferred','来源另记影响'),
],'来源以其为俄罗斯异域元素进入法国文化圈的关键人物。'))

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
    p=f'sources/{DOC}/extract/batch-11.json'
    json.dump({'doc_id':DOC,'batch':'batch-11','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

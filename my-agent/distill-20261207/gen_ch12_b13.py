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

U_.append(U('idea','polemic','context','idea-french-graphic-art-nouveau-debate-ch12','法国平面艺术家归属新艺术的争议',
'来源所述设计史学者不赞成把法国平面艺术家笼统纳入新艺术、而坚持更严格定义的观点。本条只记来源所述。',[
 F('idea_statement','设计史学者不赞成法国平面艺术家应该包括在新艺术风格之中的观点',[('S0095','设计史学者不赞成法国平面艺术家应该包括在新艺术风格之中的观点')]),
 F('arguments','坚持一种更为严格的定义更有价值，将那些作品或者在题材上表现出了与新艺术风格的建筑、家具和装饰艺术，尤其是对装饰的突出相类似的，或者有着共同文化冲动的艺术家纳入考虑的范畴',[('S0095','而是坚持一种更为严格的定义更有价值，将那些作品或者在题材上表现出了与新艺术风格的建筑、家具和装饰艺术，尤其是对装饰的突出相类似的，或者有着共同文化冲动的艺术家纳入考虑的范畴')]),
 F('context','在法国，新艺术的主要推动者，如宾、麦耶·格拉非、吉玛德和葛莱是独立的企业家，对于他们而言，平面艺术不如他们正在设计、制作和销售的家具、装饰艺术及建筑重要',[('S0095','然而，在法国，新艺术的主要推动者，如宾、麦耶·格拉非、吉玛德和葛莱是独立的企业家，对于他们而言，平面艺术不如他们正在设计、制作和销售的家具、装饰艺术及建筑重要')]),
 F('research_boundary','本条只记来源所述定义争议，不替学者裁定归属',[('S0095','在比利时，就像在其他世纪里的相似运动一样，“自由美学”对于平面艺术家来说显然富有感召力')],'inferred','来源另记比利时对照'),
],'来源以其说明法国新艺术边界的学术分歧。'))

U_.append(U('work','graphic','context','work-lemmen-lart-nouveau-poster-ch12','雷曼的新艺术之家开业海报',
'1895年宾委托乔治·雷曼为其“新艺术之家”商店开业设计的简单海报。本卡只记来源所述。',[
 F('object_type','海报',[('S0096','1895年，宾委托比利时人乔治·雷曼(Georges Lemmen）设计了一幅在他的“新艺术之家”商店开业时用的简单海报')]),
 F('designers','乔治·雷曼',[('S0096','宾委托比利时人乔治·雷曼(Georges Lemmen）设计了一幅')]),
 F('design_date','1895年',[('S0096','1895年，宾委托比利时人乔治·雷曼(Georges Lemmen）设计了一幅')]),
 F('client','宾的“新艺术之家”商店',[('S0096','在他的“新艺术之家”商店开业时用的简单海报')]),
 F('instance_boundary','本卡只记商店开业用的那幅简单海报',[('S0096','一幅在他的“新艺术之家”商店开业时用的简单海报')],'inferred','来源只记该幅'),
 F('research_boundary','本卡只记该幅海报，不记后续订购的广告物品',[('S0096','随后又订购了有着更具表现性的弧线形字母和鞭形装饰的广告物品')],'inferred','来源另记后续订购'),
],'来源以其为宾的新艺术之家平面委托实例。'))

U_.append(U('work','graphic','context','work-orazi-maison-moderne-poster-ch12','奥拉茨的现代之家海报',
'意大利艺术家哀默努尔·奥拉茨为麦耶·格拉非“现代之家”创作的海报。本卡只记来源所述。',[
 F('object_type','海报',[('S0096','意大利艺术家哀默努尔·奥拉茨（Emmanuel Orazi, 1860—1934年）给麦耶·格拉非的“现代之家”(La Maison Moderne）创作了一幅海报')]),
 F('designers','哀默努尔·奥拉茨',[('S0096','意大利艺术家哀默努尔·奥拉茨（Emmanuel Orazi, 1860—1934年）给麦耶·格拉非的“现代之家”(La Maison Moderne）创作了一幅海报')]),
 F('client','麦耶·格拉非的“现代之家”',[('S0096','给麦耶·格拉非的“现代之家”(La Maison Moderne）创作了一幅海报')]),
 F('design_rationale','海报呈现的是一个在一些商店所出售的物品前面有侧面的神秘女人',[('S0096','海报呈现的是一个在一些商店所出售的物品前面有侧面的神秘女人')]),
 F('instance_boundary','本卡只记该幅现代之家海报',[('S0096','创作了一幅海报，海报呈现的是一个在一些商店所出售的物品前面有侧面的神秘女人')],'inferred','来源只记该幅'),
 F('research_boundary','本卡只记来源所述海报题材，不记奥拉茨全部作品',[('S0096','在她衣服的装饰、物品的外观和程式化的字体上，新艺术特色很明显')],'inferred','来源另记风格特征'),
],'来源以其为法国商店海报的另一实例。'))

U_.append(U('work','graphic','context','work-grasset-illustrated-revue-heading-ch12','《滑稽画报》新题头',
'法国第一份彩色印刷杂志《滑稽画报》委托格拉谢特设计的新题头。本卡只记来源所述。',[
 F('object_type','新题头',[('S0099','《滑稽画报》（Illustrated Revue），法国第一份彩色印刷杂志委托他为他们设计一个新题头')]),
 F('client','《滑稽画报》（Illustrated Revue）',[('S0099','《滑稽画报》（Illustrated Revue），法国第一份彩色印刷杂志委托他为他们设计一个新题头')]),
 F('instance_boundary','本卡只记《滑稽画报》委托设计的那个新题头',[('S0099','委托他为他们设计一个新题头')],'inferred','来源只记该次委托'),
 F('research_boundary','本卡只记该新题头委托，不记格拉谢特全部日历与封面',[('S0099','卓有名望的出版人拉鲁斯（Larousse）要求他创作一个版权页或者说是印刷者的标志')],'inferred','来源另记另一委托'),
],'来源以其为法国彩色印刷杂志与格拉谢特的委托关系。'))

U_.append(U('person','entrepreneur','actor','person-klaas-groesbeek-ch12','卡拉斯·格罗斯伯格',
'19世纪90年代荷兰书籍艺术复兴的中心人物，舍特曼·恩·豪克玛图书公司与凡·韦斯林艺术商店负责人。本卡只记来源所述。',[
 F('name_original','Klaas Groesbeek',[('S0124','卡拉斯·格罗斯伯格（Klaas Groesbeek, 1858—1936 年）')]),
 F('birth_death','1858—1936年',[('S0124','卡拉斯·格罗斯伯格（Klaas Groesbeek, 1858—1936 年）')]),
 F('professional_roles','舍特曼·恩·豪克玛图书公司与凡·韦斯林艺术商店负责人',[('S0124','他是阿姆斯特丹一家出版公司舍特曼·恩·豪克玛图书公司（Scheltema en'),('S0125',"Holkema's Boekhandel）以及凡·韦斯林（Van Wisselingh）艺术商店的负责人")]),
 F('major_works','委托迪塞霍夫设计克兰《装饰艺术的主张》；以一体化书籍设计方法成为范本',[('S0125','他委托迪塞霍夫对克兰的《装饰艺术的主张》（Clains of Decorative Art）进行设计，他对书籍设计的一体化方法成为其他新艺术风格设计师的范本')]),
 F('research_boundary','本卡只记来源所述出版与委托活动，不记全部书目',[('S0124','在 19 世纪 90 年代荷兰书籍艺术复兴中的中心人物是')],'inferred','来源只作定位'),
],'来源以其为荷兰书籍艺术复兴的组织者。'))

U_.append(U('work','graphic','context','work-chris-lebeau-batik-cover-ch12','勒博的《隐藏的力量》蜡染封面',
'科里斯·勒博为路易斯·库普勒斯小说《隐藏的力量》所做的蜡染封面和装帧。本卡只记来源所述。',[
 F('object_type','蜡染封面和装帧',[('S0125','他为荷兰自由作家路易斯·库普勒斯（Louis Couperus）以荷兰东印度公司为背景的小说《隐藏的力量》（De Stille Kracht）做了蜡染封面和装帧')]),
 F('designers','科里斯·勒博',[('S0125','如科里斯·勒博（Chris Lebeau, 1878—1945年）')]),
 F('materials','爪哇蜡染中的有机设计',[('S0125','爪哇蜡染中的有机设计也启发了书籍设计师')]),
 F('instance_boundary','本卡只记《隐藏的力量》的蜡染封面和装帧',[('S0125','做了蜡染封面和装帧')],'inferred','来源只记该书'),
 F('research_boundary','本卡只记该书封面，不记勒博全部书籍设计',[('S0125','让·特罗普为库普勒斯的情色神话小说《心智》（Psyche）')],'inferred','来源另记特罗普'),
],'来源以其为爪哇蜡染图案进入荷兰书籍设计的实例。'))

U_.append(U('idea','principle','context','idea-dutch-book-batik-ornament-ch12','爪哇蜡染对荷兰书籍设计的启发',
'来源所述爪哇蜡染与影子木偶的有机设计启发荷兰书籍设计师的封面与装帧。本条只记来源所述。',[
 F('idea_statement','爪哇蜡染中的有机设计也启发了书籍设计师',[('S0125','爪哇蜡染中的有机设计也启发了书籍设计师')]),
 F('applications','勒博的蜡染封面和装帧；特罗普为《心智》与《想象力之书》所做封面；贝尔拉格为《高王牌》设计封面和装帧',[('S0125','他为荷兰自由作家路易斯·库普勒斯（Louis Couperus）以荷兰东印度公司为背景的小说《隐藏的力量》（De Stille Kracht）做了蜡染封面和装帧'),('S0125',"让·特罗普为库普勒斯的情色神话小说《心智》（Psyche）和路易斯的《想象力之书》（Ahn-de Jongh's Een Boek van Verbeelding）所做的封面"),('S0125','甚至建筑师贝尔拉格为库帕斯的历史小说《高王牌》（Hooge Troeven）设计了封面和装帧')]),
 F('research_boundary','本条只记来源所述装饰来源与应用，不写成全部荷兰书籍设计史',[('S0125','特罗普对鞭形线的强调表现为被扭曲以适应于他的装饰性图案的字体')],'inferred','来源另记字体处理'),
],'来源以其说明荷兰新艺术与殖民文化借用的关系。'))

U_.append(U('idea','principle','context','idea-russian-peasant-romanticism-ch12','俄罗斯农民浪漫化与巡回画派',
'来源所述19世纪晚期俄罗斯知识分子把农民浪漫化、以及巡回画派以农民为主题的背景。本条只记来源所述。',[
 F('idea_statement','在俄罗斯，许多19世纪晚期的知识分子把农民浪漫化当作是真实俄罗斯灵魂的拥有者',[('S0255','在俄罗斯，许多19世纪晚期的知识分子把农民浪漫化当作是真实俄罗斯灵魂的拥有者')]),
 F('context','随着1863年对农奴的解放，一群自称为“巡回画派”（Peredvizhniki）的圣彼得堡艺术学院（St. Petersburg Academy of Art）的艺术家首次开始绘制以农民为主题的作品',[('S0255','随着1863年对农奴的解放，一群自称为“巡回画派”（Peredvizhniki）的圣彼得堡艺术学院（St. Petersburg Academy of Art）的艺术家首次开始绘制以农民为主题的作品')]),
 F('applications','休金与莫里索夫成为法国现代艺术的狂热收藏家；铁路大亨萨瓦·马蒙托夫对俄罗斯农民文化持有浪漫主义观点',[('S0255','其中的许多人，如谢尔盖·休金（Sergei Shchukin, 1854—1936年）和伊万·莫里索夫（Ivan Morisov, 1871—1921年）成为法国现代艺术的狂热收藏家，而其他人如铁路大亨萨瓦·马蒙托夫（Savva Mamontov, 1841—1918年）对俄罗斯农民文化持有一种浪漫主义观点')]),
 F('research_boundary','本条只记来源所述背景与收藏取向，不写成完整俄罗斯艺术史',[('S0255','俄罗斯追随英国的样板致力于工业化，但绝大多数居民以土地为生')],'inferred','来源另记经济背景'),
],'来源以其为俄罗斯民间工艺复兴的思想背景。'))

U_.append(U('person','designer','actor','person-alexandre-de-riquer-ch12','亚历山大·德·瑞克·艾·英格拉达',
'加泰罗尼亚现代主义平面艺术主要人物、两份艺术杂志的艺术指导与1896年巴塞罗那现代欧洲海报展协调者。本卡只记来源所述。',[
 F('name_original','Alexandre de Riquer i Inglada',[('S0284','亚历山大·德·瑞克·艾·英格拉达（Alexandre de Riquer i Inglada, 1856—1920年）')]),
 F('birth_death','1856—1920年',[('S0284','亚历山大·德·瑞克·艾·英格拉达（Alexandre de Riquer i Inglada, 1856—1920年）')]),
 F('professional_roles','诗人、艺术家和设计师；《青年》与《光》艺术指导',[('S0284','一位诗人、艺术家和设计师'),('S0284','德·瑞克是两份最有影响力的艺术杂志《青年》（Youth）和《光》（Light）的艺术指导')]),
 F('major_works','以空灵女性为特征的海报；协调1896年的巴塞罗那现代欧洲海报展',[('S0284','除了生产像格罗塞和穆夏流行于法国的那种空灵女性为特征的海报'),('S0284','正是德·瑞克协调了1896年的巴塞罗那现代欧洲海报展')]),
 F('research_boundary','本卡只记来源所述平面活动，不记全部绘画作品',[('S0284','非常赞赏“拉斐尔前派”和英国“艺术与手工艺运动”以及法国“新艺术运动”')],'inferred','来源只作影响说明'),
],'来源以其为加泰罗尼亚现代主义平面艺术的代表。'))

U_.append(U('event','exhibition','context','event-barcelona-poster-exhibition-1896-ch12','巴塞罗那现代欧洲海报展',
'1896年由德·瑞克协调、让巴塞罗那艺术家看到欧洲海报作品机会的展览。本卡只记来源所述。',[
 F('event_type','现代欧洲海报展',[('S0284','正是德·瑞克协调了1896年的巴塞罗那现代欧洲海报展')]),
 F('date_range','1896年',[('S0284','正是德·瑞克协调了1896年的巴塞罗那现代欧洲海报展')]),
 F('organizers','亚历山大·德·瑞克·艾·英格拉达协调',[('S0284','正是德·瑞克协调了1896年的巴塞罗那现代欧洲海报展')]),
 F('process','展览 给了这个城市的艺术家一次看到谢雷、格罗塞、比亚兹莱、图卢兹－劳特累克和其他人作品的机会',[('S0284','展览 给了这个城市的艺术家一次看到谢雷、格罗塞、比亚兹莱、图卢兹－劳特累克和其他人作品的机会')]),
 F('research_boundary','本卡只记该次展览与展品来源，不记全部参展目录',[('S0284','新艺术的动力比任何欧洲其他城市都多地将巴塞罗那的城市景观转化为一个现代特征随处可见的城市')],'inferred','来源另记城市景观'),
],'来源以其为欧洲海报进入加泰罗尼亚的渠道。'))

U_.append(U('idea','polemic','context','idea-american-skepticism-art-nouveau-ch12','美国对新艺术的怀疑',
'来源所述新艺术对美国几乎没有影响、美国人更着迷于老欧洲的判断。本条只记来源所述。',[
 F('idea_statement','新艺术对美国几乎没有影响',[('S0289','新艺术对美国几乎没有影响')]),
 F('context','对美国人而言，欧洲在绘画、文学、戏剧和建筑方面的进展仍然是值得怀疑的',[('S0289','对美国人而言，欧洲在绘画、文学、戏剧和建筑方面的进展仍然是值得怀疑的')]),
 F('arguments','作家如亨利·吉姆斯、工业家如威廉·鲁道夫·哈斯特与桑·西蒙更着迷于老欧洲而不是新欧洲',[('S0289','作家，如亨利·吉姆斯（Henry James）；工业家，如抢掠了欧洲城堡用于装点他加利福尼亚住所的威廉·鲁道夫·哈斯特（William Randolph Hearst）和桑·西蒙（San Simeon），他们更着迷于老欧洲而不是新欧洲')]),
 F('research_boundary','本条只记来源所述态度判断，不否认美国艺术与手工艺回应的存在',[('S0290','作为对英国艺术与手工艺运动的美国回应')],'inferred','来源另段记美国回应'),
],'来源以其说明新艺术在美国的有限影响。'))

U_.append(U('person','designer','actor','person-ernesto-basile-ch12','埃奈斯托·巴希尔',
'接受建筑训练、在西西里设计很多建筑并与杜克托合作华丽家具的建筑师。本卡只记来源所述。',[
 F('name_original','Ernesto Basile',[('S0270','埃奈斯托·巴希尔（Ernesto Basile, 1857—1932 年）')]),
 F('birth_death','1857—1932年',[('S0270','埃奈斯托·巴希尔（Ernesto Basile, 1857—1932 年）')]),
 F('professional_roles','接受建筑训练、设计很多建筑的建筑师',[('S0270','接受建筑训练的埃奈斯托·巴希尔（Ernesto Basile, 1857—1932 年）设计了很多建筑')]),
 F('major_works','巴勒莫的城市小售货亭；与维克特里亚·杜克托合作创作的华丽家具',[('S0274','（Palermo）的城市小售货亭，与西西里制造商维克特里亚·杜克托（Vittorio Ducrot, 1867—1942）合作创作了非常华丽的家具')]),
 F('research_boundary','本卡只记来源所述西西里活动，不记全部建筑作品',[('S0270','在西西里，接受建筑训练的埃奈斯托·巴希尔')],'inferred','来源只作地域定位'),
],'来源以其为西西里新艺术家具与建筑的代表。'))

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
    p=f'sources/{DOC}/extract/batch-13.json'
    json.dump({'doc_id':DOC,'batch':'batch-13','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

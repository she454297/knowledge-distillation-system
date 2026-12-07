import json, sys, re, os
sys.path.insert(0,'tools')
from pipeline import norm_text
DOC='2026-design-history-ch10-arts-and-crafts'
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

U_.append(U('institution','association','subject','institution-art-workers-guild-ch10','艺术工作者协会',
'1884年由诺曼·肖事务所年轻设计师成立，促进艺术家、建筑师与手工艺人合作。本卡只记来源所述。',[
 F('official_name','艺术工作者协会（Art Workers\' Guild）',[('S0097','“艺术工作者协会”（Art Workers\' Guild）')]),
 F('founded','1884年',[('S0097','1884年，工作于诺曼·肖（Norman Shaw）设计事务所的一群年轻设计师和设计助理决定成立')]),
 F('founders','工作于诺曼·肖设计事务所的一群年轻设计师和设计助理',[('S0097','工作于诺曼·肖（Norman Shaw）设计事务所的一群年轻设计师和设计助理决定成立')]),
 F('research_boundary','本卡只记成立年、目的与成员性质，不记全部活动',[('S0097','以促进艺术家、建筑师、手工艺人之间的合作')],'inferred','来源只作目的说明'),
],'来源称其相对于皇家艺术学会等更专业组织提供另一种选择。'))

U_.append(U('institution','association','context','institution-the-fifteen-ch10','第十五',
'由路易斯·戴依组织、加入艺术工作者协会的艺术家小组。本卡只记来源所述。',[
 F('official_name','第十五（The Fifteen）',[('S0097','一群被称作“第十五”（The Fifteen）的艺术家加入该协会')]),
 F('founders','路易斯·戴依',[('S0097','他们由路易斯·戴依组织起来讨论对于日常生活而言艺术与设计之间的关系。')]),
 F('research_boundary','本卡只记该小组的组织者与讨论主题，不记成员名单',[('S0097','讨论对于日常生活而言艺术与设计之间的关系')],'inferred','来源只作主题说明'),
],'来源把其讨论主题限定在日常生活的艺术与设计关系。'))

U_.append(U('event','exhibition','context','event-arts-crafts-exhibitions-ch10','艺术与手工艺展览协会的展览与讲座',
'1886年从艺术工作者协会分裂出的组织举办公共展览和讲座传播手工艺复兴理想。本条只记来源所述。',[
 F('event_type','一系列公共展览和讲座',[('S0098','组织举办了一系列公共展览和讲座以更广泛地传播手工艺复兴的理想。')]),
 F('date_range','1886年',[('S0098','是1886年从“艺术工作者协会”中分裂出来的人所组织的')]),
 F('participants','艺术与手工艺展览协会',[('S0098','“艺术与手工艺展览协会”（Arts and Crafts Exhibition Society）')]),
 F('process','从艺术工作者协会中分裂出来的人组织该协会',[('S0098','是1886年从“艺术工作者协会”中分裂出来的人所组织的')]),
 F('result','这些展览均把与艺术家并行的手工艺人看作是合法设计师',[('S0099','这些展览均把与艺术家并行的手工艺人看作是合法设计师。')]),
 F('research_boundary','本条只记展览目的与传播效果，不记各届目录',[('S0099','在传播艺术与手工艺运动的理想中起了主要作用。')],'inferred','来源只作作用说明'),
],'来源称其第一任主席是瓦尔特·克兰。'))

U_.append(U('person','designer','context','person-lethaby-ch10','威廉·理查德·莱斯比',
'建筑师，艺术工作者协会早期成员，后领导中央工艺美术学校。本卡只记来源所述。',[
 F('name_original','William Richard Lethaby',[('S0102','威廉·理查德·莱斯比（William Richard Lethaby, 1857—1931年）')]),
 F('birth_death','1857—1931年',[('S0102','威廉·理查德·莱斯比（William Richard Lethaby, 1857—1931年）')]),
 F('professional_roles','建筑师',[('S0102','这些人包括建筑师威廉·理查德·莱斯比')]),
 F('major_works','来源本段只记其为早期成员，未列具体作品',[],'not_found',scope='来源本段只记协会成员身份'),
 F('research_boundary','本卡只记其协会身份，不记其教育 reform 详情',[('S0102','在后来的英格兰“手工艺复兴运动”的进一步发展中起着重要作用')],'inferred','来源只作作用说明'),
],'来源把他列为手工艺复兴运动中重要的早期成员。'))

U_.append(U('institution','association','context','institution-home-arts-industries-ch10','家庭艺术与工业协会',
'1884年由中产阶级女性成立，以慈善方式把手工艺知识带给乡村和小城镇。本卡只记来源所述。',[
 F('official_name','家庭艺术与工业协会（the Home Arts and Industries Association）',[('S0100','“家庭艺术与工业协会”（the Home Arts and Industries Association）')]),
 F('founded','1884年',[('S0100','1884年，全体成员为男性的“艺术工作者协会”成立的同一年')]),
 F('founders','一群基本为中产阶级的女性',[('S0100','一群基本为中产阶级的女性成立了')]),
 F('research_boundary','本卡只记成立年、创办群体与目的，不记各地方分会',[('S0100','其目的是将手工艺方面的知识，包括各种老手艺的恢复，带给与城市里的艺术知识相隔绝的乡村和小城镇。')],'inferred','来源只作目的说明'),
],'来源称其给许多女性提供了重要培训资源。'))

U_.append(U('institution','association','context','institution-clarion-guild-ch10','手工艺的号角协会',
'朱丽叶·道森1902年成立，为女性等提供手工艺工作室。本卡只记来源所述。',[
 F('official_name','手工艺的号角（Clarion Guild of Handicraft）',[('S0101','“手工艺的号角”（Clarion Guild of Handicraft）协会所办的工作室')]),
 F('founded','1902年',[('S0101','该协会由一位化名为朱丽叶·道森（Julia Dawson）的女性于1902年成立。')]),
 F('founders','朱丽叶·道森',[('S0101','由一位化名为朱丽叶·道森（Julia Dawson）的女性于1902年成立')]),
 F('research_boundary','本卡只记成立年、创办人与培训功能，不记各小组名单',[('S0101','到1905年，每一届都有超过1,000件展品。')],'inferred','来源只作展览规模说明'),
],'来源指出受训者并不全是女性。'))

U_.append(U('person','designer','subject','person-ashbee-ch10','查尔斯·罗伯特·阿什比',
'手工艺行会与学校创办人，批评传统学徒制与设计学院正规课程。本卡只记来源所述。',[
 F('name_original','Charles Robert Ashbee',[('S0103','查尔斯·罗伯特·阿什比（Charles Robert Ashbee, 1863—1942年）')]),
 F('birth_death','1863—1942年',[('S0103','查尔斯·罗伯特·阿什比（Charles Robert Ashbee, 1863—1942年）')]),
 F('professional_roles','设计师与行会创办人',[('S0103','他1888年创办的“手工艺行会与学校”')]),
 F('major_works','手工艺行会与学校；《竞争性行业中的工艺》',[('S0103','他1888年创办的“手工艺行会与学校”（Guild and School of Handicraft）'),('S0120','他的《竞争性行业中的工艺》（Craftsmanship in Competitive Industry）一书')]),
 F('training','在剑桥大学学习历史，后跟从乔治·弗里德里克·博德利接受建筑师训练',[('S0103','他在剑桥大学学习历史，但后来跟从乔治·弗里德里克·博德利（G. F. Bodley）接受了建筑师训练。')]),
 F('research_boundary','本卡只记其行会与教育主张，不记其巴勒斯坦顾问工作详情',[('S0120','当他做英国托管巴勒斯坦的顾问时，他推翻了这一看法。')],'inferred','来源只作后续转折'),
],'来源称他坚信技工的个性。'))

U_.append(U('institution','association','subject','institution-guild-school-handicraft-ch10','手工艺行会与学校',
'阿什比1888年创办，指导并组织家庭及教会使用的物品生产。本卡只记来源所述。',[
 F('official_name','手工艺行会与学校（Guild and School of Handicraft）',[('S0103','“手工艺行会与学校”（Guild and School of Handicraft）')]),
 F('founded','1888年',[('S0103','他1888年创办的')]),
 F('founders','查尔斯·罗伯特·阿什比',[('S0103','这些年轻人成为他1888年创办的“手工艺行会与学校”（Guild and School of Handicraft）的核心成员。')]),
 F('production_lines','家具、壁纸、钟表、金属制品以及玻璃制品；碗、杯子、刀具和银首饰',[('S0104','在行会工匠所生产的产品中有家具、壁纸、钟表、金属制品以及玻璃制品'),('S0104','虽然行会最为人所知的产品是它的碗、杯子、刀具和银首饰')]),
 F('research_boundary','本卡只记成立、产品与来源所述装饰特征，不记全部作品',[('S0105','许多行会产品上面都有浮雕的树叶、花朵和藤本植物。')],'inferred','来源只作装饰概述'),
],'来源以汤恩比大厦学习小组为核心成员的来源。'))

U_.append(U('idea','polemic','context','idea-ashbee-education-ch10','阿什比对正规教育的批评',
'阿什比批评传统行会学徒制和设计学院呆板课程，主张教育学生进行设计创造。本条只记来源所述。',[
 F('idea_statement','阿什比是对传统行会学徒制和设计学院（Schools of Design）中呆板的正规课程的批评者',[('S0103','阿什比是对传统行会学徒制和设计学院（Schools of Design）中呆板的正规课程的批评者。')]),
 F('proponents','阿什比',[('S0103','阿什比是对传统行会学徒制')]),
 F('applications','他坚信技工的个性，并促成了一个以教育学生进行设计创造为开端的教育环节，由此他们将学会应对不同的材料',[('S0103','他坚信技工的个性，并促成了一个以教育学生进行设计创造为开端的教育环节，由此他们将学会应对不同的材料。')]),
 F('research_boundary','本条只记该教育主张在来源中的表述，不记课程设置',[('S0103','由此他们将学会应对不同的材料。')],'inferred','来源只作目的'),
],'来源把技工个性置于正规课程之上。'))

U_.append(U('event','commission','context','event-darmstadt-commission-1897-ch10','达姆施塔特公爵府委托',
'1897年黑塞大公爵派特使参观行会作品，并委托重新装饰府邸房间。本条只记来源所述。',[
 F('event_type','公爵府休息室与餐厅的重新装饰委托',[('S0106','重新装饰并布置公爵府（Ducal Palace）里的休息室和餐厅')]),
 F('date_range','1897年',[('S0106','1897年，德国达姆施塔特市黑塞大公爵（Grand Duke of Hesse in Darmstadt）派出特使去参观他们的作品。')]),
 F('participants','黑塞大公爵；巴里·司各特；手工艺协会',[('S0106','大公爵委托建筑师巴里·司各特（M. H. Baillie Scott, 1865—1945年）'),('S0106','手工艺协会被邀请设计了所有的家具、灯具配件和金工制品。')]),
 F('process','协会的名声开始提升，大公爵派出特使去参观他们的作品',[('S0106','协会的名声开始提升，1897年，德国达姆施塔特市黑塞大公爵（Grand Duke of Hesse in Darmstadt）派出特使去参观他们的作品。')]),
 F('result','手工艺协会被邀请设计了所有的家具、灯具配件和金工制品',[('S0106','手工艺协会被邀请设计了所有的家具、灯具配件和金工制品。')]),
 F('research_boundary','本条只记委托经过与范围，不记府邸建筑史',[('S0106','在大公爵与巴里·司各特的建议下')],'inferred','来源只作建议说明'),
],'来源以该委托说明协会名声提升。'))

U_.append(U('event','disruption','context','event-cotswolds-relocation-ch10','手工艺行会迁往科茨沃尔德',
'阿什比将50名行会成员及家庭迁往奇平·坎普登并建立工作室。本条只记来源所述。',[
 F('event_type','行会迁往科茨沃尔德',[('S0107','他不是在伦敦其他区找，而是决定将50名行会成员和他们的家庭搬迁到')]),
 F('date_range','来源未给具体年份',[],'not_found',scope='来源本段未记迁移年份'),
 F('participants','阿什比；50名行会成员和他们的家庭',[('S0107','决定将50名行会成员和他们的家庭搬迁到')]),
 F('location','奇平·坎普登，科茨沃尔德',[('S0107','被称作科茨沃尔德（Cotswolds）的奇平·坎普登（Chipping Campden）')]),
 F('process','在那里，他建立起了工作室，除生产用于销售的物品外，他还给当地的成人和孩子组建班级',[('S0107','在那里，他建立起了工作室，除生产用于销售的物品外，他还给当地的成人和孩子组建班级')]),
 F('research_boundary','本条只记迁移、工作室与课程，不记全部社区活动',[('S0107','传授远远超越了手工艺之外的生活技 巧，这包括游泳、园艺、厨艺，以及木匠活。')],'inferred','来源只作课程列举'),
],'来源说迁移原因不是伦敦其他区，而是英格兰西部中心区域。'))

U_.append(U('idea','theory','context','idea-ashbee-art-life-fusion-ch10','阿什比的艺术与生活融合',
'来源所述阿什比创造艺术与生活融合的试验及其经济失败。本条只记来源所述。',[
 F('idea_statement','阿什比创造了艺术与生活的融合，这是拉斯金和莫里斯都曾经倡导的',[('S0110','阿什比创造了艺术与生活的融合，这是拉斯金和莫里斯都曾经倡导的')]),
 F('critiques','但只维持了六年，因为这在经济上是不可行的',[('S0110','但只维持了六年，因为这在经济上是不可行的。')]),
 F('arguments','由于行会是在乡下而不是伦敦，当行会的产品销售速度慢下来的时候，工匠们无法获得其他的工作机会',[('S0110','由于行会是在乡下而不是伦敦，当行会的产品销售速度慢下来的时候，工匠们无法获得其他的工作机会')]),
 F('research_boundary','本条只记来源所述试验与失败原因，不记全部经济细节',[('S0110','根本性的不切实际远远超过了它保持长时期成功的机会。')],'inferred','来源只作评价'),
],'来源把失败归于乡村位置与销售联系困难。'))

U_.append(U('institution','firm','context','institution-kendon-ch10','肯顿公司',
'1890年成立、由家具设计师和制造商组成的伦敦商行，吉姆森与巴恩斯利曾为合伙人。本卡只记来源所述。',[
 F('official_name','肯顿公司（Kendon and Company）',[('S0111','肯顿公司（Kendon and Company）')]),
 F('founded','1890年',[('S0111','这是一家成立于1890年，由家具设计师和制造商组成的伦敦商行')]),
 F('locations','伦敦',[('S0111','由家具设计师和制造商组成的伦敦商行')]),
 F('key_persons','恩斯特·吉姆森；悉尼·巴恩斯利',[('S0111','之前已经是肯顿公司（Kendon and Company）合伙人的设计师')]),
 F('research_boundary','本卡只记成立年、性质与两位合伙人，不记全部产品',[('S0111','当它两年后因资金短缺而倒闭时')],'inferred','来源只作倒闭说明'),
],'来源称其为世纪行会之后第一家受莫里斯公司影响的家具商行。'))

U_.append(U('person','designer','context','person-gimson-ch10','恩斯特·吉姆森',
'擅长橱柜镶嵌，与巴恩斯利共同以朴素约曼风格设计家具。本卡只记来源所述。',[
 F('name_original','Ernest Gimson',[('S0111','恩斯特·吉姆森（Ernest Gimson, 1864—1919年）')]),
 F('birth_death','1864—1919年',[('S0111','恩斯特·吉姆森（Ernest Gimson, 1864—1919年）')]),
 F('professional_roles','家具设计师',[('S0115','吉姆森培养出一种能力，可以在橱柜上进行镶嵌')]),
 F('major_works','橱柜镶嵌；餐柜、餐桌和梯背椅',[('S0115','将木材或珍珠母镶嵌到他所设计的优雅配件上。'),('S0115','这可以从许多餐柜、餐桌和梯背椅（ladderback chair）中看到')]),
 F('research_boundary','本卡只记其镶嵌与约曼风格，不记建筑项目',[('S0115','吉姆森指导着一群工匠，而不是亲自做家具')],'inferred','来源只作工作方式说明'),
],'来源称其约曼风格摒弃莫里斯的中世纪照搬与马克穆多的弯曲图案。'))

U_.append(U('idea','principle','context','idea-yeoman-style-ch10','约曼风格与适宜性美学',
'来源所述吉姆森和巴恩斯利的朴素约曼风格及其对“适宜性”美学的影响。本条只记来源所述。',[
 F('idea_statement','吉姆森和悉尼·巴恩斯利还以一种朴素的约曼（yeoman）风格从事设计',[('S0115','吉姆森和悉尼·巴恩斯利还以一种朴素的约曼（yeoman，译者注：经济转型时期的英国乡村精英群体）风格从事设计')]),
 F('arguments','就是这种风格，摒弃了莫里斯照搬中世纪的风格和马克穆多的弯曲图案',[('S0115','就是这种风格，摒弃了莫里斯照搬中世纪的风格和马克穆多的弯曲图案')]),
 F('influence','这对于确立“适宜性”（references）美学观念的开创性地位非常有影响，该美学主导着英国的设计一直到“二战”结束',[('S0115','这对于确立“适宜性”（references）美学观念的开创性地位非常有影响，该美学主导着英国的设计一直到“二战”结束。')]),
 F('research_boundary','本条只记来源所述风格与影响，不记“适宜性”美学全部内涵',[('S0115','二人并没有积极地调整自己的设计以适应工业生产。')],'inferred','来源只作限制说明'),
],'来源把这一风格的确立与二战后英国设计的主导美学相连。'))

U_.append(U('person','entrepreneur','subject','person-heal-ch10','安布罗斯·希尔',
'希尔及其后代家具商行成员，以机器生产便宜家具向中产阶级推销而知名。本卡只记来源所述。',[
 F('name_original','Ambrose Heal',[('S0117','（Ambrose Heal, 1872—1959 年）')]),
 F('birth_death','1872—1959 年',[('S0117','（Ambrose Heal, 1872—1959 年）')]),
 F('professional_roles','家具设计师',[('S0117','他最为人知的是作为第一批向中产阶级推销并售出借助于机器生产出来的便宜家具的家具设计师之一。')]),
 F('major_works','《工艺》小册子；希尔及其后代公司的栎木乡村家具',[('S0117','在一个标题为“工艺”（Workmanship）的小册子里'),('S0117','“希尔及其后代”公司生产了一系列栎木做的简易乡村家具')]),
 F('training','在做了几年细木工学徒之后，1896年他进入了家族多年经营的“希尔及其后代”家具商行',[('S0117','在做了几年细木工学徒之后，1896 年他进入了家族多年经营的“希尔及其后代”（Heal and Sons）家具商行。')]),
 F('research_boundary','本卡只记其身份、小册子与公司产品，不记全部设计',[('S0117','作为一名“艺术与手工艺展览协会”的成员')],'inferred','来源只作协会身份'),
],'来源称他为第一批向中产阶级推销机器生产便宜家具的设计师之一。'))

U_.append(U('idea','polemic','context','idea-heal-machine-ch10','希尔的机器观',
'希尔认为机器速度更快、把工匠从单调工作中解放出来，从而合理降低价格。本条只记来源所述。',[
 F('idea_statement','“机器，”他写道，“（速度）恰好更快，将工匠从大量单调乏味的工作中解放出来，从而合理地降低了产品的价格。”',[('S0117','“机器，”他写道，“（速度）恰好更快，将工匠从大量单调乏味的工作中解放出来，从而合理地降低了产品的价格。”')]),
 F('proponents','安布罗斯·希尔',[('S0117','希尔揭示了由工匠全面主导的奥秘')]),
 F('context','在一个标题为“工艺”（Workmanship）的小册子里',[('S0117','在一个标题为“工艺”（Workmanship）的小册子里')]),
 F('research_boundary','本条只记该机器观在来源中的表述，不记小册子全文',[('S0117','他认为如果由工匠做木板的切割和规划，不会得到某种神奇的效果。')],'inferred','来源只作对照'),
],'来源以它与莫里斯的机器观形成对照。'))

U_.append(U('person','designer','context','person-benson-ch10','W. A. S. 本森',
'1880年成立工作室，关注生产金属灯具和照明配件的机器，把电视为现代动力来源。本卡只记来源所述。',[
 F('name_original','W. A. S. Benson',[('S0118','本森（W. A. S. Benson, 1854—1924年）')]),
 F('birth_death','1854—1924年',[('S0118','本森（W. A. S. Benson, 1854—1924年）')]),
 F('professional_roles','灯具设计师',[('S0118','本森却生产了几百种无装饰灯具和剥离金属照明配件')]),
 F('major_works','几百种无装饰灯具和剥离金属照明配件',[('S0118','本森却生产了几百种无装饰灯具和剥离金属照明配件。')]),
 F('research_boundary','本卡只记其工作室年份与产品，不记全部灯具目录',[('S0118','尽管他的工作室规模只有中等大小')],'inferred','来源只作规模说明'),
],'来源称他不同于艺术与手工艺运动中其他设计师。'))

U_.append(U('idea','theory','context','idea-benson-electricity-ch10','本森的现代动力观',
'本森把电视为现代动力来源，同时也设计油、气、蜡烛为能源的灯具。本条只记来源所述。',[
 F('idea_statement','不同于艺术与手工艺运动中的其他设计师，本森把电看作是一种现代动力来源',[('S0118','不同于艺术与手工艺运动中的其他设计师，本森把电看作是一种现代动力来源')]),
 F('applications','虽然他也设计以油或气为能源的灯具，甚至还有以蜡烛为能源的灯具',[('S0118','虽然他也设计以油或气为能源的灯具，甚至还有以蜡烛为能源的灯具。')]),
 F('research_boundary','本条只记该动力观的来源表述，不记灯具技术细节',[('S0118','本森（W. A. S. Benson, 1854—1924年）在他成立于1880年的工作室中突出了他对生产金属灯具和照明配件的机器的关注。')],'inferred','来源只作背景'),
],'来源把他与运动其他设计师明确区分。'))

U_.append(U('publication','book','context','publication-craftsmanship-competitive-industry-ch10','《竞争性行业中的工艺》',
'阿什比1908年出版，推动艺术与手工艺运动道德价值观统一。本卡只记来源所述。',[
 F('title_original','《竞争性行业中的工艺》（Craftsmanship in Competitive Industry）',[('S0120','《竞争性行业中的工艺》（Craftsmanship in Competitive Industry）一书')]),
 F('publication_type','书',[('S0120','Press）出版了他的《竞争性行业中的工艺》')],'inferred','依来源所述出版形式'),
 F('year_range','1908年',[('S0119','1908年，阿什比的艾塞克斯府印刷厂'),('S0120','Press）出版了他的《竞争性行业中的工艺》')]),
 F('authors_editors','查尔斯·罗伯特·阿什比',[('S0119','阿什比的艾塞克斯府印刷厂')]),
 F('editorial_stance','推动了艺术与手工艺运动中道德价值观的统一',[('S0120','推动了艺术与手工艺运动中道德价值观的统一。')]),
 F('research_boundary','本卡只记出版年、出版方与主旨，不记全书章节',[('S0120','“艺术与手工艺运动起初的目标是制造有用的物品，”他写道')],'inferred','来源只作引文'),
],'来源以该书引文说明运动起初目标。'))

U_.append(U('idea','theory','context','idea-ashbee-machine-education-ch10','阿什比的机器教育转向',
'来源所述阿什比到1911年承认新式艺术教育体系不得不顾及机器。本条只记来源所述。',[
 F('idea_statement','到1911年，在他写作《我们应该停止教艺术吗？》时，阿什比已经来到了在现代生活中机器居于中心地位的时代，他承认任何新式艺术教育体系都不得不顾及它',[('S0120','到1911年，在他写作《我们应该停止教艺术吗？》（Should We Stop Teaching Art?）时，阿什比已经来到了在现代生活中机器居于中心地位的时代，他承认任何新式艺术教育体系都不得不顾及它。')]),
 F('proponents','阿什比',[('S0120','阿什比已经来到了在现代生活中机器居于中心地位的时代')]),
 F('research_boundary','本条只记来源所述的承认及其后续推翻，不记其全部教育思想',[('S0120','在后来的几年里，当他做英国托管巴勒斯坦的顾问时，他推翻了这一看法。')],'stated','来源明确记其推翻'),
],'来源还记他后来在巴勒斯坦顾问任内推翻这一看法。'))

U_.append(U('person','entrepreneur','subject','person-liberty-ch10','亚瑟·莱森比·利伯提',
'最为成功地推动艺术运动与手工艺理想新风格销售的企业家。本卡只记来源所述。',[
 F('name_original','Arthur Lasenby Liberty',[('S0122','亚瑟·莱森比·利伯提（Arthur Lasenby Liberty, 1843—1917年）')]),
 F('birth_death','1843—1917年',[('S0122','亚瑟·莱森比·利伯提（Arthur Lasenby Liberty, 1843—1917年）')]),
 F('professional_roles','企业家',[('S0122','最为成功地推动了“艺术运动”和“手工艺理想”新风格销售的企业家')]),
 F('major_works','1875年第一家店；1884年服装部门与利伯提家具和装饰工作室',[('S0122','在他1875年开业的第一家店里'),('S0123','1884年，利伯提成立了一个由古德温（E.W.Godwin）指导的服装部门')]),
 F('research_boundary','本卡只记其销售角色、开店与部门设立，不记全部经营',[('S0125','作为商人，利伯提主要是对促销他的产品感兴趣')],'inferred','来源只作角色说明'),
],'来源强调他作为商人不假装拥护手工艺理想。'))

U_.append(U('institution','firm','subject','institution-liberty-ch10','利伯提公司',
'1875年开业，先售亚洲进口商品，后自己生产服装、家具与家用装饰品。本卡只记来源所述。',[
 F('official_name','利伯提公司',[('S0124','利伯提公司参考艺术与手工艺设计师们的想法')]),
 F('founded','1875年',[('S0122','在他1875年开业的第一家店里')]),
 F('founders','亚瑟·莱森比·利伯提',[('S0122','利伯提专注于销售亚洲进口商品')]),
 F('production_lines','亚洲进口商品；服装；家具；家用装饰品；壁纸；银器和白镴器',[('S0122','尤其是印度丝绸、亚洲地毯以及日本的青花瓷器'),('S0122','但他很快从进口转向了自己生产服装、家具和其他家用装饰品。'),('S0127','利伯提在他大规模生产活动中又增加了银器和白镴器。')]),
 F('research_boundary','本卡只记产品线与经营转向，不记各系列全部目录',[('S0125','他没有将直接为他工作的设计师的名字公之于众。')],'inferred','来源只作保密说明'),
],'来源称其家具是批量化生产而非工艺传统承诺。'))

U_.append(U('institution','studio','context','institution-silver-studio-ch10','西沃工作室',
'亚瑟·西沃1880年创办，利伯提公司主要纺织品供应商。本卡只记来源所述。',[
 F('official_name','西沃工作室（Silver Studio）',[('S0126','利伯提公司的主要纺织品供应商是由亚瑟·西沃（Arthur Silver, 1853—1896年）于1880年创办的西沃工作室')]),
 F('founded','1880年',[('S0126','由亚瑟·西沃（Arthur Silver, 1853—1896年）于1880年创办的')]),
 F('founders','亚瑟·西沃',[('S0126','由亚瑟·西沃（Arthur Silver, 1853—1896年）于1880年创办')]),
 F('production_lines','纺织品图案；重复性孔雀羽毛图案的乡村风格棉布',[('S0126','该工作室最著名的设计是一款有着重复性孔雀羽毛图案的乡村风格棉布')]),
 F('research_boundary','本卡只记创办、供应关系与著名图案，不记全部设计',[('S0126','这种图案或许来源于惠斯勒在弗里德里克·利兰餐厅墙壁上所画的那只声名狼藉的孔雀。')],'inferred','来源用“或许”限定'),
],'来源用“或许”限定孔雀羽毛图案与惠斯勒孔雀的关系。'))

U_.append(U('idea','polemic','context','idea-liberty-celtic-marketing-ch10','凯尔特风格的营销化',
'利伯提Cymric与Tudric系列借凯尔特复兴风格的文化真实性作营销。本条只记来源所述。',[
 F('idea_statement','这些产品具有同时期凯尔特复兴风格的文化真实性但又与该风格没有关系',[('S0128','这些产品具有同时期凯尔特复兴风格的文化真实性但又与该风格没有关系。')]),
 F('arguments','作品上的凯尔特图画被作为营销手段',[('S0128','作品上的凯尔特图画被作为营销手段。')]),
 F('applications','最初的金银Cymric系列产品是手工制造的，而Tudric白镴器物所瞄准的是一个更便宜的市场，是由机器生产的',[('S0128','最初的金银Cymric系列产品是手工制造的，而Tudric白镴器物所瞄准的是一个更便宜的市场，是由机器生产的（图10.10）。')]),
 F('research_boundary','本条只记来源所述营销与生产差异，不记各系列全部产品',[('S0128','这些物品在黎波提的宣传中被誉为“一批原始的、初步的新作品”')],'inferred','来源只作宣传引文'),
],'来源把凯尔特图画明确称为营销手段。'))

U_.append(U('person','designer','context','person-knox-ch10','阿奇博·克诺斯',
'来自马恩岛的设计师，推动利伯提凯尔特系列产品。本卡只记来源所述。',[
 F('name_original','Archibald Knox',[('S0128','阿奇博·克诺斯(Archibald Knox, 1864—1933年)')]),
 F('birth_death','1864—1933年',[('S0128','阿奇博·克诺斯(Archibald Knox, 1864—1933年)')]),
 F('professional_roles','设计师',[('S0128','推动凯尔特系列产品的背后动力是来自马恩岛')]),
 F('major_works','Tudric托盘与茶具',[('S0131','图 10.10：阿奇博·克诺斯，Tudric 托盘与茶具（白镴），1903—1904 年')]),
 F('training','在马恩岛获得关于凯尔特装饰的专业知识，后来到伦敦为利伯提工作',[('S0128','在来到伦敦为利伯提工作之前，他在那里获得了关于凯尔特装饰的专业知识。')]),
 F('research_boundary','本卡只记其与凯尔特系列的关系，不记全部作品',[('S0128','那里受爱尔兰影响很大')],'inferred','来源只作背景'),
],'来源把马恩岛的爱尔兰影响视为其专业知识来源。'))

U_.append(U('work','metalware','context','work-tudric-tray-tea-set-ch10','Tudric托盘与茶具',
'克诺斯设计、1903—1904年的白镴器，面向更便宜市场。本卡只记来源所述。',[
 F('object_type','托盘与茶具',[('S0131','Tudric 托盘与茶具（白镴），1903—1904 年')]),
 F('title_original','Tudric',[('S0128','“Tudric”系列产品')]),
 F('designers','阿奇博·克诺斯',[('S0131','阿奇博·克诺斯，Tudric 托盘与茶具')]),
 F('manufacturers','利伯提公司',[('S0127','利伯提在他大规模生产活动中又增加了银器和白镴器。')]),
 F('materials','白镴',[('S0131','Tudric 托盘与茶具（白镴）')]),
 F('design_date','1903—1904 年',[('S0131','1903—1904 年')]),
 F('instance_boundary','本卡指该系列器物的设计，不推及Cymric金银系列',[('S0128','Tudric白镴器物所瞄准的是一个更便宜的市场')],'inferred','来源把两系列分开'),
 F('research_boundary','本卡只记年份、材料与市场定位，不记每件器物',[('S0128','是由机器生产的')],'inferred','来源只作生产方式'),
],'来源以它说明白镴系列面向更便宜市场且由机器生产。'))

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
                err.append((u['id'],f['key'],'引文',c['block'],c['quote'][:50]))
print('单元',len(U_),'问题',len(err))
for e in err: print(e)
if not err:
    p=f'sources/{DOC}/extract/batch-04.json'
    json.dump({'doc_id':DOC,'batch':'batch-04','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

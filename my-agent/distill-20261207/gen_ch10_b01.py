import json, sys, re, os
sys.path.insert(0,'tools')
from pipeline import norm_text

DOC='2026-design-history-ch10-arts-and-crafts'
B={json.loads(l)['id']:json.loads(l)['text'] for l in open(f'sources/{DOC}/blocks.jsonl',encoding='utf-8') if l.strip()}

def F(key,value,quotes,state='stated',basis=None,scope=None,conflict=None,trigger=None):
    d={'key':key,'value':value,'state':state}
    if basis: d['basis']=basis
    if scope: d['scope']=scope
    if conflict: d['conflict']=conflict
    if trigger: d['trigger']=trigger
    d['evidence']=[{'block':b,'quote':q} for b,q in quotes]
    return d

def U(t,st,role,id,title,desc,fields,sig='',q=''):
    return {'admission':{'a1':True,'a2':True,'a3':True,'a4':True},'type':t,'sub_type':st,'role':role,
            'id':id,'title':title,'description':desc,'fields':fields,'relations':[],
            'significance':sig,'questions':q}

U_=[]

# 1 卡莱尔
U_.append(U('person','scholar','context','person-carlyle-ch10','托马斯·卡莱尔',
'英国历史学者、散文家，其对工业化的批评强烈影响了拉斯金。本卡只记来源所述。',[
 F('name_original','Tomas Carlyle',[('S0005','托马斯·卡莱尔（Tomas Carlyle）')]),
 F('birth_death','1795—1881年',[('S0005','卡莱尔（1795—1881年）')]),
 F('professional_roles','英国历史学者、散文家',[('S0005','英国历史学者、散文家托马斯·卡莱尔')]),
 F('major_works','《时代的标志》',[('S0005','在他的《时代的标志》（Signs of the Times）一文中哀叹现 代生活中道德和精神内容的缺失')]),
 F('research_boundary','本卡只记其工业化批评与对拉斯金的影响，不记其全部著作',[('S0005','关于工业化的批评强烈影响了后来成为艺术与手工艺运动设计师的约翰·拉斯金')],'inferred','来源只作影响陈述'),
],'来源把他放在设计改革前几年的思想背景中。'))

# 2 机械时代
U_.append(U('term','concept','context','term-mechanical-age-ch10','机械时代',
'卡莱尔用以命名当下时代、区分于更早时代的词。本条只记来源所述。',[
 F('term_original','Mechanical Age',[('S0005','“机械时代”（Mechanical Age）')]),
 F('term_zh','机械时代',[('S0005','将当下这一刻命名为“机械时代”（Mechanical Age）')]),
 F('definition','卡莱尔对当下时代的命名，以区分于之前那个他认为更加富有英雄主义、虔诚、崇高及道德的时代',[('S0005','将当下这一刻命名为“机械时代”（Mechanical Age），以区分于之前的那个他认为更加富有英雄主义、虔诚、崇高及道德的时代。')]),
 F('scope_note','卡莱尔赋予“机械”一词的含义远比机器的控制要多得多',[('S0005','卡莱尔赋予“机械”一词的含义远比机器的控制要多得多。')]),
 F('term_type','concept',[('S0005','将当下这一刻命名为“机械时代”（Mechanical Age）')],'inferred','依来源所述用法'),
 F('research_boundary','本条只记该词在来源中的命名与含义，不推及后世用法',[('S0005','他关心工业化是如何最大程度地改变生活方式。')],'inferred','来源只作含义说明'),
],'来源强调该词指向生活方式改变而不只是机器控制。'))

# 3 卡莱尔工业化批评
U_.append(U('idea','polemic','context','idea-carlyle-industrial-criticism-ch10','卡莱尔的工业化批评',
'卡莱尔对现代生活道德与精神内容缺失的批评。本条只记来源所述。',[
 F('idea_statement','哀叹现 代生活中道德和精神内容的缺失，将当下这一刻命名为“机械时代”',[('S0005','在他的《时代的标志》（Signs of the Times）一文中哀叹现 代生活中道德和精神内容的缺失')]),
 F('proponents','卡莱尔',[('S0005','卡莱尔（1795—1881年）')]),
 F('arguments','“借助于我们在机械中的技术”，他认为，“这已经发生了，在对外部事物的管理中，我们优于其他任何时代；而同时，在纯粹道德本性的任何层面，在精神和个性的真正尊严中，我们或许又劣于大多数文明时代。”',[('S0005','“借助于我们在机械中的技术”，他认为，“这已经发生了，在对外部事物的管理中，我们优于其他任何时代；而同时，在纯粹道德本性的任何层面，在精神和个性的真正尊严中，我们或许又劣于大多数文明时代。”')]),
 F('context','1829年，在第一次议会改革（Parliamentary Acts）于英国开始设计改革的前几年',[('S0005','1829年，在第一次议会改革（Parliamentary Acts）于英国开始设计改革的前几年')]),
 F('research_boundary','本条只记该批评的要点与时代语境，不记卡莱尔全部社会思想',[('S0005','他的同胞们全神贯注于发展精确科学，以解释和管理社会生活，却将所有的灵感从他们的生存中挤压出去。')],'inferred','来源只作背景'),
],'来源把它作为拉斯金后来批评工业化的思想来源。'))

# 4 拉斯金
U_.append(U('person','critic','subject','person-ruskin-ch10','约翰·拉斯金',
'艺术批评家，后转向建筑与设计并进入政治经济学，其准则指导了艺术与手工艺实践。本卡只记来源所述。',[
 F('name_original','John Ruskin',[('S0006','约翰·拉斯金（John Ruskin, 1819—1900年）')]),
 F('birth_death','1819—1900年',[('S0006','约翰·拉斯金（John Ruskin, 1819—1900年）')]),
 F('professional_roles','艺术批评家',[('S0006','拉斯金开始是一位艺术批评家，在转向建筑和设计之前')]),
 F('major_works','《建筑的七盏灯》；《威尼斯之石》；《给未来者言》',[('S0006','在他的《建筑的七盏灯》（The Seven Lamps of Architecture, 1849年）一书中'),('S0006','1853年，他出版了《威尼斯之石》（The Stones of Venice）'),('S0014','两年后，这些文章以《给未来者言》（Unto This Last）为名出版')]),
 F('research_boundary','本卡只记其身份、主要著述与艺术教育角色，不记全部著作',[('S0015','拉斯金是一个复杂的人')],'inferred','来源只作总体评价'),
],'来源称其批评科尔机械的教育体系最成功。'))

# 5 建筑的七盏灯
U_.append(U('publication','book','context','publication-seven-lamps-ch10','《建筑的七盏灯》',
'拉斯金1849年著作，提出后来指导艺术与手工艺实践的准则。本卡只记来源所述。',[
 F('title_original','《建筑的七盏灯》（The Seven Lamps of Architecture）',[('S0006','《建筑的七盏灯》（The Seven Lamps of Architecture, 1849年）')]),
 F('publication_type','书',[('S0006','在他的《建筑的七盏灯》')],'inferred','依来源所述出版形式'),
 F('year_range','1849年',[('S0006','《建筑的七盏灯》（The Seven Lamps of Architecture, 1849年）')]),
 F('authors_editors','拉斯金',[('S0006','拉斯金提出了许多后来成为指导艺术与手工艺实践的标志性准则')]),
 F('contents','手工艺的道德、材料的诚实，以及置身其中的设计的简洁性',[('S0006','手工艺的道德、材料的诚实，以及置身其中的设计的简洁性。')]),
 F('research_boundary','本卡只记出版年与来源列出的准则，不记七盏灯全部内容',[('S0006','许多后来成为指导艺术与手工艺实践的标志性准则')],'inferred','来源只列三项'),
],'来源把三项准则视为艺术与手工艺实践的指导。'))

# 6 威尼斯之石
U_.append(U('publication','book','context','publication-stones-of-venice-ch10','《威尼斯之石》',
'拉斯金1853年著作，延续普金关于哥特艺术的论断但支持较适度的威尼斯哥特式。本卡只记来源所述。',[
 F('title_original','《威尼斯之石》（The Stones of Venice）',[('S0006','《威尼斯之石》（The Stones of Venice）')]),
 F('publication_type','书',[('S0006','1853年，他出版了《威尼斯之石》')],'inferred','依来源所述出版形式'),
 F('year_range','1853年',[('S0006','1853年，他出版了《威尼斯之石》（The Stones of Venice）')]),
 F('authors_editors','拉斯金',[('S0006','他出版了《威尼斯之石》')]),
 F('editorial_stance','延续了普金几年前关于哥特艺术的论断，但是拉斯金支持较为适度的威尼斯哥特式，而不是启迪了普金大多数设计的大教堂的新哥特式',[('S0006','此书延续了普金（A. W. N. Pugin）几年前关于哥特艺术的论断。但是拉斯金支持较为适度的威尼斯哥特式，而不是启迪了普金大多数设计的大教堂的新哥特式。')]),
 F('research_boundary','本卡只记出版年与立场，不记全书章节',[('S0006','拉斯金并不是普金那样的虔诚信徒')],'inferred','来源只作立场说明'),
],'来源强调拉斯金对宣扬宗教风格并无兴趣。'))

# 7 哥特的天性
U_.append(U('idea','theory','context','idea-ruskin-gothic-labour-ch10','拉斯金的哥特劳动观',
'拉斯金越过风格而指向威尼斯建造者的劳动实践，赞扬手与眼的关系。本条只记来源所述。',[
 F('idea_statement','他越过风格而指向威尼斯建造者的劳动实践，赞扬手与眼之间错综复杂的关系',[('S0006','他越过风格而指向威尼斯建造者的劳动实践，赞扬手与眼之间错综复杂的关系')]),
 F('key_terms','“哥特的天性”（The Nature of Gothic）',[('S0006','在他的著名章节“哥特的天性”（The Nature of Gothic）中')]),
 F('proponents','拉斯金',[('S0006','拉斯金并不是普金那样的虔诚信徒')]),
 F('research_boundary','本条只记该章节的取向，不记其全部文本',[('S0006','他对宣扬一种宗教风格并无兴趣。')],'inferred','来源只作立场说明'),
],'来源以此说明拉斯金与普金的分歧。'))

# 8 批评过于完美
U_.append(U('idea','polemic','context','idea-ruskin-perfection-criticism-ch10','拉斯金对完美外观的批评',
'拉斯金批评过于完美的建筑和室内，认为粗糙结果可能更好。本条只记来源所述。',[
 F('idea_statement','拉斯金批评那些看起来过于完美的建筑和室内，他认为这样的完美抑制了人类精神中的不确定性，这种不确定性如果呈现为一种较粗糙的结果可能更好',[('S0007','拉斯金批评那些看起来过于完美的建筑和室内，他认为这样的完美抑制了人类精神中的不确定性，这种不确定性如果呈现为一种较粗糙的结果可能更好。')]),
 F('proponents','拉斯金',[('S0007','在认同克莱尔对于机械批评的基础上')]),
 F('arguments','“机器取代技工是一种真正的堕落”，他写道，“它远远超过了同时代的其他任何罪恶，正将这个国家各地的大众带入到徒劳、没有条理、破坏性的斗争中，而对于斗争所争取的自由，他们对自己都无法解释其本质。”',[('S0007','“机器取代技工是一种真正的堕落”，他写道，“它远远超过了同时代的其他任何罪恶，正将这个国家各地的大众带入到徒劳、没有条理、破坏性的斗争中，而对于斗争所争取的自由，他们对自己都无法解释其本质。”')]),
 F('research_boundary','本条只记该批评及其引文，不记其全部美学主张',[('S0007','他同样关注自身工作过程中快乐的衰减以及对于财富的质疑')],'inferred','来源只作背景'),
],'来源把对完美外观的批评与对机器取代技工的批评并列。'))

# 9 劳动分工批评
U_.append(U('idea','polemic','context','idea-ruskin-division-of-labour-ch10','拉斯金对劳动分工的批评',
'拉斯金在“哥特艺术的本质”中认为劳动分工侵害人类自尊。本条只记来源所述。',[
 F('idea_statement','与密尔（Mill）相反，拉斯金在“哥特艺术的本质”（The Nature of Gothic）中认为，劳动分工侵害了人类的自尊',[('S0008','与密尔（Mill）相反，拉斯金在“哥特艺术的本质”（The Nature of Gothic）中认为，劳动分工侵害了人类的自尊。')]),
 F('proponents','拉斯金',[('S0008','拉斯金间接地批评了亚当·史密斯（Adam Smith）')]),
 F('arguments','“人被划分为细小的部分——被打碎为生活的片段和碎屑；以至于一个人身上所剩余的所有才智碎片已经不足以制作一个扣针或一个钉子，而只能在制作一个扣针针尖或者一个钉子头中耗尽自身。”',[('S0008','“人被划分为细小的部分——被打碎为生活的片段和碎屑；以至于一个人身上所剩余的所有才智碎片已经不足以制作一个扣针或一个钉子，而只能在制作一个扣针针尖或者一个钉子头中耗尽自身。”')]),
 F('context','亚当在《国富论》（The Wealth of Nations, 1776年）中以一家扣针厂中的劳动分工为例揭示了工厂系统的优点',[('S0008','亚当在《国富论》（The Wealth of Nations, 1776年）中以一家扣针厂中的劳动分工为例揭示了工厂系统的优点。')]),
 F('research_boundary','本条只记对劳动分工的批评，不记斯密理论全文',[('S0008','就像克莱尔一样，拉斯金认识到了英国在生产各种物品中所具有的力量')],'inferred','来源只作对照'),
],'来源以斯密扣针厂为例说明拉斯金批评的对象。'))

# 10 三条规则
U_.append(U('idea','principle','context','idea-ruskin-three-rules-ch10','拉斯金的造物规则',
'来源所记“哥特艺术的本质”中三条规则，正文只逐字给出第一条。本条只记来源所述。',[
 F('idea_statement','“哥特艺术的本质”中最为人再三引用的段落是拉斯金对创造富有价值的产品和提高劳动力所描述的三条规则',[('S0009','“哥特艺术的本质”中最为人再三引用的段落是拉斯金对创造富有价值的产品和提高劳动力所描述的三条规则：')]),
 F('key_terms','永远不要鼓励制作没有任何必要性的任何物品，这类物品没有什么创造性值得分享',[('S0010','1. 永远不要鼓励制作没有任何必要性的任何物品，这类物品没有什么创造性值得分享。')]),
 F('research_boundary','本条只记来源逐字给出的第一条规则，另两条来源未列，不补造',[('S0010','1. 永远不要鼓励制作没有任何必要性的任何物品')],'inferred','来源只列一条'),
],'来源把三条规则作为该章节最常被引用的段落。'))

# 11 拉斐尔前派兄弟会
U_.append(U('institution','association','context','institution-pre-raphaelite-ch10','拉斐尔前派兄弟会',
'拉斯金1851至1854年间支持的画家群体，反对皇家学院生硬绘画。本卡只记来源所述。',[
 F('official_name','拉斐尔前派兄弟会（Pre-Raphaelite Brotherhood）',[('S0011','自称为“拉斐尔前派兄弟会”（Pre-Raphaelite Brotherhood）的画家')]),
 F('founded','来源未给成立年份，只记受拉斯金支持期间',[],'not_found',scope='来源本段未记成立年'),
 F('key_persons','但丁·迦百利·罗塞蒂；福特·马多克斯·布朗；爱德华·伯恩·琼斯',[('S0011','但丁·迦百利·罗塞蒂（Dante Gabriel Rosetti, 1828—1882年）、福特·马多克斯·布朗（Ford Maddox Brown, 1821—1893年）'),('S0011','爱德华·伯恩·琼斯（Edward Burne-Jones, 1833—1898年）')]),
 F('research_boundary','本卡只记拉斯金与该群体的关系及其成员，不记全部作品',[('S0011','因为他们受到了15世纪和16世纪意大利艺术的启发。')],'inferred','来源只作取向说明'),
],'来源称他们反对皇家学院的生硬绘画。'))

# 12 罗塞蒂
U_.append(U('person','designer','context','person-rossetti-ch10','但丁·迦百利·罗塞蒂',
'拉斐尔前派画家，后来与莫里斯和伯恩·琼斯联系。本卡只记来源所述。',[
 F('name_original','Dante Gabriel Rosetti',[('S0011','但丁·迦百利·罗塞蒂（Dante Gabriel Rosetti, 1828—1882年）')]),
 F('birth_death','1828—1882年',[('S0011','但丁·迦百利·罗塞蒂（Dante Gabriel Rosetti, 1828—1882年）')]),
 F('professional_roles','拉斐尔前派画家',[('S0011','自称为“拉斐尔前派兄弟会”（Pre-Raphaelite Brotherhood）的画家')],'inferred','依来源所述群体身份'),
 F('major_works','后来与设计师威廉·莫里斯和朋友伯恩·琼斯进行联系',[('S0011','后来积极地与设计师威廉·莫里斯和他的朋友爱德华·伯恩·琼斯（Edward Burne-Jones, 1833—1898年）进行联系。')]),
 F('research_boundary','本卡只记其与莫里斯圈的联系，不记其全部绘画',[('S0024','罗塞蒂和他的朋友们已经讨论过成立一家公司生产装饰品')],'inferred','来源另段述公司构想'),
],'来源以他作为拉斐尔前派与莫里斯之间的连接点。'))

# 13 福特·马多克斯·布朗
U_.append(U('person','designer','context','person-maddox-brown-ch10','福特·马多克斯·布朗',
'拉斐尔前派画家，后来在伦敦工人学院授课。本卡只记来源所述。',[
 F('name_original','Ford Maddox Brown',[('S0011','福特·马多克斯·布朗（Ford Maddox Brown, 1821—1893年）')]),
 F('birth_death','1821—1893年',[('S0011','福特·马多克斯·布朗（Ford Maddox Brown, 1821—1893年）')]),
 F('professional_roles','拉斐尔前派画家',[('S0011','但丁·迦百利·罗塞蒂（Dante Gabriel Rosetti, 1828—1882年）、福特·马多克斯·布朗（Ford Maddox Brown, 1821—1893年）后来积极地与设计师威廉·莫里斯')],'inferred','依来源所述群体身份'),
 F('major_works','在伦敦工人学院授课',[('S0012','拉斯金说服了罗塞蒂和马多克斯·布朗到学院里授课')]),
 F('research_boundary','本卡只记来源所述的授课与群体身份，不记其全部作品',[('S0049','拉斐尔前派艺术家福特·马多克斯·布朗（1821—1893年）或许已经设计过的一个圆形藤编椅')],'inferred','来源另段述家具设计'),
],'来源以他说明拉斯金在工人学院的教学网络。'))

# 14 伯恩·琼斯
U_.append(U('person','designer','context','person-burne-jones-ch10','爱德华·伯恩·琼斯',
'很有天赋的画家，与莫里斯合作项目中采用拉斐尔前派中世纪主题。本卡只记来源所述。',[
 F('name_original','Edward Burne-Jones',[('S0011','爱德华·伯恩·琼斯（Edward Burne-Jones, 1833—1898年）')]),
 F('birth_death','1833—1898年',[('S0011','爱德华·伯恩·琼斯（Edward Burne-Jones, 1833—1898年）')]),
 F('professional_roles','非常有天赋的画家',[('S0011','琼斯是一个非常有天赋的画家')]),
 F('major_works','在自己的绘画以及与莫里斯合作的很多项目中采用“拉斐尔前派”的中世纪主题',[('S0011','他在自己的绘画以及与莫里斯合作的很多项目中都采用“拉斐尔前派”的中世纪主题。')]),
 F('research_boundary','本卡只记其绘画取向与莫里斯合作，不记全部作品',[('S0029','爱德华的妻子乔治亚娜·伯恩-琼斯')],'inferred','来源另段记亲属'),
],'来源把他列为拉斐尔前派与莫里斯合作的关键人物。'))

# 15 伦敦工人学院
U_.append(U('institution','school','context','institution-working-mens-college-ch10','伦敦工人学院',
'1854年由基督教社会主义者莫里斯创立、拉斯金教授制图与设计的学院。本卡只记来源所述。',[
 F('official_name','伦敦工人学院（Working Men\'s College）',[('S0012','“伦敦工人学院”（Working Men\'s College）')]),
 F('founded','1854年',[('S0012','1854年，拉斯金在伦敦东区的“伦敦工人学院”（Working Men\'s College）里开始实施他想要做一名教师的人生理想。这个学院在那一年刚刚由“基督教社会主义运动”（Christian Socialist movement）中的杰出人物弗里德里克·丹尼森·莫里斯（F. D. Maurice, 1805—1872年）创立。')]),
 F('locations','伦敦东区',[('S0012','1854年，拉斯金在伦敦东区的“伦敦工人学院”')]),
 F('founders','弗里德里克·丹尼森·莫里斯',[('S0012','由“基督教社会主义运动”（Christian Socialist movement）中的杰出人物弗里德里克·丹尼森·莫里斯（F. D. Maurice, 1805—1872年）创立')]),
 F('key_persons','拉斯金；罗塞蒂；马多克斯·布朗；爱德华·伯恩·琼斯；马克穆多',[('S0012','拉斯金在这里教授制图与设计'),('S0012','拉斯金说服了罗塞蒂和马多克斯·布朗到学院里授课，爱德华·伯恩·琼斯也加入了他们。'),('S0012','学院的另一位行政人员阿瑟·赫吉特·马克穆多')]),
 F('research_boundary','本卡只记创立年、地点、课程与教师，不记全部校史',[('S0012','这需要通过包括制图、历史、科学和艺术方面的一系列课程来实现。')],'inferred','来源只作课程概述'),
],'来源把它与科尔监督的设计院校作为两种教学思路对照。'))

# 16 F. D. 莫里斯
U_.append(U('person','educator','context','person-fd-maurice-ch10','弗里德里克·丹尼森·莫里斯',
'基督教社会主义运动杰出人物，1854年创立伦敦工人学院。本卡只记来源所述。',[
 F('name_original','F. D. Maurice',[('S0012','弗里德里克·丹尼森·莫里斯（F. D. Maurice, 1805—1872年）')]),
 F('birth_death','1805—1872年',[('S0012','弗里德里克·丹尼森·莫里斯（F. D. Maurice, 1805—1872年）')]),
 F('professional_roles','基督教社会主义运动中的杰出人物',[('S0012','“基督教社会主义运动”（Christian Socialist movement）中的杰出人物')]),
 F('major_works','创立伦敦工人学院',[('S0012','由“基督教社会主义运动”（Christian Socialist movement）中的杰出人物弗里德里克·丹尼森·莫里斯（F. D. Maurice, 1805—1872年）创立')]),
 F('research_boundary','本卡只记其创立工人学院一事，不记其全部神学与社会主张',[('S0012','这个学院在那一年刚刚由')],'inferred','来源只作创立陈述'),
],'来源把他放在基督教社会主义运动的语境中。'))

# 17 拉斯金的教育观
U_.append(U('idea','principle','context','idea-ruskin-education-broad-culture-ch10','拉斯金的宽广文化教育观',
'拉斯金认为设计技术只是培养好设计师的宽广文化结构中的一部分。本条只记来源所述。',[
 F('idea_statement','他认为设计技术只是能够培养出一名好设计师的远为宽广的文化结构中的一部分',[('S0013','他认为设计技术只是能够培养出一名好设计师的远为宽广的文化结构中的一部分。')]),
 F('proponents','拉斯金',[('S0013','在他的宣言中，拉斯金与科尔的最大不同之处在于')]),
 F('context','相对于受亨利·科尔监督、遍布英格兰、多少有些呆板的设计院校，工人学院的教学是另一种思路',[('S0013','相对于受亨利·科尔监督、遍布英格兰、多少有些呆板的设计院校，工人学院的教学是另一种思路。')]),
 F('influence','在19世纪50年代，受拉斯金著作的影响，关于英国设计教育的讨论被激发',[('S0013','在19世纪50年代，受拉斯金著作的影响，关于英国设计教育的讨论被激发')]),
 F('research_boundary','本条只记该教育观及其与科尔的对照，不记工人学院全部课程',[('S0013','很多人开始阅读拉斯金的作品。')],'inferred','来源只作影响陈述'),
],'来源把这一差别视为拉斯金与科尔的最大不同。'))

# 18 《康希尔》杂志
U_.append(U('publication','journal','context','publication-cornhill-ch10','《康希尔》杂志',
'拉斯金1860年发表政治经济学文章的新杂志。本卡只记来源所述。',[
 F('title_original','《康希尔》（Cornhill）',[('S0014','发表于新的《康希尔》（Cornhill）杂志上的一系列政治经济学方面的文章')]),
 F('publication_type','杂志',[('S0014','新的《康希尔》（Cornhill）杂志')]),
 F('year_range','1860年',[('S0014','到1860年时，拉斯金被邀请向不同层次的听众宣讲他关于设计道德的观点。这一年，他将自己对于道德的关注压缩为发表于新的《康希尔》（Cornhill）杂志上的一系列政治经济学方面的文章。')]),
 F('contents','拉斯金关于政治经济学的一系列文章',[('S0014','一系列政治经济学方面的文章')]),
 F('research_boundary','本卡只记刊名与拉斯金文章，不记该刊全部目录',[('S0014','三期之后，杂志读者们被激怒了')],'inferred','来源只作读者反应'),
],'来源以该刊作为拉斯金政治经济学文章的发表场所。'))

# 19 《给未来者言》
U_.append(U('publication','book','context','publication-unto-this-last-ch10','《给未来者言》',
'拉斯金1862年将《康希尔》文章结集出版的著作，后来被甘地称作“我生命的转折点”。本卡只记来源所述。',[
 F('title_original','《给未来者言》（Unto This Last）',[('S0014','《给未来者言》（Unto This Last）')]),
 F('publication_type','书',[('S0014','这些文章以《给未来者言》（Unto This Last）为名出版')],'inferred','依来源所述出版形式'),
 F('year_range','1860年之后两年',[('S0014','到1860年时'),('S0014','两年后，这些文章以《给未来者言》（Unto This Last）为名出版')]),
 F('authors_editors','拉斯金',[('S0014','这些文章以《给未来者言》（Unto This Last）为名出版')]),
 F('contents','在发表于《康希尔》的文章中，拉斯金严厉斥责富人剥削那些为他们工作的人',[('S0014','在发表于《康希尔》的文章中，拉斯金严厉斥责富人剥削那些为他们工作的人。')]),
 F('research_boundary','本卡只记结集年与来源所述评价，不记全书章节',[('S0014','该书后来被印度政治领袖莫罕达斯·甘地（Mohandas Gandhi）称作“我生命的转折点”。')],'inferred','来源只作评价'),
],'来源把甘地的评价作为该书后世影响的证据。'))

# 20 标准工资主张
U_.append(U('idea','polemic','context','idea-ruskin-standard-wage-ch10','拉斯金的标准工资主张',
'拉斯金呼吁正义感而非剥削关系，提出为所有劳动者制定标准工资的激进建议。本条只记来源所述。',[
 F('idea_statement','他呼吁一种正义感而非雇佣者与被雇佣者之间的剥削关系，提出了一个要求为所有劳动者制定标准工资的激进建议',[('S0014','他呼吁一种正义感而非雇佣者与被雇佣者之间的剥削关系，提出了一个要求为所有劳动者制定标准工资的激进建议。')]),
 F('proponents','拉斯金',[('S0014','拉斯金严厉斥责富人剥削那些为他们工作的人')]),
 F('research_boundary','本条只记该主张在来源中的表述，不记其经济学论证',[('S0015','他在政治经济学领域的鲁莽表现也暴露出其在经济学训练上的缺失')],'inferred','来源只作批评'),
],'来源也指出其经济学训练缺失。'))

# 21 康希尔文章撤稿
U_.append(U('event','dispute','context','event-cornhill-withdrawal-ch10','《康希尔》文章撤稿',
'拉斯金的文章激怒读者后第四篇被撤稿。本条只记来源所述。',[
 F('event_type','杂志文章被撤稿',[('S0014','第四篇文章被撤稿')]),
 F('date_range','1860年发表第三期之后',[('S0014','到1860年时'),('S0014','三期之后，杂志读者们被激怒了，第四篇文章被撤稿')]),
 F('process','三期之后，杂志读者们被激怒了，第四篇文章被撤稿',[('S0014','三期之后，杂志读者们被激怒了，第四篇文章被撤稿')]),
 F('cause','拉斯金严厉斥责富人剥削那些为他们工作的人',[('S0014','拉斯金严厉斥责富人剥削那些为他们工作的人。')]),
 F('result','这些文章后来在拉斯金以书的形式出版后才为人所知',[('S0014','这些文章后来在拉斯金以书的形式出版后才为人所知。')]),
 F('research_boundary','本条只记撤稿事件，不记读者来信内容',[('S0014','杂志读者们被激怒了')],'inferred','来源只作反应陈述'),
],'来源以撤稿说明拉斯金政治经济学文章的接受阻力。'))

# 22 拉斯金对莫里斯与马克穆多的影响
U_.append(U('idea','theory','context','idea-ruskin-influence-on-designers-ch10','拉斯金对设计师政治参与的影响',
'来源所述拉斯金为莫里斯和马克穆多树立的榜样。本条只记来源所述。',[
 F('idea_statement','他还是为他人树立起榜样，如威廉·莫里斯和阿瑟·赫吉特·马克穆多，他们逐渐相信政治参与对于设计实践不可或缺',[('S0015','他还是为他人树立起榜样，如威廉·莫里斯和阿瑟·赫吉特·马克穆多（Arthur Heygate Mackmurdo），他们逐渐相信政治参与对于设计实践不可或缺。')]),
 F('proponents','拉斯金',[('S0015','他还是为他人树立起榜样')]),
 F('critiques','他最成功的地方就是对亨利·科尔机械的艺术与设计教育体系的批评，以及他对建筑 师和设计师道德价值的支持',[('S0015','他最成功的地方就是对亨利·科尔机械的艺术与设计教育体系的批评，以及他对建筑 师和设计师道德价值的支持。')]),
 F('research_boundary','本条只记来源所述的影响与批评，不记两位设计师的全部政治活动',[('S0015','他在政治经济学领域的鲁莽表现也暴露出其在经济学训练上的缺失')],'inferred','来源只作批评'),
],'来源把政治参与视为拉斯金传给后来设计师的关键观念。'))

# 本地校验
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
    p=f'sources/{DOC}/extract/batch-01.json'
    os.makedirs(os.path.dirname(p),exist_ok=True)
    json.dump({'doc_id':DOC,'batch':'batch-01','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

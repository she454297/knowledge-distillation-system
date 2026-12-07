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

U_.append(U('institution','association','subject','institution-ecole-de-nancy-ch12','南锡学派（l\'École de Nancy）',
'1901年由葛莱等南锡设计师命名的团体，偏好把自然中更直接的形象吸收到家具、玻璃器和铁艺中。本卡只记来源所述。',[
 F('official_name','南锡学派（1\'École de Nancy）',[('S0089','到1901年时他已经把他们自己组织命名为“南锡学派”（1\'École de Nancy）')]),
 F('founded','1901年',[('S0089','到1901年时他已经把他们自己组织命名为“南锡学派”')]),
 F('locations','南锡',[('S0089','在偏远小镇南锡')]),
 F('production_lines','家具；玻璃器；铁工艺品',[('S0089','偏好于将自然中更为直 接的形象吸收到他们的家具、玻璃器和铁工艺品中。')]),
 F('key_persons','艾米勒·葛莱；路易斯·马若雷勒；维克多·普欧沃',[('S0089','艾米勒·葛莱（Emile Galle, 1846—1904 年）'),('S0093','路易斯·马若雷勒（Louis Majorelle, 1859—1926年）'),('S0093','维克多·普欧沃（Victor Prouvé, 1858—1943年）')]),
 F('research_boundary','本卡只记学派命名与设计取向，不记全部成员作品',[('S0089','自然也是新艺术风格设计的主要来源，但它不是巴黎最为明显的抽象线条。')],'inferred','来源另作风格对比'),
],'来源以南锡学派说明法国新艺术中直接自然形象的一支。'))

U_.append(U('person','designer','subject','person-emile-galle-ch12','艾米勒·葛莱',
'南锡设计师引领者，学过植物学与陶瓷玻璃工艺，以夹层玻璃技法和镶嵌木家具著称。本卡只记来源所述。',[
 F('name_original','Emile Galle',[('S0089','艾米勒·葛莱（Emile Galle, 1846—1904 年）')]),
 F('birth_death','1846—1904年',[('S0089','艾米勒·葛莱（Emile Galle, 1846—1904 年）')]),
 F('professional_roles','玻璃设计师；家具设计师',[('S0089','最初，葛莱是作为一名玻璃设计师而为自己建立起了良好声誉'),('S0090','葛莱对家具设计变得感兴趣了')]),
 F('major_works','夹层玻璃花瓶与灯罩；1889年巴黎国际博览会家具；镶嵌木家具',[('S0089','其中最吸引人的是他的夹层玻璃（verre doublé）或分层玻璃技法'),('S0090','并在1889 年巴黎国际博览会上获得了成功的展示。'),('S0090','镶嵌工艺或者说是镶嵌木')]),
 F('research_boundary','本卡只记其玻璃与家具成就，不记全部作品',[('S0092','他不太关心抽象结构方面的创新，而关注于创造表现自然的技术')],'inferred','来源另作取向说明'),
],'来源称其为南锡设计师的引领者。'))

U_.append(U('procedure','forming','subject','procedure-galle-doubled-glass-ch12','葛莱夹层玻璃技法',
'来源所述葛莱把不同颜色玻璃片层叠后切割成层次化样式以获得多彩效果的技法。本条只记来源所述。',[
 F('action_name','夹层玻璃（verre doublé）或分层玻璃技法',[('S0089','其中最吸引人的是他的夹层玻璃（verre doublé）或分层玻璃技法。')]),
 F('purpose','获得丰富的多彩效果，把自然带入家庭',[('S0089','由此，葛莱获得了丰富的多彩效果（图12.11）。'),('S0089','他把这看作是将自然带入家庭的媒介。')]),
 F('inputs','不同颜色的玻璃片',[('S0089','这种技法是将不同颜色的玻璃片一层叠一层地堆积起来')]),
 F('steps','将不同颜色玻璃片层叠堆积；切割成层次化样式以形成设计',[('S0089','这种技法是将不同颜色的玻璃片一层叠一层地堆积起来，然后切割成层次化样式以形成他的设计')]),
 F('outputs','花瓶产品与玻璃灯罩',[('S0089','他将这项技术应用于花瓶产品以及玻璃灯罩')]),
 F('research_boundary','本条只记来源所述层叠切割步骤，不编造温度参数',[('S0089','他钻研出几种在玻璃上画出形象的新奇技术。')],'inferred','来源另记其他技术'),
],'来源以该技法说明葛莱表现自然的技术取向。'))

U_.append(U('idea','principle','context','idea-galle-nature-technique-ch12','葛莱的表现自然技术',
'来源引西沃曼所述，葛莱不谋求现代风格而关注创造表现自然的技术，并受象征主义诗兴趣引导。本条只记来源所述。',[
 F('idea_statement','葛莱并不像宾和吉玛德那样谋求一种现代风格，他不太关心抽象结构方面的创新，而关注于创造表现自然的技术',[('S0092','葛莱并不像宾和吉玛德那样谋求一种现代风格。'),('S0092','他不太关心抽象结构方面的创新，而关注于创造表现自然的技术')]),
 F('proponents','艾米勒·葛莱；黛博拉·西沃曼',[('S0092','历史学者黛博拉·西沃曼（Deborah Silverman）')]),
 F('applications','在看起来像花的灯或木头、陶瓷、玻璃二维表面上描绘植物、昆虫或动物',[('S0092','不管是在一盏看起来像花的灯上，还是在二维表面上描绘植物、昆虫，或动物，它可以是木头、陶瓷，或者是玻璃。')]),
 F('influence','对象征主义艺术和诗的兴趣引导他探索自然、触摸心灵的内心世界',[('S0092','这引导他去探索自然，去触摸心灵的内心世界。')]),
 F('research_boundary','本条只记来源所述取向，不写成完整艺术理论',[('S0092','葛莱并不像宾和吉玛德那样谋求一种现代风格。')],'inferred','来源只作对比'),
],'来源以葛莱对比宾与吉玛德的现代风格追求。'))

U_.append(U('person','designer','context','person-louis-majorelle-ch12','路易斯·马若雷勒',
'南锡重要家具设计师，从家族家具陶瓷业务起步，坚持较传统形式并抵制葛莱把家具部件变成自然形式。本卡只记来源所述。',[
 F('name_original','Louis Majorelle',[('S0093','路易斯·马若雷勒（Louis Majorelle, 1859—1926年）')]),
 F('birth_death','1859—1926年',[('S0093','路易斯·马若雷勒（Louis Majorelle, 1859—1926年）')]),
 F('professional_roles','家具设计师',[('S0093','在南锡的其他家具设计师中，在葛莱影响下后来所出现的最重要的家具设计师是路易斯·马若雷勒')]),
 F('major_works','从家族家具与陶瓷生产业务起步，19世纪90年代尝试更现代的物品',[('S0093','他像葛莱一样，也是从他家庭的家具和陶瓷生产业务起步。'),('S0093','在19世纪90年代尝试更为现代的物品之前，马若雷勒已经用更早时代的风格做了很多年。')]),
 F('research_boundary','本卡只记其形式取向，不记全部家具作品',[('S0093','他对家具的理解比葛莱要深入，坚持一种更为传统的形式')],'inferred','来源只作比较'),
],'来源以其抵制葛莱把椅子腿变树枝的做法。'))

U_.append(U('person','designer','subject','person-eugene-grasset-ch12','尤金·格拉谢特',
'定居巴黎的瑞士建筑师艺术家，19世纪90年代新艺术平面艺术先驱，跨海报、书籍、字体与装饰艺术。本卡只记来源所述。',[
 F('name_original','Eugène Grasset',[('S0097','尤金·格拉谢特（Eugène Grasset）')]),
 F('birth_death','1841—1917年',[('S0097','格拉谢特（Grasset, 1841—1917年）')]),
 F('professional_roles','建筑师；艺术家；平面设计师',[('S0097','是一位瑞士建筑师和艺术家，定居于巴黎，是19世纪90年代新艺术风格平面艺术的重要先驱。')]),
 F('major_works','《埃蒙四子之史》插图；格拉谢特体；1885年首批海报',[('S0097','他开创性的书籍《埃蒙四子之史》（Histoire de Quatre Fils Aymon）的插图中很明显'),('S0100','他们将这种字体称作“格拉谢特”'),('S0098','格拉谢特的许多海报，其中的第一份创作于1885年')]),
 F('research_boundary','本卡只记其平面与装饰艺术成就，不记全部作品',[('S0097','还是一个多产的壁纸、挂毯、家具、陶瓷和珠宝设计师。')],'inferred','来源另记门类'),
],'来源称其为19世纪90年代新艺术平面艺术的重要先驱。'))

U_.append(U('publication','book','context','publication-quatre-fils-aymon-ch12','《埃蒙四子之史》',
'格拉谢特1883年出版的插图书，把文本、插图与装饰性书边整合为完整作品，为法国书籍设计建立新标准。本卡只记来源所述。',[
 F('title_original','《埃蒙四子之史》（Histoire de Quatre Fils Aymon）',[('S0097','《埃蒙四子之史》（Histoire de Quatre Fils Aymon）')]),
 F('publication_type','书籍',[('S0097','他开创性的书籍')]),
 F('authors_editors','尤金·格拉谢特',[('S0097','这两者在他的设计和他开创性的书籍')],'inferred','来源以格拉谢特设计叙述'),
 F('year_range','1883年',[('S0097','该书出版于1883年')]),
 F('illustrations','对日本艺术和中世纪艺术的广泛了解体现在插图中；将每章开篇看作一个单元',[('S0097','他对日本艺术和中世纪艺术有着广泛的了解，这两者在他的设计和他开创性的书籍'),('S0097','格拉谢特将每一章的开篇看作是一个单元。')]),
 F('editorial_stance','把书页设想为完整作品，整合文本、插图和装饰性书边',[('S0097','他还把书纸页设想为一个完整的作品，将文本、插图和装饰性书边在其中进行整合。')]),
 F('research_boundary','本卡只记出版年与设计方法，不记全部文本内容',[('S0097','为法国书籍设计建立起新的标准。')],'inferred','来源只作评价'),
],'来源称其具有莫里斯后期书籍的优点并树立法国书籍设计新标准。'))

U_.append(U('work','typeface','subject','work-grasset-typeface-ch12','格拉谢特体',
'培诺特公司铸造的以格拉谢特命名的装饰字体，可能是第一个以设计师命名的字体。本卡只记来源所述。',[
 F('object_type','字体',[('S0100','铸造了一种由艺术家设计的装饰字体以及装饰')]),
 F('title_original','格拉谢特',[('S0100','他们将这种字体称作“格拉谢特”')]),
 F('designers','尤金·格拉谢特',[('S0100','他们将这种字体称作“格拉谢特”，这或许是第一个以设计师命名的字体')]),
 F('design_rationale','由艺术家设计的装饰字体及装饰，或许第一个以设计师命名',[('S0100','铸造了一种由艺术家设计的装饰字体以及装饰。'),('S0100','这或许是第一个以设计师命名的字体，在法国出版界引起了相当大的轰动。')]),
 F('materials','来源未给材料',[],'not_found',scope='来源本段未记材料'),
 F('instance_boundary','本卡指该字体，不推及格拉谢特其他字体',[('S0100','他们将这种字体称作“格拉谢特”')],'inferred','来源以单一字体为对象'),
 F('research_boundary','本卡只记命名与影响，不记全部字模',[('S0100','朱尔斯·麦耶－格拉非把这种字体予以吸收后用在《现代之家》的出版物中')],'inferred','来源另记应用'),
],'来源称其在法国出版界引起相当轰动。'))

U_.append(U('publication','book','context','publication-plante-ornee-ch12','《植物及其装饰化应用》',
'格拉谢特1897年出版的著作，阐述以自然植物为装饰源泉的理论。本卡只记来源所述。',[
 F('title_original','《植物及其装饰化应用》（La Plante et ses Applications Ornamentales）',[('S0101','《植物及其装饰化应用》（La Plante et ses Applications Ornamentales）')]),
 F('publication_type','著作',[('S0101','并将他的理论发表于')]),
 F('authors_editors','尤金·格拉谢特',[('S0101','作为教师，就像吉玛德和葛莱一样，格拉谢特将自然的植物看作是装饰的一个源泉')]),
 F('year_range','1897年',[('S0101','并将他的理论发表于1897年面世的')]),
 F('editorial_stance','把自然的植物看作装饰的一个源泉',[('S0101','格拉谢特将自然的植物看作是装饰的一个源泉')]),
 F('research_boundary','本卡只记书名年份与主旨，不记全部图版',[('S0101','三年前，他已经为印刷行业出版了来自于他标本书中关于细节繁杂的题头、尾花和源自于自然装饰的三打套装书《字体装饰》（Ornaments Typographiques, 1894年）。')],'inferred','来源另记前作'),
],'来源以其说明格拉谢特将教学与装饰理论结合。'))

U_.append(U('person','designer','subject','person-mucha-ch12','阿方斯·穆夏',
'捷克裔巴黎平面艺术家，以莎拉·贝恩哈特海报成名，将鞭形线与装饰字体商业化。本卡只记来源所述。',[
 F('name_original','Alphonse Mucha',[('S0102','阿方斯·穆夏（Alphonse Mucha, 1860—1939 年）')]),
 F('birth_death','1860—1939年',[('S0102','阿方斯·穆夏（Alphonse Mucha, 1860—1939 年）')]),
 F('professional_roles','平面艺术家',[('S0102','最能展现新艺术风格的平面艺术家是阿方斯·穆夏')]),
 F('major_works','《茶花女》海报；Job与Meuse啤酒广告；《装饰组合》与《装饰文档》图案书',[('S0103','在《茶花女》（La Dame aux Camélias）的海报中'),('S0105','如啤酒制造商“Meuse 啤酒”和烟纸制造公司“Job”'),('S0110','出版于1900年的《装饰组合》（Combinaisons Ornamentales）以及1902年的《装饰文档》（Documents Décoratifs）。')]),
 F('research_boundary','本卡只记其海报与图案书，不记全部舞台美术作品',[('S0110','他还设计家具、地毯、彩绘玻璃窗，并为剧院做舞台美术和服装设计。')],'inferred','来源另记门类'),
],'来源称其为最能展现新艺术风格的平面艺术家。'))

U_.append(U('work','graphic','subject','work-dame-aux-camelias-poster-ch12','《茶花女》海报',
'穆夏为莎拉·贝恩哈特主演歌剧所作的1896年海报，以白衣女子、星空蓝背景与鞭形线边框为特色。本卡只记来源所述。',[
 F('object_type','海报',[('S0103','在《茶花女》（La Dame aux Camélias）的海报中')]),
 F('title_original','《茶花女》（La Dame aux Camélias）',[('S0103','《茶花女》（La Dame aux Camélias）')]),
 F('designers','阿方斯·穆夏',[('S0102','阿方斯·穆夏（Alphonse Mucha, 1860—1939 年）')]),
 F('design_rationale','贝恩哈特身着白色服装站在繁星点点的蓝色背景前；字体从无衬线罗马体变体到曲线形字体；借用鞭形线作文本与人物边框',[('S0103','扮演妓女角色的贝恩哈特身着白色服装站在繁星点点的蓝色背景前面'),('S0103','其字体从无衬线体标准罗马体的变体变化到展现法国新艺术风格的更风格化的曲线形字体。'),('S0103','穆夏借用了鞭形线，这或许来自于吉玛德，将它作为文本和贝恩哈特自己的边框。')]),
 F('materials','来源未给材料',[],'not_found',scope='来源本段未记材料'),
 F('instance_boundary','本卡指这张海报，不推及贝恩哈特其他歌剧海报',[('S0103','在《茶花女》（La Dame aux Camélias）的海报中')],'inferred','来源以单张海报为对象'),
 F('research_boundary','本卡只记构图与字体，不记印刷数量',[('S0102','1894 年，他迎来了他设计人生的第一个重大突破')],'inferred','来源另记生平'),
],'来源以其展示穆夏色调与鞭形线的典型手法。'))

U_.append(U('institution','firm','context','institution-champenois-ch12','费迪南·香槟平版印刷商',
'销售穆夏设计并与之合作的平版印刷商，把其插图改编为日历、菜单和明信片。本卡只记来源所述。',[
 F('official_name','费迪南·香槟（Ferdinand Champenois）',[('S0104','平版印刷商费迪南·香槟（Ferdinand Champenois）')]),
 F('production_lines','海报印刷；装饰嵌板插图；日历、菜单和明信片',[('S0104','除了印刷穆夏的海报外'),('S0104','他将这些图画再次运用于丝绸、天鹅绒或昂贵的纸上'),('S0104','香槟还将穆夏的设计改编为日历、菜单和明信片。')]),
 F('key_persons','阿方斯·穆夏',[('S0104','穆夏开始了与销售他的设计的平版印刷商费迪南·香槟（Ferdinand Champenois）的业务合作。')]),
 F('research_boundary','本卡只记其与穆夏的合作，不记全部印刷业务',[('S0104','他还建议出版了穆夏的一些可以用作无文字装饰嵌板的插图。')],'inferred','来源只作合作说明'),
],'来源以其说明穆夏设计的商业化扩散渠道。'))

U_.append(U('idea','polemic','context','idea-mucha-commercialization-ch12','穆夏风格的商业化',
'来源所述穆夏把鞭形线与装饰字体商业化汇集于图案书，使新艺术装饰普及却瓦解其原则性基础。本条只记来源所述。',[
 F('idea_statement','新艺术风格装饰的商业化使其对于即使是最普通的艺术家而言也是可能的，这逐步瓦解了它所发展出来的更为原则性的基础',[('S0110','新艺术风格装饰的商业化使其对于即使是最普通的艺术家而言也是可能的，这逐步瓦解了它所发展出来的更为原则性的基础。')]),
 F('proponents','阿方斯·穆夏',[('S0110','他将鞭形线和装饰字体以及从中衍生出来的装饰图案商业化地汇集于一些图案书籍中')]),
 F('applications','将鞭形线、装饰字体及衍生图案汇集于《装饰组合》与《装饰文档》',[('S0110','他将鞭形线和装饰字体以及从中衍生出来的装饰图案商业化地汇集于一些图案书籍中')]),
 F('influence','平面艺术家通过复制穆夏风格仿效其成功',[('S0110','对于平面艺术家而言通过复制穆夏的风格而仿效他的成功的做法相同。')]),
 F('research_boundary','本条只记来源所述商业化判断，不写成完整风格批判',[('S0110','这就和生产典型化的新艺术风格曲线家具的工作室')],'inferred','来源只作类比'),
],'来源以其说明新艺术从原则到商品化的转向。'))

U_.append(U('person','designer','context','person-georges-auriol-ch12','乔治·奥理奥勒',
'法国艺术家插图师，经格拉谢特接触字体排印，用毛笔绘字，为佩格诺设计奥理奥勒体并設計大量封面。本卡只记来源所述。',[
 F('name_original','Georges Auriol',[('S0110','乔治·奥理奥勒（Georges Auriol, 1863—1938年）')]),
 F('birth_death','1863—1938年',[('S0110','乔治·奥理奥勒（Georges Auriol, 1863—1938年）')]),
 F('professional_roles','艺术家；插图师；字体设计师',[('S0111','奥理奥勒是一位艺术家和插图师')]),
 F('major_works','奥理奥勒体；为以诺公司设计的200多个封面；《印章、标志和图案式组合字母第一书》',[('S0113','他1901年铸造并销售的奥理奥勒体（Auriol）'),('S0112','他为一家流行歌曲出版商以诺（Enoch）公司完成了超过200个封面设计。'),('S0112','从1901年的《印章、标志和图案式组合字母第一书》（Le Premier Livre des Cachets, Marques et Monogrammes）开始')]),
 F('research_boundary','本卡只记其字体与商业插图，不记全部作品',[('S0111','通过格拉谢特，奥理奥勒对字体和字体排印产生了兴趣。')],'inferred','来源只作背景'),
],'来源称其虽被批评为新艺术风格艺术家却不承认该标签。'))

U_.append(U('work','typeface','subject','work-auriol-typeface-ch12','奥理奥勒体（Auriol）',
'奥理奥勒1901年为佩格诺铸造厂设计的字体，以毛笔与墨水绘出，被称为世纪之交法国最具表现性的字体。本卡只记来源所述。',[
 F('object_type','字体',[('S0113','他1901年铸造并销售的奥理奥勒体（Auriol）')]),
 F('title_original','Auriol',[('S0113','奥理奥勒体（Auriol）')]),
 F('designers','乔治·奥理奥勒',[('S0113','乔治·佩格诺（Georges Peignot）要求奥理奥勒为他的铸造厂创造一种新式字体以及装饰')]),
 F('design_rationale','用毛笔和墨水画出字体与装饰，并与印刷工人紧密合作保证铸字符合要求',[('S0113','首先，奥理奥勒用毛笔和墨水画出字体和相关的装饰。'),('S0113','然后，他与印刷工人紧密合作，以保证铸出来的字体符合他的要求。')]),
 F('materials','来源未给材料',[],'not_found',scope='来源本段未记材料'),
 F('instance_boundary','本卡指该字体，不推及奥理奥勒其他字体',[('S0113','他1901年铸造并销售的奥理奥勒体（Auriol）')],'inferred','来源以单一字体为对象'),
 F('research_boundary','本卡只记绘制方法与评价，不记全部字模',[('S0113','这或许是因为它是在世纪之交的法国所铸造的最具表现性的字体。')],'inferred','来源只作评价'),
],'来源以其为世纪之交法国最具表现性的字体。'))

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

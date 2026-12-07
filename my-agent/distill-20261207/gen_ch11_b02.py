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

U_.append(U('idea','principle','context','idea-french-illustrated-press-ch11','法国画报的兴起',
'来源所述19世纪30年代起法国插图杂志的教育目标及其对大众世界想象的开掘。本条只记来源所述。',[
 F('idea_statement','一系列插图杂志在19世纪30年代初期的法国出现，所有这些出版物都有着宽泛的教育目标',[('S0031','在这里，一系列插图杂志在19世纪30年代初期的法国出现了。'),('S0031','所有这些出版物都有着宽泛的教育目标')]),
 F('applications','《如画杂志》《环球杂志》《家庭博物馆》以科学发现、旅行和其他开启大众对于世界想象的主题为特色',[('S0031','最重要的一份是法国最早的月刊《如画杂志》（Magasin Pittoresque），由艾多德·查顿（Édouard Charton, 1807—1890年）创办。'),('S0031','其他同时期出现的画报有《环球杂志》（Le Magazin Universel）和《家庭博物馆》（Musée des Familles）。'),('S0031','其特色文章主题是关于科学发现、旅行和其他开启大众对于世界想象的主题。')]),
 F('influence','最初插图来自伦敦杂志的英文版，第二年后编辑们开始与法国艺术家合作以改善法文版质量',[('S0031','最初，它的插图是来自伦敦杂志的英文版，但第二年后，编辑们为了改善法文版的质量，开始与法国艺术家合作。')]),
 F('research_boundary','本条只记画报总体趋向，不逐期统计发行量',[('S0032','在 1833 至 1893 年间，一种画报的后续形式出现了')],'inferred','来源另段记后续形式'),
],'来源把画报视为大众教育与世界想象的重要媒介。'))

U_.append(U('publication','journal','subject','publication-magasin-pittoresque-ch11','《如画杂志》',
'法国最早的月刊，由艾多德·查顿创办，后转向与法国艺术家合作。本卡只记来源所述。',[
 F('title_original','《如画杂志》（Magasin Pittoresque）',[('S0031','《如画杂志》（Magasin Pittoresque）')]),
 F('publication_type','月刊',[('S0031','法国最早的月刊')]),
 F('authors_editors','艾多德·查顿',[('S0031','由艾多德·查顿（Édouard Charton, 1807—1890年）创办')]),
 F('contents','科学发现、旅行和其他开启大众对于世界想象的主题',[('S0031','其特色文章主题是关于科学发现、旅行和其他开启大众对于世界想象的主题。')]),
 F('editions','最初插图来自伦敦杂志英文版，第二年后开始与法国艺术家合作',[('S0031','最初，它的插图是来自伦敦杂志的英文版，但第二年后，编辑们为了改善法文版的质量，开始与法国艺术家合作。')]),
 F('year_range','来源未给创刊年',[],'not_found',scope='来源本段只记19世纪30年代背景'),
 F('research_boundary','本卡只记刊名、类型、创办者与内容取向，不记全部期号',[('S0033','他因为给马格森·皮特里斯克（Magasin Pittoresque）所画的插图而首次得到公众关注')],'inferred','来源只作关联说明'),
],'来源称其为法国最重要的早期画报。'))

U_.append(U('person','entrepreneur','context','person-charton-ch11','艾多德·查顿',
'《如画杂志》创办人与《世界旅行》出版者，推动法国画报发展。本卡只记来源所述。',[
 F('name_original','Édouard Charton',[('S0031','艾多德·查顿（Édouard Charton, 1807—1890年）')]),
 F('birth_death','1807—1890年',[('S0031','艾多德·查顿（Édouard Charton, 1807—1890年）')]),
 F('professional_roles','画报创办人与出版者',[('S0031','由艾多德·查顿（Édouard Charton, 1807—1890年）创办'),('S0032','1860年，艾多德·查顿（Édouard Charton）开始出版《世界旅行》')]),
 F('major_works','《如画杂志》；《世界旅行》',[('S0031','最重要的一份是法国最早的月刊《如画杂志》（Magasin Pittoresque），由艾多德·查顿（Édouard Charton, 1807—1890年）创办。'),('S0032','1860年，艾多德·查顿（Édouard Charton）开始出版《世界旅行》（Tour du Monde）')]),
 F('research_boundary','本卡只记其画报出版活动，不记全部著作',[('S0032','一份由法国最知名艺术家刻版的新式旅行画报')],'inferred','来源只作刊物说明'),
],'来源把他列为法国画报兴起的关键人物。'))

U_.append(U('publication','journal','context','publication-illustration-journals-ch11','《插图》及其后继画报',
'1843年创刊的《插图》及19世纪后期一系列后继画报，构成法国画报的后续形式。本卡只记来源所述。',[
 F('title_original','《插图》（L\'Illustration）；《画报》；《世界画报》；《巴黎画报》；《插图年代》',[('S0032','《插图》（L\'Illustration）始于 1843 年，被众多刊物中的《画报》（Journal Illustré）、《世界画报》（Le Monde Illustré）、《巴黎画 报》（Paris Illustré）、《插图年代》（L\'Année Illustré）所追随。')]),
 F('publication_type','画报',[('S0032','一种画报的后续形式出现了')]),
 F('year_range','1833至1893年间出现后续形式；《插图》始于1843年',[('S0032','在 1833 至 1893 年间，一种画报的后续形式出现了'),('S0032','《插图》（L\'Illustration）始于 1843 年')]),
 F('research_boundary','本卡只记刊名序列与时间，不记各刊全部期号',[('S0032','被众多刊物中的')],'inferred','来源只作列举'),
],'来源以这组刊物说明法国画报在19世纪后半叶的延续。'))

U_.append(U('publication','journal','context','publication-tour-du-monde-ch11','《世界旅行》',
'1860年由查顿开始出版的新式旅行画报，由法国知名艺术家刻版。本卡只记来源所述。',[
 F('title_original','《世界旅行》（Tour du Monde）',[('S0032','《世界旅行》（Tour du Monde）')]),
 F('publication_type','旅行画报',[('S0032','一份由法国最知名艺术家刻版的新式旅行画报')]),
 F('authors_editors','艾多德·查顿',[('S0032','1860年，艾多德·查顿（Édouard Charton）开始出版')]),
 F('year_range','1860年开始出版',[('S0032','1860年，艾多德·查顿（Édouard Charton）开始出版')]),
 F('illustrations','由法国最知名艺术家刻版',[('S0032','一份由法国最知名艺术家刻版的新式旅行画报')]),
 F('research_boundary','本卡只记刊名、年份与刻版特色，不记全部旅行文章',[('S0032','一份由法国最知名艺术家刻版的新式旅行画报')],'inferred','来源只作形式说明'),
],'来源以它说明旅行画报与知名艺术家的结合。'))

U_.append(U('procedure','printing','context','procedure-french-illustration-reproduction-ch11','法国书籍插图的木版与石版再生产',
'来源所述期刊与普及版小说推动大量插图师就业，其画作主要经木版或石版再生产。本条只记来源所述。',[
 F('action_name','以木版或石版再生产插图',[('S0033','他们的画作主要是通过木版或石版进行再生产。')]),
 F('purpose','为期刊与普及版小说提供大量插图',[('S0033','这些期刊的出版以及需要无数木刻板的普及版小说，为大量插图师提供了工作机会')]),
 F('inputs','插图师的画作；木刻板；石版',[('S0033','他们的画作主要是通过木版或石版进行再生产。')]),
 F('steps','出版期刊与普及版小说；插图师绘制画作；通过木版或石版再生产',[('S0033','这些期刊的出版以及需要无数木刻板的普及版小说，为大量插图师提供了工作机会'),('S0033','他们的画作主要是通过木版或石版进行再生产。')]),
 F('outputs','大量插图师的工作机会与刊行插图',[('S0033','为大量插图师提供了工作机会')]),
 F('research_boundary','本条只记来源所述的再生产方式，不细化具体刀法',[('S0033','其中首部以复杂插图为特色的书籍是西班牙人拉泽里·德·托马斯')],'inferred','来源另记具体书籍'),
],'来源以此说明插图产业与印刷技术的关系。'))

U_.append(U('person','craftsman','context','person-gigoux-ch11','让·吉吉斯',
'为《吉尔·布拉斯》画600幅插图的法国插图师，因《如画杂志》插图获得公众关注。本卡只记来源所述。',[
 F('name_original','Jean Gigoux',[('S0033','让·吉吉斯（Jean Gigoux, 1806—1894年）')]),
 F('birth_death','1806—1894年',[('S0033','让·吉吉斯（Jean Gigoux, 1806—1894年）')]),
 F('professional_roles','插图师',[('S0033','他因为给马格森·皮特里斯克（Magasin Pittoresque）所画的插图而首次得到公众关注。')]),
 F('major_works','《吉尔·布拉斯》600幅插图',[('S0033','该书有让·吉吉斯（Jean Gigoux, 1806—1894年）所画的600幅插图')]),
 F('research_boundary','本卡只记其插图作品与声誉来源，不记全部画作',[('S0033','吉吉斯为《吉尔·布拉斯》刻的木版启发了塞万提斯')],'inferred','来源只作影响说明'),
],'来源称其《吉尔·布拉斯》木版启发了《堂·吉诃德》插图。'))

U_.append(U('publication','book','context','publication-don-quichote-illustrated-ch11','《堂·吉诃德》插图本',
'1836年出版的塞万提斯小说插图本，有托尼·约翰诺绘制的接近800幅插图。本卡只记来源所述。',[
 F('title_original','《堂·吉诃德》（Don Quichotte）',[('S0033','小说《堂·吉诃德》（Don Quichotte）')]),
 F('publication_type','书籍',[('S0033','该书有托尼·约翰诺（Tony Johannot, 1803—1852年）绘制的接近800幅插图')],'inferred','来源以书籍叙述'),
 F('year_range','1836年',[('S0033','在1836年的出版')]),
 F('illustrations','托尼·约翰诺绘制的接近800幅插图',[('S0033','该书有托尼·约翰诺（Tony Johannot, 1803—1852年）绘制的接近800幅插图')]),
 F('research_boundary','本卡只记出版年与插图规模，不记全部版本',[('S0033','这个数字几乎很少再有任何其他插图师比得上了')],'inferred','来源只作评价'),
],'来源称其销量好并为其他插图刻工的书提供方法。'))

U_.append(U('person','craftsman','context','person-johannot-ch11','托尼·约翰诺',
'法国最受欢迎的插图师，为1836年《堂·吉诃德》绘制接近800幅插图。本卡只记来源所述。',[
 F('name_original','Tony Johannot',[('S0033','托尼·约翰诺（Tony Johannot, 1803—1852年）')]),
 F('birth_death','1803—1852年',[('S0033','托尼·约翰诺（Tony Johannot, 1803—1852年）')]),
 F('professional_roles','插图师',[('S0033','约翰诺是法国最受欢迎的插图师')]),
 F('major_works','《堂·吉诃德》插图',[('S0033','该书有托尼·约翰诺（Tony Johannot, 1803—1852年）绘制的接近800幅插图')]),
 F('research_boundary','本卡只记其插图成就，不记全部作品',[('S0033','他的成就对于恢复木刻作为一种插图技术的传统有很大贡献。')],'inferred','来源只作影响说明'),
],'来源把木刻插图传统的恢复归于他的成就。'))

U_.append(U('idea','principle','context','idea-illustration-book-promotion-ch11','以插图促销图书',
'来源所述19世纪50年代中期以前，受欢迎艺术家绘制的插图被放大为小海报用于图书促销。本条只记来源所述。',[
 F('idea_statement','那些由受欢迎的艺术家绘制插图的书经常以分部的形式销售，在书店的玻璃窗前和路边上用小海报做广告',[('S0034','那些由受欢迎的艺术家绘制插图的书经常以分部的形式销售，在书店的玻璃窗前和路边上用小海报做广告')]),
 F('applications','这些海报的特色是放大书中的插图作为主题，如托尼·约翰诺为塞万提斯的《堂·吉诃德》所画海报',[('S0034','这些海报的特色是放大书中的插图作为主题，如托尼·约翰诺为塞万提斯的《堂·吉诃德》所画海报')]),
 F('influence','这种把插图用作图书促销手段的做法在19世纪50年代中期以后逐渐减少',[('S0034','这种把插图用作图书促销手段的做法在19世纪50年代中期以后逐渐减少。')]),
 F('research_boundary','本条只记插图与海报的促销关系，不记全部广告史',[('S0034','尽管这些插图明显提升了读者的阅读体验，但并没有营造出像海报那样的强烈印象。')],'inferred','来源只作比较'),
],'来源以图书海报说明现代海报出现前的一种促销形态。'))

U_.append(U('person','designer','subject','person-cheret-ch11','朱尔斯·谢雷特',
'法国海报画家，直接在石板上绘画，被视为现代画报风格特征的首次界定者。本卡只记来源所述。',[
 F('name_original','Jules Chéret',[('S0035','朱尔斯·谢雷特（Jules Chéret, 1836—1932年）')]),
 F('birth_death','1836—1932年',[('S0035','朱尔斯·谢雷特（Jules Chéret, 1836—1932年）')]),
 F('professional_roles','海报画家；石印艺术家',[('S0035','法国海报画家通过朱尔斯·谢雷特（Jules Chéret, 1836—1932年）的作品获得了新生')]),
 F('major_works','蒙马特尔音乐厅、夜总会和化装舞会海报；《红磨坊》之前的化装舞会海报；约1,000幅海报',[('S0039','但他为19世纪80至90年代时蒙马特尔地区繁荣发展的音乐厅、夜总会以及化装舞会所画的海报得到了更多的认可。'),('S0043','在他1894年为由歌剧院（Téâtre de l\'Opéra）举办的化装舞会所画的狂欢节海报中'),('S0045','谢雷特在其职业生涯中大约画出了接近1,000幅海报')]),
 F('research_boundary','本卡只记其海报技法、声誉与产量，不记私人生活',[('S0035','人们普遍认为这位艺术家第一次界定了现代画报的风格特征。')],'inferred','来源只作地位评价'),
],'来源称其第一次界定了现代画报的风格特征。'))

U_.append(U('procedure','printing','context','procedure-cheret-lithographic-poster-ch11','谢雷特的石印海报技法',
'来源所述谢雷特直接在石板上绘画、以多色套印形成新效果的现代海报制作方法。本条只记来源所述。',[
 F('action_name','直接在石板上绘画并套色印刷海报',[('S0035','谢雷特直接在石板上绘画并产生了以前从没见过的效果。')]),
 F('purpose','产生早期海报艺术没有的效果并界定现代画报风格',[('S0035','人们普遍认为这位艺术家第一次界定了现代画报的风格特征。')]),
 F('inputs','石板；颜料',[('S0035','谢雷特直接在石板上绘画')],'inferred','来源只记石板与套色'),
 F('steps','在英格兰学习石版套色印刷新技术；回到巴黎建立石印业务；直接在石板上绘画；用三种以上颜色套印',[('S0039','在英国，他学习了石版套色印刷的许多相关新技术'),('S0039','1866年回到巴黎后，谢雷特在赞助人香水制造商尤金·雷米尔的支持下建立起了自己的石印业务。'),('S0035','谢雷特直接在石板上绘画并产生了以前从没见过的效果。'),('S0040','直到1888年时，谢雷特都是用三种颜色绘画，但在此之后他再也没用过少于四种或五种颜色。')]),
 F('outputs','具有新视觉效果的现代海报',[('S0035','并产生了以前从没见过的效果。')]),
 F('research_boundary','本条只记来源所述技法步骤，不细化化学印刷参数',[('S0040','海报的字体经常是后来添加的')],'inferred','来源另记字体问题'),
],'来源把他的直接石上绘画视为现代海报风格的关键。'))

U_.append(U('institution','firm','context','institution-imprimerie-chaix-ch11','柴思公司',
'谢雷特出售石印业务后的印刷企业，吸引众多海报客户并聚集穆涅、盖瑞、皮恩等海报艺术家。本卡只记来源所述。',[
 F('official_name','柴思公司（Imprimerie Chaix）',[('S0040','柴思公司（Imprimerie Chaix）')]),
 F('production_lines','海报石印',[('S0040','对于柴思和其他生产海报的石版印刷企业来说')]),
 F('key_persons','朱尔斯·谢雷特；乔治·穆涅；亨利·盖瑞；雷恩·皮恩',[('S0040','随后作为独立艺术家与其合作。'),('S0040','他对其他为柴思公司设计海报的同事有着强烈的影响，包括乔治·穆涅（Georges Meunier, 1869—1942年）、亨利·鲍朗格（Henri Boulanger），也被称作亨利·盖瑞（Henri Gray, 1858—1924年）以及雷恩·皮恩（Rène Pean, 1875—1940年）。')]),
 F('research_boundary','本卡只记石印业务与海报作者群，不记公司全部经营史',[('S0040','印刷厂可能吸引着很多的客户，这就解释了谢雷特绘制海报的客户多样性。')],'inferred','来源只作客户说明'),
],'来源以柴思公司说明海报石印企业的组织方式。'))

U_.append(U('idea','principle','context','idea-cherettes-belle-epoque-ch11','谢雷特的“可人儿”与美好年代',
'来源所述谢雷特笔下“可人儿”成为美好年代热情代表，并在父权社会中塑造神奇女人形象。本条只记来源所述。',[
 F('idea_statement','谢雷特笔下那活生生的女人，通常被称作“可人儿”（chérettes），成为“美好年代”（Belle Epoque）热情的代表',[('S0042','谢雷特笔下那活生生的女人，通常被称作“可人儿”（chérettes），成为“美好年代”（Belle Epoque）热情的代表。')]),
 F('applications','在19世纪晚期的法国促成神奇女人形象的形成',[('S0042','他们在19世纪晚期的法国促成了一个神奇女人形象的形成')]),
 F('research_boundary','本条只记来源所述形象的社会解读，不把图像等同于现实女性地位',[('S0042','此时，这个国家依然是一个父权国家，没有几个女性在家庭之外具有公众作用。')],'inferred','来源只作社会背景'),
],'来源以“可人儿”说明海报图像与时代想象的关系。'))

U_.append(U('person','critic','context','person-maindron-ch11','欧内斯特·马德隆',
'1884年在《美术报》发表法国第一篇海报评论，1886年出版《插图海报》并推动海报收藏风潮。本卡只记来源所述。',[
 F('name_original','Ernest Maindron',[('S0041','批评家欧内斯特·马德隆（Ernest Maindron）')]),
 F('professional_roles','批评家',[('S0041','批评家欧内斯特·马德隆（Ernest Maindron）')]),
 F('major_works','《插图海报》；1884年《美术报》海报评论',[('S0041','1884年，批评家欧内斯特·马德隆（Ernest Maindron）在《美术报》（Gazette des Beaux-Arts）上发表了他在法国的第一篇关于海报的评论文章。'),('S0041','两年后，他出版了一部关于现代海报的书《插图海报》（Les Afches Illustrés）')]),
 F('research_boundary','本卡只记其海报批评与收藏推动，不记全部评论文字',[('S0041','这本书在19世纪90年代激起了从法国到欧洲大陆其他国家，一直到美国的海报收藏风潮。')],'inferred','来源只作影响说明'),
],'来源把他与海报收藏风潮的兴起联系起来。'))

U_.append(U('work','graphic','subject','work-carnival-poster-1894-ch11','1894年歌剧院化装舞会海报',
'谢雷特为歌剧院化装舞会绘制的狂欢节海报，以戴面具女性、小丑和强烈色彩对比为特色。本卡只记来源所述。',[
 F('object_type','海报',[('S0043','在他1894年为由歌剧院（Téâtre de l\'Opéra）举办的化装舞会所画的狂欢节海报中')]),
 F('title_original','歌剧院化装舞会狂欢节海报',[('S0043','由歌剧院（Téâtre de l\'Opéra）举办的化装舞会所画的狂欢节海报')],'inferred','来源用描述性题名'),
 F('designers','朱尔斯·谢雷特',[('S0043','谢雷特在前景中表现了一个戴面具的女性形象')]),
 F('design_rationale','以戴面具女性、羡慕她的小丑和逐渐模糊的狂欢者为画面，红黄色点与粉色长裙和大量蓝色形成对比',[('S0043','谢雷特在前景中表现了一个戴面具的女性形象，一个小丑所羡慕的，以逐渐模糊的狂欢者为背景的女性形象。'),('S0043','强烈的红色或黄色色点与前面戴面具女人的粉色长裙和海报上大量涂抹的蓝色形成鲜明对比（彩图35）。')]),
 F('materials','来源未给材料',[],'not_found',scope='来源本段未记材料'),
 F('instance_boundary','本卡指这张海报的设计，不推及谢雷特其他海报',[('S0043','在他1894年为由歌剧院（Téâtre de l\'Opéra）举办的化装舞会所画的狂欢节海报中')],'inferred','来源以单张海报为对象'),
 F('research_boundary','本卡只记构图与色彩，不记全部印刷数量',[('S0044','与当时海报中的大多数形象不同，谢雷特的形象并不全都是现实主义的。')],'inferred','来源另作总体评价'),
],'来源以其色彩对比说明谢雷特晚期简化倾向。'))

U_.append(U('person','designer','subject','person-toulouse-lautrec-ch11','亨利·德·图拉索·劳特累克',
'法国海报艺术家，以《红磨坊》等作品呈现巴黎夜生活，并借鉴谢雷特技法与浮世绘。本卡只记来源所述。',[
 F('name_original','Pierre Bonnard Henri de Toulouse-Lautrec',[('S0045','皮埃尔·伯纳德·亨利·德·图拉索·劳特累克（Pierre Bonnard Henri de Toulouse-Lautrec, 1864—1901年）')]),
 F('birth_death','1864—1901年',[('S0045','皮埃尔·伯纳德·亨利·德·图拉索·劳特累克（Pierre Bonnard Henri de Toulouse-Lautrec, 1864—1901年）')]),
 F('professional_roles','海报艺术家',[('S0045','劳特累克的第一张海报是1891年为《红磨坊》所画的')]),
 F('major_works','《红磨坊》；以珍妮·阿芙莉、依薇·吉尔伯特和阿里斯蒂德·布里昂为角色的海报；30余张海报',[('S0045','劳特累克的第一张海报是1891年为《红磨坊》所画的'),('S0045','而劳特累克才刚刚超过30张。'),('S0045','然而，劳特累克以杰出艺人如珍妮·阿芙莉（Jane Avril）、依薇·吉尔伯特（Yvette Guilbert）和阿里斯蒂德·布里昂（Aristide Bruant）为角色的海报')]),
 F('research_boundary','本卡只记其海报创作与技法来源，不记全部绘画作品',[('S0045','相对于谢雷特的招贴提供了更多令人相信的巴黎夜生活场景。')],'inferred','来源只作比较'),
],'来源称其海报比谢雷特提供更多令人相信的巴黎夜生活场景。'))

U_.append(U('work','graphic','subject','work-moulin-rouge-poster-ch11','《红磨坊》海报',
'劳特累克1891年为蒙马特尔夜总会《红磨坊》所画的第一张海报，以拉·古留和无骨人瓦伦汀为招牌。本卡只记来源所述。',[
 F('object_type','海报',[('S0045','劳特累克的第一张海报是1891年为《红磨坊》所画的')]),
 F('title_original','《红磨坊》',[('S0045','劳特累克的第一张海报是1891年为《红磨坊》所画的')]),
 F('designers','亨利·德·图拉索·劳特累克',[('S0045','劳特累克使用了一些谢雷特探索出来的技术效果，如点画法')]),
 F('design_rationale','以拉·古留和无骨人瓦伦汀为招牌，让点彩部分与其他顾客的纯黑剪影形成对比',[('S0045','以被称作拉·古留（La Goulue，译者注：意即“老饕”）的舞者露易丝·韦伯（Louise Weber）和她身体柔软的舞伴“无骨人瓦伦汀”（Valentin the Boneless）为招牌'),('S0045','但在《红磨坊》海报中他让点彩部分与其他顾客的纯黑剪影形成对比。')]),
 F('materials','来源未给材料',[],'not_found',scope='来源本段未记材料'),
 F('instance_boundary','本卡指1891年这张海报，不推及劳特累克其他作品',[('S0045','劳特累克的第一张海报是1891年为《红磨坊》所画的')],'inferred','来源以第一张海报为对象'),
 F('research_boundary','本卡只记题材、技法与构图，不记印刷数量',[('S0045','他的构图和强烈的色彩特征令人想起自19世纪70年代起影响了他和其他欧洲艺术家的浮世绘版画。')],'inferred','来源只作影响说明'),
],'来源以点彩与黑色剪影对比说明海报视觉特征。'))

U_.append(U('person','designer','context','person-steinlen-ch11','泰奥菲勒-亚历山大·斯泰因勒',
'从瑞士来到巴黎的海报艺术家，以社会主义立场和描绘巴黎社会各阶层的石版海报著称。本卡只记来源所述。',[
 F('name_original','Théophile-Alexandre Steinlen',[('S0049','泰奥菲勒-亚历山大·斯泰因勒（Théophile-Alexandre Steinlen, 1859—1901年）')]),
 F('birth_death','1859—1901年',[('S0049','泰奥菲勒-亚历山大·斯泰因勒（Théophile-Alexandre Steinlen, 1859—1901年）')]),
 F('professional_roles','海报艺术家',[('S0049','那个时期的第三位重要海报艺术家是泰奥菲勒-亚历山大·斯泰因勒')]),
 F('major_works','吉略特兄弟消毒牛奶海报；彻让大夫动物诊所海报',[('S0049','把她画在1894年为吉略特兄弟公司消毒牛奶的海报上'),('S0049','在他1905年给彻让大夫（Dr.Chéron）的动物诊所所画海报上作为特色也被表现出来。')]),
 F('research_boundary','本卡只记其海报主题与社会立场，不记全部作品',[('S0049','作为一名社会主义者，他同情被压榨和压迫者。')],'inferred','来源只作立场说明'),
],'来源称他在选择主题时有社会原因。'))

U_.append(U('idea','polemic','context','idea-poster-racism-ch11','法国海报中的种族主义主题',
'来源所述19世纪后期法国海报中对黑人的夸张描画与白人肤色特权，作为美好年代海报的另一面。本条只记来源所述。',[
 F('idea_statement','大量法国海报画家还表现了种族主义主题，尤其是被夸张描画的黑人',[('S0052','大量法国海报画家还表现了种族主义主题，尤其是被夸张描画的黑人。')]),
 F('applications','黑人作为咖啡到眼镜广告的陪衬、红磨坊等夜总会的异国风情演员、摔跤手或杂技演员、祖鲁人以及戴黑人面具的白人歌手',[('S0052','他们在为从咖啡到眼镜的所有东西的 广告中作为陪衬，否则就是被表现为在红磨坊或其他夜总会中有着异国风情的演员。'),('S0052','在给红磨坊所画的海报中，人们可以看到黑人摔跤手或杂技演员、一群祖鲁人（Zulus），或者戴着黑人面具的白人歌手。')]),
 F('research_boundary','本条只记来源所述图像现象与评价，不推及全部法国社会态度',[('S0052','享有特权的白人因为有着第一等级的肤色而侮辱其他除了白色以外的任何东西（彩图36）。')],'inferred','来源只作评价'),
],'来源以此揭示美好年代海报图像的种族化面向。'))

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
    p=f'sources/{DOC}/extract/batch-02.json'
    json.dump({'doc_id':DOC,'batch':'batch-02','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

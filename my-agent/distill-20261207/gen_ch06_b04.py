import json,sys,re
sys.path.insert(0,'tools')
from pipeline import norm_text
B={}
for line in open('sources/2026-design-history-ch06-renaissance-ottoman/blocks.jsonl',encoding='utf-8'):
    b=json.loads(line); B[b['id']]=b

def F(key,value,quotes,state='stated',basis=None,scope=None):
    d={'key':key,'value':value,'state':state}
    if basis: d['basis']=basis
    if scope: d['scope']=scope
    d['evidence']=[{'block':bid,'quote':q} for bid,q in quotes]
    return d

def U(t,st,role,id,title,desc,fields,sig='',q=''):
    return {'admission':{'a1':True,'a2':True,'a3':True,'a4':True},'type':t,'sub_type':st,'role':role,
            'id':id,'title':title,'description':desc,'fields':fields,'relations':[],
            'significance':sig,'questions':q}

units=[]
# 1 木刻书籍
units.append(U('term','publication','subject','term-woodcut-book-ch06','木刻书籍','15世纪欧洲由单页图文汇编成的宗教书籍。本条只记来源所述制作与上色方式。',[
 F('term_original','木刻书籍',[('S0087','这些书籍也被称为木刻书籍，通常包含30到50张单页。')]),
 F('term_zh','木刻书籍',[('S0087','这些书籍也被称为木刻书籍')]),
 F('definition','15世纪印刷的单页包含图片和文字，被集合在一起汇编成宗教书籍',[('S0087','早在15世纪，印刷的单页可能包含图片和文字，它们被集合在一起汇编成宗教书籍。')]),
 F('scope_note','本条指来源所述的欧洲木刻书籍，不推及后来的雕版书',[('S0087','这些书籍也被称为木刻书籍，通常包含30到50张单页。')],'inferred','来源以15世纪印刷单页汇编定义该类书籍'),
 F('term_type','书籍类型',[('S0087','这些书籍也被称为木刻书籍')],'inferred','依来源分类'),
 F('research_boundary','本条只记其汇编与上色，不记具体存世书目',[('S0087','一些图书中的色彩是手绘上去的，还有的是用漏字板，即最初为扑克牌上色的工具。')],'inferred','来源只述上色方式'),
 F('production','木刻图书的生产由行会严格分类：绘图与文字艺术家归一行会，雕版师归入木匠行会',[('S0088','一般来说，在纸张 或刻板上绘图和文字的艺术家受一个行会管辖，而雕版师（德语 formschneider）一般会归入木匠行会。')]),
]))

# 2 凹雕术
units.append(U('procedure','printing','subject','procedure-intaglio-ch06','凹雕术','在铜版上研磨凹线并拓印图文的印刷方法。本条只记来源所述工序。',[
 F('action_name','凹雕术（intaglio）',[('S0099','这项技术叫作“凹雕术”（intaglio），与浮雕术用凸面印刷的方法正好相反。')]),
 F('purpose','在铜版上制作可拓印的凹线图文',[('S0099','工匠们在图形和文字的金属雕版技术上已经非常成熟，他们开始在铜版基础上研磨凹线来制作新式雕版')]),
 F('inputs','铜版；油烟墨水；纸张',[('S0099','他们开始在铜版基础上研磨凹线来制作新式雕版，将油烟当作墨水涂抹上去，再用纸张拓下字迹。')]),
 F('steps','在铜版基础上研磨凹线—将油烟当作墨水涂抹—用纸张拓下字迹',[('S0099','他们开始在铜版基础上研磨凹线来制作新式雕版，将油烟当作墨水涂抹上去，再用纸张拓下字迹。')]),
 F('outputs','凹版拓印的图文',[('S0099','再用纸张拓下字迹。')]),
 F('research_boundary','本条只记来源在德国莱茵兰与意大利北部所述的工序，不记发明者姓名',[('S0099','雕刻铜版印刷术在德国莱茵兰和意大利北部两地独立出现。')],'inferred','来源称发明者真名不得而知'),
]))

# 3 九十五条论纲印刷传播
units.append(U('event','reformation','subject','event-95-theses-print-ch06','九十五条论纲的印刷传播','路德在维滕堡张贴论纲后复印件被大量印刷，使地方事件扩大为争议。本条只记来源所述。',[
 F('event_type','宗教改革事件',[('S0105','印刷业在德国的传播很大程度上助推了宗教改革')]),
 F('date_range','1517年',[('S0105','1517年，路德在维滕堡城堡教堂（Castle Church in Wittenberg）门上钉上了具有鼓动性的“九十五条论纲”（Ninety-five Theses）。')]),
 F('process','路德在维滕堡城堡教堂门上钉上论纲，复印件被大量印刷并传播，将地方事件扩大成大争议',[('S0105','1517年，路德在维滕堡城堡教堂（Castle Church in Wittenberg）门上钉上了具有鼓动性的“九十五条论纲”（Ninety-five Theses）。'),('S0105','之后，复印件被大量印刷并传播开来，将本可能只是一次地方的事件扩大成了影响深远的大争议。')]),
 F('research_boundary','本条只记印刷对其传播的作用，不记论纲神学内容',[('S0105','一些学者认为，印刷业在德国的传播很大程度上助推了宗教改革')],'inferred','来源侧重印刷传播'),
]))

# 4 塞里尼
units.append(U('person','craftsman','subject','person-cellini-ch06','本韦努托·塞里尼','在罗马教皇铸币厂任职、后赴法为国王制作盐罐的金匠。本卡只记来源所述。',[
 F('name_original','Benvenuto Cellini',[('S0061','本韦努托·塞里尼（Benvenuto Cellini, 1500—1571年）')]),
 F('professional_roles','金匠；铸币厂设计师；铸模师',[('S0061','他本人在佛罗伦萨学艺，但是在罗马教皇铸币厂任职设计师和铸模师')]),
 F('major_works','为国王完成的黄金珐琅盐罐',[('S0061','他在1540到1543年间为国王完成了这件黄金珐琅质地的作品（彩图12）')]),
 F('birth_death','1500—1571年',[('S0061','（Benvenuto Cellini, 1500—1571年）')]),
 F('research_boundary','本卡只记其任职与盐罐委托，不记其自传所述其他事迹',[('S0061','在负责了几项教皇克勉七世（Clement VII）硬币和奖章的委托后成名。')],'inferred','来源止于盐罐与成名经过'),
]))

# 5 塞里尼盐罐
units.append(U('work','product','subject','work-cellini-saltcellar-ch06','塞里尼盐罐','为国王完成的黄金珐琅盐罐，含“海”等形象。本卡只记来源所述。',[
 F('object_type','黄金珐琅盐罐',[('S0061','他在1540到1543年间为国王完成了这件黄金珐琅质地的作品（彩图12）')]),
 F('materials','黄金；珐琅',[('S0061','他在1540到1543年间为国王完成了这件黄金珐琅质地的作品（彩图12）')]),
 F('designers','本韦努托·塞里尼',[('S0061','弗朗西斯还赞助了意大利金匠本韦努托·塞里尼（Benvenuto Cellini, 1500—1571年）的一间大型工坊。')]),
 F('design_rationale','主要目的是取悦国王',[('S0062','盐罐装 饰中蕴含着丰富的故事元素，这也说明它的主要目的是取悦国王。')]),
 F('instance_boundary','本卡指为国王完成的这件盐罐，不推及其他同名器物',[('S0061','他在1540到1543年间为国王完成了这件黄金珐琅质地的作品（彩图12）')],'inferred','来源以单件委托描述'),
 F('research_boundary','本卡只记材料、作者与意图，不记形象的全部寓意',[('S0062','盐罐是微型雕刻技艺一个里程碑式的代表')],'inferred','来源只举“海”等两形象'),
]))

# 6 弗朗西斯一世
units.append(U('person','administrator','subject','person-francis-i-ch06','弗朗西斯一世','招募意大利工匠与艺术家到法国王室制造奢侈品的法国统治者。本卡只记来源所述。',[
 F('name_original','Francis I',[('S0060','法国统治者弗朗西斯一世（Francis I）')]),
 F('professional_roles','法国国王',[('S0060','法国统治者弗朗西斯一世（Francis I）')],'inferred','来源称其统治者并建皇家工厂'),
 F('major_works','招募意大利工匠与艺术家，安置在皇家工厂生产丝绸、挂毯、瓷器与玻璃制品',[('S0060','弗朗西斯和其继任者们招募了不少意大利工匠和艺术家，将他们安置在了顶尖的皇家 工厂，负责生产丝绸、挂毯、瓷器、新奇的玻璃制品以及其他物件。')]),
 F('birth_death','1515—1547年在位',[('S0060','1515年到1547年的法国统治者弗朗西斯一世（Francis I）')]),
 F('research_boundary','本卡只记其招徕工匠与王室生产，不记其全部外交',[('S0060','弗朗西斯在1516年宣布自己希望邀请李奥纳多·达·芬奇赴法，对法国王室进行现代化改造。')],'inferred','来源集中于意大利工匠'),
]))

# 7 皮菲斯特
units.append(U('person','craftsman','subject','person-pfister-ch06','阿伯特·皮菲斯特','第一次尝试用木版印刷呈现其书的德国印刷匠。本卡只记来源所述。',[
 F('name_original','Albert Pfister',[('S0102','印刷匠阿伯特·皮 菲斯特（Albert Pfister, 1416—1465 年）')]),
 F('professional_roles','印刷匠',[('S0102','印刷匠阿伯特·皮 菲斯特')]),
 F('major_works','第一次尝试用木版印刷呈现其书',[('S0102','第一次尝试使用木版印刷呈现其书，其他印刷匠随之模仿。')]),
 F('birth_death','1416—1465年',[('S0102','（Albert Pfister, 1416—1465 年）')]),
 F('research_boundary','本卡只记其木版印刷尝试，不记其全部出版物',[('S0102','其他印刷匠随之模仿。')],'inferred','来源只述这一尝试'),
]))

# 8 苏比亚克修道院出版社
units.append(U('institution','publisher','subject','institution-subiaco-press-ch06','苏比亚克修道院出版社','罗马附近苏比亚克的修道院印刷机构，德国印刷匠在此工作。本卡只记来源所述。',[
 F('official_name','苏比亚克（Subiaco）修道院',[('S0149','罗马附近苏比亚克（Subiaco）的本尼迪克特（Benedictine）修道院。')]),
 F('location_note','罗马附近',[('S0149','罗马附近苏比亚克（Subiaco）的本尼迪克特（Benedictine）修道院。')]),
 F('research_boundary','本卡只记其延请印刷匠与早期印量，不记修道院沿革',[('S0149','从1465年开始，在两人将出版社搬到罗马之前，苏比亚克仅印刷了四份文章。')],'inferred','来源只述印刷活动'),
]))

# 9 斯温海姆
units.append(U('person','craftsman','subject','person-sweynheym-ch06','康拉德·斯温海姆','曾为美因茨舍弗工作、后到苏比亚克的德国印刷匠。本卡只记来源所述。',[
 F('name_original','Conrad Sweynheym',[('S0149','康拉德·斯温海姆（Conrad Sweynheym，出生年不详—1477年）')]),
 F('professional_roles','印刷匠',[('S0149','他接待了两位德国印刷匠')]),
 F('major_works','与帕纳茨在苏比亚克印刷四份文章，后迁往罗马',[('S0149','从1465年开始，在两人将出版社搬到罗马之前，苏比亚克仅印刷了四份文章。')]),
 F('birth_death','出生年不详—1477年',[('S0149','（Conrad Sweynheym，出生年不详—1477年）')]),
 F('research_boundary','本卡只记其苏比亚克印书与师承，不记罗马时期书目',[('S0149','曾为美因茨的皮特·舍弗工作')],'inferred','来源只提此前经历'),
]))

# 10 帕纳茨
units.append(U('person','craftsman','subject','person-pannartz-ch06','阿诺德·帕纳茨','主要出版拉丁文公众经典读物的德国印刷匠。本卡只记来源所述。',[
 F('name_original','Arnold Pannartz',[('S0149','阿诺德·帕纳茨（Arnold Pannartz，出生年不详—1476年）')]),
 F('professional_roles','印刷匠',[('S0149','他接待了两位德国印刷匠')]),
 F('major_works','主要出版拉丁文公众经典读物',[('S0149','主要出版拉丁文公众经典读物的阿诺德·帕纳茨')]),
 F('birth_death','出生年不详—1476年',[('S0149','（Arnold Pannartz，出生年不详—1476年）')]),
 F('research_boundary','本卡只记其出版取向，不记其全部印本',[('S0149','从1465年开始，在两人将出版社搬到罗马之前，苏比亚克仅印刷了四份文章。')],'inferred','来源只给总数'),
]))

# 11 拉特多特
units.append(U('person','craftsman','subject','person-ratdolt-ch06','艾哈德·拉特多特','前往威尼斯的奥格斯堡印刷大师，以标题页与木刻边框装饰著称。本卡只记来源所述。',[
 F('name_original','Erhard Ratdolt',[('S0183','艾哈德·拉特多特是前往威尼斯的德国人之一')]),
 F('professional_roles','印刷大师',[('S0183','拉特多特是一位来自奥格斯堡（Augsburg）的印刷大师')]),
 F('major_works','在《天文法》设计中第一次加入标题页；在文字页面周围使用自然元素的木刻画',[('S0183','据说他在1476年约翰内斯·雷格蒙塔努斯（Johanne Regionmontanus）的著作《天文法》（Calendrium）的设计中第一次加入了标题页，方便了人们辨认图书。'),('S0183','拉特多特还在文字页面周围使用包含了自然元素的木刻画作为装饰。')]),
 F('research_boundary','本卡只记来源所举的标题页与边框，边框设计意图另有争议',[('S0183','菲利普·梅格思提出了一种观点，他认为拉特多特可能不是有意设计出了这些边框，而仅仅是堆砌了这些设计元素。')],'inferred','来源并存两说'),
]))

# 12 艾斯提艾尼
units.append(U('person','craftsman','subject','person-estienne-ch06','亨利·艾斯提艾尼','在巴黎设立印刷机构的法国印刷匠。本卡只记来源所述。',[
 F('name_original','Henri Estienne',[('S0185','亨利·艾斯提艾尼（Henri Estienne，约1470—1520年）')]),
 F('professional_roles','印刷匠',[('S0185','第一位重要的法国印刷匠可能是亨利·艾斯提艾尼')]),
 F('major_works','1503年在巴黎设立一家印刷机构',[('S0185','1503年，他在巴黎设立了一家印刷机构。')]),
 F('birth_death','约1470—1520年',[('S0185','（Henri Estienne，约1470—1520年）')]),
 F('research_boundary','本卡只记其设厂与字体选择，不记其全部书目',[('S0185','艾斯提艾尼的印刷字体从哥特体开始，经历了德国字体，最终在阿尔都斯优雅出版物的影响下采用了罗马字体。')],'inferred','来源止于字体'),
]))

# 13 约翰·菲尔
units.append(U('person','administrator','subject','person-fell-ch06','约翰·菲尔','购荷兰与法国铸模用于牛津大学出版社的牛津主教。本卡只记来源所述。',[
 F('name_original','John Fell',[('S0244','约翰·菲尔（John Fell, 1625—1686年）')]),
 F('professional_roles','牛津基督教堂主持牧师；牛津大学副校长；牛津主教',[('S0244','在英国，牛津基督教堂主持牧师、牛津大学副校长、牛津主教约翰·菲尔（John Fell, 1625—1686年）')]),
 F('major_works','从荷兰购买荷兰和法国铸模用于牛津大学出版社；将一家字体铸造厂收归出版社',[('S0244','从荷兰购买了荷兰和法国的铸模，并用于牛津大学出版社的出版工作'),('S0244','菲尔将一家字体铸造厂收归牛津大学出版社')]),
 F('birth_death','1625—1686年',[('S0244','（John Fell, 1625—1686年）')]),
 F('research_boundary','本卡只记其铸模与出版社，不记其神学著述',[('S0244','为出版社在优质图书印刷质量方面的声誉提升做出了贡献。')],'inferred','来源只述印刷贡献'),
]))

# 14 通告报
units.append(U('publication','newspaper','subject','publication-avis-ch06','《通告——报道或新闻报》','17世纪德国沃尔芬比特尔发行的正式报纸。本卡只记来源所述。',[
 F('title_original','Avisa Relation oder Zeitung',[('S0245','最古老的正式报纸《通告——报道或新闻报》（Avisa Relation oder Zeitung）在德国的沃尔芬比特尔（Wolfenbüttel）发行')]),
 F('publication_type','报纸',[('S0245','最古老的正式报纸《通告——报道或新闻报》')]),
 F('year_range','可能追溯到1604年',[('S0245','时间可能要追溯到1604年。')]),
 F('research_boundary','本卡只记其发行地与年代，不记其全部期号',[('S0245','尽管新闻传单或阔幅说明书在15世纪末期已经出现')],'inferred','来源只述先后'),
]))

# 15 库朗特
units.append(U('term','media','subject','term-coranto-ch06','库朗特','英国小幅新闻传单，登载有报道价值的事件。本条只记来源所述。',[
 F('term_original','coranto',[('S0245','小幅新闻传单被称为“库朗特”（coranto），用于登载有报道价值的事件。')]),
 F('term_zh','库朗特',[('S0245','小幅新闻传单被称为“库朗特”（coranto）')]),
 F('definition','英国的小幅新闻传单，用于登载有报道价值的事件',[('S0245','在英国，小幅新闻传单被称为“库朗特”（coranto），用于登载有报道价值的事件。')]),
 F('scope_note','本条指17世纪英国的新闻传单，不推及后来的正式报纸',[('S0245','其第一个正规名称是“新闻周报”（The Weekly News），于1622年首次出现')],'inferred','来源将两者分开叙述'),
 F('term_type','传播媒介',[('S0245','小幅新闻传单')],'inferred','依来源分类'),
 F('research_boundary','本条只记其定义与后续改名，不记每期内容',[('S0245','之后在17世纪40和50年代经历了书籍或传单等形式的变迁，并多次更换名称。')],'inferred','来源只述形式变迁'),
]))

# 16 印刷与古典复兴
units.append(U('idea','printing','subject','idea-print-classical-revival-ch06','印刷术与古典文学复兴','活字印刷使古典文献得以广泛传播，进而影响生活各方面。本条只记来源所述。',[
 F('idea_statement','在活字印刷术发明之前希腊罗马文献译本未能广泛传播；印刷术发明后古典文学开始复兴并影响生活各方面',[('S0005','但是在15世纪活字印刷术发明之前，这些知识和文献译本都没能得到广泛传播。'),('S0005','印刷术发明后，古典文学开始复兴，并进而影响到了生活的各个方面。')]),
 F('research_boundary','本条只记印刷与古典复兴的关系，不记各版本校勘',[('S0005','成千上万的书籍流传到了欧洲大陆各个地方')],'inferred','来源只述规模'),
]))

# 17 素描与工坊
units.append(U('idea','workshop','subject','idea-drawing-workshop-ch06','素描作为工坊委托的前提','文艺复兴艺术家须精通素描才能收到委托，并指导工坊生产。本条只记来源所述。',[
 F('idea_statement','艺术家只有在精通素描的基础上才可能收到绘画、雕塑、建筑或烛台等委托，并承接设计委托、指导工坊专家制造',[('S0024','这时的艺术家只有在精通素描的基础上，才可能收到一件绘画、雕塑、建筑或如烛台等装饰品的委托。'),('S0024','艺术家也承接以上产品的设计委托，并指导工坊专家制造生产这些产品。')]),
 F('research_boundary','本条只记来源所述的工坊分工，不记具体师徒合同',[('S0025','文艺复兴时期对绘画水平的高要求吸引了更多的艺术家参与到了设计过程')],'inferred','来源只述原因'),
]))

# 18 农民自给生产
units.append(U('idea','economy','subject','idea-peasant-production-ch06','农民自给生产','无资本参与市场的农民多自制产品，其手艺缺乏形式与装饰原创性。本条只记来源所述。',[
 F('idea_statement','没有资本参与市场游戏的农民大多数时间自己制造产品；铁匠与木匠满足家庭需求，但缺乏形式与装饰上的原创性',[('S0019','由于没有资本参与这些市场游戏，农民阶级大多数时间自己制造产品。'),('S0019','这些手艺人能熟练地制作各种物件，但是与为贵族和皇家服务的同行相比较而言，他们缺乏形式和装饰上的原创性。')]),
 F('research_boundary','本条只记来源对农民生产的概述，不记各地农具形制',[('S0019','农耕用具，如犁（除了公用）、手推车、耙和其他许多手艺人的工具大部分都是木质的')],'inferred','来源只举类别'),
]))

# 19 葡萄牙印度航线
units.append(U('event','exploration','subject','event-portugal-india-route-ch06','葡萄牙通往印度的海上航线','葡萄牙导航员开辟印度航线并控制印度洋航路。本条只记来源所述。',[
 F('event_type','航海探索',[('S0048','葡萄牙导航员开辟了一条通往印度的海上航线')]),
 F('date_range','15世纪后期',[('S0048','到了15世纪后期，葡萄牙导航员开辟了一条通往印度的海上航线')]),
 F('process','开辟通往印度的海上航线并控制印度洋航路；沿非洲海岸到塞拉利昂；征服果阿并在印度、锡兰与东非设贸易前哨站',[('S0048','到了15世纪后期，葡萄牙导航员开辟了一条通往印度的海上航线，不久之后他们便强势控制了在印度洋上的所有航路。'),('S0048','到了1460年，他们沿着非洲海岸探索到了塞拉利昂'),('S0048','1510年，葡萄牙人征服了印度南部的果阿（Goa）地区，在印度、锡兰和东非海岸建立起一系列贸易前哨站。')]),
 F('research_boundary','本条只记航线与据点，不记奴隶贩运的全部规模',[('S0048','成为欧洲第一个积极从事非洲黑奴贩运的国家')],'inferred','来源一笔带过'),
]))

# 20 哥伦布
units.append(U('event','exploration','subject','event-columbus-caribbean-ch06','哥伦布登陆加勒比群岛','西班牙王室资助的香料探寻之旅意外登陆美洲加勒比群岛。本条只记来源所述。',[
 F('event_type','航海探索',[('S0051','资助克里斯托弗·哥伦布（Christopher Columbus）在西印度群岛的香料探寻之旅')]),
 F('date_range','1492年',[('S0051','可是1492年他意外登陆了美洲大陆上的加勒比（Caribbean）群岛。')]),
 F('process','费迪南德国王与伊莎贝拉王后资助哥伦布探寻西印度群岛香料，1492年意外登陆加勒比群岛',[('S0051','西班牙费迪南德（Ferdinand）国王和伊莎贝拉（Isabella）王后从中受到了启发，资助克里斯托弗·哥伦布（Christopher Columbus）在西印度群岛的香料探寻之旅，可是1492年他意外登陆了美洲大陆上的加勒比（Caribbean）群岛。')]),
 F('research_boundary','本条只记这次航行的资助者与结果，不记后续殖民',[('S0051','在17世纪受到英国和荷兰的挑战之前，西班牙和葡萄牙是欧洲寻猎新世界、新资源的先锋')],'inferred','来源只作背景'),
]))

# 21 东印度公司
units.append(U('institution','trading-company','subject','institution-east-india-company-ch06','东印度公司','英国成立最早且延续最长的贸易公司。本卡只记来源所述。',[
 F('official_name','东印度公司',[('S0076','东印度公司是其中最成功、延续时间最长的公司。')]),
 F('research_boundary','本卡只记其成立目的与对华贸易，不记其殖民统治全过程',[('S0076','它成立于1600年，起初是为了在东亚、东南亚和印度（1757年成为英国殖民地）建立贸易关系。')],'inferred','来源只述贸易关系'),
]))

# 22 英国社会流动
units.append(U('idea','society','subject','idea-english-mobility-ch06','英国社会流动与商业阶级','英国社会流动性产生独立于政府的新商业阶级，企业家享有罕见自由。本条只记来源所述。',[
 F('idea_statement','英国社会前所未有的流动性产生利益独立于政府的新商业阶级；议会权力上升削弱王权，企业家享有罕见自由',[('S0078','相对于经济变革来说，英国社会前所未有的流动性影响更为深远，无论是向上或向下都比欧洲其他地区更为剧烈。'),('S0078','其结果是新商业阶级的产生，他们的利益独立于政府。'),('S0078','英国议会缺乏管控经济的能力，因此17世纪时英国企业家享受着前所未有的自由，这在世界范围内也属罕见。')]),
 F('research_boundary','本条只记来源与法国的对照，不记英国政治史全貌',[('S0078','这与法国的情况不同，例如科博特主张将法国商人纳入高度规范的国家制造体系中。')],'inferred','来源以法国为对照'),
]))

# 23 奥斯曼帝国
units.append(U('institution','state','subject','institution-ottoman-empire-ch06','奥斯曼帝国','13世纪末建立、巅峰时横跨欧亚非的帝国。本卡只记来源所述。',[
 F('official_name','奥斯曼帝国',[('S0248','在15世纪和16世纪，奥斯曼帝国是世界上最强大的国家之一')]),
 F('research_boundary','本卡只记其版图与名称来源，不记历代苏丹世系',[('S0248','“奥斯曼”（Ottoman）一词来自奥斯曼（Osmen，土耳其君主，他在13世纪末建立了这个帝国）。')],'inferred','来源只作词源说明'),
]))

# 24 皇家海军工程学校
units.append(U('institution','school','subject','institution-naval-engineers-school-ch06','皇家海军工程学校','奥斯曼为培养造船师与制图师设立的学校。本卡只记来源所述。',[
 F('official_name','皇家海军工程学校（Naval Engineers School）',[('S0278','苏丹·穆斯塔法三世（Sultan Mustafa III）于1773年成立了皇家海军工程学校（Naval Engineers School）')]),
 F('research_boundary','本卡只记其设立目的与对船舶设计的作用，不记历届毕业生',[('S0278','致力于培养造船师和制图师，促进了奥斯曼船舶设计的改良。')],'inferred','来源只述目的'),
]))

# 25 土耳其洛可可式
units.append(U('term','style','subject','term-turkish-rococo-ch06','土耳其洛可可式风格','奥斯曼晚期仿制欧洲巴洛克与洛可可产品的装饰风格。本条只记来源所述。',[
 F('term_original','土耳其洛可可式风格',[('S0262','这种土耳其洛可可式风格在刺绣等装饰艺术以及建筑设计和内饰中也很常见。')]),
 F('term_zh','土耳其洛可可式风格',[('S0262','这种土耳其洛可可式风格在刺绣等装饰艺术以及建筑设计和内饰中也很常见。')]),
 F('definition','欧洲巴洛克和洛可可风格取代经典奥斯曼风格后形成的仿制之风，见于咖啡桌、大口水壶、托盘、水罐和镜子',[('S0262','这种趋势在咖啡桌、大口水壶、托盘、水罐和镜子中很明显。')]),
 F('scope_note','本条指奥斯曼晚期对西方产品的仿制风格，不推及早期奥斯曼风格',[('S0262','最终，欧洲的巴洛克和洛可可（Baroque and Rococo）风格取代了16和17世纪中经典的奥斯曼风格')],'inferred','来源以先后区分'),
 F('term_type','风格',[('S0262','这种土耳其洛可可式风格')],'inferred','依来源命名'),
 F('research_boundary','本条只记器物与装饰类别，不记具体纹样谱系',[('S0262','在刺绣等装饰艺术以及建筑设计和内饰中也很常见。')],'inferred','来源只列领域'),
]))

# 26 Kitab salat al-sawa'i
units.append(U('publication','book','subject','publication-kitab-salat-ch06','Kitab salat al-sawa\'i','1514年法诺出版的第一本活字印刷阿拉伯语书籍。本卡只记来源所述。',[
 F('title_original',"Kitab salat al-sawa'i",[('S0293',"第一本使用活字印刷的阿拉伯语书籍 Kitab salat al-sawa'i 是关于基督教祈祷的内容")]),
 F('publication_type','阿拉伯语祈祷书',[('S0293',"第一本使用活字印刷的阿拉伯语书籍 Kitab salat al-sawa'i 是关于基督教祈祷的内容")]),
 F('year_range','1514年',[('S0293','它出现在 1514 年意大利的法诺。')]),
 F('publisher','格雷戈里奥·德·格里高利',[('S0293','一位威尼斯印刷匠格雷戈里奥·德·格里高利（Gregorio de Gregori, 1480—1528 年）印刷出版了此书。')]),
 F('research_boundary','本卡只记其出版、装饰与用途，不记全部祈祷文',[('S0293','其目的基本上是为了在叙利亚境内的基督教社区传播教义。')],'inferred','来源只述目的'),
]))

# 27 扎克希尔
units.append(U('person','craftsman','subject','person-zakhir-ch06','阿布德·阿拉·扎克希尔','金匠学徒出身，为黎巴嫩山出版社制作阿拉伯文字模。本卡只记来源所述。',[
 F('name_original','Abd Allah Zakhir',[('S0305','（Abd Allah Zakhir，生卒年不详）')]),
 F('professional_roles','金匠学徒；字模雕刻师',[('S0305','他是一位金匠学徒。'),('S0305','他还是完成了母版的雕刻，制作了相关工具并完成了字模的雕铸。')]),
 F('major_works','为黎巴嫩山出版社制作字模，印刷1706年赞美诗及1706到1711年间约九种书',[('S0305','其第一份字模的字母相对粗糙，被用来印刷了1706年的一份基督教赞美诗。'),('S0305','在1706到1711年间，这个出版社印制了大概九种书。')]),
 F('birth_death','生卒年不详',[('S0305','（Abd Allah Zakhir，生卒年不详）')]),
 F('research_boundary','本卡只记其字模与出版社，不记其宗教著述',[('S0305','他放弃了最初的字模，又制作了两种新字模')],'inferred','来源只述字模'),
]))

# 28 克罗姆博格
units.append(U('person','entrepreneur','subject','person-cromberger-ch06','雅各布·克罗姆博格','在塞维利亚设厂并取得墨西哥印刷特权的德国印刷匠。本卡只记来源所述。',[
 F('name_original','Jacob Cromberger',[('S0235','雅各布·克罗姆博格（Jacob Cromberger，出生年不详—1528年）')]),
 F('professional_roles','印刷匠；印刷企业家',[('S0235','是一位活跃于西班牙的德国印刷匠')]),
 F('major_works','1502年在塞维利亚成立出版社；从西班牙国王获得在墨西哥印刷的特权',[('S0235','1502年他在塞维利亚（Seville）成立了一家出版社。'),('S0235','因此他从西班牙国王那里获得在墨西哥印刷的特权')]),
 F('birth_death','出生年不详—1528年',[('S0235','（Jacob Cromberger，出生年不详—1528年）')]),
 F('research_boundary','本卡只记其塞维利亚与墨西哥布局，不记其全部印本',[('S0235','他的儿子康望（出生年不详—1540年）管理印刷企业')],'inferred','来源只述家族经营'),
]))

# 29 Vaybertayts
units.append(U('term','typeface','subject','term-vaybertayts-ch06','Vaybertayts','一种行书希伯来文字体，用于印制意第绪语读物。本条只记来源所述。',[
 F('term_original','Vaybertayts',[('S0239','Vaybertayts，一种行书希伯来文字体')]),
 F('term_zh','为妇女提供可理解的一些东西',[('S0239','字面意思为“为妇女提供可理解的一 些东西”')]),
 F('definition','一种行书希伯来文字体，用来印制为妇女提供的意第绪语读物',[('S0239','Vaybertayts，一种行书希伯来文字体'),('S0239','人们用它来印制一些为妇女提供的意第绪语（Yiddish）读物')]),
 F('scope_note','本条指来源所列布拉格、安特卫普、莱顿等希伯来文印刷中心所用字体',[('S0239','安特卫普、比利时和荷兰的莱顿市也发展成为希伯来文的印刷中心。')],'inferred','来源列举中心'),
 F('term_type','字体',[('S0239','一种行书希伯来文字体')],'inferred','依来源分类'),
 F('research_boundary','本条只记字体名称与用途，不记其字形谱系',[('S0239','这种语言是以中古高地德语(Middle High German)为基础的一种方言')],'inferred','来源只述语言背景'),
]))

# 本地校验
err=[]
for u in units:
    for f in u['fields']:
        qn=norm_text(''.join(c['quote'] for c in f['evidence']))
        for num in re.findall(r'\d{3,}',f['value']):
            if num not in qn: err.append((u['id'],f['key'],'数字',num))
        for c in f['evidence']:
            if norm_text(c['quote']) not in norm_text(B[c['block']]['text']):
                err.append((u['id'],f['key'],'引文',c['block'],c['quote'][:40]))
print('单元',len(units),'本地校验问题',len(err))
for e in err: print(e)
if not err:
    p='sources/2026-design-history-ch06-renaissance-ottoman/extract/batch-04.json'
    json.dump({'doc_id':'2026-design-history-ch06-renaissance-ottoman','batch':'batch-04','units':units},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)
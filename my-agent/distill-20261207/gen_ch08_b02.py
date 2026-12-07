import json, sys, re
sys.path.insert(0,'tools')
from pipeline import norm_text

DOC='2026-design-history-ch08-industrial-revolution'
B={json.loads(l)['id']:json.loads(l)['text'] for l in open(f'sources/{DOC}/blocks.jsonl',encoding='utf-8')}

def F(key,value,quotes,state='stated',basis=None,scope=None):
    d={'key':key,'value':value,'state':state}
    if basis: d['basis']=basis
    if scope: d['scope']=scope
    d['evidence']=[{'block':b,'quote':q} for b,q in quotes]
    return d

def U(t,st,role,id,title,desc,fields,sig='',q=''):
    return {'admission':{'a1':True,'a2':True,'a3':True,'a4':True},'type':t,'sub_type':st,'role':role,
            'id':id,'title':title,'description':desc,'fields':fields,'relations':[],'significance':sig,'questions':q}

U_=[]
# 1 约翰·卡斯隆（英国）
U_.append(U('person','craftsman','subject','person-caslon-ch08','约翰·卡斯隆','英国工业时代第一种字体的创造者，字体设计者。本卡只记来源所述。',[
 F('name_original','William Caslon',[('S0061','卡斯隆1722年左右设计的具有类似罗马正体字外形的“古体字”')],'inferred','来源以中文名叙述，原名据卡名标注'),
 F('professional_roles','字体设计师',[('S0060','卡斯隆的精力主要放在了字体设计上')]),
 F('major_works','1720年接受第一份字体设计任务创造英阿字体；1722年左右设计古体字；1734年第一份样张',[('S0061','他在1720年接受了第一份字体设计任务，创造出了“英阿字体”（English Arabic font）'),('S0061','卡斯隆1722年左右设计的具有类似罗马正体字外形的“古体字”'),('S0061','1734年，卡斯隆的第一份样张用十四种字号展示了他的罗马正体和斜体字，并以此奠定了自己的声誉。')]),
 F('research_boundary','本卡只记其字体设计，不记其铸造厂经营细节',[('S0060','卡斯隆的字体应归类于“古体字”（Old Style）')],'inferred','来源集中于字体'),
]))

# 2 古体字
U_.append(U('work','typeface','subject','work-old-style-ch08','古体字','卡斯隆设计的类似早期书法的英文字体。本卡只记来源所述。',[
 F('title_original','Old Style',[('S0060','卡斯隆的字体应归类于“古体字”（Old Style）')]),
 F('object_type','字体',[('S0060','卡斯隆的字体应归类于“古体字”（Old Style）')]),
 F('designers','约翰·卡斯隆',[('S0061','卡斯隆1722年左右设计的具有类似罗马正体字外形的“古体字”')]),
 F('design_date','1722年左右',[('S0061','卡斯隆1722年左右设计的具有类似罗马正体字外形的“古体字”')]),
 F('design_rationale','将英国图书印刷业从早期手工印书的影响中解放出来',[('S0061','卡斯隆1722年左右设计的具有类似罗马正体字外形的“古体字”将英国图书印刷业从早期手工印书的影响中解放出来')]),
 F('materials','',[],'not_found','S0060/S0061 只述字体风格与年代，未写字模材质'),
 F('instance_boundary','本卡指卡斯隆的古体字这一字体，不指某套字模',[('S0060','卡斯隆的字体应归类于“古体字”（Old Style）')],'inferred','来源作字体叙述'),
 F('research_boundary','本卡只记风格、年代与影响，不记各字号',[('S0060','其字体中笔画的粗细区分不是很明显')],'inferred','来源只作风格描述'),
]))

# 3 英阿字体
U_.append(U('work','typeface','subject','work-english-arabic-ch08','英阿字体','卡斯隆1720年创造、用于宗教读物的字体。本卡只记来源所述。',[
 F('title_original','English Arabic font',[('S0061','创造出了“英阿字体”（English Arabic font）')]),
 F('object_type','字体',[('S0061','创造出了“英阿字体”（English Arabic font）')]),
 F('designers','约翰·卡斯隆',[('S0061','他在1720年接受了第一份字体设计任务，创造出了“英阿字体”（English Arabic font）')]),
 F('design_date','1720年',[('S0061','他在1720年接受了第一份字体设计任务')]),
 F('intended_use','基督教知识宣传协会将其用在赞美诗集和《新约全书》中',[('S0061','在各国发行宗教读物的基督教知识宣传协会将其用在了赞美诗集和《新约全书》中。')]),
 F('materials','',[],'not_found','S0061 只述任务与用途，未写字模材质'),
 F('instance_boundary','本卡指英阿字体这一字体，不指某套字模',[('S0061','创造出了“英阿字体”（English Arabic font）')],'inferred','来源作字体叙述'),
 F('research_boundary','本卡只记设计者与用途，不记字形细节',[('S0061','在各国发行宗教读物的基督教知识宣传协会将其用在了赞美诗集和《新约全书》中。')],'inferred','来源未述字形'),
]))

# 4 约翰·巴斯克维尔
U_.append(U('person','craftsman','subject','person-baskerville-ch08','约翰·巴斯克维尔','关注纸张墨水设计排版质量的印刷者。本卡只记来源所述。',[
 F('name_original','John Baskerville',[('S0060','巴斯克维尔的兴趣则在于整个印刷的过程')],'inferred','来源以中文名叙述，原名据图注标注'),
 F('professional_roles','印刷者；字体设计师',[('S0060','巴斯克维尔的兴趣则在于整个印刷的过程；后者因其对纸张、墨水、设计和排版质量的关注而名声斐然。')],'inferred','来源述其印刷关注'),
 F('major_works','改良高光泽白纸和浓厚黑墨水；1763年为剑桥大学刊印大约50册对开本《圣经》',[('S0062','他参与到了印刷流程中的各个步骤，包括高光泽白纸和浓厚黑墨水的改良。'),('S0063','巴斯克维尔在1763年为剑桥大学刊印的大约50册对开本《圣经》被认为是其代表作。')]),
 F('research_boundary','本卡只记其印刷与字体，不记其漆器生意细节',[('S0062','他通过生产日式风格的涂漆和装饰物件获得了利润，并借此开设了自己的出版社。')],'inferred','来源只作背景'),
]))

# 5 巴斯克维尔字体
U_.append(U('work','typeface','subject','work-baskerville-type-ch08','巴斯克维尔字体','被认为处于古体字与现代字体之间的过渡字体。本卡只记来源所述。',[
 F('object_type','字体',[('S0060','巴斯克维尔的字体被认为是“古体字”和现代字体之间的过渡形态。')]),
 F('designers','约翰·巴斯克维尔',[('S0060','巴斯克维尔的兴趣则在于整个印刷的过程')]),
 F('design_rationale','较卡斯隆的更为开放，其作为书法家的早期经历使字体更为优雅',[('S0060','其字体较卡斯隆的更为开放，而且其作为书法家的早期经历也使得其字体更为优雅。')]),
 F('materials','',[],'not_found','S0060 只述字体风格，未写字模材质'),
 F('instance_boundary','本卡指巴斯克维尔字体这一字体，不指某套字模',[('S0060','巴斯克维尔的字体被认为是“古体字”和现代字体之间的过渡形态。')],'inferred','来源作字体叙述'),
 F('research_boundary','本卡只记风格定位，不记各字号',[('S0060','巴斯克维尔的字体被认为是“古体字”和现代字体之间的过渡形态。')],'inferred','来源只作定位'),
]))

# 6 维吉尔田园诗集
U_.append(U('publication','book','subject','publication-virgil-baskerville-ch08','维吉尔田园诗集','巴斯克维尔1757年出版的维吉尔作品。本卡只记来源所述。',[
 F('title_original','Bucolica, Georgica, et Aeneis',[('S0062','即1757年出版的罗马田园诗诗人维吉尔（Virgil）的《牧歌》（Bucolica）、《农事诗集》（Georgica）和《埃涅阿斯纪》（et Aeneis）。')]),
 F('publication_type','诗集',[('S0062','罗马田园诗诗人维吉尔（Virgil）的《牧歌》')]),
 F('year_range','1757年',[('S0062','即1757年出版的罗马田园诗诗人维吉尔')]),
 F('publisher','约翰·巴斯克维尔',[('S0168','图 8.08: 约翰·巴斯克维尔，维吉尔田园诗集'),('S0062','他参与到了印刷流程中的各个步骤')]),
 F('illustrations','在书籍中轴的两侧均匀排版，在行与行之间以及字母周围留出超乎寻常的空白',[('S0062','巴斯克维尔在书籍中轴的两侧均匀排版，在行与行之间以及字母周围留出了超乎寻常的空白（图8.08）。')]),
 F('research_boundary','本卡只记出版年、出版者与版式，不记诗文内容',[('S0062','巴斯克维尔在书籍中轴的两侧均匀排版')],'inferred','来源只作版式描述'),
]))

# 7 剑桥大学圣经
U_.append(U('publication','book','subject','publication-cambridge-bible-ch08','剑桥大学《圣经》','巴斯克维尔1763年刊印的对开本《圣经》。本卡只记来源所述。',[
 F('title_original','《圣经》',[('S0063','巴斯克维尔在1763年为剑桥大学刊印的大约50册对开本《圣经》被认为是其代表作。')]),
 F('publication_type','圣经',[('S0063','对开本《圣经》')]),
 F('year_range','1763年',[('S0063','巴斯克维尔在1763年为剑桥大学刊印的大约50册对开本《圣经》')]),
 F('publisher','约翰·巴斯克维尔',[('S0063','巴斯克维尔在1763年为剑桥大学刊印')]),
 F('contents','大约50册对开本',[('S0063','大约50册对开本《圣经》被认为是其代表作。')]),
 F('research_boundary','本卡只记刊印者、年份与册数，不记经文',[('S0063','他的版面设计简洁明朗')],'inferred','来源只作评价'),
]))

# 8 约翰·贝尔
U_.append(U('person','entrepreneur','subject','person-bell-ch08','约翰·贝尔','1788年宣传更现代字体的出版商和印刷商。本卡只记来源所述。',[
 F('name_original','John Bell',[('S0064','约翰·贝尔（John Bell, 1745—1831年）')]),
 F('professional_roles','出版商；印刷商',[('S0064','出版商和印刷商约翰·贝尔（John Bell, 1745—1831年）')]),
 F('major_works','1788年宣传更现代的字体',[('S0064','而且也正如出版商和印刷商约翰·贝尔（John Bell, 1745—1831年）于1788年所宣传的那样，他们为更现代的字体亦贡献颇多。')]),
 F('birth_death','1745—1831年',[('S0064','（John Bell, 1745—1831年）')]),
 F('research_boundary','本卡只记其宣传现代字体一事，不记其全部出版',[('S0064','卡斯隆和巴斯克维尔的字体设计为英国图书和期刊的大规模出版打下了坚实的基础')],'inferred','来源只作背景'),
]))

# 9 托马斯·比威克
U_.append(U('person','craftsman','subject','person-bewick-ch08','托马斯·比威克','重新发扬木刻雕版术的制版工与插画师。本卡只记来源所述。',[
 F('name_original','Thomas Bewick',[('S0064','托马斯·比威克（Thomas Bewick, 1753—1828年）')]),
 F('professional_roles','制版工；插画师',[('S0064','来自纽卡斯尔的制版工和插画师托马斯·比威克')]),
 F('major_works','发明白线技艺；出版《四足动物通史》与两卷《英国鸟类史》',[('S0158','比威克使用土耳其黄杨木制作雕版，创造了以微型插图为代表的“白线”（white-line）技艺。'),('S0169','他在1790年出版发行了自己的巨著《四足动物通史》（A General History of Quadrupeds），并分别在1797年和1804年出版了两卷《英国鸟类史》（History of British Birds）')]),
 F('birth_death','1753—1828年',[('S0064','（Thomas Bewick, 1753—1828年）')]),
 F('research_boundary','本卡只记其木刻雕版与博物学图书，不记其全部插图',[('S0169','自然主义者，而且在为众多18世纪作者绘制精巧的书籍插图之外')],'inferred','来源只作背景'),
]))

# 10 木刻雕版术
U_.append(U('procedure','printing','subject','procedure-wood-engraving-ch08','木刻雕版术','比威克重新发扬的凸版印刷技术。本条只记来源所述。',[
 F('action_name','木刻雕版术',[('S0064','重新将木刻雕版术发扬光大。')]),
 F('purpose','使整个印刷过程只用在凸起的表面印刷一次',[('S0064','使得整个印刷过程只用在凸起的表面印刷一次')]),
 F('inputs','土耳其黄杨木',[('S0158','比威克使用土耳其黄杨木制作雕版')]),
 F('tools','称为“錾刀”的锋利雕刻工具',[('S0158','即用称为“錾刀”的锋利雕刻工具来处理木头粗糙的根部纹路。')]),
 F('steps','用錾刀处理木头根部纹路；在木板上雕刻纹路',[('S0158','比威克发明了一种技艺，即用称为“錾刀”的锋利雕刻工具来处理木头粗糙的根部纹路。')]),
 F('outputs','以微型插图为代表的白线技艺作品',[('S0158','创造了以微型插图为代表的“白线”（white-line）技艺。')]),
 F('research_boundary','本条只记比威克所用工具与材料，不记各刻版流派',[('S0158','这项技巧相比木刻能够呈现出更精细以及更暗的色调')],'inferred','来源只作比较'),
]))

# 11 白线技艺
U_.append(U('term','technique_name','subject','term-white-line-ch08','白线技艺','比威克创造的微型插图雕刻技艺。本条只记来源所述。',[
 F('term_original','white-line',[('S0158','创造了以微型插图为代表的“白线”（white-line）技艺。')]),
 F('term_zh','白线技艺',[('S0158','创造了以微型插图为代表的“白线”（white-line）技艺。')]),
 F('definition','以微型插图为代表的雕刻技艺，相比木刻能呈现更精细更暗的色调',[('S0158','这项技巧相比木刻能够呈现出更精细以及更暗的色调，并且印制的图案非常接近铜版印刷和钢雕印刷的效果。')]),
 F('scope_note','本条指比威克的白线技艺，不推及其他雕刻法',[('S0158','比威克使用土耳其黄杨木制作雕版')],'inferred','来源特指比威克'),
 F('term_type','technique_name',[('S0158','创造了以微型插图为代表的“白线”（white-line）技艺。')],'inferred','依来源所述技艺'),
 F('research_boundary','本条只记效果特征，不记各作品细节',[('S0158','印制的图案非常接近铜版印刷和钢雕印刷的效果。')],'inferred','来源只作比较'),
]))

# 12 每日新闻
U_.append(U('publication','journal','subject','publication-daily-courant-ch08','《每日新闻》','1702年创刊的英国第一份日报。本卡只记来源所述。',[
 F('title_original','Daily Courant',[('S0171','英国第一份日报是1702年创刊的《每日新闻》（Daily Courant）')]),
 F('publication_type','日报',[('S0171','英国第一份日报是1702年创刊的《每日新闻》')]),
 F('year_range','1702年',[('S0171','英国第一份日报是1702年创刊的《每日新闻》（Daily Courant）')]),
 F('research_boundary','本卡只记其创刊与地位，不记各期内容',[('S0171','而更广为人知且发行时间更久的《泰晤士报》（London Times）则直到1785年才创刊。')],'inferred','来源只作对照'),
]))

# 13 约翰·霍顿
U_.append(U('person','entrepreneur','subject','person-houghton-ch08','约翰·霍顿','报纸和期刊广告发展的创新者。本卡只记来源所述。',[
 F('name_original','John Houghton',[('S0171','约翰·霍顿（John Houghton，生卒年不详）')]),
 F('professional_roles','药剂师；宣传员',[('S0171','作为一名药剂师和宣传员，约翰·霍顿（John Houghton，生卒年不详）是报纸和期刊广告发展的创新者。')]),
 F('major_works','向商人和出版商展示广告作用；大量运用视觉设计引起对广告的关注',[('S0171','他不仅向商人和出版商展示了广告的作用，还大量运用视觉设计来引起对广告的关注。')]),
 F('birth_death','生卒年不详',[('S0171','（John Houghton，生卒年不详）')]),
 F('research_boundary','本卡只记其广告创新，不记其药剂业务',[('S0172','霍顿采用了一些具有视觉冲击效果的表现形式，如首字母下沉一行、首词大写、手指型指向标志和三星号段落标记等。')],'inferred','来源只述广告手法'),
]))

# 14 广告视觉手法
U_.append(U('idea','principle','subject','idea-ad-visual-ch08','广告的视觉手法','霍顿采用首字母下沉、手指标志等视觉冲击形式。本条只记来源所述。',[
 F('idea_statement','霍顿采用首字母下沉一行、首词大写、手指型指向标志和三星号段落标记等具有视觉冲击效果的表现形式',[('S0172','霍顿采用了一些具有视觉冲击效果的表现形式，如首字母下沉一行、首词大写、手指型指向标志和三星号段落标记等。')]),
 F('research_boundary','本条只记来源所列手法，不记各广告客户',[('S0172','书籍印刷商很早就采用了这些方法，但经霍顿的处理后取得了更好的效果。')],'inferred','来源只作比较'),
]))

# 15 沃伦鞋油广告
U_.append(U('work','graphic','subject','work-warren-ad-ch08','沃伦鞋油广告','被称为第一个观点呈现型广告的猫与靴子图片广告。本卡只记来源所述。',[
 F('object_type','广告',[('S0175','广告史学家弗兰克·普利斯布瑞（Frank Presbrey）将沃伦公司的鞋油广告称为第一个“观点呈现型”（idea illustration）广告')]),
 F('designers','乔治·克鲁克山',[('S0179','尔斯·狄更斯（Charles Dickens）小说画插图闻名的插画师乔治·克鲁克山（George Cruikshank, 1792—1878年）绘制了这则广告。')]),
 F('design_rationale','由一张图片和几行打油诗组成，描绘一只猫从闪亮的靴子中看自己倒影',[('S0175','这一广告由一张图片和几行打油诗组成，图片中描绘的是一只猫从闪亮的靴子中看自己倒影的情形。')]),
 F('materials','',[],'not_found','S0175/S0179 只述图片内容与绘制者，未写印刷材质'),
 F('instance_boundary','本卡指沃伦鞋油广告这一则，不推及其他广告',[('S0175','沃伦公司的鞋油广告')],'inferred','来源指单则'),
 F('research_boundary','本卡只记形式、作者与观点，不记后续仿制',[('S0179','这种夸张手法在19世纪广告的视觉和文字修饰策略中十分普遍。')],'inferred','来源只作评价'),
]))

# 16 展示字体
U_.append(U('term','object_type','subject','term-display-type-ch08','展示字体','用以区别于书本字体的新型大字字体。本条只记来源所述。',[
 F('term_original','展示字体',[('S0182','展示字体是一种新型字体，用以区分阅读所用的小型书本字体。')]),
 F('term_zh','展示字体',[('S0182','展示字体是一种新型字体')]),
 F('definition','广告海报要求更大更富创意的字母而产生的新型字体',[('S0182','这促使了展示字体的发展，展示字体是一种新型字体，用以区分阅读所用的小型书本字体。')]),
 F('scope_note','本条指19世纪广告海报所用展示字体，不推及书本字体',[('S0182','即字母应比传统书籍的印刷字体更大且更富创意')],'inferred','来源以书本字体为对照'),
 F('term_type','object_type',[('S0182','展示字体是一种新型字体')],'inferred','依来源所述类别'),
 F('research_boundary','本条只记其产生缘由，不记各字体谱系',[('S0182','首批尝试新字体设计的有几位威廉·卡斯隆过去的学徒')],'inferred','来源只提首批设计者'),
]))

# 17 约瑟夫·杰克逊
U_.append(U('person','craftsman','subject','person-jackson-ch08','约瑟夫·杰克逊','卡斯隆学徒、展示字体早期设计者。本卡只记来源所述。',[
 F('name_original','Joseph Jackson',[('S0182','约瑟夫·杰克逊（Joseph Jackson, 1733—1792 年）')]),
 F('professional_roles','字体设计师',[('S0182','首批尝试新字体设计的有几位威廉·卡斯隆过去的学徒，包括了约瑟夫·杰克逊')],'inferred','来源列为早期设计者'),
 F('major_works','来源只记其为卡斯隆学徒和早期展示字体设计者',[('S0182','首批尝试新字体设计的有几位威廉·卡斯隆过去的学徒，包括了约瑟夫·杰克逊')],'not_found','S0182 未列其具体字体'),
 F('birth_death','1733—1792年',[('S0182','（Joseph Jackson, 1733—1792 年）')]),
 F('research_boundary','本卡只记其学徒身份与字体尝试，不记其全部作品',[('S0192','费金斯是约瑟夫·杰克逊的学徒，他在1792年杰克逊逝世后成立了自己的铸造厂')],'inferred','来源只作衔接'),
]))

# 18 托马斯·科特罗
U_.append(U('person','craftsman','subject','person-cotterell-ch08','托马斯·科特罗','找到沙模铸造两英寸高金属字母方法的字体设计师。本卡只记来源所述。',[
 F('name_original','Thomas Cotterell',[('S0182','托马斯·科特罗（Thomas Cotterell，出生年不详—1785 年）')]),
 F('professional_roles','字体设计师',[('S0182','托马斯·科特罗（Thomas Cotterell，出生年不详—1785 年）')],'inferred','来源列为早期设计者'),
 F('major_works','找到沙模铸造两英寸高金属字母的方法并列入1766年铸造产品目录',[('S0183','科特罗找到了一种沙模铸造两英寸高金属字母的方法，这比卡斯隆和巴斯克维尔的字体大十倍以上。'),('S0183','他将该字体列入1766年出版的铸造产品目录中进行出售。')]),
 F('birth_death','出生年不详—1785年',[('S0182','（Thomas Cotterell，出生年不详—1785 年）')]),
 F('research_boundary','本卡只记其沙模铸造法，不记其全部字体',[('S0183','其他字体设计师采用了科特罗大号字体的方法，设计出更宽、更圆的字体。')],'inferred','来源只作影响'),
]))

# 19 粗黑体
U_.append(U('work','typeface','subject','work-fat-face-ch08','粗黑体','夸张放大粗细线条对比的罗马风格字体。本卡只记来源所述。',[
 F('title_original','Fat Face',[('S0183','粗黑体是一种夸张地放大粗细线条对比的罗马风格字体。')]),
 F('object_type','字体',[('S0183','粗黑体是一种夸张地放大粗细线条对比的罗马风格字体。')]),
 F('design_style','竖线与衬线之间连接处呈现一定的角度',[('S0183','前者呈现一定的角度而后者呈现一定的弧度。')]),
 F('materials','',[],'not_found','S0183 只述字体形态，未写字模材质'),
 F('instance_boundary','本卡指粗黑体这一类字体，不指某套字模',[('S0183','粗黑体是一种夸张地放大粗细线条对比的罗马风格字体。')],'inferred','来源作字体叙述'),
 F('research_boundary','本卡只记形态特征与发明者争议，不记各版本',[('S0183','一般观点认为，罗伯特·索恩（Robert Throne，出生年不详—1820年）在1803年发')],'inferred','来源标明一般观点'),
]))

# 20 文森特·费金斯
U_.append(U('person','craftsman','subject','person-figgins-ch08','文森特·费金斯','铸造埃及体等多种字型的字体铸造者。本卡只记来源所述。',[
 F('name_original','Vincent Figgins',[('S0192','文森特·费金斯（Vincent Figgins, 1766—1844年）')]),
 F('professional_roles','字体铸造者',[('S0192','他在1792年杰克逊逝世后成立了自己的铸造厂')],'inferred','来源述其设厂'),
 F('major_works','1815年样本书首次出现埃及体；1792年成立铸造厂生产罗马字型外文字型及数理符号',[('S0192','第二类印刷字体是粗体拉丁体或埃及体，这在索恩的竞争对手文森特·费金斯（Vincent Figgins, 1766—1844年）1815年的样本书中首次出现。'),('S0192','他在1792年杰克逊逝世后成立了自己的铸造厂，并生产了一系列完整的罗马字型、外文字型以及许多从数学、天文学和其他学科中提取的符号。')]),
 F('birth_death','1766—1844年',[('S0192','（Vincent Figgins, 1766—1844年）')]),
 F('research_boundary','本卡只记其铸造厂与埃及体，不记其全部字型',[('S0192','埃及字体与粗黑体字差异巨大')],'inferred','来源只作比较'),
]))

# 21 埃及体
U_.append(U('work','typeface','subject','work-egyptian-ch08','埃及体','费金斯1815年样本书中首次出现的粗体拉丁体。本卡只记来源所述。',[
 F('title_original','Egyptian',[('S0189','图 8.11：文森特·费金斯，四行十二点字体古埃及语。')]),
 F('object_type','字体',[('S0192','第二类印刷字体是粗体拉丁体或埃及体')]),
 F('design_date','1815年样本书首次出现',[('S0192','这在索恩的竞争对手文森特·费金斯（Vincent Figgins, 1766—1844年）1815年的样本书中首次出现。')]),
 F('design_rationale','据考可能因拿破仑1798—1799年入侵埃及期间得名，反映对埃及文化的狂热追逐',[('S0192','据考可能是拿破仑·波拿巴（Napoleon Bonaparte）1798—1799年入侵埃及期间得名，它有可能反映了其对埃及文化的狂热追逐。')]),
 F('materials','',[],'not_found','S0192 只述字体形态来源，未写字模材质'),
 F('instance_boundary','本卡指埃及体这一类字体，不指某套字模',[('S0192','第二类印刷字体是粗体拉丁体或埃及体')],'inferred','来源作字体叙述'),
 F('research_boundary','本卡只记得名与形态，不记各变体细节',[('S0192','埃及字体有两种变形：一是爱奥尼亚字体')],'inferred','来源只列举变形'),
]))

# 22 无衬线字体
U_.append(U('term','object_type','subject','term-sans-serif-ch08','无衬线字体','19世纪早期仅由无衬线字母构成的字体。本条只记来源所述。',[
 F('term_original','无衬线字体',[('S0219','印刷字体的第三种创新是19世纪早期的无衬线字体，即仅由无衬线的字母构成。')]),
 F('term_zh','无衬线字体',[('S0219','19世纪早期的无衬线字体')]),
 F('definition','仅由无衬线字母构成的字体，1816年以英式埃及体名义出现在卡斯隆样本书中',[('S0219','印刷字体的第三种创新是19世纪早期的无衬线字体，即仅由无衬线的字母构成。'),('S0219','它以英式埃及体的名义出现在1816年威廉·卡斯隆的样本书中')]),
 F('scope_note','本条指19世纪早期无衬线字体，不推及后来的无衬线体系',[('S0219','只有费金斯定义其为无衬线字体并沿用至今，成为使用最广泛的名称。')],'inferred','来源只述命名'),
 F('term_type','object_type',[('S0219','无衬线字体')],'inferred','依来源所述类别'),
 F('research_boundary','本条只记出现时间与命名，不记各版本字形',[('S0219','卡斯隆字母结构匀称且粗细均匀，看起来颇具都市风')],'inferred','来源只作风格描述'),
]))

# 23 托斯卡纳体
U_.append(U('work','typeface','subject','work-tuscan-ch08','托斯卡纳体','衬线于中央处断裂的最华丽新奇字体。本卡只记来源所述。',[
 F('title_original','Tuscan',[('S0220','其中最华丽的当属衬线于中央处断裂的托斯卡纳体（Tuscan）。')]),
 F('object_type','字体',[('S0220','其中最华丽的当属衬线于中央处断裂的托斯卡纳体（Tuscan）。')]),
 F('design_style','衬线于中央处断裂',[('S0220','其中最华丽的当属衬线于中央处断裂的托斯卡纳体（Tuscan）。')]),
 F('distribution','1815年出现在费金斯产品目录，1825年其他主要铸造厂推出仿制版本',[('S0220','早在1815年托斯卡纳体就出现在费金斯的产品目录中，到了1825年其他主要铸造厂也推出各自的仿制版本。')]),
 F('materials','',[],'not_found','S0220 只述字体形态与目录，未写字模材质'),
 F('instance_boundary','本卡指托斯卡纳体这一类字体，不指某套字模',[('S0220','其中最华丽的当属衬线于中央处断裂的托斯卡纳体（Tuscan）。')],'inferred','来源作字体叙述'),
 F('research_boundary','本卡只记形态与流通，不记各版本字形',[('S0220','到了1825年其他主要铸造厂也推出各自的仿制版本。')],'inferred','来源只提仿制'),
]))

# 24 约瑟夫·普利斯特里
U_.append(U('person','scholar','subject','person-priestley-ch08','约瑟夫·普利斯特里','1765年发布第一幅时间线图的科学家和神学家。本卡只记来源所述。',[
 F('name_original','Joseph Priestley',[('S0224','约瑟夫·普利斯特里（Joseph Priestley, 1733—1804 年）')]),
 F('professional_roles','科学家；神学家',[('S0224','科学家和神学家约瑟夫·普利斯特里')]),
 F('major_works','1765年发布第一幅时间线图',[('S0224','在 1765 年取得了突破并发布了第一幅时间线图，该图表的不同栏目中分别呈现出约两千位历史人物的生平。')]),
 F('birth_death','1733—1804年',[('S0224','（Joseph Priestley, 1733—1804 年）')]),
 F('research_boundary','本卡只记其时间线图，不记其科学神学全部著作',[('S0224','用时间线来呈现历史事件的设计在当时还是新奇的想法')],'inferred','来源只述此图'),
]))

# 25 威廉·普莱费尔
U_.append(U('person','scholar','subject','person-playfair-ch08','威廉·普莱费尔','苏格兰启蒙运动产物，数据统计图表发展的重要人物。本卡只记来源所述。',[
 F('name_original','William Playfair',[('S0225','威廉·普莱费尔（William Playfair, 1759—1823年）')]),
 F('professional_roles','作家；绘图员',[('S0225','他曾作为蒸汽机绘图员为詹姆斯·瓦特效力。'),('S0225','大约从1790年开始，普莱费尔的主要职业是作家')]),
 F('major_works','1786年《商业与政治图解》应用柱形统计图；1801年《统计学摘要》应用饼状图；发明扇形图',[('S0225','他在1786年出版的里程碑式作品《商业与政治图解》（Commercial and Political Atlas）中应用了称之为“线性算法”（lineal arithmetic）的柱形统计图'),('S0228','饼状 图，他在1801年的《统计学摘要》（Statistical Breviary）中将其应用于展现土耳其帝国1789年前在亚洲、欧洲和非洲的领土比例，另外还有扇形图。')]),
 F('birth_death','1759—1823年',[('S0225','（William Playfair, 1759—1823年）')]),
 F('research_boundary','本卡只记其图表发明，不记其政治经济全部作品',[('S0225','发表了多部关于政治和经济的作品。')],'inferred','来源只作背景'),
]))

# 26 商业与政治图解
U_.append(U('archive','manuscript','subject','archive-commercial-atlas-ch08','《商业与政治图解》','普莱费尔1786年出版、应用柱形统计图的著作。本卡只记来源所述。',[
 F('title_original','Commercial and Political Atlas',[('S0225','《商业与政治图解》（Commercial and Political Atlas）')]),
 F('doc_type','图解著作',[('S0225','他在1786年出版的里程碑式作品《商业与政治图解》')]),
 F('creators','威廉·普莱费尔',[('S0225','他在1786年出版的里程碑式作品《商业与政治图解》（Commercial and Political Atlas）中应用了称之为“线性算法”（lineal arithmetic）的柱形统计图')]),
 F('date_range','1786年',[('S0225','他在1786年出版的里程碑式作品')]),
 F('content_summary','应用线性算法的柱形统计图表示一定年份中若干国家的进出口情况',[('S0225','用以表示一定年份中若干国家的进出口情况。')]),
 F('extent','将一年的进出口数据绘制成34个柱形，呈现苏格兰与17个贸易伙伴的互动',[('S0225','他将一年的进出口数据绘制成了34个柱形，呈现出苏格兰与17个贸易伙伴的互动情况')]),
 F('research_boundary','本卡只记图表方法，不记全部数据',[('S0225','由于缺乏苏格兰的数据')],'inferred','来源只作背景'),
]))

# 本地校验
err=[]
for u in U_:
    for f in u['fields']:
        qn=norm_text(''.join(c['quote'] for c in f['evidence']))
        for num in re.findall(r'\d{3,}',f['value']):
            if num not in qn: err.append((u['id'],f['key'],'数字',num))
        for c in f['evidence']:
            if norm_text(c['quote']) not in norm_text(B[c['block']]):
                err.append((u['id'],f['key'],'引文',c['block'],c['quote'][:40]))
print('单元',len(U_),'问题',len(err))
for e in err: print(e)
if not err:
    p=f'sources/{DOC}/extract/batch-02.json'
    json.dump({'doc_id':DOC,'batch':'batch-02','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

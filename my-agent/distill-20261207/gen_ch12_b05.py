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

U_.append(U('term','style_name','subject','term-nieuwe-kunst-ch12','荷兰新艺术（Nieuwe Kunst）',
'受荷属东印度视觉图案与蜡染布影响的荷兰新装饰风格。本卡只记来源所述。',[
 F('term_original','Nieuwe Kunst',[('S0118','被称作“新艺术”（Nieuwe Kunst）的荷兰新艺术风格')]),
 F('term_zh','荷兰新艺术',[('S0118','荷兰新艺术风格面貌的地区')]),
 F('definition','荷属东印度文化以视觉图案和形式影响了荷兰新装饰风格的面貌',[('S0118','荷属东印度（the Dutch East Indies），一个以文化形式影响了被称作“新艺术”（Nieuwe Kunst）的荷兰新艺术风格面貌的地区。')]),
 F('scope_note','尤其借用复杂的蜡染布图案与爪哇瓦扬木偶影子戏，1883年阿姆斯特丹殖民地博览会后蜡染图案流行',[('S0118','尤其是复杂的蜡染布图案——爪哇的手工染纺织品和爪哇人的瓦扬（wayang），这是一种木偶影子戏。'),('S0118','蜡染图案在1883年的阿姆斯特丹殖民地博览会（Colonial Exhibition in Amsterdam）后非常流行。')]),
 F('term_type','风格名',[('S0118','荷兰新艺术风格')],'inferred','来源以风格叙述'),
 F('research_boundary','本卡只记风格的文化来源，不写成完整荷兰设计史',[('S0118','一些手工艺人和艺术家用传统的染布技术进行试验，而其他人则寻求简化染制过程以适应于批量化产品。')],'inferred','来源另记技术试验'),
],'来源以殖民文化借用说明荷兰新艺术的独特性。'))

U_.append(U('person','architect' if False else 'designer','context','person-cuypers-ch12','库帕斯',
'荷兰建筑师，设计阿姆斯特丹国立博物馆，运用维欧勒·勒·杜克对形式的理性主义而非装饰。本卡只记来源所述。',[
 F('name_original','P. J. H. Cuypers',[('S0119','库帕斯（P. J. H. Cuypers, 1827—1921年）')]),
 F('birth_death','1827—1921年',[('S0119','库帕斯（P. J. H. Cuypers, 1827—1921年）')]),
 F('professional_roles','建筑师',[('S0119','荷兰建筑师不像装饰艺术家那样对印度文化感兴趣。库帕斯')]),
 F('major_works','阿姆斯特丹国立博物馆',[('S0119','在1876年至1885年间设计阿姆斯特丹国立博物馆（Amsterdam\'s Rijksmuseum）时')]),
 F('research_boundary','本卡只记其理性主义取向与国立博物馆，不记全部建筑',[('S0119','曾在法国在维欧勒·勒·杜克的指导下学习，运用了维欧勒对于形式方面的理性主义而不是装饰。')],'inferred','来源只作取向说明'),
],'来源以库帕斯说明荷兰建筑师与装饰艺术家的不同取向。'))

U_.append(U('person','designer','subject','person-berlage-ch12','亨德里克·皮塔斯·贝尔拉格',
'荷兰建筑师，1897至1903年设计阿姆斯特丹证券交易所，以结构而非装饰见长，并以社会主义立场关注劳动阶级。本卡只记来源所述。',[
 F('name_original','Hendrik Petrus Berlage',[('S0119','亨德里克·皮塔斯·贝尔拉格（Hendrik Petrus Berlage）')]),
 F('birth_death','1856—1934年',[('S0119','贝尔拉格（Berlage, 1856—1934年）')]),
 F('professional_roles','建筑师',[('S0119','追随着库帕斯，亨德里克·皮塔斯·贝尔拉格')]),
 F('major_works','阿姆斯特丹证券交易所；宾恩会斯工作室',[('S0119','于1897年至1903年间设计的阿姆斯特丹证券交易所（Amsterdam Beurs）'),('S0120','1900年，在证券交易所建设时，他开办了一个名为宾恩会斯（Binnenhuis）的工作室')]),
 F('research_boundary','本卡只记其建筑与家具设计活动，不记全部作品',[('S0119','贝尔拉格自己设计了证券交易所的家具')],'inferred','来源另记家具'),
],'来源称其证券交易所突出建造结构而非装饰。'))

U_.append(U('building','office','subject','building-amsterdam-beurs-ch12','阿姆斯特丹证券交易所',
'贝尔拉格1897至1903年设计的建筑，突出建造结构而非装饰，并由多位艺术家合作完成总体艺术。本卡只记来源所述。',[
 F('original_name','阿姆斯特丹证券交易所（Amsterdam Beurs）',[('S0119','阿姆斯特丹证券交易所（Amsterdam Beurs）')]),
 F('building_type','交易所',[('S0119','于1897年至1903年间设计的阿姆斯特丹证券交易所')]),
 F('location','阿姆斯特丹',[('S0119','于1897年至1903年间设计的阿姆斯特丹证券交易所')]),
 F('designers','亨德里克·皮塔斯·贝尔拉格',[('S0119','亨德里克·皮塔斯·贝尔拉格（Hendrik Petrus Berlage）于1897年至1903年间设计')]),
 F('design_period','1897至1903年',[('S0119','于1897年至1903年间设计')]),
 F('structure_system','突出建造结构而不是装饰',[('S0119','同样突出的是建造结构而不是装饰。')]),
 F('spatial_program','雕塑（兰伯特斯·兹吉）、装饰壁画（扬·托岁普、罗兰·霍斯特）、彩绘玻璃（德肯德仁）及贝尔拉格设计的家具',[('S0119','包括制作雕塑的兰伯特斯·兹吉（Lambertus Zijl, 1866—1947年），绘制装饰壁画的扬·托岁普（Jan Toorop, 1858—1928年）和理查德·尼古拉斯·罗兰·霍斯特'),('S0119','以及设计彩绘玻璃的比利时艺术家安顿·德肯德仁（Anton Derkinderen, 1859—1925年）。'),('S0119','贝尔拉格自己设计了证券交易所的家具')]),
 F('research_boundary','本卡只记设计者与艺术协作，不记施工细节',[('S0119','贝尔拉格（Berlage, 1856—1934年）将建筑看作是一种总体的艺术（Gesamtkunstwerk）')],'inferred','来源另作理念说明'),
],'来源以其为贝尔拉格总体艺术观的体现。'))

U_.append(U('idea','theory','context','idea-berlage-structure-furniture-ch12','贝尔拉格的结构性家具观',
'来源所述贝尔拉格把建筑看作总体艺术，把家具理解为部分组合为坚实整体的结构。本条只记来源所述。',[
 F('idea_statement','贝尔拉格将建筑看作是一种总体的艺术（Gesamtkunstwerk）',[('S0119','贝尔拉格（Berlage, 1856—1934年）将建筑看作是一种总体的艺术（Gesamtkunstwerk）')]),
 F('proponents','亨德里克·皮塔斯·贝尔拉格',[('S0119','贝尔拉格自己设计了证券交易所的家具，并将他的结构方法归纳如下')]),
 F('applications','一件家具包含着将部分组合成一个坚实整体的结构，部分的作用就像镶嵌板的框架',[('S0119','“一件家具包含着将部分组合成一个坚实整体的结构，对于这种结构而言，部分的作用就像是镶嵌板的框架。”')]),
 F('research_boundary','本条只记来源所述结构观，不写成完整建筑理论',[('S0120','作为一名社会主义者，贝尔拉格很注意作为他设计潜在客户的劳动阶级。')],'inferred','来源另记社会立场'),
],'来源以该结构观说明其家具设计要求。'))

U_.append(U('institution','firm','context','institution-binnenhuis-ch12','宾恩会斯工作室',
'贝尔拉格1900年开设的制作朴实便宜家具的工作室，因多方面原因未获成功。本卡只记来源所述。',[
 F('official_name','宾恩会斯（Binnenhuis）',[('S0120','一个名为宾恩会斯（Binnenhuis）的工作室')]),
 F('founded','1900年',[('S0120','1900年，在证券交易所建设时，他开办了一个名为宾恩会斯（Binnenhuis）的工作室')]),
 F('founders','亨德里克·皮塔斯·贝尔拉格',[('S0120','他开办了一个名为宾恩会斯（Binnenhuis）的工作室')]),
 F('production_lines','朴实的便宜家具',[('S0120','以制作朴实的便宜家具')]),
 F('research_boundary','本卡只记工作室目标与结果，不记全部产品',[('S0120','尽管因为多方面原因这个项目并没有成功。')],'inferred','来源只作结果说明'),
],'来源以其说明贝尔拉格社会主义立场与廉价家具实践。'))

U_.append(U('institution','firm','context','institution-van-wisselingh-ch12','凡·韦斯林公司工作室',
'1898年在阿姆斯特丹成立的工作室，为运河沿岸富有市民设计豪华家具和室内。本卡只记来源所述。',[
 F('official_name','凡·韦斯林公司（E. J. Van Wisselingh & Co.）',[('S0120','凡·韦斯林公司（E. J. Van Wisselingh & Co.）的工作室在阿姆斯特丹成立')]),
 F('founded','1898年',[('S0120','在这之前几年的1898年，凡·韦斯林公司（E. J. Van Wisselingh & Co.）的工作室在阿姆斯特丹成立')]),
 F('locations','阿姆斯特丹',[('S0120','的工作室在阿姆斯特丹成立')]),
 F('production_lines','豪华家具和室内',[('S0120','为居住在城市运河沿岸的富有市民设计豪华家具和室内。')]),
 F('key_persons','格瑞特·威尔姆·迪塞霍夫；凯罗尔·阿道夫·莱恩·科柴特；泰多·威尔姆·纽文惠斯',[('S0120','由三位明显与新艺术风格相关的设计师负责：格瑞特·威尔姆·迪塞霍夫（Gerrit Willem Dijsselhof, 1866—1924年）、凯罗尔·阿道夫·莱恩·科柴特（Carol Adolph Lion Cachet, 1864—1945年）和泰多·威尔姆·纽文惠斯（Teodoor Willem Nieuwenhuis, 1866—1951年）。')]),
 F('research_boundary','本卡只记工作室性质与设计者，不记全部室内项目',[('S0120','他们都在库帕斯创建的工业艺术学院')],'inferred','来源另记设计师背景'),
],'来源以其说明荷兰新艺术设计师的训练来源。'))

U_.append(U('publication','book','context','publication-claims-decorative-art-dutch-ch12','《装饰艺术的主张》荷兰语版',
'克兰著作1894年的荷兰语译本，配有迪塞霍夫受蜡染启发设计的封面。本卡只记来源所述。',[
 F('title_original','《装饰艺术的主张》（The Claims of Decorative Art）',[('S0121','瓦尔特·克兰的《装饰艺术的主张》（The Claims of Decorative Art）一书')]),
 F('publication_type','书籍',[('S0121','一书')]),
 F('authors_editors','瓦尔特·克兰',[('S0121','瓦尔特·克兰的《装饰艺术的主张》')]),
 F('year_range','1894年被翻译成荷兰语',[('S0121','该书1894年被翻译成荷兰语')]),
 F('illustrations','装饰性木刻小插图和由迪塞霍夫受蜡染启发所设计的封面',[('S0121','出版时有着装饰性木刻小插图和由迪塞霍夫（Dijsselhof）受蜡 染启发所设计的封面。')]),
 F('research_boundary','本卡只记译本年份与封面，不记全书内容',[('S0121','克兰的社会主义视角在新艺术风格设计师中找到了一位兴趣相投的读者')],'inferred','来源另记影响'),
],'来源以该译本说明英国艺术与手工艺运动对荷兰的影响。'))

U_.append(U('institution','association','context','institution-vank-ch12','荷兰艺术与手工艺协会（V.A.N.K.）',
'1904年成立的协会，推动英国艺术与手工艺运动理想在荷兰的扩散。本卡只记来源所述。',[
 F('official_name','荷兰艺术与手工艺协会（V.A.N.K.）',[('S0121','荷兰艺术与手工艺协会（V.A.N.K.）于1904年成立')]),
 F('founded','1904年',[('S0121','荷兰艺术与手工艺协会（V.A.N.K.）于1904年成立')]),
 F('research_boundary','本卡只记成立年与宗旨，不记全部活动',[('S0121','同样推动了那场英国设计运动理想的扩散。')],'inferred','来源只作宗旨说明'),
],'来源以其为英国设计运动理想在荷兰扩散的推手。'))

U_.append(U('work','graphic','subject','work-salad-oil-poster-ch12','代尔夫特色拉油海报',
'扬·托岁普为代尔夫特色拉油设计的海报，以弯曲的线组合拉长的爪哇木偶人物。本卡只记来源所述。',[
 F('object_type','海报',[('S0123','为代尔夫特色拉油（Delftsche Slaolie）所设计的海报')]),
 F('title_original','代尔夫特色拉油（Delftsche Slaolie）',[('S0123','代尔夫特色拉油（Delftsche Slaolie）')]),
 F('designers','扬·托岁普',[('S0123','由艺术家扬·托岁普（Jan Toorop）为代尔夫特色拉油（Delftsche Slaolie）所设计的海报')]),
 F('design_rationale','生于爪哇并吸收当地文化；以弯曲的线将拉长的爪哇木偶人物组合，可能源于对象征主义的兴趣',[('S0123','他生于爪哇，年轻时就吸收了那里的文化。'),('S0123','他的海报以弯曲的线将拉长的爪哇木偶人物组合起来，这样的方式可能源于他对象征主义的兴趣。')]),
 F('materials','来源未给材料',[],'not_found',scope='来源本段未记材料'),
 F('instance_boundary','本卡指这张海报，不推及托岁普其他作品',[('S0123','为代尔夫特色拉油（Delftsche Slaolie）所设计的海报')],'inferred','来源以单张海报为对象'),
 F('research_boundary','本卡只记构图与文化来源，不记印刷数量',[('S0123','代尔夫特色拉油是特罗普对于神秘主义的兴趣在商业上的罕见表现。')],'inferred','来源另记背景'),
],'来源称其为最为人知的新艺术范例之一。'))

U_.append(U('person','designer','context','person-dijsselhof-ch12','格瑞特·威尔姆·迪塞霍夫',
'荷兰新艺术设计师，受库帕斯工业艺术学院训练，为克兰《装饰艺术的主张》设计蜡染启发封面。本卡只记来源所述。',[
 F('name_original','Gerrit Willem Dijsselhof',[('S0120','格瑞特·威尔姆·迪塞霍夫（Gerrit Willem Dijsselhof, 1866—1924年）')]),
 F('birth_death','1866—1924年',[('S0120','格瑞特·威尔姆·迪塞霍夫（Gerrit Willem Dijsselhof, 1866—1924年）')]),
 F('professional_roles','设计师；书籍设计者',[('S0120','由三位明显与新艺术风格相关的设计师负责：格瑞特·威尔姆·迪塞霍夫'),('S0121','由迪塞霍夫（Dijsselhof）受蜡 染启发所设计的封面')]),
 F('major_works','克兰《装饰艺术的主张》荷兰语版封面',[('S0121','出版时有着装饰性木刻小插图和由迪塞霍夫（Dijsselhof）受蜡 染启发所设计的封面。')]),
 F('research_boundary','本卡只记其书籍设计与 training 背景，不记全部作品',[('S0120','他们都在库帕斯创建的工业艺术学院（Rijksschool voor Kunstnijverheid）中接受过训练')],'inferred','来源只作背景'),
],'来源以其封面说明蜡染图案在书籍设计中的应用。'))

U_.append(U('person','designer','context','person-de-roos-ch12','德·罗斯',
'荷兰书籍设计师，重视字体排印与书页设计胜过封面，舍弃中世纪主义转向现代书籍设计方式。本卡只记来源所述。',[
 F('name_original','Sjoerd H. De Roos',[('S0126','德·罗斯（Sjoerd H. De Roos, 1877—1962年）')]),
 F('birth_death','1877—1962年',[('S0126','德·罗斯（Sjoerd H. De Roos, 1877—1962年）')]),
 F('professional_roles','书籍设计师',[('S0126','一种较少对书进行装饰的方法以德·罗斯（Sjoerd H. De Roos, 1877—1962年）的作品为例')]),
 F('major_works','1903年莫里斯《艺术与社会》荷兰语转译版',[('S0126','他的第一本重要书籍是1903年威廉·莫里斯的《艺术与社会》（Kunst en Maatschappij）的荷兰语转译版。')]),
 F('research_boundary','本卡只记其书籍设计取向，不记全部作品',[('S0126','一些学者把德·罗斯看作是为荷兰现代风格建立基础的书籍设计师。')],'inferred','来源只作评价'),
],'来源以其为荷兰现代书籍设计奠定基础。'))

U_.append(U('idea','principle','context','idea-dutch-book-design-modernity-ch12','荷兰书籍设计的现代转向',
'来源所述德·罗斯受莫里斯高标准影响却舍弃其中世纪主义，转向由罗杰斯、厄普代克和沃克提出的现代方式。本条只记来源所述。',[
 F('idea_statement','德·罗斯舍弃他的中世纪主义，取而代之以一种对于书籍设计而言更为现代的方式',[('S0126','德·罗斯舍弃他的中世纪主义，取而代之以一种对于书籍设计而言更为现代的方式。')]),
 F('proponents','德·罗斯；布鲁斯·罗杰斯；厄普代克；艾莫瑞·沃克',[('S0126','这种方式由美国的布鲁斯·罗杰斯（Bruce Rogers）和乌普代克（D. B. Updike）和英格兰的艾莫瑞·沃克（Emory Walker）提出。')]),
 F('applications','字体排印和书页设计比封面重要；放弃格罗塞体',[('S0126','对他而言，字体排印和书页设计要比封面重要。'),('S0126','这种字体被德·罗斯在后来的设计项目中放弃。')]),
 F('influence','一些学者视其为荷兰现代风格建立基础的书籍设计师',[('S0126','一些学者把德·罗斯看作是为荷兰现代风格建立基础的书籍设计师。')]),
 F('research_boundary','本条只记来源所述转向，不写成完整书籍设计史',[('S0126','尽管受到了莫里斯的高标准的强烈影响')],'inferred','来源只作影响说明'),
],'来源以其说明莫里斯影响在荷兰的现代转化。'))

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
    p=f'sources/{DOC}/extract/batch-05.json'
    json.dump({'doc_id':DOC,'batch':'batch-05','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

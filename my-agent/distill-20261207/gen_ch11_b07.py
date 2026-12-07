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

U_.append(U('person','scholar','context','person-artemis-yagou-ch11','阿特密斯·雅格',
'研究希腊设计史的学者，认为希腊工业直到19世纪60年代后期才起飞。本卡只记来源所述。',[
 F('name_original','Artemis Yagou',[('S0174','阿特密斯·雅格（Artemis Yagou）')]),
 F('professional_roles','希腊设计史研究者',[('S0174','阿特密斯·雅格（Artemis Yagou）认为')],'inferred','来源以研究者身份引用'),
 F('major_works','关于希腊工业起飞时间与手工艺文化的研究',[('S0174','希腊工业直到19世纪60年代后期才开始起飞'),('S0177','如阿特密斯·雅格所指出的，突出的是原材料和手工艺产品。')]),
 F('research_boundary','本卡只记其被本文引用的判断，不记全部著作',[('S0177','如阿特密斯·雅格所指出的')],'inferred','来源只作引用'),
],'来源以她的判断说明希腊工业化起点。'))

U_.append(U('idea','theory','context','idea-greek-late-industrialization-ch11','希腊工业化迟滞的判断',
'来源引雅格所述，希腊工业直到19世纪60年代后期才起飞，此前农业占优势且贫富工具分化极端。本条只记来源所述。',[
 F('idea_statement','希腊工业直到19世纪60年代后期才开始起飞，在此之前并没有工业化或者即使是原始的工业化',[('S0174','阿特密斯·雅格（Artemis Yagou）认为，希腊工业直到19世纪60年代后期才开始起飞，在此之前，并没有工业化或者即使是原始的工业化。')]),
 F('proponents','阿特密斯·雅格',[('S0174','阿特密斯·雅格（Artemis Yagou）认为')]),
 F('applications','农业占优势；富商地主与缺乏工具的农业劳动者分化极端；一小群工匠提供基本需求；富人进口欧洲奢侈品',[('S0174','在整个19世纪，希腊是一个农业占优势的国家，富有的商人及地主与没有什么工具从事农业劳动的人之间分化非常极端。'),('S0174','也有一小群提供人们基本需求的工匠。'),('S0174','富人们从国外尤其是欧洲进口奢侈品。')]),
 F('research_boundary','本条只记来源所述判断，不推及全部希腊经济史',[('S0175','一个例外是希腊高超的造船技艺')],'inferred','来源另记例外'),
],'来源以此说明希腊与欧洲工业化国家的差距。'))

U_.append(U('institution','school','subject','institution-athens-school-arts-ch11','雅典艺术学院',
'1837年在奥森统治时期建立的学院，设工艺系、工业技艺系和美术系。本卡只记来源所述。',[
 F('official_name','雅典艺术学院',[('S0176','一个艺术学院在雅典建立起来')]),
 F('founded','1837年',[('S0176','早在 1837 年，在奥森的第一统治时期，一个艺术学院在雅典建立起来。')]),
 F('locations','雅典',[('S0176','一个艺术学院在雅典建立起来')]),
 F('production_lines','工艺系；工业技艺系；美术系',[('S0176','该学院有三个系：非全日制学生的工艺系、全日制学生的工业技艺系教授冶金、木工、钟表制作和其他方面的课程；一个全日制美术系教授绘画、雕塑和建筑。')]),
 F('research_boundary','本卡只记系科设置与建立年，不记全部教师名录',[('S0176','包括聘请法国曾经跟随画家安格尔学习的艺术家执教油画方面课程。')],'inferred','来源只作师资说明'),
],'来源把该学院列为希腊手工艺文化发展的第一件事。'))

U_.append(U('event','exhibition','context','event-greek-pavilion-1851-ch11','1851年水晶宫希腊馆',
'希腊为1851年伦敦水晶宫展览准备的场馆，突出原材料和手工艺产品并由《伦敦画报》提及。本条只记来源所述。',[
 F('event_type','展览场馆',[('S0177','为1851年伦敦水晶宫展览中的希腊场馆（Greek Pavilion）所做的准备')]),
 F('date_range','1851年',[('S0177','为1851年伦敦水晶宫展览中的希腊场馆（Greek Pavilion）所做的准备')]),
 F('location','伦敦',[('S0177','为1851年伦敦水晶宫展览中的希腊场馆')]),
 F('process','希腊馆突出原材料和手工艺产品；展出教会木雕与十字架雕刻',[('S0177','在希腊馆里，如阿特密斯·雅格所指出的，突出的是原材料和手工艺产品。'),('S0177','在展览的工艺品目录中令人瞩目的是艺术学院教授莱沃伦德·阿加森格罗斯（Reverend Agathangelos，生卒年不详）所做的教会木雕和另一位宗教人士的十字架雕刻，该教会木雕获得一枚金牌。')]),
 F('outputs','教会木雕获得一枚金牌',[('S0177','该教会木雕获得一枚金牌。')]),
 F('result','《伦敦画报》提到雅典艺术学院，视其为博览会推动艺术发展目的的体现',[('S0177','《伦敦画报》也提到了雅典艺术学院，认识到它的存在是为体现博览会推动艺术发展的目的和建立出于此种意图的学校作例证。')]),
 F('research_boundary','本条只记希腊馆展品与评价，不记全部参展国',[('S0177','一边是高度工业化的国家如英国、法国、德国以及美国')],'inferred','来源只作对照背景'),
],'来源以希腊馆说明工业化程度差异与批评家的比较。'))

U_.append(U('event','exhibition','context','event-olympia-national-exhibition-ch11','奥林匹亚国家展览',
'水晶宫之后希腊组织的国家展览，用于推销本国工业、农业和畜牧业产品。本条只记来源所述。',[
 F('event_type','国家展览',[('S0180','被称作奥林匹亚的国家展览的组织')]),
 F('date_range','第一届1859年；随后至1888年又举办四次',[('S0180','第一届是1859年在雅典，随后直到1888年举办了另外四次')]),
 F('location','雅典',[('S0180','第一届是1859年在雅典')]),
 F('cause','水晶宫参展的显著影响',[('S0180','对于尝试工业化的希腊来说，水晶宫的一个显著影响是')]),
 F('process','展览用于推销希腊本国的工业、农业以及畜牧业产品',[('S0180','该展览是为了推销希腊本国的工业、农业以及畜牧业产品。')]),
 F('result','确认希腊能够在欧洲国家中找到自己的位置，对经济现代化有价值',[('S0180','在伦敦参展的另一个结果是确认希腊能够在欧洲国家找到一个自己的位置，这种不定时的成果对于经济现代化而言是有价值的。')]),
 F('research_boundary','本条只记展览目的与时间，不记全部展品',[('S0180','尽管这个国家展最初是想办成年度展的。')],'inferred','来源只作频率说明'),
],'来源以该展览说明水晶宫对希腊工业化的后续影响。'))

U_.append(U('work','typeface','subject','work-didot-greek-type-ch11','迪多特希腊字体',
'迪多特1805年完成的希腊字体，在一个多世纪里成为希腊使用最广泛的字体。本卡只记来源所述。',[
 F('object_type','字体',[('S0183','迪多特完成于1805年的字体')]),
 F('title_original','迪多特希腊字体',[('S0183','迪多特的希腊字体传达出一种结实、开阔的感觉')]),
 F('designers','阿姆布罗伊斯·费曼·迪多特',[('S0183','阿姆布罗伊斯·费曼·迪多特（Ambroise Firmin Didot）')]),
 F('design_rationale','传达结实、开阔的感觉，是手写体特征与后来现代希腊体理性主义特征的中和',[('S0183','如杰瑞·列奥尼达（Gerry Leonidas）所指出的，迪多特的希腊字体传达出一种结实、开阔的感觉，它是手写体特征和后来的现代希腊体理性主义特征的中和（图11.16）。')]),
 F('materials','来源未给材料',[],'not_found',scope='来源本段未记材料'),
 F('instance_boundary','本卡指迪多特1805年完成的字体，不推及巴斯克维尔或波多尼字体',[('S0183','迪多特完成于1805年的字体在至少一个世纪里成为希腊使用最为广泛的字体。')],'inferred','来源以单一字体为对象'),
 F('research_boundary','本卡只记来源所述风格评价，不记全部字模',[('S0183','迪多特对希腊有着很深的热爱，训练了一名希腊印刷工')],'inferred','来源另记背景'),
],'来源称其在至少一个世纪里是希腊使用最广泛的字体。'))

U_.append(U('person','craftsman','context','person-didot-ch11','阿姆布罗伊斯·费曼·迪多特',
'设计希腊字体的印刷工人，完成1805年希腊字体并捐印刷机给独立后的希腊。本卡只记来源所述。',[
 F('name_original','Ambroise Firmin Didot',[('S0183','阿姆布罗伊斯·费曼·迪多特（Ambroise Firmin Didot）')]),
 F('professional_roles','印刷工人；字体设计者',[('S0183','许多杰出的印刷工人，尤其是约翰·巴斯克维尔（John Baskerville）、吉姆巴提斯塔·波多尼（Giambattista Bodoni）和阿姆布罗伊斯·费曼·迪多特（Ambroise Firmin Didot）参与设计了希腊字体')]),
 F('major_works','1805年希腊字体',[('S0183','迪多特完成于1805年的字体在至少一个世纪里成为希腊使用最为广泛的字体。')]),
 F('research_boundary','本卡只记其希腊字体与捐赠，不记全部印刷事业',[('S0183','将他的第一批印刷机之一捐献给了独立战争之后的希腊供其使用。')],'inferred','来源只作捐赠说明'),
],'来源称其字体是手写体与现代希腊理性主义的中和。'))

U_.append(U('publication','book','context','publication-garamond-greek-type-ch11','加拉蒙希腊字体',
'16世纪40年代加拉蒙以希腊书吏手迹刻出的三个尺寸希腊字体，主导希腊字体设计至18世纪。本条只记来源所述。',[
 F('title_original','加拉蒙希腊字体',[('S0182','克洛德·加拉蒙（Claude Garamond）以另外一位希腊书吏的手迹为基础进行设计，于16世纪40年代刻出了一种三个尺寸的希腊字体。')],'inferred','来源未给独立题名'),
 F('publication_type','字体样本',[('S0182','刻出了一种三个尺寸的希腊字体')],'inferred','来源以字体为对象'),
 F('year_range','16世纪40年代',[('S0182','于16世纪40年代刻出了一种三个尺寸的希腊字体')]),
 F('authors_editors','克洛德·加拉蒙',[('S0182','克洛德·加拉蒙（Claude Garamond）')]),
 F('research_boundary','本卡只记字体来源与主导期，不记全部字模',[('S0182','加拉蒙字体主导着希腊字体设计，一直延续到18世纪。')],'inferred','来源只作时期说明'),
],'来源把它列为阿尔丁字体精神的后继。'),)

U_.append(U('publication','journal','context','publication-ephemeris-ch11','《新闻》（Ephemeris）',
'1790年出现的第一份希腊文报纸，出版于维也纳而非奥斯曼帝国统治的希腊地区。本卡只记来源所述。',[
 F('title_original','《新闻》（Ephemeris）',[('S0184','第一份希腊文报纸《新闻》（Ephemeris）')]),
 F('publication_type','报纸',[('S0184','第一份希腊文报纸')]),
 F('year_range','1790年',[('S0184','出现于1790年')]),
 F('place','维也纳',[('S0184','尽管它出版于维也纳而不是多数希腊人生活的奥斯曼帝国')]),
 F('research_boundary','本卡只记刊名、年份与出版地，不记全部期号',[('S0184','系统化印刷直到独立战争时才在希腊开始采用。')],'inferred','来源另作印刷背景'),
],'来源以其说明希腊启蒙思想在海外印刷的传播。'))

U_.append(U('publication','journal','context','publication-hellenikos-tachydromos-ch11','《希腊邮报》',
'1836年起一周两期的双语报纸，包含一些最早的报纸广告。本卡只记来源所述。',[
 F('title_original','《希腊邮报》（Hellenikos Tachydromos）',[('S0194','《希腊邮报》（Hellenikos Tachydromos）')]),
 F('publication_type','报纸',[('S0194','许多报纸是双语的')],'inferred','来源以报纸叙述'),
 F('year_range','1836年起一周两期',[('S0194','起初在1836年是一周两期')]),
 F('contents','包含一些最早的报纸广告',[('S0194','包含一些最早的报纸广告。')]),
 F('research_boundary','本卡只记刊名、刊期与广告，不记全部期号',[('S0194','其中的大部分是简单的宣告')],'inferred','来源另记广告内容'),
],'来源以该报说明希腊早期报纸广告的出现。'))

U_.append(U('idea','principle','context','idea-greek-newspaper-advertising-ch11','希腊早期报纸广告',
'来源所述19世纪希腊报纸广告从简单文字告白到加入边界、装饰和插图的发展。本条只记来源所述。',[
 F('idea_statement','这些广告的设计受流行的维多利亚风格的影响，尽管他们在尝试装饰时起初是很温和的',[('S0194','如同玛利亚·尼古拉斯（Maria Nicholas）所展示出来的，这些广告的设计受流行的维多利亚风格的影响，尽管他们在尝试装饰时起初是很温和的。')]),
 F('proponents','玛利亚·尼古拉斯',[('S0194','如同玛利亚·尼古拉斯（Maria Nicholas）所展示出来的')]),
 F('applications','大部分广告只是方块形的文字稿件；19世纪40年代起一些广告出现边界和不同画家的装饰',[('S0194','大部分广告只是方块形的文字稿件，虽然从19世纪40年代开始，一些广告出现了边界和不同画家的装饰。')]),
 F('influence','第一份印刷插图广告的报纸是1864年的《黎明》，推动插图运用迅速增长',[('S0195','希腊第一份印刷插图广告的报纸是1864年的《黎明》（Auge），它推动了支持方块文字稿件的插图运用的迅速增长。')]),
 F('research_boundary','本条只记来源所述广告形式演变，不写成完整广告史',[('S0195','这种方式在19世纪后期达到了顶峰。')],'inferred','来源只作时期说明'),
],'来源以木刻、尺子、字体、边界和空白等元素说明广告视觉设计。'))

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
    p=f'sources/{DOC}/extract/batch-07.json'
    json.dump({'doc_id':DOC,'batch':'batch-07','units':U_},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p)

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

U_.append(U('term','style_name','subject','term-jugendstil-ch12','青年风格（Jugendstil）',
'德国人的新艺术风格，名称取自慕尼黑文学杂志《青年》。本卡只记来源所述。',[
 F('term_original','Jugendstil',[('S0146','为“青年风格”（Jugendstil），相当于德国人的新艺术风格（Art Nouveau），做好了准备')]),
 F('term_zh','青年风格',[('S0146','为“青年风格”（Jugendstil），相当于德国人的新艺术风格（Art Nouveau），做好了准备')]),
 F('definition','相当于德国人的新艺术风格（Art Nouveau）',[('S0146','相当于德国人的新艺术风格（Art Nouveau），做好了准备')]),
 F('scope_note','运动的名字取自首次出版于1896年的慕尼黑文学杂志《青年》（Jugend）',[('S0148','该运动的名字取自首次出版于1896年的慕尼黑的文学杂志《青年》（Jugend）')]),
 F('term_type','风格名',[('S0146','德国人的新艺术风格')],'inferred','来源以风格指称'),
 F('research_boundary','本卡只记名称来源与所指风格，不记德国新艺术全部形态',[('S0146','在 1873 至 1913 年间，德国迅速成长为一支产业力量')],'inferred','来源另记产业背景'),
],'来源以命名史把德国新艺术与杂志出版关联起来。'))

U_.append(U('publication','journal','subject','publication-jugend-ch12','《青年》（Jugend）',
'首次出版于1896年的慕尼黑文学杂志，青年风格由此得名。本卡只记来源所述。',[
 F('title_original','Jugend',[('S0148','首次出版于1896年的慕尼黑的文学杂志《青年》（Jugend）')]),
 F('publication_type','文学杂志',[('S0148','慕尼黑的文学杂志《青年》（Jugend）')]),
 F('year_range','1896年首次出版',[('S0148','该运动的名字取自首次出版于1896年的慕尼黑的文学杂志《青年》（Jugend）')]),
 F('authors_editors','乔治·赫斯创办并任编辑',[('S0148','该杂志 由艺术家和哲学家乔治·赫斯（George Hirth, 1841—1916年）创办并任编辑')]),
 F('contents','艺术和文学中的新动向以及精神性主题，如自然崇拜',[('S0148','杂志将其内容奉献给了艺术和文学中的新动向以及精神性主题，如自然崇拜')]),
 F('research_boundary','本卡只记刊名、创办与内容取向，不记各期目录',[('S0148','主要艺术家和插图师有汉斯·克里斯坦森（Hans Christensen, 1866—1945年）')],'inferred','来源另列供稿人'),
],'来源以其为青年风格命名与传播的起点。'))

U_.append(U('person','scholar','actor','person-george-hirth-ch12','乔治·赫斯',
'艺术家和哲学家，《青年》杂志的创办人与编辑。本卡只记来源所述。',[
 F('name_original','George Hirth',[('S0148','艺术家和哲学家乔治·赫斯（George Hirth, 1841—1916年）')]),
 F('birth_death','1841—1916年',[('S0148','艺术家和哲学家乔治·赫斯（George Hirth, 1841—1916年）')]),
 F('professional_roles','艺术家和哲学家；《青年》创办人与编辑',[('S0148','该杂志 由艺术家和哲学家乔治·赫斯（George Hirth, 1841—1916年）创办并任编辑')]),
 F('major_works','创办并主编《青年》',[('S0148','创办并任编辑，杂志将其内容奉献给了艺术和文学中的新动向以及精神性主题')]),
 F('research_boundary','本卡只记其创办与编辑身份，不记全部哲学著述',[('S0148','杂志将其内容奉献给了艺术和文学中的新动向以及精神性主题，如自然崇拜')],'inferred','来源只作内容举例'),
],'来源以其为青年风格命名刊物的主持者。'))

U_.append(U('idea','principle','context','idea-jugend-cover-policy-ch12','《青年》每期更换封面与报头',
'来源所述《青年》每期更换封面、并允许艺术家设计与封面一致的新报头的编辑做法。本条只记来源所述。',[
 F('idea_statement','《青年》杂志每一期的封面都要更换，它允许艺术家设计一个与封面设计相一致的新报头',[('S0148','《青年》杂志每一期的封面都要更换，它允许艺术家设计一个与封面设计相一致的新报头。')]),
 F('context','杂志将内容奉献给艺术和文学中的新动向',[('S0148','杂志将其内容奉献给了艺术和文学中的新动向以及精神性主题，如自然崇拜')]),
 F('applications','主要艺术家和插图师也都非常活跃地从事装饰艺术',[('S0148','他们所有人也都非常活跃地从事装饰艺术')]),
 F('research_boundary','本条只记封面与报头的编辑做法，不推断为所有青年风格刊物的通例',[('S0149','它是第一份记录德国新艺术和文学以与国外类似做法相呼应的杂志')],'inferred','来源另记《潘》的地位'),
],'来源以其说明杂志作为新艺术平面实验载体。'))

U_.append(U('publication','journal','context','publication-pan-ch12','《潘》（Pan）',
'1895年在柏林首次发行的文学杂志，《青年》是对它的呼应。本卡只记来源所述。',[
 F('title_original','Pan',[('S0149','《青年》是对另一份文学杂志《潘》（1895—1900年）的呼应')]),
 F('publication_type','文学杂志',[('S0149','另一份文学杂志《潘》（1895—1900年）')]),
 F('year_range','1895—1900年',[('S0149','《青年》是对另一份文学杂志《潘》（1895—1900年）的呼应')]),
 F('authors_editors','创建人之一是艺术批评家朱尔斯·麦耶-格拉非',[('S0149','创建人之一是艺术批评家朱尔斯·麦耶-格拉非，他在杂志面世不久后去了巴黎')]),
 F('illustrations','以奥托·艾克曼首次做出来的书页边缘小插图为特色',[('S0149','《潘》以新艺术风格的平面艺术家奥托·艾克曼（Otto Eckmann）首次做出来的书页边缘小插图为特色（彩图41）')]),
 F('research_boundary','本卡只记刊名、刊期与平面特色，不记各期目录',[('S0149','《潘》中新的平面装饰和字体为后来主流印刷和书籍设计的发展准备好了道路')],'inferred','来源只作影响评价'),
],'来源以其为德国新艺术平面与字体实验的先行刊物。'))

U_.append(U('person','designer','actor','person-otto-eckmann-ch12','奥托·艾克曼',
'新艺术风格平面艺术家，为《潘》作书页边缘小插图，并设计艾克曼体。本卡只记来源所述。',[
 F('name_original','Otto Eckmann',[('S0148','奥托·艾克曼（Otto Eckmann, 1865—1902年）')]),
 F('birth_death','1865—1902年',[('S0148','奥托·艾克曼（Otto Eckmann, 1865—1902年）')]),
 F('professional_roles','新艺术风格平面艺术家；字体设计者',[('S0149','《潘》以新艺术风格的平面艺术家奥托·艾克曼（Otto Eckmann）首次做出来的书页边缘小插图为特色'),('S0161','艾克曼在他1901年出版的书籍《艾克曼体范例》(Eckmann-Shriftprobe)中进一步传播着他关于字体设计的想法。')]),
 F('major_works','《潘》书页边缘小插图；艾克曼体；《艾克曼体范例》',[('S0149','以新艺术风格的平面艺术家奥托·艾克曼（Otto Eckmann）首次做出来的书页边缘小插图为特色'),('S0149','被称作艾克曼体（图12.16）'),('S0161','艾克曼在他1901年出版的书籍《艾克曼体范例》(Eckmann-Shriftprobe)中进一步传播着他关于字体设计的想法。')]),
 F('research_boundary','本卡只记来源所述平面与字体活动，不记全部绘画作品',[('S0158','与奥理奥勒体相似，艾克曼体不是直接从罗马字体中发展出来的')],'inferred','来源另记字体比较'),
],'来源以其连接《潘》装饰美学与铸造字体。'))

U_.append(U('work','typeface','subject','work-eckmann-typeface-ch12','艾克曼体',
'1900年由鲁哈德斯铸造厂把艾克曼字母表铸成的金属字体。本卡只记来源所述。',[
 F('object_type','字体',[('S0149','将一种艾克曼字母表铸造成金属字体，被称作艾克曼体（图12.16）')]),
 F('designers','奥托·艾克曼',[('S0149','将一种艾克曼字母表铸造成金属字体，被称作艾克曼体（图12.16）')]),
 F('design_date','1900年',[('S0149','1900年，鲁哈德斯铸造厂（Rudhard\'sche Foundry）将一种艾克曼字母表铸造成金属字体')]),
 F('manufacturers','鲁哈德斯铸造厂',[('S0149','1900年，鲁哈德斯铸造厂（Rudhard\'sche Foundry）将一种艾克曼字母表铸造成金属字体')]),
 F('instance_boundary','本卡只记被铸造成金属字体的艾克曼体',[('S0149','将一种艾克曼字母表铸造成金属字体，被称作艾克曼体（图12.16）')],'inferred','来源只记铸造后的字体'),
 F('research_boundary','本卡只记字体身份与铸造，不记后续无衬线字体谱系',[('S0158','尽管艾克曼体相对于正文更适合于书籍、杂志的标题和题头')],'inferred','来源另记字体用途'),
],'来源以其为德国第一种反映现代感性的字体。'))

U_.append(U('institution','firm','context','institution-klingspor-foundry-ch12','鲁哈德斯铸造厂／柯林斯坡铸造厂',
'铸造艾克曼体、后成为柯林斯坡铸造厂的德国字体铸造厂。本卡只记来源所述。',[
 F('official_name','鲁哈德斯铸造厂（Rudhard\'sche Foundry），后为柯林斯坡铸造厂（Klingspor Foundry）',[('S0149','1900年，鲁哈德斯铸造厂（Rudhard\'sche Foundry）将一种艾克曼字母表铸造成金属字体，被称作艾克曼体（图12.16）。该厂厂长为卡尔·柯林斯坡（Karl Klingspor），工厂不久也变成柯林斯坡铸造厂（Klingspor Foundry）。')]),
 F('key_persons','厂长卡尔·柯林斯坡',[('S0149','该厂厂长为卡尔·柯林斯坡（Karl Klingspor）')]),
 F('production_lines','铸造艾克曼字母表与装饰；发布伯恩斯－施密特体',[('S0149','将一种艾克曼字母表铸造成金属字体'),('S0171','随着艾克曼体的成功，卡尔·柯林斯坡决定发布另一种由青年风格设计师设计的字体伯恩斯－施密特体（Behrens-Schrift）')]),
 F('research_boundary','本卡只记来源所述字体铸造活动，不记该厂全部产品目录',[('S0158','除了艾克曼的大写、小写字母表外，铸造厂还铸造了他的一些装饰')],'inferred','来源只作产品线补充'),
],'来源以其说明青年风格字体进入商业铸造。'))

U_.append(U('work','typeface','context','work-boecklin-typeface-ch12','博科林体（Böcklin）',
'由奥托·韦斯特发布、以德国象征主义画家阿诺德·博科林命名的折衷主义字体。本卡只记来源所述。',[
 F('object_type','字体',[('S0162','或许这些字体中传播最为广泛的是博科林体（Böcklin）')]),
 F('designers','奥托·韦斯特',[('S0162','韦斯特亲自设计了这一字体')]),
 F('manufacturers','舍特哲色利·奥托·韦斯特（Schriftgiesserei Otto Weisert）',[('S0162','由斯图加特（Stuttgart）的舍特哲色利·奥托·韦斯特（Schriftgiesserei Otto Weisert）发布的一种折衷主义字体')]),
 F('design_rationale','以德国象征主义画家阿诺德·博科林的名字命名',[('S0162','以德国象征主义画家阿诺德·博科林（Arnold Böcklin）的名字命名')]),
 F('instance_boundary','本卡只记博科林体这一字体产品',[('S0162','或许这些字体中传播最为广泛的是博科林体（Böcklin）')],'inferred','来源只记该字体'),
 F('research_boundary','本卡只记来源所述命名与形式来源，不记全部新奇字体',[('S0162','设计师将比利时和法国新艺术的流畅线条转移到字体上')],'inferred','来源另记形式来源'),
],'来源以其为青年风格字体中传播最广的一例。'))

U_.append(U('work','typeface','context','work-behrens-schrift-ch12','伯恩斯－施密特体（Behrens-Schrift）',
'由建筑师皮特·伯恩斯设计、柯林斯坡决定发布的字体。本卡只记来源所述。',[
 F('object_type','字体',[('S0171','卡尔·柯林斯坡决定发布另一种由青年风格设计师设计的字体伯恩斯－施密特体（Behrens-Schrift）')]),
 F('designers','皮特·伯恩斯',[('S0171','由建筑师皮特·伯恩斯（图12.18）设计')]),
 F('design_rationale','与艾克曼不同，伯恩斯用钢笔写他的字母，探索一种不太流畅的风格',[('S0171','与艾克曼不同，伯恩斯用钢笔写他的字母，探索一种不太流畅的风格')]),
 F('instance_boundary','本卡只记伯恩斯－施密特体这一字体产品',[('S0171','由青年风格设计师设计的字体伯恩斯－施密特体（Behrens-Schrift）')],'inferred','来源只记该字体'),
 F('research_boundary','本卡只记来源所述字体形态与比较，不记伯恩斯全部建筑作品',[('S0171','在用于正文时，伯恩斯－施密特体有一种与威廉·莫里斯的乔叟体相似的稠密感')],'inferred','来源另记字体比较'),
],'来源以其说明青年风格字体的另一种取向。'))

U_.append(U('publication','journal','context','publication-die-insel-ch12','《岛》（Die Insel）',
'以德国与欧洲艺术家作品为主的杂志，繁衍出因色－沃莱革出版公司。本卡只记来源所述。',[
 F('title_original','Die Insel',[('S0171','这些杂志的作品包括《彩色的鸟》（Die Bunte Vogel）和《岛》（Die Insel,')]),
 F('publication_type','杂志',[('S0174','这是一份以德国艺术家')]),
 F('year_range','1899—1902年',[('S0174','1899—1902年）。这是一份以德国艺术家')]),
 F('research_boundary','本卡只记刊名、刊期与性质，不记各期目录',[('S0174','虽然《岛》是一份肤浅出版物')],'inferred','来源只作评价'),
],'来源以其说明杂志向现代书籍出版机构的转化。'))

U_.append(U('institution','publisher','context','institution-insel-verlag-ch12','因色－沃莱革出版公司',
'由《岛》繁衍出的莱比锡出版公司，以设计良好的现代书籍闻名。本卡只记来源所述。',[
 F('official_name','因色－沃莱革（Insel-Verlag）',[('S0174','但它却繁衍出了莱比锡出版公司因色－沃莱革（Insel-Verlag）')]),
 F('production_lines','以设计良好的现代书籍而闻名',[('S0174','该公司以设计良好的现代书籍而闻名')]),
 F('brands','伯恩斯设计的一艘在圆圈里的帆船公司标志',[('S0174','伯恩斯设计了公司的标志，一艘在圆圈里的帆船，该标志被用作封面设计、版权标记、标签和水印')]),
 F('research_boundary','本卡只记来源所述机构与标志，不记全部出版书目',[('S0174','因色－沃莱革公司在早期几年所印刷的主要书籍有弗里德里希·尼采的《查拉图斯特拉如是说》（Also Sprach Zarathustra）')],'inferred','来源另列早期书目'),
],'来源以其说明青年风格向现代书籍设计的延伸。'))

U_.append(U('work','typeface','context','work-stefan-george-schrift-ch12','斯特凡－乔治－思瑞福特体',
'诗人斯特凡·乔治用以出版自己诗集、以无衬线圆形字母为特色的字体。本卡只记来源所述。',[
 F('object_type','字体',[('S0175','他用自己的“斯特凡－乔治－思瑞福特”体出版了几本诗集，这种字体以无衬线的圆形字母为特色')]),
 F('designers','斯特凡·乔治',[('S0175','与法国象征主义运动有关联的诗人斯特凡·乔治（Stefan George, 1868—1933年）以诗音步（poetic meter）、标点和模糊图像进行试验')]),
 F('instance_boundary','本卡只记由奥托·凡·霍顿在柏林的字体铸造厂发布的该字体',[('S0175','该字体于1907年被奥托·凡·霍顿（Otto von Holten）在柏林的字体铸造厂以四点的尺寸发布出来。')],'inferred','来源只记该次发布'),
 F('research_boundary','本卡只记字体身份与发布，不记全部诗集书目',[('S0175','这种字体以无衬线的圆形字母为特色')],'inferred','来源只作字形描述'),
],'来源以其为诗人自造字体的一例。'))

U_.append(U('publication','journal','context','publication-simplicissimus-ch12','《同步画派》（Simplicissimus）',
'1896年首次发行于慕尼黑的讽刺周刊，以幽默插图和政治卡通为特色。本卡只记来源所述。',[
 F('title_original','Simplicissimus',[('S0176','讽刺周刊《同步画派》（Simplicissimus）')]),
 F('publication_type','讽刺周刊',[('S0176','重要的青年风格出版物还包括讽刺周刊《同步画派》（Simplicissimus）')]),
 F('year_range','1896年首次发行',[('S0176','1896年首次发行于慕尼黑，与《青年》杂志同一年')]),
 F('contents','以传统幽默插图和政治卡通为特色，而不是神秘人物或抽象装饰',[('S0176','然而，《同步画派》以传统幽默插图和政治卡通为特色（图12.19），而不是神秘人物或抽象装饰')]),
 F('research_boundary','本卡只记刊名、刊期与内容特色，不记各期目录',[('S0176','其他为《同步画派》绘图的艺术家包括奥乐夫·古尔布朗森（Olaf Gulbrannson, 1873—1958年）')],'inferred','来源另列供稿人'),
],'来源以其说明青年风格出版物中的讽刺取向。'))

U_.append(U('person','designer','actor','person-thomas-theodor-heine-ch12','汤姆斯·西奥多·黑恩',
'《同步画派》联合创办人与主要人物，以图画和促销海报批评社会各阶层。本卡只记来源所述。',[
 F('name_original','Thomas Theodore Heine',[('S0176','汤姆斯·西奥多·黑恩（Thomas Theodore Heine, 1867—1948年）')]),
 F('birth_death','1867—1948年',[('S0176','汤姆斯·西奥多·黑恩（Thomas Theodore Heine, 1867—1948年）')]),
 F('professional_roles','《同步画派》联合创办人；图画与促销海报作者',[('S0176','《同步画派》联合创办人汤姆斯·西奥多·黑恩（Thomas Theodore Heine, 1867—1948年）是杂志背后的主要人物，他的图画和促销海报批评从中产阶级和贵族阶级到军人的所有人')]),
 F('major_works','《同步画派》图画与促销海报',[('S0176','他的图画和促销海报批评从中产阶级和贵族阶级到军人的所有人')]),
 F('research_boundary','本卡只记其在该刊的角色，不记全部绘画与书籍设计',[('S0176','他的合伙人是出版商阿尔伯特·兰根（Albert Langen, 1869—1909年）')],'inferred','来源另记合伙人'),
],'来源以其为《同步画派》讽刺平面风格的代表。'))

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

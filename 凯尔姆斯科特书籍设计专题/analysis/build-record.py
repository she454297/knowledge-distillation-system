import sys,os,json,re,shutil,hashlib,subprocess,datetime,html,zipfile
from pathlib import Path
sys.dont_write_bytecode=True
sys.stdout.reconfigure(encoding='utf-8')
base=Path('D:/知识库/my-agent')
old=base/'distill-20261207'
work=Path('D:/CODEX/2026-12-08/re/work')
outputs=Path('D:/CODEX/2026-12-08/re/outputs')
t=base/'凯尔姆斯科特书籍设计专题'
resume='--resume' in sys.argv
assert resume or not t.exists(), '独立专题目录已存在，禁止覆盖'
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
before=json.loads((t/'verification/original-files-before.json').read_text(encoding='utf-8')) if resume else {str(p.relative_to(base)):sha(p) for p in base.rglob('*') if p.is_file()}
t.mkdir(exist_ok=resume)
def save(p,x):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
save(t/'verification/original-files-before.json',before)
for name in ['tools','registry','templates']:
    if not resume:shutil.copytree(old/name,t/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
deps=old/'supplements/kelmscott-20261208-202320/_dependencies'
if not resume:shutil.copytree(deps,t/'_dependencies',ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
(t/'generated').mkdir(exist_ok=True)
# 仅对独立副本做英文适配，保持原库完全不变。
pipeline=t/'tools/pipeline.py'
txt=(old/'tools/pipeline.py').read_text(encoding='utf-8')
txt,n=re.subn(r'def is_bibliography\(.*?(?=\ndef chunk_text\()', 'def is_bibliography(section, line):\n    # Topic-only adaptation: this primary-source corpus includes an annotated\n    # bibliography as research data; English prose is not reference apparatus.\n    return False\n\n',txt,flags=re.S)
assert n==1
pipeline.write_text(txt,encoding='utf-8')
save(t/'verification/runtime-adaptation.json',{'upstream':str(old/'tools/pipeline.py'),'upstream_sha256':sha(old/'tools/pipeline.py'),'local_sha256':sha(pipeline),'change':'只在本专题副本中取消无中文即书目的启发式；本研究中的注释出版目录为一手研究资料，按正文参与提取。其余类型字段、谓词、证据语法与四道闸沿用原系统。','original_changed':False})
rows=json.loads((work/'printing-paragraphs.json').read_text(encoding='utf-8'))
spec=json.loads((work/'kelmscott_full_specs.json').read_text(encoding='utf-8'))
docid='pg-31596-printing-1902'
sroot=t/'sources'; doc=sroot/docid;doc.mkdir(parents=True,exist_ok=True)
shutil.copy2(work/'printing-31596.html',doc/'capture.html')
save(doc/'paragraph-map.json',rows)
# 保留每段、表格单元、转录注；完整HTML为不可变原始捕获。
raw='# The Art and Craft of Printing — 1902 edition, Gutenberg transcription\n\n'+'\n\n'.join('## P%04d\n\n%s'%(r['i'],r['text']) for r in rows)+'\n'
(doc/'raw.md').write_text(raw,encoding='utf-8')
save(doc/'manifest.json',{'doc_id':docid,'doc_type':'primary-source-edition','title':'The Art and Craft of Printing','citation':'Morris, William, with Emery Walker and S. C. Cockerell. The Art and Craft of Printing. Elston Press, 1902. Project Gutenberg eBook 31596. https://www.gutenberg.org/files/31596/31596-h/31596-h.htm (accessed 2026-12-08).','edition_note':'1902年汇编的电子转录，不能冒充1898年原版扫描。收录创办宗旨、简史、注释书目、《理想的书》、印刷论述及勘误；同一汇编不算多项独立印证。','capture_sha256':sha(doc/'capture.html'),'raw_sha256':sha(doc/'raw.md'),'normalization':'HTML实体解码、移除页码span、空白归一、按HTML段落与表格单元生成P编号；无译写。所有原HTML仍保留。P编号不是印刷页码。Gutenberg许可与页眉保留于完整capture.html，不作为史论知识。','review_method':'AI对照全文转录进行语义核验与字符核验；未核原版页图，未有人类复核。'})
env=dict(os.environ,PYTHONPATH=str(t/'_dependencies'),PYTHONDONTWRITEBYTECODE='1',PYTHONIOENCODING='utf-8')
logs=t/'verification'; logs.mkdir(exist_ok=True)
def run(tool,args,name):
    p=subprocess.run([sys.executable,'-B',str(t/'tools'/tool),*args],env=env,capture_output=True,text=True,encoding='utf-8',errors='replace')
    (logs/(name+'.log')).write_text(p.stdout+'\n'+p.stderr,encoding='utf-8')
    print(name,p.returncode,p.stdout[-500:],flush=True)
    assert p.returncode==0, p.stdout[-1500:]+p.stderr
common=['--doc',docid,'--sources',str(sroot)]
run('pipeline.py',['ingest',*common,'--max-chars','20000'],'ingest')
run('pipeline.py',['mine',*common],'mine')
run('pipeline.py',['prompt',*common,'--max-blocks','1000','--max-chars','500000'],'prompt')
blocks=[json.loads(x) for x in (doc/'blocks.jsonl').read_text(encoding='utf-8').splitlines()]
by_p={}
for b in blocks:
    m=re.search(r'P(\d{4})',b['section'])
    if m and b['kind']!='heading':by_p.setdefault(int(m[1]),[]).append(b)
assert all(len(v)==1 for v in by_p.values()),'正文段落不得被切断'
def ev(i,text=None):
    b=by_p[i][0]; text=rows[i]['text'] if text is None else text
    assert text in b['text'],(i,text)
    chunks=[];start=0
    while start<len(text):
        end=min(start+175,len(text))
        if end<len(text):
            sp=text.rfind(' ',start+20,end)
            if sp>start:end=sp
        q=text[start:end].strip()
        if len(q)<6 and chunks:
            chunks[-1]['quote']+=' '+q
        elif q:chunks.append({'block':b['id'],'quote':q})
        start=end
        while start<len(text) and text[start]==' ':start+=1
    return chunks
def field(k,value,indices,state='stated',basis=None):
    out={'key':k,'value':value,'state':state,'evidence':[e for i in indices for e in ev(i)]}
    if basis:out['basis']=basis
    return out
units=[];assigned={};decisions={};semantic=[]
def add(u,indices,why):
    if u['type']=='person':
        representative={'person-william-morris':('Golden字体设计',22),'person-emery-walker':('The House of the Wolfings的印刷协作，非原著作者',21),'person-ep-prince':('莫里斯字体的字冲雕刻',14)}[u['id']]
        u['fields'].append(field('major_works',representative[0],[representative[1]]))
    if u['type']=='work':
        u['fields'].extend([{'key':'materials','value':'','state':'not_found','scope':'本卡引用段落未提供可独立归属该设计或该份实物的材料信息，不由其他作品外推','evidence':[]},field('instance_boundary','本卡描述来源指明的设计或试印成果，不擅自区分未经独立著录的馆藏实物。',indices,'inferred','依据来源的对象范围，保留设计对象与馆藏实物之间的边界。')])
    u.update(admission={'a1':True,'a2':True,'a3':True,'a4':True},significance='',questions='粗蒸馏版本；AI已对照本次电子转录，未核原版页图，不代表人工核验或独立史料印证。')
    units.append(u)
    for i in indices:assigned.setdefault(i,[]).append(u['id'])
    semantic.append({'id':u['id'],'type':u['type'],'scope_paragraphs':indices,'admission_reason':why,'reviewer':'AI/Codex','method':'逐段读全文、检查主张与引文的语义对应；通过机械字符闸后保留来源所述状态','human_reviewed':False,'external_independence_confirmed':False})
def boundary(value,indices):return field('research_boundary',value,indices,'inferred','由所引来源的对象和版本范围限定，不添加外部史实。')
def idea(slug,title,claim,indices,sub='principle'):
    joint=any(411<=i<=425 for i in indices) and all(i>=411 for i in indices)
    authors=[410] if joint else [394] if any(395<=i<=409 for i in indices) else [10]
    rels=[]
    for who in (['person-william-morris','person-emery-walker'] if joint else ['person-william-morris']):
        rels.append({'predicate':'proposed_by','target':who,'scope':'本次汇编署名文本中的设计主张；不主张首次提出时间','evidence':ev(authors[0])})
    add({'id':'idea-'+slug,'type':'idea','sub_type':sub,'role':'subject','title':title,'description':claim,'fields':[field('idea_statement',claim,indices),field('arguments','；'.join(rows[i]['text'] for i in indices),indices),field('proponents','William Morris; Emery Walker' if joint else 'William Morris',authors),boundary('仅为所引文本中的设计主张或历史评价，不自动视为当代通则、已实施事实或首次发表证明。',indices)],'relations':rels},indices,'可辨识的设计原则或评价框架，作为proposed_by关系端点；跨文本同义项合并在本专题卡，不并入旧库。')
for slug,title,claim,indices,sub in spec['ideas']:idea(slug,title,claim,indices,sub)
# 人物端点在独立库内重建，禁止链接或改写原库人物卡。
for pid,title,name,sub,role,idx in [('person-william-morris','威廉·莫里斯','William Morris','designer','字体设计者',22),('person-emery-walker','埃默里·沃克','Emery Walker','craftsman','具有印刷技术知识的合作者与共同作者',21),('person-ep-prince','E. P. Prince','E. P. Prince','craftsman','字体字冲雕刻执行者',14)]:
    add({'id':pid,'type':'person','sub_type':sub,'role':'actor','title':title,'description':role+'。只登记本专题文献明确支持的贡献与身份。','fields':[field('name_original',name,[idx]),field('professional_roles',role,[idx]),boundary('限定于本来源的书籍生产或论述角色，不从单一合作关系推定雇佣、财务合伙或师承。',[idx])],'relations':[]},[idx],'来源有超出姓名的角色陈述，为设计和主张关系所必需的自然人端点。')
add({'id':'institution-kelmscott-press','type':'institution','sub_type':'publisher','role':'subject','title':'凯尔姆斯科特印刷所','description':'本专题研究的印刷机构；据简史登记起步、制作规模、材料和生产分工。','fields':[field('official_name','KELMSCOTT PRESS',[18]),field('founded','1891年：租用场所并开始试印的活动记录，非工商注册日期',[23]),field('production_capacity','fifty-two works, in sixty-six volumes; besides the two pages of Froissart’s Chronicles',[34]),field('production_lines','书籍、试印样张、邀请函及其他印刷品',[34,161,163]),field('key_persons','William Morris; Emery Walker; E. P. Prince',[22,21,14]),boundary('仅指本次简史中的印刷所，不与同名住宅、庄园或后来的其他印刷机构合并。',[18])],'relations':[]},[18,21,22,23,34,161,163],'有独立名称、生产活动与人员记录，是文献记载关系的机构端点。')
# 字体作为设计对象，不把字号变体混成一张卡。
for slug,title,idx in [('golden','Golden',22),('troy','Troy',24),('chaucer','Chaucer',25)]:
    fs=[field('title_original',title,[idx]),field('object_type','字体设计',[idx]),field('designers','William Morris',[22] if slug=='golden' else [13,10],'inferred','文本作者莫里斯自述其哥特字体设计，简史随后区分Troy与Chaucer。'),field('variants',rows[idx]['text'],[idx]),boundary('只记录该字体设计及来源指明的字号与使用范围，不作为某一馆藏字模的实物记录。',[idx])]
    add({'id':'work-type-'+slug,'type':'work','sub_type':'typeface','role':'subject','title':title+'字体','description':'印刷所使用的字体设计。保留来源中的设计、字号或范本说明，不作精细字形复原。','fields':fs,'relations':[{'predicate':'designed_by','target':'person-william-morris','scope':'莫里斯自述设计及简史的字体归属；与Prince的字冲雕刻分工区分','evidence':ev(22 if slug=='golden' else 13)+ev(10)}]},[idx],'可辨识的字体设计对象，为designed_by关系端点；Golden、Troy、Chaucer按来源区别。')
# 注释目录：一个编号/卷次作为一张粗粒度版本卡；尚不进行跨卷合并。
entries=[r for r in rows if any(x.startswith('item_') for x in r['ids']) and 38<=r['i']<=158]
for pos,r in enumerate(entries):
    i=r['i']; num=next(x[5:] for x in r['ids'] if x.startswith('item_'))
    end=entries[pos+1]['i'] if pos+1<len(entries) else 160
    indices=list(range(i,end))
    first=r['text'];title=re.sub(r'^\d+[a-z]?\.\s*','',r['bold'][0] if r['bold'] else first.split('. ')[1]).strip()
    cid='publication-kp-'+num
    if num=='46':
        # 未完成著作的两页试印，不伪装成已刊专著。
        add({'id':'work-froissart-trial','type':'work','sub_type':'graphic','role':'subject','title':'Froissart两页试印','description':'拟刊Froissart著作留下的试印页，不能算作完整出版著作。','fields':[field('title_original',title,[i]),field('object_type','两页试印样张',[i]),field('design_rationale','；'.join(rows[j]['text'] for j in indices),indices),boundary('仅为拟刊项目的试印页，不将整部拟刊书籍标为已刊。',[i])],'relations':[]},indices,'来源明确为两页试印的平面设计成果，而非完成出版的专著。')
        continue
    if num=='53':indices += list(range(11,18))+list(range(19,36))+[37]+list(range(161,172))+[393]
    fs=[field('title_original',title,[i]),field('publication_type','book',[i],'inferred','注释目录的书籍条目；仅按该次刊行记录建版本卡。'),field('contents','；'.join(rows[j]['text'] for j in indices),indices),boundary('仅指注释目录编号'+num+'对应的刊行版本或分卷；标题沿用原条目，责任者措辞待精整，不将印刷者等同原著作者。',[i])]
    match=re.search(r'(?:Dated|Not dated|Finished)\b.*?(?=\s+(?:Published|Sold|Bound)\b|$)',first)
    if match:fs.append(field('year_range',match[0],[i]))
    else:fs.append({'key':'year_range','value':'','state':'not_found','scope':'本条目录首段没有完整可直接抽取的日期句；不从邻项推年','evidence':[]})
    # 修正原书明确勘误，保留原错年份而不静默覆盖来源。
    if num=='40':
        fs=[f for f in fs if f['key']!='year_range']
        fs.append(field('year_range','June 26, 1896',[435]))
        fs.append(field('editions','本条发行年原印1893；本汇编末尾勘误更正为1896。原文照录保留。',[119,435]))
        indices.append(435)
    rels=[]
    # 印刷所书目明确记载它的字体、机构和制作人员，不以目录归属推断出版者。
    if num=='53':
        for target,idx in [('institution-kelmscott-press',18),('work-type-golden',22),('work-type-troy',24),('work-type-chaucer',25),('person-ep-prince',14),('person-emery-walker',21),('person-william-morris',22)]:
            rels.append({'predicate':'documents','target':target,'scope':'该1898年文献在1902年汇编中的转录内容记载该对象','evidence':ev(idx)})
    add({'id':cid,'type':'publication','sub_type':'book','role':'subject','title':('目录'+num+'：'+title),'description':'凯尔姆斯科特注释书目中的版本记录。保留开本、字体、颜色、发行、装帧及附注的原文细节；尚未精整为逐项中文字段。','fields':fs,'relations':rels},indices,'具有刊行身份与可区分编号/卷次的书籍版本；通过证据记载关系连接专题对象。')
# 汇编自身：承接书目索引、原书勘误和现代转录说明；不把它们冒充莫里斯的论述。
extra=[0,1,2,3,4,5,6,7,8,9,10,17,19,35,36,37,160,162]+list(range(172,394))+list(range(426,466))+[394,410]
extra=[i for i in extra if len(re.sub(r'\s','',rows[i]['text']))>=6]
add({'id':'publication-printing-1902','type':'publication','sub_type':'book','role':'source_document','title':'The Art and Craft of Printing（1902汇编）','description':'本专题的全文来源版本；区分莫里斯自述、Cockerell简史、共同署名文章、原书勘误与现代转录附注。','fields':[field('title_original','The Art And Craft Of Printing',[439]),field('publication_type','book',[439],'inferred','末尾刊记说明该书的印制与销售。'),field('year_range','MDCCCCII',[439]),field('contents','；'.join(rows[j]['text'] for j in extra),extra),boundary('仅为本次汇编的Gutenberg转录版本，不等同此前原版，不将现代转录附注当作历史作者原话。',[439])],'relations':[]},extra,'有明确汇编标题、刊记与版本身份，作为全文来源和勘误记录的证据端点。')
# 每段给出明确归宿，标题与索引不拆成虚增的知识元。
for r in rows:
    i=r['i']
    if i in assigned:decisions[i]={'decision':'承接','cards':list(dict.fromkeys(assigned[i]))}
    elif r['tag'].startswith('h') or i in [10] or len(re.sub(r'\s','',r['text']))<6:decisions[i]={'decision':'不建卡','reason':'标题、索引页码或章节结构；保留定位，不独立拆卡或充当过短引文'}
    else:raise AssertionError(('存在未分析段落',i,r['text'][:100]))
save(t/'analysis/paragraph-dispositions.json',[{'paragraph':'P%04d'%i,**v} for i,v in sorted(decisions.items())])
save(t/'analysis/semantic-reviews.json',semantic)
save(doc/'extract/batch-01.json',{'doc_id':docid,'batch':'batch-01','units':units,'mentions':[]})
save(t/'analysis/extraction-scope.json',{'grain':'全文粗蒸馏；论述按原则合并，注释书目按版本/卷次保留，不逐人名或每个数字扩建卡片','fulltext':'1902年汇编可获取电子转录全文；正文、简史、目录、附注均逐段分配','not_claimed':['Peterson专著全文已处理','1898原版页图核验完成','用户人工核验完成','同一汇编中的文本相互印证构成独立来源'],'deferred_precision':['详细中文译名统一','每种纸张和装帧的独立实体化','跨卷合并','每个历史人物和引用旧书独立建卡']})
if resume and (doc/'rejects.jsonl').exists():shutil.copy2(doc/'rejects.jsonl',logs/'first-pass-rejects.jsonl')
run('pipeline.py',['compose',*common,'--out',str(t/'cards'),'--update'],'compose')
manifest=json.loads((doc/'manifest.json').read_text(encoding='utf-8'))
manifest['coverage_notes']=[{'block':b['id'],'decision':'不建卡','reason':'章节/P段定位结构，不作为独立知识元'} for b in blocks if b['kind']=='heading']
save(doc/'manifest.json',manifest)
run('pipeline.py',['audit',*common,'--out',str(t/'cards')],'audit')
run('adapt.py',['check','--cards',str(t/'cards'),'--sources',str(sroot)],'card-check')
# 独立索引、关系表与逐字段证据核验，不写旧图谱。
cards=list((t/'cards').rglob('*.md'))
assert len(cards)==len(units)
relations=[{'subject':u['id'],**r,'review_status':'AI对照转录；待原版与人工核验'} for u in units for r in u['relations']]
save(t/'index.json',[{'id':u['id'],'title':u['title'],'type':u['type'],'path':'cards/'+u['type']+'/'+u['id']+'.md'} for u in units])
save(t/'relations.json',relations)
save(t/'source-register.json',{'read_fulltext':[{'id':docid,'url':'https://www.gutenberg.org/files/31596/31596-h/31596-h.htm','edition':1902,'independence_group':'Morris-Cockerell-Walker-primary-compilation'}],'comparison_transcription':'早先Marxists Internet Archive《理想的书》转录仅用于差异核对，不计独立历史来源','bibliographic_only':[{'title':'William S. Peterson, The Kelmscott Press (1991)','status':'未获取全文，不纳入全文提取统计'}]})
review=[]
for u in units:
    for f in u['fields']:
        for e in f['evidence']:
            b=next(b for b in blocks if b['id']==e['block'])
            assert e['quote'] in b['text']
        review.append({'card':u['id'],'field':f['key'],'state':f['state'],'quote_count':len(f['evidence']),'character_check':'pass','reviewer':'AI/Codex','semantic_scope':'来源所述及明确推定边界；未把转录的历史评价升级为客观定论','human_reviewed':False})
save(t/'verification/field-review.json',review)
save(t/'verification/known-corrections.json',[
 {'issue':'《乔叟作品集》发行年份','original':'1893','corrected':'1896','basis_paragraphs':['P0119','P0435'],'action':'新库year_range采用勘误，contents保留原印文本，旧卡未改'},
 {'issue':'作品数量和目录编号','finding':'简史称五十二部作品、六十六卷，另有Froissart两页试印；注释目录编号到53并含字母分卷。编号项、作品、卷数不能混计。','basis_paragraphs':['P0034','P0143','P0158'],'action':'版本卡数量仅作为本专题建模产物，不宣称等于历史出版总量'},
 {'issue':'Troy和Chaucer关系','finding':'简史称二者仅字号不同；新库分为两款字体对象，未将Chaucer概括为未经限定的简化版。','basis_paragraphs':['P0025'],'action':'只在新专题记录，不改旧库'},
 {'issue':'合作与合伙','finding':'沃克拒绝财务合伙邀请但持续提供技术建议，不据此创建法律合伙关系。','basis_paragraphs':['P0022'],'action':'不建立partner_of关系'},
 {'issue':'原转录差异','finding':'旧MIA转录有maker与本汇编matter等措辞差异；页边文字和装饰page/book用词也有异文。','action':'以本次完整汇编的可追溯文本为提取底本；不将两个转录网站计为独立史料印证'}])
changed=[n for n,h in before.items() if not(base/n).is_file() or sha(base/n)!=h]
save(t/'verification/original-files-after-check.json',{'checked':len(before),'changed':changed})
assert not changed
result={'target':str(t),'fulltext_editions':1,'paragraph_records':len(rows),'paragraphs_disposed':len(decisions),'cards':len(cards),'type_counts':{k:sum(u['type']==k for u in units) for k in sorted({u['type'] for u in units})},'relations':len(relations),'fields_reviewed':len(review),'quote_character_failures':0,'human_reviewed':0,'original_files_checked':len(before),'original_files_changed':0,'stage':'全文粗蒸馏和AI来源核验完成；尚未精整或核原版页图'}
save(t/'result.json',result)
# 直接可浏览的独立入口，保持简单。
head='<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>凯尔姆斯科特书籍设计专题</title><style>body{font:16px/1.8 system-ui;max-width:1100px;margin:35px auto;padding:20px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #ddd;padding:9px;text-align:left}a{color:#176352}input{font:inherit;width:95%;padding:10px}</style>'
body='<h1>凯尔姆斯科特书籍设计专题</h1><p>独立于原设计史论蒸馏系统；全文粗蒸馏，不作精整。</p><p>'+html.escape(result['stage'])+'</p><p>知识卡 '+str(len(cards))+' 张，关系 '+str(len(relations))+' 条，全文段落/结构记录 '+str(len(rows))+' 项，逐项归宿均已登记；引文字符失败0。旧文件变更0。这里的“核验”为AI对照电子转录，不等于人工核验或原版页图校勘。</p><p>全文范围为1902年《The Art and Craft of Printing》可获取转录，含宗旨、简史、注释出版目录、《理想的书》、印刷论述、勘误及转录附注。表格索引不重复拆卡，试印页不冒充完成出版的书籍；未获取的Peterson专著仅登记。</p><p><a href="analysis/extraction-scope.json">范围与粒度</a> · <a href="verification/known-corrections.json">勘误与核验发现</a> · <a href="verification/original-files-after-check.json">原文件保护核验</a> · <a href="verification/card-check.log">卡片检查</a> · <a href="verification/audit.log">覆盖审计</a> · <a href="sources/'+docid+'/capture.html">原始全文捕获</a></p><input id="q" placeholder="筛选知识卡名称或类型"><table><thead><tr><th>类型</th><th>知识卡</th></tr></thead><tbody>'+''.join('<tr><td>'+u['type']+'</td><td><a href="cards/'+u['type']+'/'+u['id']+'.md">'+html.escape(u['title'])+'</a></td></tr>' for u in units)+'</tbody></table><script>document.getElementById("q").oninput=function(){document.querySelectorAll("tbody tr").forEach(r=>r.hidden=!r.textContent.toLowerCase().includes(this.value.toLowerCase()))}</script></html>'
(t/'专题入口.html').write_text(head+body,encoding='utf-8')
(t/'说明.txt').write_text('先打开 专题入口.html。\n本文件夹为独立专题，原有蒸馏内容未改。\nregistry/templates/tools 为用户系统的独立副本；仅本副本调整英文书目识别，详见 verification/runtime-adaptation.json。\n全文粗蒸馏完成是指本次可获取汇编逐段处理，不意味着所有相关书籍全文已取得。\n核验包括AI语义对照、字符比对、字段和类型校验；无人类核验、未校原版页图。\nsource_backed 等状态由原程序派生，不应当作外部独立印证。\n',encoding='utf-8')
shutil.copy2(work/'build_independent_kelmscott.py',t/'analysis/build-record.py')
save(outputs/'kelmscott-independent-result.json',result)
with zipfile.ZipFile(outputs/'凯尔姆斯科特独立专题.zip','w',zipfile.ZIP_DEFLATED) as z:
    for p in t.rglob('*'):
        if p.is_file() and '_dependencies' not in p.relative_to(t).parts:z.write(p,p.relative_to(t))
print(json.dumps(result,ensure_ascii=False,indent=2))

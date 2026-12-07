# -*- coding: utf-8 -*-
from genlib import G, idea, person, inst, pub, work, event, save

DOC = '2026-design-history-ch03-classical-byzantine'
g = G(DOC)

# ================= batch-01 简介 =================
B1 = [
 idea(g, 'batch-01', 'idea-makers-of-things-ch03', '“器物制造者”的统一身份',
      '希腊文化把建筑师、雕刻家、工程师、陶艺画家与修鞋匠一并归入手艺人（banausoi），不同行业共享同一个社会身份。',
      [('S0003', 'banausoi'), ('S0006', '统一的阶层')], keys=['idea_statement', 'influence']),
 idea(g, 'batch-01', 'idea-contempt-for-crafts-ch03', '对工匠的蔑视',
      '希腊罗马均以体力／脑力之分贬低手艺人；柏拉图称手工劳作压垮身体，普鲁塔克称天分青年不会渴望成为伟大艺术家。',
      [('S0004', '柏拉图在其哲学论著'), ('S0011', '普鲁塔克（Plutarch）曾写道')], keys=['idea_statement', 'critiques']),
 idea(g, 'batch-01', 'idea-invention-as-activity-ch03', '发明作为独立的思想活动',
      '希腊人最早把艺术与科技纳入社会运转的阐释，发明被理解为设计新事物而非改进现有事物的活动；罗马人把工程设计视为发明的一种形式。',
      [('S0007', '发明作为一种设计新事物'), ('S0007', '罗马人把工程设计视为发明的一种形式')], keys=['idea_statement', 'applications']),
 idea(g, 'batch-01', 'idea-roman-law-trade-ch03', '罗马法律体系与统一贸易区',
      '罗马法为帝国境内经济活动提供统一清晰的框架，保护契约与财产、裁决纠纷，使遥远生产中心之间的交换成为可能。',
      [('S0010', '罗马法律体系是市场经济发展')], keys=['idea_statement']),
 idea(g, 'batch-01', 'idea-roman-engineering-priority-ch03', '罗马重工程而轻科学',
      '罗马人把精力投入城镇、桥梁、道路与沟渠，而非科学与哲学；扩张至公元2世纪横跨幼发拉底河到苏格兰。',
      [('S0008', '罗马人把精力更多地投入到城镇')], keys=['idea_statement']),
 idea(g, 'batch-01', 'idea-greek-roman-lead-ch03', '希腊罗马与欧洲其他族群的技术落差',
      '公元前900年至公元476年间希腊罗马是地中海与欧洲最先进文明，其他族群仍以农业与基础工具为主，铁器到公元前11至前8世纪才逐渐传入欧洲。',
      [('S0012', '欧洲其他族群依然将重心放在农业')], keys=['idea_statement']),
]

# ================= batch-02 希腊图像与陶艺 =================
B2 = [
 idea(g, 'batch-02', 'idea-image-over-text-ch03', '图像优先于文本的公共交流',
      '古风与古典早期民众读写能力弱，图像承担公共交流职能；阿里斯托芬、亚里士多德也会参考店铺上方的标示牌图像。',
      [('S0014', '图像比文本扮演着更为重要的角色')], keys=['idea_statement']),
 idea(g, 'batch-02', 'idea-statues-model-behavior-ch03', '雕像以物化形式塑造公共价值',
      '公共雕像与商店标示牌不同，呈现理想化行为，以物化形式树立行为典范，作用类似后世广告的商业化表达。',
      [('S0014', '公共雕像与起着标示商店')], keys=['idea_statement']),
 work(g, 'batch-02', 'work-kylix-ch03', '基里克斯（kylix）水杯',
      '颈短面宽的水杯，雅典赤陶制品；图 3.01 一件约公元前 540 年的杯面绘马厩场景，作者为画家阿玛西斯。',
      [('S0015', '基里克斯（kylix）'), ('S0017', '赤陶基里克斯')], sub='ceramic'),
 person(g, 'batch-02', 'person-exekias-ch03', '埃克塞基亚斯',
      '希腊陶艺家兼画家，在容器上署名，是陶艺与绘画同为一人的例子。',
      [('S0015', '埃克塞基亚斯（Exekias）'), ('S0015', '既是陶艺家也是画家')], sub='craftsman'),
 person(g, 'batch-02', 'person-euphronios-ch03', '欧弗洛尼奥斯',
      '希腊陶器画家，只作画不制器，与制陶者分工。',
      [('S0015', '欧弗洛尼奥斯（Euphronios）')], sub='craftsman'),
 idea(g, 'batch-02', 'idea-vase-painter-craft-ch03', '陶艺画家的双重技艺',
      '陶艺画家既是技师也是艺术家，须与化妆土打交道：烧制前几乎看不清图案，烧制后才显出所需颜色。',
      [('S0019', '器技师，还是一位艺术家')], keys=['idea_statement']),
 idea(g, 'batch-02', 'idea-ceramic-record-public-life-ch03', '陶瓷器皿记录公众生活',
      '陶瓷承担记录公众生活的功能，直到希腊晚期读写普及，书籍才取代它成为记录、保存与传播文化的主要载体。',
      [('S0019', '陶瓷器皿肩负着记录公众生活的功能')], keys=['idea_statement']),
]

# ================= batch-03 希腊家具与机械发明 =================
B3 = [
 work(g, 'batch-03', 'work-kismos-chair-ch03', '克里斯莫斯椅',
      '为居家舒适与美观而设计的新式轻便座椅，从弧形椅背到曲形椅腿比例精巧，公元前5世纪实现规格统一。',
      [('S0021', '克里斯莫斯椅（kismos）'), ('S0022', '克里斯莫斯椅是为了居家舒适')], sub='furniture'),
 idea(g, 'batch-03', 'idea-beauty-separated-from-narrative-ch03', '美与叙事功能的分离',
      '克里斯莫斯椅表明美的观念已同叙事功能分离，设计基于结构元素之间的关系而非仪式性构件，装饰依附于结构，形态趋于流线型。',
      [('S0026', '美的观念已同叙事功能分离开来'), ('S0027', '装饰性元素依附于结构性设计')], keys=['idea_statement', 'influence']),
 work(g, 'batch-03', 'work-x-folding-stool-ch03', 'X 型折叠椅',
      '与埃及早期椅子形制相近的折叠椅，造型简单；据希腊作家记载其轻便或因奴隶需在主人外出时携带。',
      [('S0026', 'X型折叠椅同埃及早期的椅子'), ('S0026', '其轻便的设计可能是由于奴隶')], sub='furniture'),
 person(g, 'batch-03', 'person-philon-ch03', '菲隆（拜占庭）',
      '希腊化时期最著名的发明家之一，引入力学原理并尝试水、空气、风能等新能源，制造齿轮、螺丝与杠杆等基础装置。',
      [('S0028', '拜占庭的菲隆（Philon'), ('S0028', '引入力学基本原理')], sub='engineer'),
 person(g, 'batch-03', 'person-ctesibius-ch03', '特西比乌斯',
      '亚历山大的发明家，撰写第一本关于压缩空气的论著并制造第一台气泵。',
      [('S0028', '特西比乌斯（Ctesibius')], sub='engineer'),
 person(g, 'batch-03', 'person-archimedes-ch03', '阿基米德',
      '以数学家知名，提出机械原理并造出杠杆秤、滑轮组与蜗杆等模型。',
      [('S0028', '阿基米德（Archimedes')], sub='scholar'),
 person(g, 'batch-03', 'person-hero-alexandria-ch03', '亚历山大的希罗',
      '理论家与多产实验者，著有《气体力学》《折光仪》《弹弩》《力学》，描述螺旋压榨机与汽转球等装置。',
      [('S0028', '亚历山大的希罗（Hero'), ('S0028', '《气体力学》（Pneumatics）')], sub='engineer'),
 work(g, 'batch-03', 'work-aeolipile-ch03', '汽转球（希罗引擎）',
      '带底部热源蓄水池与两喷嘴旋转球的装置，蒸汽从喷嘴喷出推动球体转动，被许多学者视为早期蒸汽机。',
      [('S0028', '汽转球（aeolipile'), ('S0030', '汽转球，最初由希罗')], sub='prototype'),
 idea(g, 'batch-03', 'idea-theory-production-separation-ch03', '理论与制造的分离',
      '希腊理论型发明家先构思机械原理再设计设备，与第一代匠人“从直观改进到产品成型”的方式根本不同，可视为早期的设计研究。',
      [('S0032', '在发明史上，理论与产品制造的分离'), ('S0032', '早期的设计研究人员')], keys=['idea_statement', 'influence']),
 idea(g, 'batch-03', 'idea-slave-labor-mechanization-ch03', '奴工与省力机器的争论',
      '希腊古典学者讨论大量奴工是否阻碍省力机器发明；若广泛使用蒸汽、风能、水能设备，可大幅节约劳动力。',
      [('S0034', '省力机器发明')], keys=['idea_statement']),
]

# ================= batch-04 希腊文字与军事技术 =================
B4 = [
 idea(g, 'batch-04', 'idea-greek-alphabet-ch03', '希腊音标字母表',
      '约公元前1000年希腊人采用腓尼基字母并传入周边城邦，把部分辅音变为元音，公元前400年左右编成通用字母表。',
      [('S0038', '早期希腊人采用了腓尼基字母'), ('S0038', '编制了字母表')], keys=['idea_statement', 'context']),
 idea(g, 'batch-04', 'idea-greek-stone-cutters-ch03', '石刻家与对称字母',
      '与陶艺画家、家具制造者同属手艺人阶层的希腊石刻家开发出结构对称的字母，与腓尼基人的粗糙记号相区别。',
      [('S0039', '希腊石刻家开发了结构对称'), ('S0042', '以此与使用粗糙记号的腓尼基人相区别')], keys=['idea_statement', 'context']),
 idea(g, 'batch-04', 'idea-uncials-ch03', '安色尔字体',
      '公元2世纪希腊抄写员创制的圆形文字，书写于莎草纸手稿，成为记录希腊思想的主要形式。',
      [('S0042', '安色尔字体（uncials）')], keys=['idea_statement']),
 idea(g, 'batch-04', 'idea-writing-direction-ch03', '书写方向的改换',
      '希腊人起初如腓尼基人从右到左书写，后调换顺序并率先使用拉丁字母，与希腊罗马起源关联的语言沿用至今。',
      [('S0042', '起初，希腊人像腓尼基人一样从右到左书写')], keys=['idea_statement']),
 idea(g, 'batch-04', 'idea-siege-machines-ch03', '希腊攻城机器',
      '投石器提高弓的投掷能力，龟盾攻城车以轮驱动、以斜置木板护兵，攻城槌借自亚述；这些设备后被罗马采用改进。',
      [('S0035', '龟盾攻城车（tortoise'), ('S0035', '攻城槌')], keys=['idea_statement', 'applications']),
 work(g, 'batch-04', 'work-trireme-ch03', '三排桨座战船',
      '桨手驱动的战船，希腊人在腓尼基与埃及早期设计基础上作出多项革新，是海上生活所系的关键船型。',
      [('S0036', '三排桨座战船(trireme)')], sub='vehicle'),
]

save(g, 'batch-01', B1)
save(g, 'batch-02', B2)
save(g, 'batch-03', B3)
save(g, 'batch-04', B4)

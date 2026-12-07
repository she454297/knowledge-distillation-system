# -*- coding: utf-8 -*-
from genlib import G, idea, person, inst, pub, work, event, save

DOC = '2026-design-history-ch03-classical-byzantine'
g = G(DOC)

# ================= batch-05 罗马工艺品及工程建造 =================
B5 = [
 idea(g, 'batch-05', 'idea-roman-waterpower-ch03', '罗马对水力的自觉开发',
      '2 世纪前半叶直轮水磨在帝国广泛使用，并被用于锯木厂、切割大理石与锻造厂制铁，罗马人比希腊人更有意识地利用水力。',
      [('S0045', '直轮水磨开始在罗马帝国被广泛应用')], keys=['idea_statement']),
 inst(g, 'batch-05', 'inst-roman-armor-workshops-ch03', '罗马装甲工厂',
      '公元前100年前建于锡拉库扎、雷焦等城市的大规模装甲工厂，后迁至靠近金属矿山处，为军队批量供应盾牌、宝剑与头盔。',
      [('S0046', '建造了大规模装甲工厂'), ('S0046', '罗马金工及铁匠忙于军工生产任务')], sub='firm'),
 work(g, 'batch-05', 'work-crosby-garret-helmet-ch03', '克罗斯比·加勒特头盔',
      '带自然主义面具青铜阅兵头盔，面甲形似年轻男性面庞，帽形近弗里吉亚无边便帽，象征从专制中获得自由；断代 1 或 2 世纪。',
      [('S0046', '克罗斯比·加勒特头盔（Crosby Garret Helmet）'), ('S0047', '象征着从专制中获得自由')], sub='metalware'),
 work(g, 'batch-05', 'work-ballista-ch03', '床弩炮与蝎式弩',
      '罗马工程师的弹射器谱系：床弩炮射远程目标，轻弩炮以马车驱动可移动，蝎式弩小巧可单人操作。',
      [('S0048', '床弩炮（ballista）'), ('S0048', '蝎式弩（scorpio）')], sub='tool'),
 idea(g, 'batch-05', 'idea-mold-mass-production-ch03', '模具铸造与批量生产',
      '罗马金属工匠先塑模再制模，铸件经车床反转切割；无论金属或陶瓷，用模具制造器物成为批量生产小件器物的基本方式。',
      [('S0049', '用模具制造器物成了批量生产小件器物的基本方式')], keys=['idea_statement']),
 idea(g, 'batch-05', 'idea-roman-decorative-decline-ch03', '罗马器物转向浮华装饰',
      '罗马陶器未在叙事性画作上取得实质发展，家具也缺乏希腊式美学，转而添加浮华装饰，如青铜雕饰长沙发，预示 18 世纪下半叶洛可可风格。',
      [('S0050', '罗马人更倾向于在家具中添加浮华的装饰'), ('S0050', '这种风格在1500年前就预示着18世纪')], keys=['idea_statement', 'influence']),
 work(g, 'batch-05', 'work-sella-curulis-ch03', '克尔利斯椅',
      '地方法官使用的公务家具，X 型折叠椅，形制类似埃及人与希腊人此前的设计。',
      [('S0051', '克尔利斯椅（sella curulis）')], sub='furniture'),
 idea(g, 'batch-05', 'idea-glass-blowing-ch03', '玻璃吹制技术的发明',
      '公元前1世纪玻璃吹制发明改变罗马手工艺：融化的玻璃由内而外吹胀成器，亦可置入模具塑形，并发展出玻璃切削浮雕。',
      [('S0052', '玻璃吹制技术的发明彻底改变了这一过程'), ('S0052', '罗马人还精通玻璃切削')], keys=['idea_statement', 'applications']),
 work(g, 'batch-05', 'work-portland-vase-ch03', '波特兰花瓶',
      '紫罗兰色双耳瓶，外层覆坚硬白色玻璃并雕出人物画面：一名略倾斜的女性与侧面的几名裸体男性，年代 5—25 年。',
      [('S0052', '波特兰花瓶（Portland Vase）'), ('S0053', '波特兰花瓶，5-25 年')], sub='glass'),
]

# ================= batch-06 罗马标识、海报及字体 =================
B6 = [
 idea(g, 'batch-06', 'idea-roman-shop-signs-ch03', '以图形充当象征性标志',
      '罗马商人把特定图形用作标志传达店肆特点：灌木表示酒馆，山羊指奶制品，拉磨的骡子表示面包师；部分街道名即源于标识。',
      [('S0057', '灌木表示酒馆'), ('S0057', '罗马的一些街道名来源于标识')], keys=['idea_statement', 'context']),
 work(g, 'batch-06', 'work-pompeii-tavern-sign-ch03', '庞贝与赫库兰尼姆的店招',
      '约公元70年酒馆经营者标识绘两名搬运盛酒双耳壶的奴隶；另有酒神巴克斯踩葡萄、持鞋丘比特等手绘标识，或为鞋匠标志。',
      [('S0058', '大约在公元70年'), ('S0058', '带着一双鞋的丘比特')], sub='signage'),
 idea(g, 'batch-06', 'idea-narrative-signage-ch03', '标识的叙事性策略',
      '部分罗马标识把产品嵌入故事或情景：持女士鞋的丘比特联系含情氛围，巴克斯踩葡萄把酒馆同罗马神话相连。',
      [('S0060', '某些标识采用了叙事性策略')], keys=['idea_statement']),
 idea(g, 'batch-06', 'idea-libelli-posters-ch03', 'libelli 海报与早期广告',
      '罗马海报 libelli 由专业书写员写在便笺上张贴于柱上，用于宣传在售地产、公布潜逃债务人、招领失物；庞贝墙上亦有浴室开业、选举与斗剑表演公告。',
      [('S0061', '被称为 libelli 的罗马海报'), ('S0061', '在庞贝废墟中的房屋和商店墙壁上')], keys=['idea_statement', 'applications']),
 idea(g, 'batch-06', 'idea-ordinator-ch03', '“造字师”的排版分工',
      '负责文字排布者称 ordinator，先用画笔在石上画出字母形状，再由石匠雕刻；罗马字母早期即具形式美感，后世纪字体设计师难以超越。',
      [('S0062', '负责文字排布的人员被称为“造字师”（ordinator）')], keys=['idea_statement']),
 idea(g, 'batch-06', 'idea-roman-alphabet-origin-ch03', '罗马字母的源流与字母数',
      '罗马字母经由伊特鲁里亚人取自希腊文字系统，用于书写拉丁语；字母数由 24 减至 23，中世纪再加三个，成今 26 字母。',
      [('S0063', '罗马字母曾被称为库迈字母（Cumaean）'), ('S0068', '这26个字母构成了现今的罗马字母表')], keys=['idea_statement', 'context']),
 idea(g, 'batch-06', 'idea-imperial-inscriptions-ch03', '王室碑文的公共声明功能',
      '公元1至3世纪王室碑文遍及帝国：刻于赞美王权的公共古迹，字母较大且规格不同于私人书写，书写雕刻优美而得以保存。',
      [('S0069', '王室碑文在整个罗马帝国兴起')], keys=['idea_statement']),
 idea(g, 'batch-06', 'idea-capitalis-scripts-ch03', '方形大写与简写大写字体',
      '除古罗马方块大写字母外，罗马人另创方形大写（capitalis quadrata）与简写大写（capitalis rustica），用于非正式交流，见于庞贝与赫库兰尼姆墙上告示。',
      [('S0069', '方形大写字体（capitalis quadrata）')], keys=['idea_statement']),
]

# ================= batch-07 欧洲铁器时代及大迁徙时期 =================
B7 = [
 idea(g, 'batch-07', 'idea-iron-age-periodization-ch03', '欧洲铁器时代的分期',
      '考古学家按器物材质差异把欧洲铁器时代划为前罗马时期与罗马时期，后者反映罗马帝国对日耳曼部族的影响。',
      [('S0071', '前罗马时期和罗马时期'), ('S0074', '罗马铁器时代特指斯堪的纳维亚半岛')], keys=['idea_statement', 'context']),
 idea(g, 'batch-07', 'idea-hallstatt-ch03', '哈尔斯塔特文化',
      '奥地利上奥地利州哈尔斯塔特遗址出土前罗马时期工艺品，铁剑与匕首为死者陪葬；青铜、铁、金制品以容器、头盔、盾牌、马饰为特点，刻复杂曲线与动植物形象。',
      [('S0071', '哈尔斯塔特（Hallstatt）遗址')], keys=['idea_statement']),
 idea(g, 'batch-07', 'idea-la-tene-ch03', '拉坦诺文化',
      '公元前450年至公元1世纪蓬勃发展的铁器文化，后被罗马征服，遗存遍及爱尔兰、英国、法国、西班牙与奥地利；凯尔特人与高卢人属其族群。',
      [('S0072', '拉坦诺（La Tène）文化'), ('S0073', '凯尔特人（Celts）和高卢人（Gauls）')], keys=['idea_statement', 'context']),
 work(g, 'batch-07', 'work-gundestrup-cauldron-ch03', '古讷斯楚普大锅',
      '拉坦诺晚期银制器皿，出土于丹麦希默兰半岛，发源地仍有争议；面板带浮雕，每张有希腊神灵头像与野猪、狗、飞马等动物形象，可溯至公元前1世纪。',
      [('S0073', '古讷斯楚普大锅（Gundestrip Cauldron）')], sub='metalware'),
 idea(g, 'batch-07', 'idea-germanic-iron-age-ch03', '日耳曼铁器时代与民族大迁徙',
      '罗马铁器时代之后为日耳曼铁器时代，亦称欧洲民族大迁徙时期；斯堪的纳维亚出土丹麦划艇与木质货车，战事自罗马衰落绵延至约公元800年。',
      [('S0075', '亦被称为欧洲民族大迁徙时期'), ('S0075', '丹麦划艇和木质货车')], keys=['idea_statement', 'context']),
 idea(g, 'batch-07', 'idea-medieval-divisions-ch03', '中世纪的分期',
      '民族大迁徙与“中世纪早期”重合；中世纪大体由罗马衰落延至约公元1000年，其后为中期（1000—1300年）与后期（1300—1453年），后者与文艺复兴重叠。',
      [('S0076', '中世纪中期（1000—1300年）')], keys=['idea_statement']),
 idea(g, 'batch-07', 'idea-nomad-tool-stagnation-ch03', '游牧族群的工具停滞',
      '好战游牧族群除打磨宝剑、匕首、头盔、盾牌等铁制武器外，工具制造未获大发展；部分族群转而制作玻璃容器，但不关注哲学、科学与艺术。',
      [('S0077', '工具制造未能获得大的发展')], keys=['idea_statement']),
]

# ================= batch-08 拜占庭 =================
B8 = [
 idea(g, 'batch-08', 'idea-byzantium-roman-extension-ch03', '拜占庭作为罗马的延续',
      '只有拜占庭达到可与希腊罗马相匹敌的发展水平：基督教建筑与教会艺术盛行，工程亦受重视，城市延续千年至 1453 年。',
      [('S0079', '只有拜占庭达到了能同希腊和罗马相匹敌'), ('S0081', '基督教建筑与教会艺术在拜占庭同样盛行')], keys=['idea_statement', 'context']),
 event(g, 'batch-08', 'event-byzas-constantinople-ch03', '拜占斯建城与君士坦丁堡更名',
      '公元前667年希腊殖民者以国王拜占斯之名建城，因扼欧亚之间位置成为贸易城市；330年康斯坦丁在此重建皇宫，337年更名君士坦丁堡。',
      [('S0079', '公元前667年，希腊殖民者发现了'), ('S0079', '337年，康斯坦丁大帝去世后')], sub='commission'),
 idea(g, 'batch-08', 'idea-star-crescent-emblem-ch03', '星月市徽',
      '拥有专属市徽的城市不多，拜占庭取星星与新月为标志；该符号可溯至苏美尔时期，在用于拜占庭货币前已见于波斯萨珊王朝硬币。',
      [('S0080', '拜占庭选择将星星和新月作为标志')], keys=['idea_statement']),
 pub(g, 'batch-08', 'pub-mechanike-syntaxis-ch03', '《力学纲要》',
      '菲隆编撰的大型力学著作，旨在把力学一般原理用于军事与民用工程，如修港口、造大炮、建堡垒与制机械玩具。',
      [('S0081', '《力学纲要》（Mechanike Syntaxis）'), ('S0081', '旨在将力学的一般原理用于特定工程中')], sub='book'),
 idea(g, 'batch-08', 'idea-philon-automata-ch03', '菲隆的自动装置',
      '菲隆设想持酒壶的人形自动装置：置杯于左手即触发倾倒并按比例混水；另有水磨、弩链续射装置与盥洗盆自动出水装置。',
      [('S0082', '他还对自动装置感兴趣'), ('S0082', '菲隆依据基础机械原理设想了多种应用方式')], keys=['idea_statement', 'applications']),
]

save(g, 'batch-05', B5)
save(g, 'batch-06', B6)
save(g, 'batch-07', B7)
save(g, 'batch-08', B8)

# 知识元提取 · 2026-design-history-ch02-early-civilization · batch-04

> 本文由 `tools/pipeline.py prompt` 生成，输入块已内嵌，可直接整篇使用。
> 输出只允许一个 JSON 对象，符合 `schema.json`。
> 生成依据：ku-types 0.3.0｜digest 8fee01c54f2f（ku-types／ku-fields／relation-types／value-states 四份注册表算一次指纹；其中任何一份改过，本提示词里的类型、子类、必填字段清单就可能已过期，须重跑 prompt）

## 0 你被允许做什么、禁止做什么

你只被允许说**这些块里写了什么**。块外的一切——你的常识、你对这个人/这件东西已知的其他知识、
别的书上的说法——一律不准进卡，哪怕你确信它是对的。

三条硬约束，违反即整张卡作废（不是提示，是程序会拒绝落盘）：
1. 每条证据必须写成 `[块号]「引文」`，引文从块内**逐字复制**，含原有标点。不许改写、不许拼接两段、不许翻译、不许用省略号跳过中间。
2. 值里出现的**每一个三位以上数字**，都必须在你给的引文里出现过。原文写 1859，你就不能写 1859 年创立于 1860。
3. 来源没直说的，用 `inferred` 并在 `basis` 写推断依据；不要用 `verified`/`stated` 包装你的推测。

## 1 输入块（块号即定位，块内文字即全部事实）

### S0055 · 第 126–126 行 · 埃及

## ·埃及

### S0056 · 第 128–128 行 · 埃及

公元前3100年左右，埃及文明发源于北非尼罗河流域。尽管埃及和苏美尔一样都对肥沃的土地进行精耕细作，但埃及人可耕种的土地比苏美尔人更有限，因此其人口分布更广，其城市的性质也有所不同。这些城市倾向于成为精英型的 仪礼中心，而非居住人口众多的大都市中心。埃及也没有类似于苏美尔的城邦体制。相反，其农村公社经过几个阶段的演变，凝聚形成单一的埃及王朝：公元前3100年至公元前2700年的早期王朝，之后是公元前2700年至公元前1069年间的古王朝、中王朝和新王朝。

### S0057 · 第 130–130 行 · 埃及

埃及经济由国家控制，其统治者是法老。主要的商品是农业产品，剩余的粮食储存在大粮仓中以备未来所需。国家还扶持民用项目、工艺工坊和记录行政经济事务的大型官僚机构。

### S0058 · 第 132–132 行 · 埃及

埃及人进行了大规模的建造活动，其建筑师和工程师设计了不朽的神庙、金字塔、陵墓和方尖碑，许多都有精心绘制的壁画或印刻的铭文。如果没有大量的奴隶完成繁重的建筑劳动，就无法建造出宏伟的建筑。同时，建筑一旦完工就给各式工匠创造了机会，例如画师以及在石头上铭刻图像、象形文字和埃及文字形式字符的雕刻师等。

### S0059 · 第 134–134 行 · 埃及

作为一种文字系统，埃及人并没有采用楔形文字发展成的抽象音标符号。相反，他们设计了一种象形文字系统，希腊人之后称其为“hieroglyphs”，来源于“hieros”（神圣的）和“glyphein”（雕刻）。最早的象形文字可以追溯至公元前3100年左右的第一王朝早期，而已知最晚的象形文字雕刻于公元前394年，远晚于埃及沦为罗马殖民地。埃及人对来世的重视可能也有助于解释他们为何会采取不太实际的方法来发展现世语言，并且利用象形文字来记录、通信、铭刻和进行文学表达，而不是将其发展为与口语对应的书写文字；即使某一些象形文字音形一致，但其他的都是用以描绘生物或物体的象形体。

### S0060 · 第 136–136 行 · 埃及

然而，埃及人发展了一种与苏美尔人相比更实用的记录书写方式。他们创造了一种柔韧的材料来代替苏美尔人笨重的泥板。这种材料是将纸莎草植物编制成薄条带，浸湿后在阳光下晒干，以便胶状的植物汁液将纸莎草条带黏合在一起。“纸莎草纸”（papyrus）得名于同名植物，这种材料发展出一种保存信息的新事物：书。其过渡形式是埃及卷轴，记录员在上面用最早被称为“祭祀体”（hieratic）的流线型象形文字来记录文本。这使得之后出现的更受欢迎且更容易驾驭的书写形式被希腊人称为“世俗体”（demotic）。“Demotic”来源于希腊词语“demos”，含义是“平民”。

### S0061 · 第 138–138 行 · 埃及

埃及人开始将文本和图片组合在一起，意识到图像可以在叙述时对更抽象的象形文字符号进行补充。最著名的埃及卷轴是《死亡之书》（Book of the Dead），它是被放置于死者陵墓之中用来帮助死者在来世渡过难关的一段咒语。《死亡之书》不止有一个版本，因为一些富人委托制作了属于他们自己的抄本。抄写员记录象形文字文本，艺术家用有限的几种有色颜料绘制图片，他们共同制作了这些精美的卷轴。

### S0062 · 第 140–140 行 · 埃及

和之前及同时期的其他社会一样，埃及有大量的工匠制作不同的工艺品，在这之中就有陶器的制作。在古王朝应用陶轮之前，工匠们将黏土片贴敷于木芯上，晒干后移除木芯。大多数陶器都由红棕色黏土制成。在陶壶上，工匠们雕刻或绘制几何图形，内容涉及人物、动物、物件的风格化装饰图案。

### S0063 · 第 142–142 行 · 埃及

埃及也因玻璃制造而闻名。最早的玻璃物品大都是不透明的珠子，在公元前3500年被发现于埃及和美索不达米亚东部，而在美索不达米亚 被发现的玻璃花瓶大约可追溯至公元前1600年左右。公元前1500年左右，埃及工匠在新王朝时期开始时发现了一种生产玻璃壶的特殊方法。然而，玻璃物品的制造被严格限制在雇用了专业玻璃工人的皇家工坊中进行，并不向普通民众提供，只有包括祭司阶层成员在内的埃及上层社会才能委托工坊制造这些物品。在这些物品中，有为富有的客户制造的用于装香水的小瓶子。这些瓶子有的采用了天马行空的形状设计，比如鱼形（彩图2）。

### S0064 · 第 144–144 行 · 埃及

还有的工匠精于家具设计。尽管早期家具被认为在埃及人出现前就已经存在，但他们首先将家中陈设物的制造转变成一种艺术形式。富有的埃及人住在房间众多的大屋中，房内满是木质家具，包括椅子、桌子、床和储物箱。木质头靠用作枕头，有时它们装饰着神明图像，以保护睡眠者免受伤害。

### S0065 · 第 146–146 行 · 埃及

在吉萨大金字塔附近，考古学家发现了属于王后赫特弗瑞丝（Hetepheres）——金字塔的建造者法老基奥普斯（Cheops，译者注：即法老胡夫）母亲的一套家具。发现的碎片包括一个镀金扶手椅，一个轿子或运输用的椅子，一个木制头靠，一张嵌入了踏足板但没有床头板的床，以及放置梳妆用品和珠宝的储物箱等。这些碎片体现了只有最富有的埃及人才能享受到的奢侈和舒适。而住在简单泥房中的穷人只拥有很少的家具，可能有固定的砖制长凳或用于挂衣服的木制墙钉。早在新石器时期建造的民居中就发现了这种固定的长凳。

### S0066 · 第 148–148 行 · 埃及

在王后赫特弗瑞丝生活的第四王朝（公元前2686—公元前2613年）和法老图坦卡蒙（Tutankhamen）统治的新王朝（公元前1333— 公元前1323年）之间的千年时间里，皇室家具的风格基本没有变化。于1922年发现的图坦卡蒙陵墓中满是家具和其他物品。其中值得一提的是他的木质王座，饰以丰富的叙事性绘画（彩图3），椅靠背装饰着华丽灿烂的法老和王后的浮雕象。王座扶手为镂空雕刻的眼镜蛇神的形象，眼镜蛇神两翼尾端装饰着一个铭刻有象形文字的椭圆形，象形文字含义为“上下埃及之王”。在王座扶手前端装饰着狮头和狮腿熊爪，因而也强化了王座拟人化的象征意义。精致的装饰既有叙事性又包含象征性，暗示着它作为国王身份的标志且超越普通人的重要性。这种象征含义是为法老的现世和来世所准备的，埃及人相信在墓中陪葬的东西可用于死后的世界。

### S0067 · 第 150–150 行 · 埃及

中王朝时期，具体是在公元前2040至公元前1674年的某个时间，出现了一种有着独特用途的木质折椅（图2.07）。其设计的独创性体现在由两个交叉相扣的带有弧形支撑面的木质框架组合而成。折凳最有可能用作军官的便椅。从设计的角度讲，它非常重要，原因有以下几点：第一，它是首个可折叠、便于携带的家具；第二，它是发现于图坦卡蒙墓中的折叠床，很可能首次将利用零散空间作为设计的一部分，这里所指的零散空间即框架上弧形支座间的空间。

### S0068 · 第 152–152 行 · 埃及

总体而言，埃及的座椅设计除了一些仪式性的椅子，其高度暗示着所坐人的社会地位外，一般都比较矮。折椅一般是由布或皮一类的材料包覆在支架上的。桌子通常较矮且少见。虽然许多桌子都是四条桌腿，但也有三腿桌。以模拟人腿和动物足部的设计比较普遍，这可能是皇室家具设计中残留的动物象征痕迹。床不是普及性的大众产品，只有富裕人家才有。穷人只能勉强用装 满稻草或羊毛的垫子，要不就直接睡在硬地板上。

### S0069 · 第 154–154 行 · 埃及

从埃及文明各个时期的大量卷轴、壁画和浅浮雕中不难发现家具的普遍性，这告诉我们，家具制造在此时是一个重要的行业。具体的设计者尚不明确，尤其是皇室家具之外的家具设计，但是那些制作家具的人需要掌握许多不同的技能，因而可能有很多不同的工匠参与其中。对于皇室家具来说，需要有木工、雕刻工、镀金工和画师；而对于应用范围更广的家具，则需要熟练掌握木材制造技术的工匠，而雕刻师或画师可能被召唤来添加观赏性或叙事性的装饰。

### S0070 · 第 156–156 行 · 埃及

尽管埃及工匠为满足大众所需生产日常用品，但是他们还专门为富人制作奢侈品，而这种对奢侈品的兴趣很大程度上是源于富人相信这些物件在死后世界也会有用。

### S0071 · 第 158–158 行 · 埃及

> 图版载体行（图片引用或版权署名），不是文字证据，不得作为引文来源，也不要为它建卡。

![](images/55df6bffd7cc75775d4e23c16457b88e37ab4d5fa5ddc01794a425c64d68ec1a.jpg)

### S0072 · 第 162–162 行 · 埃及

图 2.07：图坦卡蒙墓中出土的折叠椅，公元前 1333—公元前 1323 年。


## 1b 本文件的破损点（引文不得跨越）

本文本在扫描或转录时存在下列破损。**引文不得跨越这些断点，也不得把断点两侧的字拼成一句。**

- 第 11–13 行（page-break-truncation）：第 11 行以「这一时期工」结尾，第 13 行另起「归于“文明”概念下的生活方式……」，中间文字缺失。禁止把两行拼成一句引文。
- 第 41–49 行（page-break-truncation）：第 41 行以「由于要负责文字的记」结尾，图 2.02 之后第 49 行接「录，抄写员们承担了……」。断口被图版块隔开，禁止跨块拼成「记录」。
- 第 113–122 行（page-break-truncation）：第 113 行以「而不仅仅是创造单一」结尾，图 2.06 之后第 122 行接「的物体或物体类型。」禁止拼成「创造单一的物体」。
- 第 171–173 行（page-break-truncation）：第 171 行以「以埃及人或黎凡特人（Levantine）为原型创造」结尾，第 173 行接「的精细神兽图像。」属同句被断页切开，各自只能截断引用。
- 第 272–274 行（page-break-truncation）：第 272 行以「可追溯至公元前」结尾，第 274 行接「4000 到公元前 1000 年」。年代被断页切成两半，禁止拼成「公元前 4000 到公元前 1000 年」整句引用。
- 第 290–292 行（page-break-truncation）：文献综述末段在「Development of」处断页，第 292 行接「Bronze Use"）。英文引文跨页，引用时不得跨行拼接。
- 第 354–358 行（bibliography-split）：Beale 的论文条目被断页切成两段：「…"Bevelled Rim Bowls」与「and Their Implications for Change…」。两段各自成块，不是同一条可引书目。
- 第 0–0 行（ocr-space-in-cjk）：OCR 在汉字之间夹了半角空格（如「还 有」「其他 金属」「决定 了」）。引文比对前会去空白，故这类空格不构成引文失败；但抄写引文时不要自行增删字。
- 第 264–264 行（heading-level-flattened）：「## 中国汉字」是「中国」一节的子标题，但 MinerU 输出了与父节同级的 h2，切块后它成为新的当前节名。卡片的 location 写块号即可，不要据此推断它在原书中的层级。

落在断口上的半句（例如只剩「……它们是根」）宁可整句不引，也不要补字。

## 2 机械候选（只是线索，不是判定）

下面这些提法是正则从块里捞出来的，用来防止漏读。它们**没有类型判断力**：
「××博物馆」可能该建 building 也可能该建 institution，也可能只是 mention。

- S0061：《死亡之书》（线索:publication）
- S0063：玻璃（线索:term）

## 3 判定顺序（先判知识种类，再判对象种类）

1. 一个词可下定义，指向具体词形？  →  term
2. 需一个以上术语才能说清的思想整体（主张、原则、纲领）？  →  idea
3. 可重复、有角色与步骤的操作？  →  procedure
4. 一次性、有起止时间与参与者？  →  event
5. 是一个集体？
   亲缘/婚姻维系 → family；章程/职务/雇佣维系 → institution；行使立法征税司法等公共权力 → polity；已进入国家阶段的最大社会文化单位 → civilization；弥散共享、无固定组织边界的实践或形态 → culture
6. 可说「在……之内」的地理实体？  →  place
7. 被建造、不可移动、可进入？  →  building
8. 被制作、可移动、可观看或可触摸？  →  work
9. 文本形态？
   经刊行、具书目身份 → publication；未刊、单件原始记录 → archive
10. 单个自然人？  →  person

## 4 准入四问（建卡前逐条回答；任一为假就不建卡）

- a1 断言问：来源是否作出了超出「名字」的实质陈述？
- a2 端点问：它是否是某条正式关系不可替代的端点？
- a3 区分问：它与既有知识元是否可明确区分？
- a4 角色问：它的角色是否属于可建卡角色？
四问全真才建卡；任一为假 → 只写进 mentions，不建卡。
注意：出现频率高不是断言；是名家不是断言；以后可能用到不是断言；「很重要」「影响深远」若无对象与证据，不是断言。

## 5 字段清单

### person（人物） 判定：可指认到单个自然人，且来源对其有超出姓名的实质陈述。
子类：designer、craftsman、engineer、entrepreneur、merchant、educator、scholar、critic、administrator、patron、anonymous
必填（缺一不可，无值也要写行）：
  - name_original（原名）：原语言全名及书写系统；与 title 指向同一人
  - professional_roles（执业身份）：设计师/工匠/工程师/厂主等，逐条给证据；身份不是标签堆叠
  - major_works（代表作品）：链接已有 work 卡或给可识别名称；标明本卡覆盖范围，不称全集
  - research_boundary（对象边界）：明确不属于此人的贡献，防止把后世应用回记
条件（来源有则填，不适用写 not_applicable + reason）：
  name_variants（异名与拼写变体）；birth_death（生卒）；birthplace（出生地）；deathplace（去世地）；training（训练）；teachers（师承）；employers（任职与受雇）；partnerships（合伙与事务所）；teaching（教学）；reception（后世评价）；attribution_note（署名与归属）

### family（家族） 判定：成员资格由血缘、婚姻或收养决定，且该群体本身被来源当作一个单位陈述。
子类：craft_lineage、family_firm、dynasty
必填（缺一不可，无值也要写行）：
  - family_name（族名）：含原文与译名；不因同姓推定同族
  - lineage_basis（成员资格依据）：血缘/婚姻/收养/收徒，说明据何判断
  - members（成员）：人物 + 支系 + 活动期 + 归属依据
  - research_boundary（对象边界）：不预设完整族谱与世代连续
条件（来源有则填，不适用写 not_applicable + reason）：
  origin_place（起源地）；active_period（活动期）；marriages（联姻）；transmission（承继）；firm_holdings（关联企业）；notable_works（相关作品）

### institution（机构） 判定：成员资格由章程、职务、雇佣或加入程序决定，且不行使公共权力。
子类：firm、studio、workshop、school、museum、association、publisher、retailer、agency、research_institute、foundation、exhibition_body
必填（缺一不可，无值也要写行）：
  - official_name（正式名称）：含原语言；简称另列，不由中文简称造新机构
  - research_boundary（对象边界）：与同名建筑、同名品牌、同名风格的界限
条件（来源有则填，不适用写 not_applicable + reason）：
  ownership_form（所有形式）；founded（成立）；dissolved（终止）；founders（创办者）；parent_org（隶属）；locations（厂址与迁址）；production_lines（生产门类）；brands（品牌与商标）；catalogs（目录与样本）；distribution（销售与分销）；key_persons（关键人物）；succession（承继与更名）

### culture（文化） 判定：弥散共享的实践、形态、传统或运动，无固定组织边界，不能由成员名册界定。
子类：movement、style、revival、tradition、scene、archaeological_culture
必填（缺一不可，无值也要写行）：
  - culture_type（形态类别）：运动/风格/复兴/传统/场景，与 sub_type 一致
  - period_range（有据使用区间）：最早与最晚的有据使用，不写成机构存续期
  - defining_traits（界定特征）：形态、材料、工艺、语汇上的可观察特征，逐条给证据
  - research_boundary（对象边界）：与同名机构、同名术语的界限
条件（来源有则填，不适用写 not_applicable + reason）：
  geographic_scope（扩散范围）；key_participants（关键人物与机构）；key_objects（代表作品）；formations（组织与刊物）；spread_channels（传播渠道）；naming_history（命名史）；relation_to_prior（与先前形态的关系）；transformation（转变与终止）；contested_boundaries（边界争议）

### place（地点） 判定：可说「在……之内」，且不是被建造的构筑物。
子类：city、town、region、country、district、site
必填（缺一不可，无值也要写行）：
  - modern_name（今名）：现行地名与范围
  - place_type（地理性质）：城市/区域/国家/街区/场地
  - research_boundary（对象边界）：与建筑、行政区划制度的界限
条件（来源有则填，不适用写 not_applicable + reason）：
  historical_names（历史名称）；spatial_scope（空间范围）；administrative_context（行政归属）；spatial_history（空间沿革）；economic_context（产业与交通条件）

### building（建筑） 判定：被建造、不可移动、可进入。
子类：factory、workshop_building、school_building、exhibition_hall、shop、office、residence、interior
必填（缺一不可，无值也要写行）：
  - building_type（建筑类型）：厂房/校舍/展馆/店铺等，与 sub_type 一致
  - location（位置）：链接 place；地址写 location_note
  - research_boundary（对象边界）：与可移动作品、固定装修、城市地块的界限
条件（来源有则填，不适用写 not_applicable + reason）：
  original_name（原名）；design_period（设计时间）；designers（设计者）；builders（建造者）；clients（委托方）；structure_system（结构体系）；materials（主要材料）；spatial_program（空间构成）；alterations（改建与损毁）；current_state（现存状态）

### work（作品） 判定：被制作、可移动、可观看或可触摸的设计造物。
子类：product、prototype、series、furniture、ceramic、glass、metalware、textile、graphic、typeface、packaging、signage、exhibition_display、vehicle、tool、toy
必填（缺一不可，无值也要写行）：
  - object_type（器物类型）：椅、壶、海报、字体等，与 sub_type 一致
  - materials（材料）：链接 term(material)；主材与辅材分列
  - instance_boundary（型号与实物边界）：本卡描述的是设计对象还是具体实物，必须说清
  - research_boundary（对象边界）：与建筑、图纸、图录的界限
条件（来源有则填，不适用写 not_applicable + reason）：
  title_original（原名）；designers（设计者）；design_date（设计时间）；client（委托方）；design_rationale（设计意图）；manufacturers（制造者）；procedures（工艺）；structure_joint（结构与连接）；dimensions（尺寸）；production_method（生产方式）；model_number（型号与货号）；intended_use（用途与场景）；target_user（目标用户）；markings（印记与铭牌）；variants（变体与再版）；instances（存世实例）

### publication（出版物） 判定：经刊行、具书目身份（有刊名/书名、出版者、发行事实）。
子类：journal、trade_catalog、pattern_book、book、manual、exhibition_catalogue、textbook、annual
必填（缺一不可，无值也要写行）：
  - title_original（原题）：刊名/书名，含副题与变体
  - publication_type（出版类型）：与 sub_type 一致
  - year_range（刊行年份）：起止 + 期数/卷数；不把馆藏覆盖期当刊行期
  - research_boundary（对象边界）：与单篇文章、未刊样本、出版机构的界限
条件（来源有则填，不适用写 not_applicable + reason）：
  authors_editors（责任者）；publisher（出版者）；place（出版地）；contents（内容构成）；illustrations（图像）；audience（读者对象）；distribution（发行）；editions（版次与重印）

### archive（档案） 判定：未刊的文献形态（手稿、图纸、专利文件、合同、账册、信函、照片、技术报告）。
子类：drawing、patent、contract、correspondence、ledger、photograph、sample_book、technical_report、manuscript
必填（缺一不可，无值也要写行）：
  - title_original（原题）：原件题名；无题名时用描述性暂题并标明性质
  - doc_type（文献类型）：与 sub_type 一致
  - creators（制作者）：作者、绘图者、签发者、抄写者分别列
  - content_summary（内容摘要）：这份文献实际写了什么，不写空泛介绍
  - research_boundary（对象边界）：与已刊图录、二次文献的界限
条件（来源有则填，不适用写 not_applicable + reason）：
  date_range（成文时间）；place_of_origin（成文地）；language（语言）；physical_form（载体形态）；related_objects（涉及对象）；holding_institution（保管机构）；collection_ref（档号）；access_note（阅读条件）

### term（术语） 判定：可下定义，指向一个具体词或词形（含材料名、工艺名、器物类型名）。
子类：material、technique_name、object_type、style_name、professional_role、concept
必填（缺一不可，无值也要写行）：
  - term_original（原词）：原语言词形，不以文件名代替考证
  - term_zh（中文词）：首选译名；过宽译名会抹掉技术区别
  - definition（定义）：必要特征；不能只用一个实例代替概念
  - scope_note（适用范围）：适用、排除与边界情况
  - term_type（术语类别）：材料名/工艺名/器物类型名/风格名/职务名/概念
  - research_boundary（对象边界）：与风格实体、观念、器物实例的界限
条件（来源有则填，不适用写 not_applicable + reason）：
  term_language（原语）；first_attested（最早有据用例）；broader_terms（上位概念）；narrower_terms（下位概念）；distinctions（辨析）；material_properties（材料属性）；availability（供应与可得性）；processing_limits（加工限制）；usage_examples（用例）

### idea（观念） 判定：需一个以上术语才能说清的思想整体（设计原则、理论、纲领、论战主张）。
子类：principle、theory、doctrine、polemic、method_creed
必填（缺一不可，无值也要写行）：
  - idea_statement（主张陈述）：用一句可检验的话概括，不加褒贬
  - research_boundary（对象边界）：与单词术语、口号、运动的界限
条件（来源有则填，不适用写 not_applicable + reason）：
  original_formulation（原始表述）；proponents（主张者）；first_stated（首次表述）；key_terms（关键术语）；context（语境）；arguments（论证）；applications（应用）；critiques（批评）；influence（影响）

### event（事件） 判定：一次性发生，有起止时间与参与者。
子类：exhibition、fair、competition、commission、award、merger、dispute、disruption、lecture_series
必填（缺一不可，无值也要写行）：
  - event_type（事件类型）：与 sub_type 一致
  - date_range（起止）：开始、结束、阶段；不随意延长终点
  - process（经过）：按阶段或时间展开；计划/举办/取消分开写
  - research_boundary（对象边界）：与惯例、机构史的界限
条件（来源有则填，不适用写 not_applicable + reason）：
  location（地点）；organizers（组织者）；participants（参与者）；cause（起因）；outputs（产出）；result（结果）；later_impact（后续影响）；documented_in（记载于）

### procedure（工序） 判定：可重复、有角色与步骤的操作或制造方法。
子类：manufacturing、assembly、forming、finishing、printing、decoration、quality_control、drafting
必填（缺一不可，无值也要写行）：
  - action_name（动作名称）：做什么、对什么做
  - purpose（目的）：该工序要达成的效果
  - inputs（输入）：材料、半成品、能源、信息
  - steps（步骤）：有序动作 + 结果；不为凑格式编造序列
  - outputs（产出）：成品、次品、副产物
  - research_boundary（对象边界）：与单次实施、材料本身的界限
条件（来源有则填，不适用写 not_applicable + reason）：
  period_developed（发展期）；tools（工具与设备）；parameters（关键参数）；division_of_labour（分工）；mechanization（机械化程度）；constraints（限制）；example_works（应用实例）

休眠类型（本批不得使用，除来源确实以其为研究对象）：政治主体、文明

## 6 关系谓词（只能用这些，不许自造）

- designed_by（由……设计）：work+building → person+institution
- attributed_to（归属（存疑））：work+building+archive → person+institution
- manufactured_by（由……制造）：work → institution
- produced_at（生产于）：work → building+place
- licensed_to（授权生产）：work → institution
- employs_procedure（采用工艺）：work+institution → procedure
- uses_material（使用材料）：work+building+procedure → term
- variant_of（为……的变体）：work → work
- reissue_of（为……的再版）：work → work
- copy_of（为……的复制）：work+archive → work+archive
- counterfeit_of（被认定为仿制）：work → work
- instance_of（为……的实物实例）：work → work
- commissioned_by（由……委托）：work+building+event → person+institution+polity
- owned_by（属……所有）：institution+work → person+family+institution
- held_by（由……收藏保管）：work+archive → institution
- succeeded_by（由……承继）：institution+procedure+culture → institution+procedure+culture
- member_of（为……成员）：person → institution+family
- employed_by（受雇于）：person → institution
- partner_of（与……合伙）：person+institution → person+institution
- trained_under（受业于）：person → person+institution
- founded（创办）：person+family → institution
- directed（主持）：person → institution
- located_at（位于）：institution+building+event+work → place
- within（在……之内）：place+building → place
- published_by（由……出版）：publication → institution
- authored_by（由……著述）：publication+archive → person+institution
- documents（记载了）：archive+publication → work+building+institution+person+event+procedure
- depicts（描绘了）：work+archive → work+building+place+person
- exhibited_at（展出于）：work → event
- organized_by（由……组织）：event → person+institution
- awarded（获奖）：work+person+institution → event
- proposed_by（由……提出）：idea+term → person+institution
- applies_idea（实践了……主张）：work+institution+procedure → idea
- associated_with（与……相关（有据的归属关系））：culture → person+institution+work+place
- exemplifies（是……的典型例证）：work+building → culture+idea
- preceded_by（前于）：event+institution → event+institution
- caused（导致）：event+procedure → event+institution

## 7 值状态（每个值必须带且只带一个）

- verified（已核对）：已对照来源原文，或对照实物与权威记录，确认过该值本身。 证据须含逐字引文；必须有实值；禁止：仅凭模型内部知识或搜索摘要填写。
- stated（来源陈述）：来源如此陈述，本系统尚未独立核对。 证据须含逐字引文；必须有实值；禁止：把「来源说」写成「事实是」。
- inferred（推定）：由已列证据推出，来源本身没有直说该值。 证据须含 `basis: …`；必须有实值；禁止：用推定值填补精确数字而不标注。
- disputed（有争议）：两个及以上来源冲突，尚未裁决。 证据须含 `conflict: …`；必须有实值；禁止：择一填写并把另一来源删掉。
- not_found（检索未见）：已在声明范围内检索，未见记载。 证据须含 `scope: …`；无值时写 （无值）；禁止：据此断言该属性不存在。
- not_applicable（不适用）：该类对象在定义上不存在此属性。 证据须含 `reason: …`；无值时写 （无值）；禁止：用不适用掩盖没查。
- pending（待补）：尚未检索，或需等下游来源（如后续章节）。 证据须含 `trigger: …`；无值时写 <待补>；禁止：长期以 pending 充当完成。

## 8 输出格式

```json
{
  "doc_id": "2026-design-history-ch02-early-civilization",
  "batch": "batch-04",
  "units": [
    {
      "admission": {"a1": true, "a2": true, "a3": true, "a4": true},
      "type": "work",
      "sub_type": "<第 5 节该类型子类之一>",
      "role": "subject",
      "id": "<小写 ASCII，短横线分隔，全库唯一>",
      "title": "<中文名（原文名）>",
      "aliases": [],
      "description": "<两句话：是什么、范围限定>",
      "fields": [
        {"key": "object_type", "value": "椅", "state": "stated",
          "evidence": [{"block": "S0007", "quote": "从块内逐字复制的一句话"}]},
        {"key": "design_date", "value": "1859 年", "state": "stated",
          "evidence": [{"block": "S0007", "quote": "……1859 年……"}]},
        {"key": "mass", "value": "", "state": "not_found",
          "evidence": [], "scope": "本批次全部块（S0001–S00xx）"},
        {"key": "structure_joint", "value": "……", "state": "inferred",
          "basis": "由块内所述构件数与连接件推出", "evidence": [{"block": "S0008", "quote": "……"}]}
      ],
      "relations": [
        {"predicate": "designed_by", "target_title": "某人", "scope": "1859 年前后",
          "evidence": [{"block": "S0007", "quote": "……"}]}
      ],
      "significance": "<来源说了什么作用；来源没说就留空字符串>",
      "questions": "<可追问但未证实的点>"
    }
  ],
  "mentions": [
    {"surface": "只被提到一次的名字", "block": "S0012", "reason": "a1 为假：来源只提名字，无实质陈述"}
  ]
}
```

字段写法补充：
- 多值字段（multi）写成一个字符串，各项用 `；` 分隔。
- 必填字段必须出现。真的没有，就写 `state: "not_found"` 并在 `scope` 说明查了哪些块。
- `relations` 里 `target` 只填**已存在的卡 id**；本批新出现的对象填 `target_title`，程序会挂成待建端点。

## 9 交付前自检（逐条打勾，任何一条不过就回去改）

- [ ] 每个 `quote` 我都能在对应块里一字不差地找到（含标点）。
- [ ] 没有任何一个数字是我推算或补充的。
- [ ] 必填字段一行不缺。
- [ ] 每张卡我都能用一句话说清「它为什么不是别的类型」。
- [ ] 我没把「很重要」「影响深远」当成断言。
- [ ] mentions 里放的是我明确决定**不**建卡的提法，且写了理由。

# 知识元提取 · 2026-dryrun-ch01-earliest-tools · batch-01

> 本文由 `tools/pipeline.py prompt` 生成，输入块已内嵌，可直接整篇使用。
> 输出只允许一个 JSON 对象，符合 `schema.json`。

## 0 你被允许做什么、禁止做什么

你只被允许说**这些块里写了什么**。块外的一切——你的常识、你对这个人/这件东西已知的其他知识、
别的书上的说法——一律不准进卡，哪怕你确信它是对的。

三条硬约束，违反即整张卡作废（不是提示，是程序会拒绝落盘）：
1. 每条证据必须写成 `[块号]「引文」`，引文从块内**逐字复制**，含原有标点。不许改写、不许拼接两段、不许翻译、不许用省略号跳过中间。
2. 值里出现的**每一个三位以上数字**，都必须在你给的引文里出现过。原文写 1859，你就不能写 1859 年创立于 1860。
3. 来源没直说的，用 `inferred` 并在 `basis` 写推断依据；不要用 `verified`/`stated` 包装你的推测。

## 1 输入块（块号即定位，块内文字即全部事实）

### S0001 · 第 1–1 行 · 最早的工具

## · 最早的工具

### S0002 · 第 3–3 行 · 最早的工具

工具是人类社会发展不可或缺的一部分。它们是对人类身体的延伸或弥补，有利于新行动和活动的施行。虽然发明的内因还不清楚，但可以推测最早的工具源于人们认识到如打猎或准备食物等活动需要工具协助，继而设想通过创建外部工具扩展身体机能。尽管尚无能够解释人类发明起源的最终理论，但是从人类身体和能力这些已知实体着手是推断工具发展的一种方法。制作这些工具的经验也开始帮助工具制造者设想如何改进和完善工具。

### S0003 · 第 5–5 行 · 最早的工具

与“能人”以及亚种东非直立人、直立猿人相关的石器工具制造被考古学家称为奥杜韦文化（Oldowan），该文化得名于坦桑尼亚的奥杜韦峡谷，在那里，考古学家路易斯·利基（Louis Leakey）于20世纪30年代发现第一批这种类型的工具。

### S0004 · 第 7–7 行 · 最早的工具

奥杜韦文化在东非繁盛起来之后传播到了南非。在南亚、西南亚地区和欧洲多地也发现了这种工具。奥杜韦工具另一个更具时代感的名称是“Mode 1”，从而将其与阿舍利（Acheulean）石器“Mode 2”以及奥杜韦文化后续其他文化“Modes”相区分。考古学家认为在奥杜韦文化前很可能已经开始应用工具了，但是奥杜韦的样品是现存最早可辨识的工具。他们制造工具的原材料多半是在溪流或河流中找到的光滑的岩心，有时亦被称为鹅卵石或圆石。工具制造者用球面的石锤击打岩心以去除其断裂处的碎片，即薄鳞片石。鳞片石锋利的边缘可以用来切割，岩心可以用来砍东西（图1.01）。

### S0005 · 第 9–9 行 · 最早的工具

奥杜韦工具之后的新式工具属于阿舍利工 具，该类工具在170万年前，也就是奥杜韦工具制造逐渐衰落的时期，开始传播到整个非洲和亚洲及欧洲的大多数地方。阿舍利工具像它之前的工具一样，都是由智人之前的原始人创造的。虽然阿舍利工具发展于非洲，但是它的名字起源于法国亚眠一个叫圣阿舍利的郊区，19世纪人们在那里发现了这些工具的样品。与“Mode 2”工具相关的是以心形、锥形、卵形等形状划分的几种类型的手斧。心形斧外形类似梨子，带有一个圆头；锥形斧是尖头；卵形斧是浑圆形的，其刀刃部分和把手之间没有明显的区分（图1.02）。

### S0006 · 第 11–11 行 · 最早的工具

尽管可能许多手斧都是像奥杜韦工具一样由鹅卵石或圆石制成，但也有其他手斧是由天然的岩石如火石、石英等打制而成，所制成的形状也比奥杜韦时期的工具更具目的性。除了锤石，工具制造者还用骨头、鹿角和木材制作斧子。除了在材料和所用锤子形制与奥杜韦工具不同之外，阿舍利工具在石头的两端经过了对称处理，因此人们用两面器这个名称来描绘其特征。除了不同形状的手斧，阿舍利工具中还包括切肉刀、刮刀和再加工的鳞片刀。有一些推测认为制作者的思考过程可能使得他们能够提前预想工具使用的几个步骤，这样不仅能够将粗糙的石头外形塑造成精致的成品，也能考虑到再去创造多个工具，正如从原石上剥离大块的鳞片石后，可以把它切削成小块的鳞片石以备他用。

### S0007 · 第 13–13 行 · 最早的工具

阿舍利工具的用途只是一种推测，但目前的观点认为它们是有多种用途，不仅能用于从树上伐取木材或者切肉，也能用于刮切兽皮。马雷克·科恩（Marek Kohn）和史蒂芬·米森（Steven Mithen）则认为许多手斧可能具有象征性的目的，因为它们显示出似乎超越了使用需求的高度技 巧、设计和对称性。科恩和米森也声称一些斧头在实际使用时不是太大就是太小。这种理论支持了另一种推测，即手斧可能是男性用来寻找另一半的展示品，因为大的石手斧显示了男性拥有足够的力量和技巧来传宗接代。

### S0008 · 第 16–16 行 · 最早的工具

> 图版载体行（图片引用或版权署名），不是文字证据，不得作为引文来源，也不要为它建卡。

版权信息：Didier Descouens/Wikimedia Commons

### S0009 · 第 19–19 行 · 最早的工具

> 图版载体行（图片引用或版权署名），不是文字证据，不得作为引文来源，也不要为它建卡。

![](images/c27ed73127f7fc6e92dac37dff0cbdfe39cd030d6a2012291aa6eaa5c956574d.jpg)

### S0010 · 第 23–23 行 · 最早的工具

图1.01：玛卡龚杜雷（Melka Kunrure）出土的奥杜韦文化砍斫器，埃塞俄比亚。

### S0011 · 第 24–24 行 · 最早的工具

> 图版载体行（图片引用或版权署名），不是文字证据，不得作为引文来源，也不要为它建卡。

版权信息：Didier Descouens/Wikimedia Commons

### S0012 · 第 27–27 行 · 最早的工具

> 图版载体行（图片引用或版权署名），不是文字证据，不得作为引文来源，也不要为它建卡。

![](images/b56b17399b9d1cc8265926975bc72b1b0a6121424357c8170859813fb7ebd598.jpg)

### S0013 · 第 31–31 行 · 最早的工具

图1.02：阿舍利手斧，公元前500,000至公元前300,000年间。

### S0014 · 第 34–34 行 · 最早的工具

> 图版载体行（图片引用或版权署名），不是文字证据，不得作为引文来源，也不要为它建卡。

![](images/5e918fd0b320121cc10929d2749f87c2cab91b328eba954e94f6fe8e0f6d8bfc.jpg)

### S0015 · 第 38–38 行 · 最早的工具

图1.03：奥瑞纳Mode4工具，公元前37,000至公元前28,000年间。

### S0016 · 第 39–39 行 · 最早的工具

> 图版载体行（图片引用或版权署名），不是文字证据，不得作为引文来源，也不要为它建卡。

版权信息：Didier Descouens/Wikimedia Commons

### S0017 · 第 42–42 行 · 最早的工具

奥杜韦和阿舍利工具都是在石器时代制造的，而石器时代还有另外三种工具制造的技术。“Mode 3”，亦即莫斯特（Mousterian）类型，由阿舍利石器演变而来，其特点是由一种被称为勒瓦卢瓦技术（Levallois technique）的复杂工序制作而成。该技术是一种系统的方法，它能将鳞片石石芯像龟甲一样通体磨光。这种技术与穴居人有关。穴居人是现代人或智人的一个亚种群，最初出现于600,000年到350,000年前，但考古学家认为他们在之后的220,000年才完全形成。在100,000多年间，穴居人与智人共存，而现代人的祖先智人起源于约200,000年前。智人与穴居人一直共存到约30,000年前，之后穴居人消失。

### S0018 · 第 44–44 行 · 最早的工具

“Mode 4”工具与47,000到41,000年前欧洲和西南亚的奥瑞纳（Aurignacian）文化有关，其代表是用精制岩心而非粗糙鳞片石打造而成的长火石刀，以及由处理过的骨头或鹿角制成的工 具（图1.03）。对奥瑞纳期的命名源于其最早发现于法国南部的村庄奥瑞纳克。在那段时期迁徙到欧洲的智人制造了这些工具。智人还制造了项链、手镯和象牙珠。奥瑞纳时期工具所表现的自我意识水平暗示了智人和早期物种及亚种群的不同之处。项链和其他装饰物的创造为工具制造引入了新的元素——身体装饰，这也暗示着人开始有意识地注意自己在他人面前的形象。


## 1b 本文件的破损点（引文不得跨越）

本文本在扫描或转录时存在下列破损。**引文不得跨越这些断点，也不得把断点两侧的字拼成一句。**

- 第 1–77 行（excerpt-slice）：本节起止截自第一章原文，未做任何改写；切片边界处的段落可能被截断，引文不得跨越切片首尾。

落在断口上的半句（例如只剩「……它们是根」）宁可整句不引，也不要补字。

## 2 机械候选（只是线索，不是判定）

下面这些提法是正则从块里捞出来的，用来防止漏读。它们**没有类型判断力**：
「××博物馆」可能该建 building 也可能该建 institution，也可能只是 mention。

- S0003：Louis Leakey（线索:person）
- S0007：Marek Kohn（线索:person）、Steven Mithen（线索:person）
- S0008：Didier Descouens（线索:person）、Wikimedia Commons（线索:person）
- S0010：Melka Kunrure（线索:person）
- S0011：Didier Descouens（线索:person）、Wikimedia Commons（线索:person）
- S0016：Didier Descouens（线索:person）、Wikimedia Commons（线索:person）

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
  "doc_id": "2026-dryrun-ch01-earliest-tools",
  "batch": "batch-01",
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

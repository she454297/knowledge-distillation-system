# 知识元提取 · 2026-design-history-ch04-medieval-europe-islam · batch-11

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

### S0101 · 第 214–214 行 · 伊斯兰的工程建造

> 图版载体行（图片引用或版权署名），不是文字证据，不得作为引文来源，也不要为它建卡。

版权信息：Universal Images Group/ SuperStock

### S0102 · 第 217–217 行 · 伊斯兰的工程建造

下抓取物体的设备，就是今天托捞网的雏形，可以分别流出热水和凉水，一个出水口控制凉水，而另一个出水口控制热水。

### S0103 · 第 219–219 行 · 伊斯兰的工程建造

相较同类型的另一本较晚出的书《精巧机械装置知识》（Book of Knowledge of Ingenious Mechanical Devices）于1206年出版，作者艾尔·加扎利（al-Jazari, 1136—1206年）是一位多才多艺的工程师和发明家，服务于阿尔图格王朝的三名统治者，这些统治者在11世纪—12世纪间统治了安纳托利亚东部、叙利亚北部和伊拉克北部地区。

### S0104 · 第 221–221 行 · 伊斯兰的工程建造

艾尔·加扎利于1198年开始撰写此书，历时28年。其对后世的影响堪比阿基米德和巴努·穆萨兄弟。

### S0105 · 第 223–223 行 · 伊斯兰的工程建造

这本书详细介绍了各式装置，主要分为六大类水钟和蜡烛钟、饮水器和类似物品、采血和受洗所用的水罐和水盆、可喷射不同形状水柱的喷泉和永久性出屑槽设备、提水机器以及其他各种设备。每个装置旁都有相关说明和插图。学者们认为这本书的价值在于它是唯一一本对装置结构进行详细介绍的书籍，技艺精湛的匠人能够通过书的说明制造出这些装置。水钟是最实用的装置之一，尤其是城堡时钟，除了计时外还有其他功能。它显示了十二宫、太阳及月亮的运行轨道，并且还有一个新月状尖头指针，它可以穿过顶部的闸门，使得包含人像的暗门每个小时自动开关一次。白天和夜晚的时长可以人工设定，当凸轮轴移动杠杆时，五个乐师自动会演奏音乐（图4.08）。与其说艾尔·加扎利是工程师，不如说他是手工艺人，他的装置考虑到了实验和错误的可能，并没有严格遵循力学定理。他因用纸张做出装置的模型和发明机械零件而出名，这些机械零件同他的机械设计不可分离。和巴努·穆萨兄弟一样，他对自动装置很感兴趣，设计了最早由水力驱动的自动闸门。正如马克·E.罗森海姆（Mark E.Rosheim）提到的，像巴努·穆萨兄弟和艾尔·加扎利这样的阿拉伯发明家，比希腊人更注重实践性，他们的发明建立在前辈人工作的基础上，并根据机械原理发明了许多应用。他们对自动装置的理解十分超前，但由于生活在工业化之前的社会，他们没有足够的动力去思考这些发明的社会应用。

### S0106 · 第 225–225 行 · 参考文献

## · 参考文献

### S0107 · 第 227–227 行 · 文献综述

## 文献综述

### S0108 · 第 229–229 行 · 文献综述

对于研究中世纪欧洲，小林恩·怀特（Lynn White Jr.）的《中世纪科技和社会变革》（Medieval Technology and Social Change）是一篇标准文本。我还参考了珍·吉姆佩尔（Jean Gimpel）的《中世纪机器：中世纪工业革命》（The Medieval Machine: The Industrial Revolution of the Middle Ages）一书，以获取欧洲这一时期的环境状况，并从其《大教堂建设者》（The Cathedral Builders）一书中了解大教堂设计与施工是如何进行组织的。亚当·罗伯特·卢卡斯（Adam Robert Lucas）在他的文章《古代和中世纪世界的工业轧机：中世纪欧洲工业革命调查》（Industrial Milling in the Ancient and Medieval Worlds: A Survey of the Evidence for an Industrial Revolution in Medieval Europe），出自《科技和文化》（2005年1月刊）中讨论了工业轧机，并将其同工业革命何时兴起的问题联系起来。爱德华·卢西·史密斯在《家具简史》（Furniture: A Concise History）中广泛描述了中世纪家具，而W.H.G.阿米蒂奇在《工程社会史》（A Social History of Engineering）一书中阐述了中世纪工程学。研究中世纪生活的法国伟大学者亨利·皮雷纳（Henri Pirenne）撰写的两本书《中世纪城市》（Medieval Cities）和《中世纪欧洲经济社会史》（Economic and Social History of Medieval Europe）提供了中世纪日常生活方方面面的有用描述。同时，伊斯兰科技历史网站和其他网站也提供了关于伊斯兰工程相关的大量信息。诺曼·鲁宾（Norman Rubin）在网上发表的文章《伊斯兰 金工》（“Islamic Metalwork”）对该主题进行了简明扼要的叙述。中世纪书法和字体章节参考了玛丽琳·斯托克斯塔德的《艺术史》（Art History）和菲利普·梅格斯（Philip Meggs）的《平面设计史》（A History of Graphic Design），同时从安德鲁·韦尔奇（Andrew Welch）的《穆斯林世界的书法艺术》（Calligraphy in the Arts of the Muslim World）中也了解到阿拉伯书法的相关信息。

### S0109 · 第 231–231 行 · 著作

## 著作

### S0110 · 第 235–235 行 · 著作

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

Armytage, W. H. G. A Social History of Engineering. Cambridge, MA: MIT Press, 1961.


## 1b 本文件的破损点（引文不得跨越）

（本文件未登记破损点。）

## 2 机械候选（只是线索，不是判定）

下面这些提法是正则从块里捞出来的，用来防止漏读。它们**没有类型判断力**：
「××博物馆」可能该建 building 也可能该建 institution，也可能只是 mention。

（本批未捞到机械候选；仍须逐块通读）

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
  "doc_id": "2026-design-history-ch04-medieval-europe-islam",
  "batch": "batch-11",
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

# 知识元提取 · 2026-design-history-ch02-early-civilization · batch-02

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

### S0019 · 第 39–39 行 · 美索不达米亚

苏美尔人以众多的发明而闻名，但其中最重要的还是楔形文字的发明。虽然之前类文字的形式与乌鲁克早期有关，学者们认为楔形文字是最早有记载的文字，可追溯到公元前3000年前。术语“楔形文字”（cuneiform）源于拉丁词语“楔形的”（wedge-shaped），这参考了箭头的外形。楔形文字发源于象形文字系统，即每个单字都形似实物。随着时间的推移，象形文字逐渐抽象化，而且其数量也缩减了将近三分之二（图2.02）。

### S0020 · 第 41–41 行 · 美索不达米亚

随着象形文字数量的减少，保留下来的部分都带有了多重含义，而其整体上变得愈发音韵化或体现了基于声音的视觉化。在该地区莎草纸和纸张发明之前的很长一段时间，记录员都是用芦苇笔在湿黏土上刻写楔形文字，然后将其放在太阳下晒干或放进窑里烤干。由于要负责文字的记

### S0021 · 第 43–43 行 · 美索不达米亚

> 图版载体行（图片引用或版权署名），不是文字证据，不得作为引文来源，也不要为它建卡。

![](images/0fe573d8942b36fe0946ffc846efee2466d6d6b81ec736914ddfb14ea8a58e7e.jpg)

### S0022 · 第 46–46 行 · 美索不达米亚

图2.02：苏美尔文（Sumerian）和阿卡德文（Akkadian）双语楔形铭文，美索不达米亚，巴比伦，公元前4世纪至公元前1世纪。

### S0023 · 第 47–47 行 · 美索不达米亚

> 图版载体行（图片引用或版权署名），不是文字证据，不得作为引文来源，也不要为它建卡。

版权信息：The Metropolitan Museum of Art, Purchase, 1886 (86.11.286a)

### S0024 · 第 49–49 行 · 美索不达米亚

录，抄写员们承担了日后复印机的职能，而不同之处在于复印机是提前输入好后才开始工作的。

### S0025 · 第 51–51 行 · 美索不达米亚

生产这些文字泥板的动力是为了促进商业发展。这些泥板文书的主要内容是关于商业或行政事务，也有学校用它来进行简单书写符号和单词练习。其中一些文本很可能源于识别食物袋和陶器内容的。后来，除了商业和行政文档，它还用于皇家和私人刻印、私人和官方书信以及宗教或仪式宣讲。

### S0026 · 第 53–53 行 · 美索不达米亚

楔形文字的发明是在苏美尔地区可视化表达的一种类型。另一种是印章的设计，这与印度河流域文明发现的相似。这些用来证明文件的真实性，以及确立财产所有权。这些印章通过独特的视觉符号来标记所有权，远早于日后相同技巧的使用，如用属于特定农民或牧场主的标记来标注动物。

### S0027 · 第 55–55 行 · 美索不达米亚

第一批印章是其中一面刻有设计样式的黏土图章，大概创制于有文字记录的早期，它们用于签署文件，标记容器盖子和贮藏室门廊。当按压潮湿的黏土表面时，印章就会在黏土上留下反向图案。印章由烘烤过的砖块制成，并包含有苏美尔统治者的标志性和象征图案。

### S0028 · 第 57–57 行 · 美索不达米亚

通过全体平民都能辨识的图案，印章证明了物件的官方性，因而确保了其社会接纳度。印章证实物件权威性的功能也是特定图像具备公众权威性的早期例子。在公众眼中，它们和真实的权力是等同的，因此形成了视觉类比的作用。这种通过图像体现政治或社会当局的功用由中世纪城镇、城市徽章，以旗帜代表国家以及最终以图标设计作为品牌标识来证明商品价值等做法继承下来。

### S0029 · 第 59–59 行 · 美索不达米亚

大约公元前3400年，神庙档案管理者用硬 岩为材料，以圆柱体的形式重新设计了印模（图2.03），刻印着人类与动物斗争的类似场景，将它在黏土版上模印时会产生相同的浮雕。印模或印章属于拥有或控制刻印图像的个人。当这些图像被压印在广口瓶盖或房门上时，就证明该财产属于某个特定的人。

### S0030 · 第 61–61 行 · 美索不达米亚

苏美尔印章所导致的结果之一是公元前7世纪安纳托利亚西部的吕底亚人（Lydians）制造出的标准重量的硬币。硬币是价值的象征，可以用来交换货物和服务，它秉承于苏美尔印章的外形。就像语言成为将经历与其表达分割开来的符号体系一样，货币作为一个经济价值的符号系统，将财富与实际货物分离开来。因此，以货币形式积累财富成为可能，货币随之可以用于交换实际货物。作为一种符号系统，货币可以在更广范围内促进货物交换，相比之前的交易手段覆盖面更广，同时也在不需要储存过量货物的情况下促进财富的积累。钱币的使用开始在苏美尔以 及之外的地区普及，并最终成为了希腊和罗马经济的一部分，并在那些能够发展包括作为价值抽象系统的钱币在内的交换体系和继续依靠以物易物甚至是掠夺的社会群体之间划分了明确的界限。

### S0031 · 第 63–63 行 · 美索不达米亚

最早的硬币之一铸造于公元前560年到公元前546年间的吕底亚国王克利萨斯王（Croesus）统治时期，它描绘了一头牛和一头狮子面对面的情景（图2.04）。这两只动物在一起的含义还未明确，但狮子可能是代表克利萨斯王自己。波斯大流士一世统治伊始，硬币上便刻有国王的肖像，从而表明经济是在他的控制之下。

### S0032 · 第 65–65 行 · 美索不达米亚

早期的苏美尔城市生活伴随着各城邦的聚合与种种野心勃勃的建筑规划，这激发了人力和材料方面的运输需求。这最初由公元前3500年出现的轮动车辆所满足，它不仅存在于美索不达米亚，也出现在北高加索和欧洲中部。最初的轮子是由木头制成的，中间有一个可供车轴穿过的孔 洞，牛和马先后作为拉车的牲畜。公元前2000年后，苏美尔人创造了更轻便的两轮推车，并引进了带辐条的轮子。轮车后来发展为用于军事的二轮战车。基于二轮战车最初用于作战的目的，车的前端弯曲以防御敌人投石等，这也为表现苏美尔军队力量的浮雕图案提供了素材。

### S0033 · 第 67–67 行 · 美索不达米亚

> 图版载体行（图片引用或版权署名），不是文字证据，不得作为引文来源，也不要为它建卡。

![](images/064bcc7ce1ef6c0896c1db627d798eb62de3a61088779b1a800a51c1db07e418.jpg)

### S0034 · 第 71–71 行 · 美索不达米亚

图2.03：苏美尔圆柱印章，公元前2350—公元前2150年及现代印记。

### S0035 · 第 75–75 行 · 美索不达米亚

> 图版载体行（图片引用或版权署名），不是文字证据，不得作为引文来源，也不要为它建卡。

版权信息：The Metropolitan Museum of Art, Gift of Nanette B. Kelekian, 1999 (1999.325.4)

### S0036 · 第 78–78 行 · 美索不达米亚

> 图版载体行（图片引用或版权署名），不是文字证据，不得作为引文来源，也不要为它建卡。

![](images/7f87849186b2c7423c9dd7146bfa187210edc576d87ab426855007745b37072f.jpg)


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

- S0023：The Metropolitan Museum（线索:person）
- S0035：The Metropolitan Museum（线索:person）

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
  "batch": "batch-02",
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

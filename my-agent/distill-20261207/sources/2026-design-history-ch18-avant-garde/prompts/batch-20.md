# 知识元提取 · 2026-design-history-ch18-avant-garde · batch-20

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

### S0191 · 第 500–500 行 · www.csc.com

图片的一侧是马里内蒂撰写的冗长的文本，另一侧则是一句口号，“三月，不腐烂”（March, Don't Rot）。

### S0192 · 第 502–502 行 · www.csc.com

与文具相对应，未来主义最激进阶段的结论，发生在1918年第一次世界大战结束后。在这一时期，马里内蒂是意大利的一位参战战士，但他没有把未来主义与特定的政治活动联系起来。在被称为未来主义的第二阶段，马里内蒂加入了法西斯党派，试图使未来主义成为一个更公开的政治运动。

### S0193 · 第 504–504 行 · 俄国的未来主义

## ·俄国的未来主义

### S0194 · 第 506–506 行 · 俄国的未来主义

俄国的诗歌和艺术在19世纪末和20世纪初受到欧洲象征主义运动的强烈影响。俄国象征主义诗人如瓦列里·布赖森（Valery Bryusov）、安德烈·别雷（Andrey Bely）、亚历山大·勃洛克（Alexandr Blok）都对神秘主义感兴趣，同时受画家帕维尔·库兹涅佐夫（Pavel Kuznetsov, 1878—1968年）和尼古拉·米尔托（Nikolai Milioti, 1875—1943年）的影响。与米尔·伊斯库斯瓦（Mir Iskusstva）或艺术世界集团相比，其领军人物艺术家亚历山大·伯尼斯（Alexander Benois, 1870—1960年）和经理谢尔盖·列夫（Sergei Diaghilev）对欧洲艺术的新潮流，尤其是对高更、凡·高、塞尚所属的后印象派绘画给予关注和回应，因此他们将俄罗斯艺术家和作家的注意力更多地转向了当代欧洲运动。

### S0195 · 第 508–508 行 · 俄国的未来主义

俄罗斯的谢尔盖·希丘金（Sergei Shchukin）和伊万·莫罗索夫（Ivan Morosov）是最早购买亨利·马蒂斯野兽派绘画作品及毕加索的早期立体派作品的艺术收藏家。参观这些收藏家的住 宅，发现年轻的俄罗斯艺术家能够了解野兽派、立体主义、后印象主义和印象主义。与这些作品的相遇，引导他们展开追求自己的探索，如在绘画和诗歌方面。画家纳塔莉亚·贡查诺娃（Natalia Goncharova, 1881—1962年）、米哈伊尔·拉里奥诺夫（Mikhail Larionov, 1881—1964年）和卡齐米尔·马勒维奇（Kazimir Malevich, 1878—1935年），则回归俄罗斯民间艺术和农民生活的主题，描述现代人的情感。在他们三人之中，马勒维奇是采用立体主义技法最多的，越来越抽象地描绘农民的工作场景。贡查诺娃被未来主义对速度的描述所吸引，她在1913年初画了一个骑自行车的人，用她自己的版本诠释了巴拉的《拴着皮带的狗》。那一年，贡查诺娃和她的丈夫拉里奥诺夫发起了一场被称为辐射主义（Luchizm）的运动，他们用“辐射”这一术语来描述绘画对象和形式射出的光线。

### S0196 · 第 510–510 行 · 俄国的未来主义

先锋派诗人与画家的主要团体开始自称为“海琳斯”（Hylaeans），以此来表示一种与黑海附近地区希腊人的祖先之间的特殊关系。正如苏珊·康普顿（Susan Compton）指出，“海琳斯”想联结自己的原始根源，从而绕过来自西欧的影响。他们与画家都渴望创建明确的俄国文化，从俄国语言的独特性以及俄国民间经验出发。团体成员包括画家、评论家大卫·波里克（David Burliuk, 1882—1967年）及他的兄弟，艺术家弗拉基米尔（Vladimir, 1886—1917年），诗人弗拉基米尔·马雅可夫斯基（Vladimir Mayakovsky, 1893—1930年）、韦利米尔·赫列勃尼科夫（Velimir Khlebnikov, 1885—1922年），以及阿列克谢·克鲁乔内赫（Alexei Kruchenykh, 1886—1970年）。尽管诗人最终采 用了俄罗斯名字未来派或未来主义者（futuristy or Futurists），但他们几乎都是马里内蒂的助手。事实上，在1914年马里内蒂访问俄罗斯时，他受到俄罗斯人很好的接待，他们既不是为了创造一种促进战争、速度和技术的感性目标，也不是为了他的爆炸性的个性。

### S0197 · 第 512–512 行 · 俄国的未来主义

未来主义诗人，尤其赫列勃尼科夫和克鲁乔内赫对俄语的语言结构非常感兴趣。他们相信使用语言的新方法对于理解当代世界和想象未来是必不可少的，并且发明了一种跨国性的语言，“zaum”，这一语言没有任何意义。1913年的一份宣言称，“单词的新方法”（New Ways of the Word）克鲁乔内赫引用元素，如“不寻常的计、押韵、字体、颜色、文字顺序等等”（unusual meter, rhyme, typography, color, word order, etc）这可能削弱日常使用的约定。他敦促诗人产生“尖锐的元素，不和谐的声音（不和谐）和纯粹的原始粗糙”（strident elements, discordant sounds (dissonances) and purely primitive roughness.）

### S0198 · 第 514–514 行 · 俄国的未来主义

1912年，海琳斯他们第一次公开发表宣言，《一个公众品位的耳光》（A Slap in the Face of Public Taste），驳斥了19世纪伟大的俄国作家普希金、陀思妥耶夫斯基及托尔斯泰，并声称诗人有权使用新组成的词来扩大词汇量。同年，曾进行过艺术学习的克鲁乔内赫与贡查诺娃和拉里奥诺夫合著了两本小书：《老式的爱》（Old-Fashioned Love）和《地狱游戏》（A Game in Hell）。贡查诺娃画了《老式的爱》的插图，带有强烈的辐射主义色彩，加上一些小的粗略的比喻画。在他早期的著作中，克鲁乔内赫首选是用手写诗，希望艺术家在他们的插图中保持文本中同样的能见度。在《老式的爱》中，绘画和文字 的粗糙外观，与本书的象征主义思想作为一个美丽的对象形成了鲜明的对比。文本还包含故意印刷错误和遗漏的逗号和句号。克鲁乔内赫通过将“笨蛋”和“呕吐”等不和谐词汇与浪漫的陈词滥调并列，以此模仿19世纪的爱情歌词，而贡查诺娃潦草的插图也嘲笑了传统的爱人和爱的场景。大多数俄罗斯未来主义的书籍是用石版印刷，有时是用锌板印刷。艺术家可能会用光刻蜡笔或钢笔在专用转印纸上画画，然后将其转印到印刷表面。

### S0199 · 第 516–516 行 · 俄国的未来主义

未来主义者对原始主义的兴趣，克鲁乔内赫和赫列勃尼科夫在1912年出版的诗集《世界各地》（Worldbackwards）体现得尤为明显，书中插图来自不同的艺术家。克鲁乔内赫希望他的设计能破坏一本精心制作的书的思想。用手写的诗与那些用橡皮图章、模板复制的诗，及土豆切割相间。每个封面都有纳塔莉亚·贡查诺娃设计的，黑色、绿色的叶形图案，或是在手写字母上方的表面上贴上了金纸（图18.17）。除了橡皮图章和模板，克鲁乔内赫使用了两种不同类型和重量的纸张，一种是更轻更薄的橡皮图章纸张；另一种是石版画中所使用的更重更黑的纸张。字母通常是混乱的，用不同的写作风格进行复制，而随后的诗歌没有标准的设置形式。

### S0200 · 第 518–518 行 · 俄国的未来主义

1913年，克鲁乔内赫也与卡齐米尔·马勒维奇合作了几本书。卡齐米尔·马勒维奇为一本诗集《仔猪》（Piglets）创作了一个平版印刷的立体派风格的农妇头像，并为克鲁乔内赫的宣言《这样的话》（The Word as Such）和诗歌《让我们抱怨吧》（Let's Grumble）创作了更抽象的立体派平版印刷作品。三本书的封面，克鲁乔内赫都是特别排版，而不是文字所表现出来的风格，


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
  "doc_id": "2026-design-history-ch18-avant-garde",
  "batch": "batch-20",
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

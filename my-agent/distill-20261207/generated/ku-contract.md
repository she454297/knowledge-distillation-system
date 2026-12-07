# 知识元类型与字段契约 · 设计史

> 版本 0.3.0 ｜ 生成日期 2026-12-03 ｜ 状态 draft-for-review
> 本文件由 `tools/adapt.py build` 从 `registry/*.yaml` 生成，请勿手改；改配置后重跑。

**规模**：15 类 ｜ 字段 215 项 ｜ 关系谓词 37 条 ｜ 值状态 7 个

**第一原则**：本系统不要求字段填满，只要求每个值都说清「凭什么在这里」。
不知道就写 `pending` 或 `not_found` 并说明检索范围——这比填一个漂亮数字更有价值。

---

## 一、类型总表

| 类型 | 中文 | 层级 | 状态 | 子类 | 字段 | 回答的问题 |
|---|---|---|---|---:|---:|---|
| `person` | 人物 | A | active | 11 | 20（必填 4） | 这个人是谁，做过什么？ |
| `family` | 家族 | B | active | 3 | 10（必填 4） | 这个亲缘群体是谁？ |
| `institution` | 机构 | A | active | 12 | 17（必填 2） | 这个组织是什么？ |
| `polity` | 政治主体 | C | dormant | 4 | 6（必填 4） | 这个统治实体如何统治？ |
| `civilization` | 文明 | C | dormant | 1 | 4（必填 4） | 这个文明综合体是什么？ |
| `culture` | 文化 | A | active | 6 | 13（必填 4） | 这种文化形态是什么？ |
| `place` | 地点 | A | active | 6 | 10（必填 3） | 这个地理实体在哪？ |
| `building` | 建筑 | A | active | 8 | 15（必填 3） | 这栋建筑是什么？ |
| `work` | 作品 | A | active | 16 | 28（必填 4） | 这件东西是什么？ |
| `publication` | 出版物 | A | active | 8 | 17（必填 4） | 这部出版物是什么？ |
| `archive` | 档案 | A | active | 9 | 16（必填 5） | 这份文献是什么？ |
| `term` | 术语 | A | active | 6 | 19（必填 6） | 这个词是什么意思？ |
| `idea` | 观念 | A | active | 5 | 11（必填 2） | 这个观念主张什么？ |
| `event` | 事件 | A | active | 9 | 12（必填 4） | 发生了什么？ |
| `procedure` | 工序 | A | active | 8 | 17（必填 6） | 一般怎么做？ |

层级说明：A＝设计史的主要对象，默认启用；B＝按需；C＝休眠，需满足 `active_if` 才激活。

## 二、判定顺序（先判知识种类，再判对象种类）

| 步 | 问 | 结论 |
|---:|---|---|
| 1 | 一个词可下定义，指向具体词形？ | `term` |
| 2 | 需一个以上术语才能说清的思想整体（主张、原则、纲领）？ | `idea` |
| 3 | 可重复、有角色与步骤的操作？ | `procedure` |
| 4 | 一次性、有起止时间与参与者？ | `event` |
| 5 | 是一个集体？ | 亲缘/婚姻维系 → `family`；章程/职务/雇佣维系 → `institution`；行使立法征税司法等公共权力 → `polity`；已进入国家阶段的最大社会文化单位 → `civilization`；弥散共享、无固定组织边界的实践或形态 → `culture` |
| 6 | 可说「在……之内」的地理实体？ | `place` |
| 7 | 被建造、不可移动、可进入？ | `building` |
| 8 | 被制作、可移动、可观看或可触摸？ | `work` |
| 9 | 文本形态？ | 经刊行、具书目身份 → `publication`；未刊、单件原始记录 → `archive` |
| 10 | 单个自然人？ | `person` |

## 三、角色与准入四问

**可建卡角色**：`subject`（研究对象）、`actor`（行动者）、`context`（背景）、`source_document`（证据文献）

**不可建卡**：`mention_only`（仅提及）、`subject_matter`（作品题材）、`apparatus`（学术装置）

| 问 | 内容 |
|---|---|
| 断言问 `a1` | 来源是否作出了超出「名字」的实质陈述？ |
| 端点问 `a2` | 它是否是某条正式关系不可替代的端点？ |
| 区分问 `a3` | 它与既有知识元是否可明确区分？ |
| 角色问 `a4` | 它的角色是否属于可建卡角色？ |

四问全真才建卡；任一为否则写入 `mentions.csv`，不建卡。
常见误用：出现频率高不是断言；是名家不是断言；以后可能用到不是断言；「很重要」「影响深远」若无对象与证据，不是断言。

## 四、各类型字段

### `person` 人物

- **判定测试**：可指认到单个自然人，且来源对其有超出姓名的实质陈述。
- **状态**：active
- **子类**：`designer` 设计师、`craftsman` 工匠／技师、`engineer` 工程师、`entrepreneur` 企业家／厂主、`merchant` 商人／经销商、`educator` 教育者、`scholar` 学者／研究者（考古学家、古物学家、艺术史家）、`critic` 评论家／批评家、`administrator` 管理者／官员、`patron` 赞助人／委托方、`anonymous` 佚名（有据的集体署名）
- **不得用于**：作坊、事务所、公司 → institution；仅出现在致谢或书目中的作者 → apparatus
- **边界规则**：
  - 厂内设计、集体署名不可强行归到某一名下；用 anonymous 或记在 institution 的 products 字段。
  - 同一人兼任设计师与厂主时，用两个 sub_type 还是拆卡，取决于来源是否分别陈述两种活动；不拆时在 practice_scope 说明。
  - scholar 与 critic 的分界在「研究」与「评议」：以分类、编年、著录、提出学理为业者归 scholar； 以评议当代设计实践、品评优劣为业者归 critic。historical 身份不确定时按来源用词判， 来源明说「考古学家／古物学家／博物馆馆长」即 scholar，明说「评论家／批评家」即 critic； 两者皆无、只有「著书立说」时归 scholar，并在 research_boundary 注明身份措辞。

| 字段 | 中文 | 基数 | 要求 | 说明 |
|---|---|---|---|---|
| `name_original` | 原名 | single | must | 原语言全名及书写系统；与 title 指向同一人 |
| `name_variants` | 异名与拼写变体 | multi | cond | 有据的转写、缩写、笔名；不合并他人 |
| `gender` | 性别 | single | opt | 仅在有据或研究必要时填写 |
| `birth_death` | 生卒 | single | cond | 保留已知的一端与历法精度，不把只有年份补成 1 月 1 日 |
| `birthplace` | 出生地 | single | cond | 历史行政归属与现代地名分列 |
| `deathplace` | 去世地 | single | cond | 同上 |
| `training` | 训练 | multi | cond | 学徒、工场历练、学校、自学；逐条给时间与场所，不硬套现代学位 |
| `teachers` | 师承 | multi | cond | 具体师从关系；影响与正式授业分开 |
| `employers` | 任职与受雇 | multi | cond | 机构 + 职位 + 起止；同一段经历只维护一次 |
| `partnerships` | 合伙与事务所 | multi | cond | 合伙关系、共同署名、事务所作坊的成员身份 |
| `professional_roles` | 执业身份 | multi | must | 设计师/工匠/工程师/厂主等，逐条给证据；身份不是标签堆叠 |
| `licences_registration` | 执业注册/资格 | multi | opt | 有注册制度时填写 |
| `major_works` | 代表作品 | multi | must | 链接已有 work 卡或给可识别名称；标明本卡覆盖范围，不称全集 |
| `patents` | 专利 | multi | opt | 专利号 + 授予年 + 标的；链接 archive(patent) |
| `writings` | 著述 | multi | opt | 著作、文章、讲稿；刊行者链 publication |
| `teaching` | 教学 | multi | cond | 任教机构、课程、时段 |
| `awards` | 获奖 | multi | opt | 奖项 + 授予机构 + 年份；不明确者不补造 |
| `reception` | 后世评价 | multi | cond | 具名评价与时间；区分当时评价与后世追认 |
| `attribution_note` | 署名与归属 | single | cond | 厂内设计、集体署名、存疑归属如何处置 |
| `research_boundary` | 对象边界 | single | must | 明确不属于此人的贡献，防止把后世应用回记 |

### `family` 家族

- **判定测试**：成员资格由血缘、婚姻或收养决定，且该群体本身被来源当作一个单位陈述。
- **状态**：active
- **子类**：`craft_lineage` 匠作世家、`family_firm` 家族企业（以家族为叙事单位时）、`dynasty` 世代相继的经营/技艺谱系
- **不得用于**：有独立章程与职务的公司 → institution（家族所有只作为 ownership_form 字段）；单纯的师徒链 → 用 person 的 trained_under 关系，不建家族
- **边界规则**：
  - 同姓不证明同族；联姻不合并两个家族。
  - 家族企业优先建 institution，家族卡只在来源以亲缘为单位叙述时建立，两者用 owned_by 连接。

| 字段 | 中文 | 基数 | 要求 | 说明 |
|---|---|---|---|---|
| `family_name` | 族名 | single | must | 含原文与译名；不因同姓推定同族 |
| `lineage_basis` | 成员资格依据 | single | must | 血缘/婚姻/收养/收徒，说明据何判断 |
| `origin_place` | 起源地 | single | cond | 链接 place |
| `active_period` | 活动期 | single | cond | 最早有据活动到终止；不确定处留白并标状态 |
| `members` | 成员 | multi | must | 人物 + 支系 + 活动期 + 归属依据 |
| `marriages` | 联姻 | multi | cond | 时间 + 双方 + 关联家族；联姻不合并家族 |
| `transmission` | 承继 | multi | cond | 技艺、字号、财产如何传给下一代 |
| `firm_holdings` | 关联企业 | multi | cond | 链接 institution，并说明所有/经营/受雇的区别 |
| `notable_works` | 相关作品 | multi | cond | 以家族为单位的产出；个人作品归 person |
| `research_boundary` | 对象边界 | single | must | 不预设完整族谱与世代连续 |

### `institution` 机构

- **判定测试**：成员资格由章程、职务、雇佣或加入程序决定，且不行使公共权力。
- **状态**：active
- **子类**：`firm` 企业／制造商、`studio` 设计事务所／工作室、`workshop` 作坊／工场、`school` 学校／教学机构、`museum` 博物馆／收藏机构、`association` 协会／联盟、`publisher` 出版机构、`retailer` 零售／百货、`agency` 政府署局（不行使统治权时）、`research_institute` 研究机构、`foundation` 基金会、`exhibition_body` 展览组织方／组委会
- **不得用于**：可立法征税司法的统治实体 → polity；风格、流派、运动 → culture；厂区建筑与厂房 → building
- **边界规则**：
  - 品牌与商标不是机构本身；一个机构可有多个品牌，记入 brands 字段。
  - 合并、改名、国有化不新建卡，记沿革；只有法人主体真正更替且来源分别陈述时才拆卡并用 succeeded_by 连接。
  - 厂址是 place，不是机构属性里的自由文本；用 located_at 关系，地址写 location_note。

| 字段 | 中文 | 基数 | 要求 | 说明 |
|---|---|---|---|---|
| `official_name` | 正式名称 | single | must | 含原语言；简称另列，不由中文简称造新机构 |
| `ownership_form` | 所有形式 | single | cond | 家族所有/合伙/股份/国有/合作社；不据此推定治理方式 |
| `founded` | 成立 | single | cond | 年份或区间 + 依据性质（注册/开业/首份目录） |
| `dissolved` | 终止 | single | cond | 停产、合并、清算分别写明；不确定不写终点 |
| `founders` | 创办者 | multi | cond | 人物/家族 + 角色 |
| `parent_org` | 隶属 | single | cond | 上级机构或集团；与受托生产区分 |
| `locations` | 厂址与迁址 | multi | cond | 链接 place/building + 起止 + 该址承担的功能 |
| `production_capacity` | 产能 | multi | opt | 产量、班次、设备数；须给年份与口径 |
| `workforce` | 人员规模 | multi | opt | 人数与构成；给年份，不把峰值当常态 |
| `production_lines` | 生产门类 | multi | cond | 产品线与工序范围，链接 work 与 procedure |
| `brands` | 品牌与商标 | multi | cond | 品牌名、商标、注册年；品牌不是机构本身 |
| `catalogs` | 目录与样本 | multi | cond | 链接 publication(trade_catalog) |
| `distribution` | 销售与分销 | multi | cond | 自营/代理/百货/出口；给年份 |
| `key_persons` | 关键人物 | multi | cond | 职位 + 起止，不把受雇写成成员资格 |
| `succession` | 承继与更名 | multi | cond | 改名、合并、国有化；法人更替才拆卡 |
| `holdings` | 藏品与档案 | multi | opt | 机构自藏或受托保管；与生产活动分开 |
| `research_boundary` | 对象边界 | single | must | 与同名建筑、同名品牌、同名风格的界限 |

### `polity` 政治主体

- **判定测试**：可立法、征税、司法、外交或行政强制。
- **状态**：dormant（设计史中出现以立法/征税/关税/专利制度本身为研究对象的统实体时激活。）
- **子类**：`state` 国家、`ministry` 部会、`municipality` 市政、`colonial_administration` 殖民管理机构
- **不得用于**：不行使统治权的官署、国营工厂 → institution
- **边界规则**：
  - 作为委托方的政府，若来源只陈述其委托行为，按 institution 处理即可；不因「政府」二字升级为 polity。

| 字段 | 中文 | 基数 | 要求 | 说明 |
|---|---|---|---|---|
| `official_name` | 正式名称 | single | must | 含时期限定，政权更替不共用一个名称 |
| `jurisdiction` | 管辖范围 | single | must | 领土与权限；链接 place |
| `active_period` | 存续期 | single | must | 起止与依据 |
| `relevant_functions` | 与本研究相关的职能 | multi | cond | 立法、关税、专利、标准、采购等，仅列有据者 |
| `agencies` | 下属机构 | multi | opt | 链接 institution |
| `research_boundary` | 对象边界 | single | must | 与不行使统治权的官署分开 |

### `civilization` 文明

- **判定测试**：已进入国家阶段的最大社会文化单位。
- **状态**：dormant（研究对象跨数个国家且以文明单位作为分析尺度时激活。）
- **子类**：`civilization` 文明
- **不得用于**：跨国风格运动 → culture；单一国家 → polity

| 字段 | 中文 | 基数 | 要求 | 说明 |
|---|---|---|---|---|
| `name` | 名称 | single | must | 含命名来源与使用者 |
| `period` | 时期 | single | must | 起止与精度 |
| `geographic_scope` | 地理范围 | single | must | 链接 place |
| `research_boundary` | 对象边界 | single | must | 与跨国风格运动、单一国家的界限 |

### `culture` 文化

- **判定测试**：弥散共享的实践、形态、传统或运动，无固定组织边界，不能由成员名册界定。
- **状态**：active
- **子类**：`movement` 运动、`style` 风格、`revival` 复兴、`tradition` 传统／行业惯习、`scene` 圈子／场景、`archaeological_culture` 考古学文化（以陶器组合与聚落形态界定）
- **不得用于**：有校舍、课程、名册的学校 → institution（风格层面的「包豪斯」才用 culture，且须消歧）；可下定义的单个词 → term；明确的主张体系 → idea
- **边界规则**：
  - 同名机构与同名风格必须消歧：机构卡记组织史，文化卡记形态特征与扩散；两者用 associated_with 连接，不互相复制内容。
  - 风格的起止年代只能是「有据的使用区间」，不得写成机构的存续期。
  - archaeological_culture 的四条判据必须同时满足：有命名（多依首次发现地）、有年代区间、有分布范围、 以器物组合与聚落形态界定。缺一条就不要用子类，改用 term（可下定义者）或 place（只指一处遗址者）。
  - 考古学文化的名字来自首次发现地，不等于族属，也不等于政权。来源未给族属时，不得据文化名推断「某民族」。
  - 同一地区的先后两期文化（如仰韶与龙山）各自建卡，用 succeeded_by 连接，不合并成一张「中国新石器文化」大卡。

| 字段 | 中文 | 基数 | 要求 | 说明 |
|---|---|---|---|---|
| `culture_type` | 形态类别 | single | must | 运动/风格/复兴/传统/场景，与 sub_type 一致 |
| `period_range` | 有据使用区间 | single | must | 最早与最晚的有据使用，不写成机构存续期 |
| `geographic_scope` | 扩散范围 | multi | cond | 链接 place；分核心区与传播区 |
| `defining_traits` | 界定特征 | multi | must | 形态、材料、工艺、语汇上的可观察特征，逐条给证据 |
| `key_participants` | 关键人物与机构 | multi | cond | 链接 person/institution，并说明其在形态中的角色 |
| `key_objects` | 代表作品 | multi | cond | 链接 work/building；只列有据者，不称全集 |
| `formations` | 组织与刊物 | multi | cond | 学校、协会、期刊；这些本身另有卡，此处只作承载 |
| `spread_channels` | 传播渠道 | multi | cond | 展览、刊物、教学、出口、殖民网络等 |
| `naming_history` | 命名史 | multi | cond | 自称、他称、后设命名分开；后设名不得冒充当时用语 |
| `relation_to_prior` | 与先前形态的关系 | multi | cond | 继承、反拨、并存；不预设线性演进 |
| `transformation` | 转变与终止 | multi | cond | 式微、分化、被吸收；不强行给终止年 |
| `contested_boundaries` | 边界争议 | multi | cond | 哪些对象算不算在内，谁说的 |
| `research_boundary` | 对象边界 | single | must | 与同名机构、同名术语的界限 |

### `place` 地点

- **判定测试**：可说「在……之内」，且不是被建造的构筑物。
- **状态**：active
- **子类**：`city` 城市、`town` 城镇、`region` 区域、`country` 国家／政区、`district` 街区／厂区地块、`site` 场地／遗址
- **不得用于**：厂房、展馆等被建造物 → building；行政区划名称作为制度 → term
- **边界规则**：
  - 历史地名与今名分列，不互相覆盖；行政归属按时期记录。
  - 区域与线路不强行给单点坐标。

| 字段 | 中文 | 基数 | 要求 | 说明 |
|---|---|---|---|---|
| `modern_name` | 今名 | single | must | 现行地名与范围 |
| `historical_names` | 历史名称 | multi | cond | 名称 + 适用期 + 范围；不互相覆盖 |
| `place_type` | 地理性质 | single | must | 城市/区域/国家/街区/场地 |
| `coordinates` | 坐标 | single | opt | 区域与线路不强给单点 |
| `spatial_scope` | 空间范围 | single | cond | 本卡采用的范围与定义来源 |
| `administrative_context` | 行政归属 | multi | cond | 按时期记录；不把今属直接套到历史年份 |
| `spatial_history` | 空间沿革 | multi | cond | 建置、扩界、功能变化 |
| `economic_context` | 产业与交通条件 | multi | cond | 与设计生产相关的区位条件，如原料、水路、铁路 |
| `related_works` | 相关作品与建筑 | multi | opt | 链接 work/building；同地不自动成强关系 |
| `research_boundary` | 对象边界 | single | must | 与建筑、行政区划制度的界限 |

### `building` 建筑

- **判定测试**：被建造、不可移动、可进入。
- **状态**：active
- **子类**：`factory` 厂房、`workshop_building` 工场建筑、`school_building` 校舍、`exhibition_hall` 展馆／陈列馆、`shop` 店铺／陈列室、`office` 办公楼、`residence` 住宅、`interior` 固定室内装修
- **不得用于**：可拆卸的展陈装置 → work（sub_type exhibition_display）；城市与地块 → place
- **边界规则**：
  - 建筑是「被设计的对象」也是「地点」，本系统只建一张 building 卡承载空间与营建， 设计行为通过 designed_by 连到 person/institution，不另建 work 卡重复同一批事实。
  - 固定装修（楼梯、壁炉、固定家具）随建筑；可移动家具 → work。

| 字段 | 中文 | 基数 | 要求 | 说明 |
|---|---|---|---|---|
| `original_name` | 原名 | single | cond | 含原语言 |
| `building_type` | 建筑类型 | single | must | 厂房/校舍/展馆/店铺等，与 sub_type 一致 |
| `location` | 位置 | single | must | 链接 place；地址写 location_note |
| `design_period` | 设计时间 | single | cond | 方案、定稿、开工、竣工分列，不合并为一个年份 |
| `designers` | 设计者 | multi | cond | 建筑师/工程师/厂内设计，逐条给角色 |
| `builders` | 建造者 | multi | cond | 营造厂、施工方、结构承包商 |
| `clients` | 委托方 | multi | cond | 业主/出资方；与使用者分开 |
| `structure_system` | 结构体系 | single | cond | 框架、拱、桁架等；给来源依据 |
| `materials` | 主要材料 | multi | cond | 链接 term(material)；分主体与装饰 |
| `dimensions` | 尺度 | multi | opt | 测量对象 + 数值 + 单位 |
| `spatial_program` | 空间构成 | multi | cond | 功能分区与流线；展馆另记展陈 |
| `alterations` | 改建与损毁 | multi | cond | 时间 + 部位 + 性质 |
| `current_state` | 现存状态 | single | cond | 存/毁/改；给观察或来源日期 |
| `heritage_status` | 保护身份 | multi | opt | 列入名录的时间与级别 |
| `research_boundary` | 对象边界 | single | must | 与可移动作品、固定装修、城市地块的界限 |

### `work` 作品

- **判定测试**：被制作、可移动、可观看或可触摸的设计造物。
- **状态**：active
- **子类**：`product` 产品（批量生产物）、`prototype` 原型／样机、`series` 系列（作为一个设计方案）、`furniture` 家具、`ceramic` 陶瓷器、`glass` 玻璃器、`metalware` 金属器、`textile` 织物／面料、`graphic` 平面作品（海报、封面、广告）、`typeface` 字体、`packaging` 包装、`signage` 标识系统、`exhibition_display` 展陈／可拆装装置、`vehicle` 交通工具、`tool` 工具／器具、`toy` 玩具
- **不得用于**：不可移动的建筑与固定装修 → building；图纸、专利、样本册 → archive；刊行的图录 → publication
- **边界规则**：
  - 型号与实物分开：一张 work 卡描述「设计对象」（型号/方案/系列）；具体实物只在有独立流传史、 改造、收藏或真伪问题时，才作为 instance 记录（instances 字段），不轻易为每件实物建卡。
  - 授权生产、再版、仿制不新建「新作品」，用 reissue_of / licensed_to / counterfeit_of 关系表达。
  - 批量产品不写「唯一原件」；单件手作不写「产量」；两者冲突时以来源陈述为准并标注 disputed。
  - 尺寸须写明测量对象（整体/单体/画面）与单位；系列不给单一尺寸。

| 字段 | 中文 | 基数 | 要求 | 说明 |
|---|---|---|---|---|
| `title_original` | 原名 | single | cond | 型号名、商品名、方案名；命名性质（原题/后拟/描述）须标明 |
| `object_type` | 器物类型 | single | must | 椅、壶、海报、字体等，与 sub_type 一致 |
| `designers` | 设计者 | multi | cond | 人物/机构 + 角色 + 部位；厂内集体设计写机构 |
| `design_date` | 设计时间 | single | cond | 设计、定稿、投产分列；概数标 inferred |
| `client` | 委托方 | multi | cond | 委托、资助、指定；与购买者区分 |
| `design_rationale` | 设计意图 | single | cond | 来源所述目标与约束；与研究者分析分开 |
| `manufacturers` | 制造者 | multi | cond | 链接 institution；授权生产另记 |
| `materials` | 材料 | multi | must | 链接 term(material)；主材与辅材分列 |
| `procedures` | 工艺 | multi | cond | 链接 procedure；不确定的工序不反推 |
| `structure_joint` | 结构与连接 | single | cond | 榫、焊、铆、螺钉等；给可观察依据 |
| `dimensions` | 尺寸 | multi | cond | 测量对象 + 数值 + 单位；系列不给单一尺寸 |
| `mass` | 重量 | single | opt | 适用于可核对的实物 |
| `production_method` | 生产方式 | single | cond | 手作单件/批量/系列化部件；与产量一致 |
| `quantity` | 产量 | multi | opt | 数量 + 年份/区间 + 口径（累计/年产量/批次） |
| `model_number` | 型号与货号 | multi | cond | 厂方编号、目录号；与实物馆藏号分开 |
| `price` | 价格 | multi | opt | 金额 + 币种 + 年份 + 性质（目录价/实售价/批发价） |
| `distribution` | 销售渠道 | multi | opt | 自营、代理、百货、出口 |
| `intended_use` | 用途与场景 | single | cond | 来源所述的预期使用；与实测使用分开 |
| `target_user` | 目标用户 | single | cond | 来源明说的市场定位，不由价格反推 |
| `markings` | 印记与铭牌 | multi | cond | 商标、钢印、标签；真伪判断的重要依据 |
| `variants` | 变体与再版 | multi | cond | 改款、再版、授权版；用关系表达，不各建同义卡 |
| `counterfeit_note` | 仿制 | multi | opt | 未授权仿制的有据记载；不把疑似写成确定 |
| `instances` | 存世实例 | multi | cond | 馆藏号 + 收藏机构 + 状态 + 证据；实物与型号分开 |
| `patents` | 专利 | multi | opt | 链接 archive(patent) |
| `exhibition_history` | 展出史 | multi | opt | 链接 event(exhibition)，给年份与展名 |
| `condition` | 保存状况 | single | opt | 针对具体实物，不针对型号 |
| `instance_boundary` | 型号与实物边界 | single | must | 本卡描述的是设计对象还是具体实物，必须说清 |
| `research_boundary` | 对象边界 | single | must | 与建筑、图纸、图录的界限 |

### `publication` 出版物

- **判定测试**：经刊行、具书目身份（有刊名/书名、出版者、发行事实）。
- **状态**：active
- **子类**：`journal` 期刊、`trade_catalog` 厂商目录／样本册（刊行流通者）、`pattern_book` 图样集、`book` 专著／图录、`manual` 手册／规范、`exhibition_catalogue` 展览图录、`textbook` 教材、`annual` 年鉴／年度报告（刊行者）
- **不得用于**：单件手稿、厂内未刊样本、图纸 → archive；出版机构本身 → institution
- **边界规则**：
  - 厂目录若确经刊行流通，用 publication(trade_catalog)；某一馆藏本的索书号、残缺、批注写在 archive 或该卡的 holding 字段，不因此另建 archive 卡重复书目。
  - 期刊与其中单篇文章分开：文章不建 publication 卡，记入该期的 contents 或 archive。
  - 连续出版物给起止期与总期数，不把馆藏覆盖期写成刊行期。

| 字段 | 中文 | 基数 | 要求 | 说明 |
|---|---|---|---|---|
| `title_original` | 原题 | single | must | 刊名/书名，含副题与变体 |
| `publication_type` | 出版类型 | single | must | 与 sub_type 一致 |
| `authors_editors` | 责任者 | multi | cond | 作者、编者、主编，责任范围分开 |
| `publisher` | 出版者 | multi | cond | 链接 institution；与印刷者、发行者分开 |
| `place` | 出版地 | single | cond | 绑定具体版本 |
| `year_range` | 刊行年份 | single | must | 起止 + 期数/卷数；不把馆藏覆盖期当刊行期 |
| `frequency` | 刊期 | single | opt | 周刊/月刊/不定期 |
| `identifiers` | 标识号 | multi | opt | ISSN/ISBN/OCLC；历史原版无号不补造 |
| `contents` | 内容构成 | multi | cond | 栏目、章节、图版范围；有实质介绍 |
| `illustrations` | 图像 | multi | cond | 图版数量、技法、是否彩色；给页码范围 |
| `editorial_stance` | 立场与导向 | single | opt | 来源所述编辑方针；与研究者判断分开 |
| `audience` | 读者对象 | single | cond | 来源明说的对象，不凭发行量反推 |
| `distribution` | 发行 | multi | cond | 定价、赠阅、代理、出口 |
| `editions` | 版次与重印 | multi | cond | 版次 + 年份 + 差异 |
| `holdings` | 馆藏 | multi | opt | 馆藏机构 + 索书号 + 残缺情况 |
| `digital_access` | 数字获取 | multi | opt | 链接 + 访问日期 + 覆盖范围 |
| `research_boundary` | 对象边界 | single | must | 与单篇文章、未刊样本、出版机构的界限 |

### `archive` 档案

- **判定测试**：未刊的文献形态（手稿、图纸、专利文件、合同、账册、信函、照片、技术报告）。
- **状态**：active
- **子类**：`drawing` 图纸／制图、`patent` 专利文件、`contract` 合同／委托书、`correspondence` 信函、`ledger` 账册／生产记录、`photograph` 照片、`sample_book` 未刊样本册／材料样本、`technical_report` 技术报告／检验记录、`manuscript` 手稿
- **不得用于**：已刊行的图录与期刊 → publication；二次文献（研究著作）→ publication(book) 或按角色 apparatus 不入库
- **边界规则**：
  - 读刊本不等于读手稿；转引不算读过原件，须在 access_note 说明实际读到的载体。
  - 同一份图纸的多个复制件不各建卡；用 instances 或 holdings 说明。

| 字段 | 中文 | 基数 | 要求 | 说明 |
|---|---|---|---|---|
| `title_original` | 原题 | single | must | 原件题名；无题名时用描述性暂题并标明性质 |
| `doc_type` | 文献类型 | single | must | 与 sub_type 一致 |
| `creators` | 制作者 | multi | must | 作者、绘图者、签发者、抄写者分别列 |
| `date_range` | 成文时间 | single | cond | 成文、签署、寄发分列；精度如实 |
| `place_of_origin` | 成文地 | single | cond | 链接 place |
| `language` | 语言 | single | cond | 原件语言 |
| `physical_form` | 载体形态 | single | cond | 纸、描图纸、蓝晒、照片；尺寸与页数 |
| `extent` | 数量 | single | opt | 页/张/件 + 单位 |
| `content_summary` | 内容摘要 | single | must | 这份文献实际写了什么，不写空泛介绍 |
| `related_objects` | 涉及对象 | multi | cond | 链接 work/building/institution；区分记载对象与被记载关系 |
| `holding_institution` | 保管机构 | single | cond | 链接 institution |
| `collection_ref` | 档号 | single | cond | 全宗/系列/卷/件号或索书号 |
| `provenance` | 来源与流传 | multi | opt | 移交、购藏、捐赠；不推测 |
| `access_note` | 阅读条件 | single | cond | 实际读到的是原件、影像还是刊本；转引须声明 |
| `published_in` | 刊录 | multi | opt | 链接 publication；全文/节录/转述性质 |
| `research_boundary` | 对象边界 | single | must | 与已刊图录、二次文献的界限 |

### `term` 术语

- **判定测试**：可下定义，指向一个具体词或词形（含材料名、工艺名、器物类型名）。
- **状态**：active
- **子类**：`material` 材料名、`technique_name` 工艺名、`object_type` 器物类型名、`style_name` 风格名（作为词时）、`professional_role` 职业/职务名、`concept` 一般概念
- **不得用于**：需多个术语构成的主张 → idea；以形态与扩散为研究对象的整体 → culture
- **边界规则**：
  - 材料名用 term(material)，并在 materials 属性组里给可得性、成本、加工限制； 当材料数量与属性复杂度增长到无法用字段表达时，才提出升为独立类型（见 upgrade_rules）。
  - 风格名（term）与风格实体（culture）不同：前者解释词义与译名，后者描述形态、扩散与分期。

| 字段 | 中文 | 基数 | 要求 | 说明 |
|---|---|---|---|---|
| `term_original` | 原词 | single | must | 原语言词形，不以文件名代替考证 |
| `term_language` | 原语 | single | cond | 语言代码 |
| `term_zh` | 中文词 | single | must | 首选译名；过宽译名会抹掉技术区别 |
| `translations` | 译名变体 | multi | opt | 有据的异译 |
| `avoid_translations` | 应避免的译法 | multi | opt | 常见误译及原因 |
| `definition` | 定义 | single | must | 必要特征；不能只用一个实例代替概念 |
| `scope_note` | 适用范围 | single | must | 适用、排除与边界情况 |
| `term_type` | 术语类别 | single | must | 材料名/工艺名/器物类型名/风格名/职务名/概念 |
| `first_attested` | 最早有据用例 | single | cond | 不给确定发明年；最早已见≠发明 |
| `coined_by` | 提出者 | multi | opt | 有据者才填 |
| `broader_terms` | 上位概念 | multi | cond | 分类依据 |
| `narrower_terms` | 下位概念 | multi | cond | 分析性细分与正式建档术语分开 |
| `distinctions` | 辨析 | multi | cond | 与易混概念的差别与可否替换 |
| `material_properties` | 材料属性 | multi | cond | 强度、耐热、透明度、可加工性；给来源或测试条件 |
| `availability` | 供应与可得性 | multi | cond | 产地、供应量、进口依赖；给年份 |
| `cost_note` | 成本特征 | single | opt | 相对成本或价格区间；不精确到无据数字 |
| `processing_limits` | 加工限制 | multi | cond | 成型、连接、收缩、老化等问题 |
| `usage_examples` | 用例 | multi | cond | 链接具体对象；实例特征不全部升为定义 |
| `research_boundary` | 对象边界 | single | must | 与风格实体、观念、器物实例的界限 |

### `idea` 观念

- **判定测试**：需一个以上术语才能说清的思想整体（设计原则、理论、纲领、论战主张）。
- **状态**：active
- **子类**：`principle` 设计原则、`theory` 理论、`doctrine` 纲领／教义、`polemic` 论战主张、`method_creed` 方法论信条
- **不得用于**：单词可定义者 → term；有组织与成员的团体 → institution
- **边界规则**：
  - 观念的提出者、首次表述、后续挪用分开记录；不把后世归纳写成当时主张。
  - 观念与口号不同：口号可作 term，须有来源标明其为口号。

| 字段 | 中文 | 基数 | 要求 | 说明 |
|---|---|---|---|---|
| `idea_statement` | 主张陈述 | single | must | 用一句可检验的话概括，不加褒贬 |
| `original_formulation` | 原始表述 | single | cond | 提出者的原话或原书表述，附定位 |
| `proponents` | 主张者 | multi | cond | 人物/机构 + 角色；区分提出、传播、挪用 |
| `first_stated` | 首次表述 | single | cond | 时间 + 场合；不确定标状态 |
| `key_terms` | 关键术语 | multi | cond | 链接 term；概念不能自造 |
| `context` | 语境 | single | cond | 针对什么状况提出的；与后世复述分开 |
| `arguments` | 论证 | multi | cond | 支撑理由，逐条 |
| `applications` | 应用 | multi | cond | 链接 work/institution/procedure；应用不等于主张者本人所为 |
| `critiques` | 批评 | multi | cond | 具名批评与时间；不把批评写成定论 |
| `influence` | 影响 | multi | cond | 后续引用与转化，区分直接影响与相似 |
| `research_boundary` | 对象边界 | single | must | 与单词术语、口号、运动的界限 |

### `event` 事件

- **判定测试**：一次性发生，有起止时间与参与者。
- **状态**：active
- **子类**：`exhibition` 展览、`fair` 博览会、`competition` 竞赛、`commission` 单次委托、`award` 评奖／授奖、`merger` 合并／重组、`dispute` 诉讼／纠纷、`disruption` 停产／火灾／罢工等中断、`lecture_series` 讲座／课程系列
- **不得用于**：反复发生的惯例 → procedure；长期存在的机构 → institution
- **边界规则**：
  - 「委托」作为单次发生用 event(commission)；委托的一般做法用 procedure。
  - 计划、举办、取消、延期分别记录；未举办者不得写成已举办。

| 字段 | 中文 | 基数 | 要求 | 说明 |
|---|---|---|---|---|
| `event_type` | 事件类型 | single | must | 与 sub_type 一致 |
| `date_range` | 起止 | single | must | 开始、结束、阶段；不随意延长终点 |
| `location` | 地点 | multi | cond | 链接 place/building |
| `organizers` | 组织者 | multi | cond | 机构/人物 + 角色 |
| `participants` | 参与者 | multi | cond | 人物/机构/作品 + 具体角色与阶段 |
| `cause` | 起因 | single | cond | 来源所述背景；解释不等于因果识别 |
| `process` | 经过 | multi | must | 按阶段或时间展开；计划/举办/取消分开写 |
| `outputs` | 产出 | multi | cond | 作品、奖项、决议、目录等 |
| `result` | 结果 | single | cond | 即时结果；与后续影响分开 |
| `later_impact` | 后续影响 | multi | cond | 须标明判断主体（谁认为有影响） |
| `documented_in` | 记载于 | multi | cond | 链接 archive/publication |
| `research_boundary` | 对象边界 | single | must | 与惯例、机构史的界限 |

### `procedure` 工序

- **判定测试**：可重复、有角色与步骤的操作或制造方法。
- **状态**：active
- **子类**：`manufacturing` 制造工艺、`assembly` 装配／连接、`forming` 成型（弯曲、冲压、浇铸等）、`finishing` 表面处理／涂饰、`printing` 印刷／复制、`decoration` 装饰工艺、`quality_control` 检验／品控、`drafting` 制图／打样
- **不得用于**：单次实施 → event；材料本身 → term(material)
- **边界规则**：
  - 工序表达一般做法，事件表达一次发生；同一材料在不同厂的参数差异写 constraints，不各建工序卡。
  - 步骤顺序只在来源支持时列出；不得由成品外观反推工序序列。

| 字段 | 中文 | 基数 | 要求 | 说明 |
|---|---|---|---|---|
| `action_name` | 动作名称 | single | must | 做什么、对什么做 |
| `purpose` | 目的 | single | must | 该工序要达成的效果 |
| `period_developed` | 发展期 | single | cond | 出现、成熟、普及分开判断 |
| `developed_by` | 发展者 | multi | opt | 证据充分才认定唯一发明者 |
| `inputs` | 输入 | multi | must | 材料、半成品、能源、信息 |
| `tools` | 工具与设备 | multi | cond | 工具、机器、模具；给年代或型号 |
| `steps` | 步骤 | multi | must | 有序动作 + 结果；不为凑格式编造序列 |
| `parameters` | 关键参数 | multi | cond | 温度、压力、时间、含水率；无据不给数字 |
| `division_of_labour` | 分工 | multi | cond | 谁做哪一步；与角色区分 |
| `mechanization` | 机械化程度 | single | cond | 手工/半机械/机械化；给年份与厂别 |
| `outputs` | 产出 | multi | must | 成品、次品、副产物 |
| `defects` | 缺陷与品控 | multi | opt | 常见缺陷、检验方式 |
| `constraints` | 限制 | multi | cond | 条件、局限、地区差异；不编造统一数值 |
| `predecessor` | 前身工艺 | multi | opt | 有据的继承关系；否则只作邻近比较 |
| `successor` | 后续工艺 | multi | opt | 替代与被替代的时间与范围 |
| `example_works` | 应用实例 | multi | cond | 链接 work；实例不升为通则 |
| `research_boundary` | 对象边界 | single | must | 与单次实施、材料本身的界限 |

## 五、关系谓词

| 谓词 | 中文 | 主语类型 | 宾语类型 | 逆向 | 说明 |
|---|---|---|---|---|---|
| `designed_by` | 由……设计 | work, building | person, institution | `designs` | 厂内集体设计写 institution；个人与机构同时存在时分两条 |
| `attributed_to` | 归属（存疑） | work, building, archive | person, institution | `has_attributed_work` | 来源存疑或旧归属；与 designed_by 互斥使用 |
| `manufactured_by` | 由……制造 | work | institution | `manufactures` | 授权生产用 licensed_to，不写 manufactured_by |
| `produced_at` | 生产于 | work | building, place | `site_of_production` | 厂址是 place，厂房是 building，二者择准确者 |
| `licensed_to` | 授权生产 | work | institution | `licensed_from` | 须有授权事实；仅有相似外观不得推定 |
| `employs_procedure` | 采用工艺 | work, institution | procedure | `applied_in` | 只连已建卡的工序；不确定不连 |
| `uses_material` | 使用材料 | work, building, procedure | term | `used_in` | object 须为 term(material) |
| `variant_of` | 为……的变体 | work | work | `has_variant` | 改款、改尺寸、换材料；不用于完全无关的两件 |
| `reissue_of` | 为……的再版 | work | work | `reissued_as` | 停产后再版；给再版年份 |
| `copy_of` | 为……的复制 | work, archive | work, archive | `copied_as` | 有据的复制行为；疑似仿制用 counterfeit_of |
| `counterfeit_of` | 被认定为仿制 | work | work | `counterfeited_as` | 须有认定依据，不写疑似 |
| `instance_of` | 为……的实物实例 | work | work | `has_instance` | 仅在实物单独建卡时使用 |
| `commissioned_by` | 由……委托 | work, building, event | person, institution, polity | `commissioned` | 委托方与购买者分开；单次委托亦可链 event(commission) |
| `owned_by` | 属……所有 | institution, work | person, family, institution | `owns` | 所有权与保管权分开 |
| `held_by` | 由……收藏保管 | work, archive | institution | `holds` | 馆藏关系；不等于所有权 |
| `succeeded_by` | 由……承继 | institution, procedure, culture | institution, procedure, culture | `succeeds` | 法人更替、工艺替代、形态演变三类不可混用 |
| `member_of` | 为……成员 | person | institution, family | `has_member` | 成员资格须由章程或名册支持；受雇不等于成员 |
| `employed_by` | 受雇于 | person | institution | `employs` | 给职位与起止 |
| `partner_of` | 与……合伙 | person, institution | person, institution | `partner_of` | 对称关系；须有合伙事实 |
| `trained_under` | 受业于 | person | person, institution | `trained` | 正式授业与受影响分开，后者不入正式关系 |
| `founded` | 创办 | person, family | institution | `founded_by` | 创办与首任管理者分开 |
| `directed` | 主持 | person | institution | `directed_by` | 校长、厂长、主编等职务 |
| `located_at` | 位于 | institution, building, event, work | place | `location_of` | work 仅在固定安置时使用 |
| `within` | 在……之内 | place, building | place | `contains` | 空间包含；不用于行政隶属 |
| `published_by` | 由……出版 | publication | institution | `publishes` | 出版者与印刷者分开 |
| `authored_by` | 由……著述 | publication, archive | person, institution | `authored` | 编者、译者另记角色 |
| `documents` | 记载了 | archive, publication | work, building, institution, person, event, procedure | `documented_in` | 证据关系；描述对象而非题材 |
| `depicts` | 描绘了 | work, archive | work, building, place, person | `depicted_in` | 图像内容；与被描绘对象的本体分开 |
| `exhibited_at` | 展出于 | work | event | `exhibited` | object 须为 event(exhibition/fair) |
| `organized_by` | 由……组织 | event | person, institution | `organized` | 主办、承办分开 |
| `awarded` | 获奖 | work, person, institution | event | `awarded_to` | object 须为 event(award) |
| `proposed_by` | 由……提出 | idea, term | person, institution | `proposed` | 提出与传播分开 |
| `applies_idea` | 实践了……主张 | work, institution, procedure | idea | `applied_by` | 须有来源说明其实践方式 |
| `associated_with` | 与……相关（有据的归属关系） | culture | person, institution, work, place | `associated_culture` | 仅用于文化形态与其载体的归属，不用于模糊联想 |
| `exemplifies` | 是……的典型例证 | work, building | culture, idea | `exemplified_by` | 须有来源明确将其置于该形态内 |
| `preceded_by` | 前于 | event, institution | event, institution | `followed_by` | 时间先后不等于因果 |
| `caused` | 导致 | event, procedure | event, institution | `caused_by` | 须有来源支持因果判断，不凭先后 |

## 六、值状态（反编造机制）

| 状态 | 中文 | 含义 | 证据列怎么写 | 无值时写什么 |
|---|---|---|---|---|
| `verified` | 已核对 | 已对照来源原文，或对照实物与权威记录，确认过该值本身。 | 证据列须有一个可回访定位（页码/馆藏号/URL+日期） | 必须给实值 |
| `stated` | 来源陈述 | 来源如此陈述，本系统尚未独立核对。 | 证据列须有一个可回访定位 | 必须给实值 |
| `inferred` | 推定 | 由已列证据推出，来源本身没有直说该值。 | 证据列须写 basis: 推定依据 | 必须给实值 |
| `disputed` | 有争议 | 两个及以上来源冲突，尚未裁决。 | 证据列须写 conflict: 冲突摘要 | 必须给实值 |
| `not_found` | 检索未见 | 已在声明范围内检索，未见记载。 | 证据列须写 scope: 检索范围 | （无值） |
| `not_applicable` | 不适用 | 该类对象在定义上不存在此属性。 | 证据列须写 reason: 不适用理由 | （无值） |
| `pending` | 待补 | 尚未检索，或需等下游来源（如后续章节）。 | 证据列须写 trigger: 何时由什么触发补全 | <待补> |

**整体证据状态由字段派生**：
- `unverified`：全部 must 字段均为 pending 或空
- `source_backed`：至少 1 个 must 字段为 verified/stated，其余为 pending 或断言型状态
- `partially_verified`：多数 must 字段为 verified/stated，但仍有 pending/disputed
- `externally_verified`：关键字段 verified，且证据来自 2 个以上独立性分组（同书不同章节只算 1 组）

## 七、证据语法（第二步起强制）

值状态只说「凭什么」，证据语法说「在哪一句」。两者缺一，值都无效。

```
[块号]「逐字引文」
```

- 引文须为所引块原文的连续子串，长度 6–200 字；禁止出现 ……、...、（略）、[…]。
- 引文比对前做归一：nfkc + strip_all_whitespace + unify_quotes + unify_dashes。
- 值中 ≥3 位的数字必须出现在所引原文中。
- 各状态最少引文：`verified` 1；`stated` 1；`inferred` 1；`disputed` 2；`not_found` 0；`not_applicable` 0；`pending` 0。

**没有 `sources/<doc_id>/blocks.jsonl` 时只做形式检查；一旦有块文件，引文不符即报错。**

## 八、卡片骨架

```markdown
---
id: <slug>
title: <中文名（原文名）>
type: <类型>
sub_type: <受控子类>
role: subject
sources:
  - doc_id: <doc-id>
    citation: <书目>
    location: <章节 + 页码/行段>
evidence_status: unverified
confidence: low
created: "YYYY-MM-DD"
updated: "YYYY-MM-DD"
---

## 描述

<两句话：对象是谁/是什么，范围与限定。不得只写来源范围声明>

## 核心内容

| 字段 | 值 | 值状态 | 证据 |
|---|---|---|---|
| <字段key> | <值> | pending | trigger: <何时补> |

## 外部补足

<本批次来源之外的补充，另注来源；没有就写：本批次无外部补足>

## 历史意义

<在具体条件下的作用；区分来源评价与研究分析>

## 比较与研究问题

<可比之处、可追问的联系、尚未证实的解释>

## 关系

| 谓词 | 目标 | 语境 | 证据 |
|---|---|---|---|

## 验证状态

<核对了什么、范围到哪、未解决什么>
```


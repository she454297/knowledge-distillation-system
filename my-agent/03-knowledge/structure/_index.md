# 知识结构索引（Structure Index）

> 依据「提示词 8」纯语义推理涌现，非聚类算法。多对多网状，一个 KU 可属多个 Topic；失去支撑的节点进休眠池，不删除。
> 层级主轴：`domain → dimension → theme → topic → KU`。

## 层级总览

```
domain: design-history 设计史（早期设计史：从史前工具到早期文明）
├── dimension: D1 材料与工艺（material-technique）
│   ├── theme: T1 生产技术与工具制造（production-technology）
│   │   ├── topic: 石器与金属工具制造技术（toolmaking-technology）
│   │   ├── topic: 制陶与陶瓷工艺（pottery-ceramics）
│   │   └── topic: 交通工具与造船设计（transport-shipbuilding）
│   └── theme: T2 早期家具与器物设计（furniture-objects）
│       └── topic: 早期家具设计（early-furniture）
├── dimension: D2 符号与传播（symbol-communication）
│   ├── theme: T3 书写与符号系统的发明（writing-symbol-systems）
│   │   ├── topic: 文字与书写系统的发明（writing-systems）
│   │   └── topic: 符号、权威与价值表达（symbol-authority-value）
├── dimension: D3 社会与空间（society-space）
│   └── theme: T4 早期文明的社会与空间（civilization-society-space）
│       └── topic: 早期文明的城市与城市规划（early-cities-planning）
└── dimension: D4 概念与史学（concept-historiography）
    └── theme: T5 设计史的史学与理论（design-historiography）
        └── topic: 设计史的概念与分期框架（design-history-concepts）
```

## 各 Topic 详情（研究问题 / 成员角色 / 边界）

### topic-1 文字与书写系统的发明（writing-systems）

- **研究问题**：早期文明如何发明和发展书写系统？文字载体（泥板/纸莎草/甲骨）如何塑造书写形式？
- **成员**：楔形文字、象形文字、腓尼基字母、线形文字 A/B、甲骨文、金文、大篆/小篆/楷书、纸莎草纸、祭祀体/世俗体（`term_anchor`）；楔形文字刻写、纸莎草纸制作（`procedure`）；阿希雷姆石棺、甲骨（`representative_work`）。
- **边界**：不含印章与货币（归 topic-2）；不含未破译文字的文明整体叙述（归 topic-7）。

### topic-2 符号、权威与价值表达（symbol-authority-value）

- **研究问题**：视觉符号如何表达权威、所有权与价值？从印章到货币如何演变？
- **成员**：印章/圆柱印章、货币/硬币（`term_anchor`）；吕底亚金币、苏美尔圆柱印章（`representative_work`）；饕餮、鼎、簋（`term_anchor`，礼器纹饰的象征）。
- **边界**：不含文字系统（归 topic-1）；鼎/簋的铸造工序归 topic-1 的 procedure（范铸法属 topic-1 之外，见 topic-3 边界说明——此处按"纹饰象征"而非"铸造技术"归入）。

### topic-3 石器与金属工具制造技术（toolmaking-technology）

- **研究问题**：从石器到金属的工具制造技术如何演进？勒瓦卢瓦、范铸法、冶铁如何改变生产？
- **成员**：奥杜韦、阿舍利、莫斯特、奥瑞纳（`culture`，作为工艺传统的载体）；勒瓦卢瓦技术、范铸法、冶铁、吹制玻璃（`procedure`）；工具、手斧、犁（`term_anchor`）。
- **边界**：不含制陶（归 topic-4）；不含造船（归 topic-5）。

### topic-4 制陶与陶瓷工艺（pottery-ceramics）

- **研究问题**：制陶工艺（彩陶、快轮、上釉）如何发展？陶器如何成为文明间贸易与文化交流的载体？
- **成员**：陶器、陶轮（`term_anchor`）；彩陶制作（`procedure`）；绳文、仰韶、龙山、奥贝德、乌鲁克（`culture`，以陶器为核心特征的考古文化）；奥贝德碗、卡马瑞斯陶罐、丰收者陶罐（`representative_work`）。
- **边界**：不含金属工艺（归 topic-3）；陶轮作为"第一个机械装置"的技术史意义与 topic-3 交叉（多对多）。

### topic-5 交通工具与造船设计（transport-shipbuilding）

- **研究问题**：早期交通工具（船、轮车）如何解决推进、操纵与结构问题？
- **成员**：双排桨快艇/三排桨座战船、轮子/轮车、独木舟（`term_anchor`）；黏土牛车模型（`representative_work`）；候姆皋弓（`boundary_case`，作为复合工具与船舶同为"部件结合"的设计）。
- **边界**：不含工具制造（归 topic-3）。

### topic-6 早期家具设计（early-furniture）

- **研究问题**：早期家具如何体现功能（便携、折叠）与象征（地位、动物图腾）？
- **成员**：图坦卡蒙折叠椅（`representative_work`）；赫特弗瑞丝、图坦卡蒙（`key_person`）；埃及文明（`historical_context`）。
- **边界**：窄（当前仅埃及家具），但 ≥2 KU 成立；待后续章节补充。

### topic-7 早期文明的城市与城市规划（early-cities-planning）

- **研究问题**：早期城市（苏美尔城邦、摩亨佐达罗）如何组织空间？城市规划如何体现社会阶层？
- **成员**：美索不达米亚、苏美尔、埃及、印度河流域、爱琴海（`historical_context`/文明）；摩亨佐达罗、克诺索斯、哈拉帕（`geographical_context`）；商朝、周朝、波斯帝国（`key_institution` 类政治实体，作为城市/政权的空间主体）。
- **边界**：不含文字/工具/制陶（分别归 topic-1/3/4）。

### topic-8 设计史的概念与分期框架（design-history-concepts）

- **研究问题**：如何定义"设计"？史前史/历史如何分期？文明与文化如何区分？
- **成员**：设计、史前、史前史、文明（定义）、文化（定义）、三时代体系（`term_anchor`）；托姆森、威尔逊、芒福德（`key_person`）。
- **边界**：不含具体物质文化对象（归 topic-1~7）。

## 多对多说明（诚实）

- 陶轮同时属于 topic-3（技术史）与 topic-4（陶瓷工艺）；
- 鼎/簋同时属于 topic-2（礼器象征）与 topic-1 相邻的范铸法工序（铸造）；
- 楔形文字同时属于 topic-1（文字）与 topic-2 相邻（作为"可视化表达"的一种，与印章并列）。

## 生命周期

所有节点 `active`；无休眠节点。这是首次发现，仅依据第一、二章 94 个 KU；后续章节引入新材料后，应只重推理受影响节点，不重算全局。

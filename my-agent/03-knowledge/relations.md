# 关系索引（Relation Index）

> 谓词受控于 `01-rules/知识元完整结构.md` 第 3 节（relation-types.yml）。
> 本索引为第一、二章知识元的正式关系，`review_status: evidence_backed_relation` 表示已有原文支持；方向按 subject→object。
> 关系门禁：每条关系须有 `source_span` 定位；证据不足的关系不列，保留为弱关联。

## 第一章 史前时代

| relation_id | subject | predicate | object | source_span | note |
|---|---|---|---|---|---|
| rel-001 | cultures/oldowan | predecessor_of | cultures/acheulean | § 最早的工具 | 奥杜韦工具之后的新式工具属于阿舍利 |
| rel-002 | cultures/mousterian | uses_procedure | procedures/levallois-technique | § 最早的工具 | 莫斯特类型由勒瓦卢瓦技术制作 |
| rel-003 | persons/jurgensen-thomsen | creator_of | terms/three-age-system | § 最早的工具 | 托姆森系统总结三时代体系 |
| rel-004 | persons/louis-leakey | associated_person | cultures/oldowan | § 最早的工具 | 利基在奥杜韦峡谷发现第一批奥杜韦工具 |
| rel-005 | works/holmgaard-bow | instantiates | terms/bow-and-arrow | § 最早的工具 | 候姆皋弓是弓的具体实例 |
| rel-006 | persons/daniel-wilson | introducer_of | terms/prehistoric | § 最早的工具 | 威尔逊向英语大众介绍「史前」一词 |

## 第二章 早期文明

| relation_id | subject | predicate | object | source_span | note |
|---|---|---|---|---|---|
| rel-101 | civilizations/sumer | located_at | places/mesopotamia | § 美索不达米亚 | 苏美尔位于美索不达米亚南部 |
| rel-102 | civilizations/sumer | creator_of | terms/cuneiform | § 美索不达米亚 | 苏美尔人发明楔形文字 |
| rel-103 | cultures/ubaid | predecessor_of | cultures/uruk | § 美索不达米亚 | 奥贝德（前5300–4000）早于乌鲁克（前4000–3100） |
| rel-104 | terms/coin | derived_from | terms/cylinder-seal | § 美索不达米亚 | 货币秉承于苏美尔印章的外形 |
| rel-105 | cultures/erlitou | predecessor_of | cultures/erligang | § 中国 | 青铜器制造在二里头之后的二里岗延续 |
| rel-106 | cultures/erlitou | predecessor_of | political-entities/shang-dynasty | § 中国 | 二里头在商朝之前（莎拉·艾兰视商朝为考古可证实第一朝代） |
| rel-107 | political-entities/shang-dynasty | predecessor_of | political-entities/zhou-dynasty | § 中国 | 周朝打败商朝后统治中国 |
| rel-108 | political-entities/shang-dynasty | uses_procedure | procedures/piece-mold-casting | § 中国 | 商朝最先应用范铸法 |
| rel-109 | political-entities/shang-dynasty | creator_of | terms/oracle-bone-script | § 中国 | 中国首个文字记载（甲骨文）出现在商朝 |
| rel-110 | civilizations/egypt | creator_of | terms/hieroglyphs | § 埃及 | 埃及人设计象形文字系统 |
| rel-111 | places/phoenicia | creator_of | terms/phoenician-alphabet | § 腓尼基 | 腓尼基人发明音标字母系统 |
| rel-112 | terms/phoenician-alphabet | exemplified_by | works/ahiram-sarcophagus | § 腓尼基 | 现存最早腓尼基字母雕刻在阿希雷姆石棺上 |
| rel-113 | cultures/minoan | part_of | civilizations/aegean | § 爱琴海文明 | 米诺斯是爱琴海文明组成部分 |
| rel-114 | cultures/mycenaean | part_of | civilizations/aegean | § 爱琴海文明 | 迈锡尼是爱琴海文明组成部分 |
| rel-115 | cultures/harappan | part_of | civilizations/indus-valley | § 印度河流域文明 | 哈拉帕文化是印度河流域文明的基础 |
| rel-116 | works/tutankhamun-folding-stool | associated_person | persons/tutankhamen | § 埃及 | 折椅实例出土于图坦卡蒙墓 |
| rel-117 | persons/cyrus-the-great | associated_person | political-entities/persian-empire | § 美索不达米亚 | 居鲁士是波斯国王 |
| rel-118 | persons/croesus | associated_person | political-entities/lydia | § 美索不达米亚 | 克利萨斯王是吕底亚国王 |
| rel-119 | events/persian-conquest-of-babylon | occurred_at | places/mesopotamia | § 美索不达米亚 | 巴比伦在美索不达米亚 |
| rel-120 | terms/oracle-bone-script | has_subject | political-entities/shang-dynasty | § 中国 | 甲骨卜辞记录商朝王室宗谱（反向：商朝为甲骨文所涉对象） |

> 反向投影说明：以上只记正向边；`created_by`、`successor_of`、`procedure_used_by`、`source_of`、`member_of` 等反向由 inverse 映射派生，不重复记。
> `rel-120` 的 has_subject 方向为「甲骨文 → 商朝」（甲骨文记录商朝宗谱），如需「商朝拥有甲骨文」请用其 inverse `subject_of` 表达，本表保留正向。

## 弱关联（不进入正式关系，供后续判读）

- cultures/oldowan → civilizations/… （设计以工具制造为最初载体，语义待界定）
- terms/design → cultures/oldowan （「设计」以奥杜韦工具为实例，exemplified_by 候选）
- political-entities/qin-dynasty → political-entities/zhou-dynasty （秦取代周，replaces 候选）
- persons/lewis-mumford → terms/civilization-definition （芒福德提出文明/文化定义，introducer_of 候选）

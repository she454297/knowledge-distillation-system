# 知识元提取 · web-2026-morris-ideal-book · batch-01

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

### S0001 · 第 1–1 行 · （无标题）

# William Morris

### S0002 · 第 2–2 行 · The Ideal Book

## The Ideal Book

### S0003 · 第 3–9 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

By the ideal book, I suppose we are to understand a book not limited by commercial exigencies of price: we can do what we like with it, according to what its nature, as a book, demands of Art.
But we may conclude, I think, that its maker will limit us somewhat; a work on differential calculus, a medical work, a dictionary, a collection of statesmen's speeches, of a treatise on manures, such books, though they might be handsomely and well printed, would scarcely receive ornament with the same exuberance as a volume of lyrical poems, or a standard classic, or such like.
A work on Art, I think, bears less of ornament than any other kind of book (NON BIS IN IDEM is a good motto);

### S0004 · 第 3–9 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

again, a book that must have illustrations, more or less utilitarian, should, I think, have no actual ornament at all, because the ornament and the illustration must almost certainly fight. Still, whatever the subject-matter of the book may be, and however bare it may be of decoration, it can still be a work of art, if the type be good and attention be paid to its general arrangement.
All here present, I should suppose, will agree in thinking an opening of Schoeffer's 1462 Bible beautiful, even when it has neither been illuminated nor rubricated; the same may be said of Schüssler, or Jenson, or, in short, of any of the good old printers;

### S0005 · 第 3–9 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

their works, without any further ornament than they derived from the design and arrangement of the letters were definite works of art.
In fact a book, printed or written, has a tendency to be a beautiful object, and that we of this age should generally produce ugly books, shows, I fear, something like malice prepense - a determination to put our eyes in our pockets wherever we can.
Well, I lay it down, first, that a book quite un-ornamented can look actually and positively beautiful, and not merely un-ugly, if it be, so to say, architecturally good, which by the by, need not add much to its price, since it costs no more to pick up pretty stamps than ugly ones, and the taste and forethought that goes to the proper setting, position, and so on, will soon grow into a habit, if cultivated, and will not take up much of the master-printer's time when taken with his other necessary business.
Now, then, let us see what this architectural arrangement claims of us.

### S0006 · 第 11–11 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

First, the pages must be clear and easy to read; which they can hardly be unless.

### S0007 · 第 13–13 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

Secondly, the type is well designed; and

### S0008 · 第 15–54 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

Thirdly, whether the margins be small or big, they must be in due proportion to the page of letter.
For clearness of reading, the things necessary to be heeded are, first, that the letters should be properly put on their bodies, and, I think, especially that there should be small whites between them.
It is curious, but to me certain, that the irregularity of some early type, notably the roman letter of the early printers of Rome, which is, of all roman type, the rudest, does not tend towards illegibility: what does do so, is the lateral compression of the letter, which necessarily involves the over-thinning out of its shape. Of course I do not mean to say that the above-mentioned irregularity is other than a fault to be corrected.
One thing should never be done in ideal printing, the spacing out of letters, that is, putting an extra white between them;

### S0009 · 第 15–54 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

except in such hurried and unimportant work as newspaper printing, it is inexcusable.
This leads us to the second matter on this head, the lateral spacing of words (the whites between them). To make a beautiful page great attention should be paid to this, which, I fear, is not often done. No more white should be used between the words than just clearly cuts them of from one another; if the whites are bigger than this it both tends to illegibility and makes the page ugly.
I remember once buying a handsome fifteenth-century Venetian book, and I could not tell at first why some of its pages were so worrying to read, and so commonplace and vulgar to look at, for there was no fault to find with the type. But presently it was accounted for by the spacing;

### S0010 · 第 15–54 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

for the said pages were spaced like a modern book, i.e., the black and white nearly equal. Next, if you want a legible book, the white should be white and the black black.
When that excellent journal the Westminster Gazette, first came out, there was a discussion on the advantages of its green paper, in which a good deal of nonsense was talked. My friend, Mr.
Jacobi, being a practical printer, set these wise men right, if they noticed his letter, which I fear they did not, by pointing out that what they had done was to lower the tone (not the moral tone) of the paper, and that, therefore, in order to make it legible as ordinary black and white, they should make their black blacker - which of course they do not do. You may depend upon it that a grey page is very trying to the eyes.
As above said, legibility depends also much on the design of the letter;

### S0011 · 第 15–54 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

and again I take up the cudgels against compressed type, and that especially in Roman letters: the full-sized lower-case letters a, b, d, & c, should be designed on something like a square to get good results: otherwise one may fairly say that there is no room for the design.
Furthermore, each letter should have its due characteristic drawing; e.g., the thickening out for a b, should not be of the same kind as that for a d; a u should not merely be an n turned upside down;

### S0012 · 第 15–54 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

the dot of the i should not be a circle drawn with compasses, but a delicately drawn diamond, and so on. To be short, the letters should be designed by an artist, and not an engineer. As to the forms of letters in England (I mean Great Britain), there has been much progress within the last forty years.
The sweltering hideousness of the Bodoni letter, the most illegible type that was ever cut, with its preposterous thicks and thins, has been mostly relegated to works that do not profess anything but the baldest utilitarianism (though why even utilitarianism should use illegible types, I fail to see), and Caslon's letter, and the somewhat wiry, but in its way, elegant old-faced type cut in our own days, has largely taken its place.
It is rather unlucky, however, that a somewhat low standard of excellence has been accepted for the design of modern roman type at its best, the comparatively poor and wiry letter of Plantin, and the Elzeviers, having served for the model, rather than the generous and logical designs of the fifteenth-century Venetian printers, at the head of whom stands Nicholas Jenson.
When it is so obvious that this is the best and clearest roman type yet struck, it see

### S0013 · 第 15–54 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

ms a pity that we should make our starting point for a possible new departure at any period worse than the best. If any of you doubt the superiority of this type over that of the seventeenth century, the study of a specimen enlarged about five times will convince him, I should think.
I must admit, however, that a commercial consideration comes in here, to wit, that the Jenson letters take up more room than the imitations of the seventeenth century; and that touches on another commercial difficulty; to wit, that you cannot have a book either handsome or clear to read which is printed in small characters.
For my part, except where books smaller than an ordinary octavo are wanted, I would fight against anything smaller than pica; but at any rate small pica seems to me the smallest type that should be used in the body of any book. I might suggest to printers that if they want to get more in they can reduce the size of the leads, or leave them out altogether.
Of course this is more desirable in some types than others;

### S0014 · 第 15–54 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

e.g., Caslon's letter, which has long ascenders and descenders, never needs leading, except for special purposes.
I have hitherto had a fine and generous roman type in my mind, but after all, a certain amount of variety is desirable, and when you have once got your roman letter as good as the best that has been, I do not think you will find much scope for development of it. I would, therefore, put in a word for some form of gothic letter for use in our improved printed book.
This may startle some of you, but you must remember that except for a very remarkable type used very seldom by Berthelette (I have only seen two books in this type, Bartholomew the Englishman, and the Gower of 1532), English black-letter, since the days of Wynkyn de Worde, has been always the letter which was introduced from Holland about that time (I except again, of course, the modern imitations of Caxton).
Now this, though a handsome and stately letter, is not very easy reading, it is too much compressed, too spiky, and, so too say, too prepensely Gothic.
But there are many types which are of a transitional character and of all degrees of transition;

### S0015 · 第 15–54 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

from those which do little more than take in just a little of the crisp floweriness of the gothic, like some of the Mentelin or quasi-Mentelin ones (which, indeed, are models of beautiful simplicity), or, say, like the letter of the Ulm Ptolemy, of which it is difficult to say whether it is gothic or roman, to the splendid Mainz type, of which, I suppose, the finest example is the Schoeffer Bible of 1462, and which is almost wholly gothic.
This gives us a wide field for variety, I think, so I make the suggestion to you, and leave this part of the subject with two remarks: first, that a good deal of the difficulty of reading gothic books is caused by the numerous contractions in them, which were a survival of the practice of the scribes;

### S0016 · 第 15–54 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

and in a lesser degree by the over abundance of tied letters, both of which drawbacks I take if for granted would be absent in modern types founded on these semi-gothic letters.
And, secondly, that in my opinion the capitals are the strong side of roman, and the lower-case of gothic letter, which is but natural, since the roman was originally an alphabet of capitals, and the lower-case a deduction from them.
We now come to the position of the page of print on the paper, which is a most important point, and one that till quite lately has been wholly misunderstood by modern, and seldom done wrong by ancient printers, or indeed by producers of books of any kind. On this head, I must begin by reminding you that we only occasionally see one page of a book at a time;

### S0017 · 第 15–54 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

the two pages making an opening are really the unit of the book, and this was thoroughly understood by the old book producers.
I think you will seldom find a book, produced before the eighteenth century, and which has not been cut down by that enemy of books (and of the human race), the binder, in which this rule is not adhered to: that the hinder edge (that which is bound in) must be the smallest member of the margins, the head margin must be larger than this, the fore larger still, and the tail largest of all.
I assert that, to the eye of any man who knows what proportion is, this looks satisfactory, and that no other does so look. But the modern printer, as a rule, dumps down his page in what he calls the middle of the paper, which is often not even really the middle, as he measures his page from the headline, if he has one, though it is not really part of the page, but a spray of type only faintly staining the head of the paper.
Now I go so far as to say that any book in which the page is properly put on the paper, is tolerable to look at, however poor the type may be - always so long as there is no `ornament' which may spoil the whole thing. Whereas any book in which the page

### S0018 · 第 15–54 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

is wrongly set on the paper is intolerable to look at, however good the type and ornaments may be.
I have got on my shelves now a Jenson's Latin Pliny, which, in spite of its beautiful type and handsome painted ornaments, I dare scarcely look at, because the binder (adjectives fail me here) has chopped off two-thirds of the tail margin. Such stupidities are like a man with his coat buttoned up behind, or a lady with her bonnet put on hindside foremost.
Before I finish this section I should like to say a word concerning large paper copies. I am clean against them, though I have sinned a good deal in that way myself, but that was in the days of ignorance, and I petition for pardon on that ground only. If you want to publish a handsome edition of a book as well as a cheap one, do so;

### S0019 · 第 15–54 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

but let them be two books, and if you (or the public) cannot afford this, spend your ingenuity and your money in making the cheap book as sightly as you can.
Your making a large paper copy out of the small one lands you in a dilemma even if you reimpose the pages for the larger paper, which is not often done I think. If the margins are right for the smaller book, they must be wrong for the larger, and you have to offer the public the worse book at the bigger price.
If they are right for the large paper they are wrong for the small, and thus spoil it, as we have seen above that they must do; and that seems scarcely fair to the general public - from the point of view of artistic morality - who might have had a book that was sightly, though not high priced.
As to the paper of our ideal book we are at a great disadvantage compared with past times. Up to the end of the fifteenth, or, indeed, the first quarter of the sixteenth centuries, no bad paper was made, and the greater part was very good indeed. At present there is very little good paper made, and most of it is very bad. Our ideal book must, I think, be printed on hand-made paper as good as it can be made;

### S0020 · 第 15–54 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

penury here will make a poor book of it.
Yet if machine-made paper must be used, it should not profess fineness or luxury;

### S0021 · 第 15–54 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

but should show itself for what it is. For my part I decidedly prefer the cheaper papers that are used for the journals, so far as appearance is concerned, to the thick, smooth, sham-fine papers on which respectable books are printed, and the worst of these are those which imitate the structure of hand-made papers.
But granted your hand-made paper, there is something to be said about its substance. A small book should not be printed on thick paper, however good it may be. You want a book to turn over easily, and to lie quiet while you are reading it, which is impossible, unless you keep heavy paper for big books.
And, by the way, I wish to make a protest against the superstition that only small books are comfortable to read. Some small books are tolerably comfortable, but the best of them are not so comfortable as a fairly big folio, the size, say, of an uncut Polyphilus, or somewhat bigger.
The fact is, a small book seldom does lie quiet, and you have either to cramp you hand by holding it, or else to put it on the table with a paraphernalia of matters to keep it down, a table-spoon on one side, a knife on another, and so on, which things always tumble off at a critical moment, a

### S0022 · 第 15–54 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

nd fidget you out of the repose which is absolutely necessary to reading.
Whereas, a big folio lies quiet and majestic on the table, waiting kindly till you please to come to it, with its leaves flat and peaceful, giving you no trouble of body, so that your mind is free to enjoy the literature which its beauty enshrines.
So far, then, I have been speaking of books whose only ornament is the necessary and essential beauty which arises out of the fitness of a piece of craftsmanship for the use which it is made. But if we get as far as that, no doubt from such craftsmanship definite ornament will arise, and will be used, sometimes with wise forbearance, sometimes with prodigality equally wise.
Meantime, if we really feel impelled to ornament our books, no doubt we ought to try what we can do;

### S0023 · 第 15–54 行 · The Ideal Book

> 参考文献列表条目，不是本次的提取对象。不要为它建卡，也不要引用它当证据。

but in this attempt we must remember one thing, that if we think the ornament is ornamentally a part of the book merely because it is printed with it, and bound up with it, we shall be much mistaken.
The ornament must form as much a part of the page as the type itself, or it will miss its mark, and in order to succeed, and to be ornament, it must submit to certain limitations, and become architectural; a mere black and white picture, however interesting it may be as a picture, may be far from an ornament in a book; while on the other hand, a book ornamented with pictures that are suitable for that, and that only, may become a work of art second to none, save a fine building duly decorated, or a fine piece of literature.
These two latter things are, indeed, the only absolutely necessary gift that we should claim of art. The picture-book is not, perhaps, absolutely necessary to man's life, but it gives us such endless pleasure, and is so intimately connected with the other absolutely necessary art of imaginative literature that it must remain one of the very worthiest things towards the production of which reasonable men should strive.

### S0024 · 第 55–55 行 · Bibliographical Note

## Bibliographical Note

### S0025 · 第 57–57 行 · Bibliographical Note > Title

### Title

### S0026 · 第 59–59 行 · Bibliographical Note > Title

The Ideal Book

### S0027 · 第 61–61 行 · Bibliographical Note > Delivery

### Delivery

### S0028 · 第 63–63 行 · Bibliographical Note > Delivery

1. 19th June 1893, at the Bibliographical Society, London

### S0029 · 第 65–65 行 · Bibliographical Note > Publication

### Publication

### S0030 · 第 67–67 行 · Bibliographical Note > Publication

1. Transactions of the Bibliographical Society, 1893


## 1b 本文件的破损点（引文不得跨越）

（本文件未登记破损点。）

## 2 机械候选（只是线索，不是判定）

下面这些提法是正则从块里捞出来的，用来防止漏读。它们**没有类型判断力**：
「××博物馆」可能该建 building 也可能该建 institution，也可能只是 mention。

- S0001：William Morris（线索:person）
- S0002：The Ideal Book（线索:person）
- S0010：Westminster Gazette（线索:person）
- S0012：Great Britain（线索:person）、Nicholas Jenson（线索:person）
- S0015：Schoeffer Bible（线索:person）、Ulm Ptolemy（线索:person）
- S0018：Latin Pliny（线索:person）
- S0024：Bibliographical Note（线索:person）
- S0026：The Ideal Book（线索:person）
- S0028：Bibliographical Society（线索:person）
- S0030：Bibliographical Society（线索:person）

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
  "doc_id": "web-2026-morris-ideal-book",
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

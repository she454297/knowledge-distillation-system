# 知识元提取 · pg-31596-printing-1902 · batch-01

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

# The Art and Craft of Printing — 1902 edition, Gutenberg transcription

### S0002 · 第 3–3 行 · P0000

## P0000

### S0003 · 第 5–5 行 · P0000

Transcriber’s Note:

### S0004 · 第 7–7 行 · P0001

## P0001

### S0005 · 第 9–9 行 · P0001

This book contains three major sections and some end-notes, but the original did not include a table of contents. The following links will take you directly to each section:

### S0006 · 第 11–11 行 · P0002

## P0002

### S0007 · 第 13–13 行 · P0002

A NOTE ON FOUNDING THE KELMSCOTT PRESS THE IDEAL BOOK AN ESSAY ON PRINTING ORIGINAL END-NOTES

### S0008 · 第 15–15 行 · P0003

## P0003

### S0009 · 第 17–17 行 · P0003

Several facsimile page images from the original book are included. Each one links to a larger copy of the image.

### S0010 · 第 19–19 行 · P0004

## P0004

### S0011 · 第 21–21 行 · P0004

Additional Transcriber’s Notes occur after the original end-notes.

### S0012 · 第 23–23 行 · P0005

## P0005

### S0013 · 第 25–25 行 · P0005

Specific text corrections made by the Online Distributed Proofreading Team are mentioned in the Transcriber’s Notes and indicated in the text by a dotted gray line under the change. Scroll the mouse over the word and the original text will appear.

### S0014 · 第 27–27 行 · P0006

## P0006

### S0015 · 第 29–29 行 · P0006

Errors mentioned in the End-Notes for the original book have not been corrected in this edition, but are indicated in the text by a dashed red line . Scrolling the mouse over the word will show the correction indicated in the End-Notes.

### S0016 · 第 31–31 行 · P0007

## P0007

### S0017 · 第 33–33 行 · P0007

THE ART AND CRAFT OF PRINTING, BY WILLIAM MORRIS.

### S0018 · 第 35–35 行 · P0008

## P0008

### S0019 · 第 37–37 行 · P0008

A NOTE BY WILLIAM MORRIS ON HIS AIMS IN FOUNDING THE KELMSCOTT PRESS, TOGETHER WITH A SHORT DESCRIPTION OF THE PRESS BY S. C. COCKERELL, AND AN ANNOTATED LIST OF THE BOOKS PRINTED THEREAT.

### S0020 · 第 39–39 行 · P0009

## P0009

### S0021 · 第 41–41 行 · P0009

Copyright, 1902 By H. M. O’Kane

### S0022 · 第 43–43 行 · P0010

## P0010

### S0023 · 第 45–45 行 · P0010

NOTE BY WILLIAM MORRIS ON HIS AIMS IN FOUNDING THE KELMSCOTT PRESS

### S0024 · 第 47–47 行 · P0011

## P0011

### S0025 · 第 49–49 行 · P0011

I began printing books with the hope of producing some which would have a definite claim to beauty, while at the same time they should be easy to read and should not dazzle the eye, or trouble the intellect of the reader by eccentricity of form in the letters. I have always been a great admirer of the calligraphy of the Middle Ages, & of the earlier printing which took its place. As to the fifteenth-century books, I had noticed that they were always beautiful by force of the mere typography, even without the added ornament, with which many of them are so lavishly supplied. And it was the essence of my undertaking to produce books which it would be a pleasure to look upon as pieces of printing and arrangement of type. Looking at my adventure from this point of view then, I found I had to consider chiefly the following things: the paper, the form of the type, the relative spacing of the letters, the words, and the lines; and lastly the position of the printed matter on the page. It was a matter of course that I should consider it necessary that the paper should be hand-made, both for the sake of durability and appearance. It would be a very false economy to stint in the quality of the paper as to price: so I had only to think about the kind of hand-made paper. On this head I came to two conclusions: 1st, that the paper must be wholly of linen (most hand-made papers are of cotton today), and must be quite ‘hard,’ i. e., thoroughly well sized; and 2nd, that, though it must be ‘laid’ and not ‘wove’ (i. e., made on a mould made of obvious wires), the lines caused by the wires of the mould must not be too strong, so as to give a ribbed appearance. I found that on these points I was at one with the practice of the paper-makers of the fifteenth century; so I took as my model a Bolognese paper of about 1473. My friend Mr. Batchelor, of Little Chart, Kent, carried out my views very satisfactorily, and produced from the first the excellent paper, which I still use.

### S0026 · 第 51–51 行 · P0012

## P0012

### S0027 · 第 53–53 行 · P0012

Next as to type. By instinct rather than by conscious thinking it over, I began by getting myself a fount of Roman type. And here what I wanted was letter pure in form; severe, without needless excrescences; solid, without the thickening and thinning of the line, which is the essential fault of the ordinary modern type, and which makes it difficult to read; and not compressed laterally, as all later type has grown to be owing to commercial exigencies. There was only one source from which to take examples of this perfected Roman type, to wit, the works of the great Venetian printers of the fifteenth century, of whom Nicholas Jenson produced the completest and most Roman characters from 1470 to 1476. This type I studied with much care, getting it photographed to a big scale, and drawing it over many times before I began designing my own letter; so that though I think I mastered the essence of it, I did not copy it servilely; in fact, my Roman type, especially in the lower case, tends rather more to the Gothic than does Jenson’s.

### S0028 · 第 55–55 行 · P0013

## P0013

### S0029 · 第 57–57 行 · P0013

After a while I felt that I must have a Gothic as well as a Roman fount; and herein the task I set myself was to redeem the Gothic character from the charge of unreadableness which is commonly brought against it. And I felt that this charge could not be reasonably brought against the types of the first two decades of printing: that Schoeffer at Mainz, Mentelin at Strasburg, and Gunther Zainer at Augsburg, avoided the spiky ends and undue compression which lay some of the later type open to the above charge. Only the earlier printers (naturally following therein the practice of their predecessors the scribes) were very liberal of contractions, and used an excess of ‘tied’ letters, which, by the way, are very useful to the compositor. So I entirely eschewed contractions, except for the ‘&,’ and had very few tied letters, in fact none but the absolutely necessary ones. Keeping my end steadily in view, I designed a black-letter type which I think I may claim to be as readable as a Roman one, and to say the truth I prefer it to the Roman. This type is of the size called Great Primer (the Roman type is of ‘English’ size); but later on I was driven by the necessities of the Chaucer (a double-columned book) to get a smaller Gothic type of Pica size.

### S0030 · 第 59–59 行 · P0014

## P0014

### S0031 · 第 61–61 行 · P0014

The punches for all these types, I may mention, were cut for me with great intelligence and skill by Mr. E. P. Prince, and render my designs most satisfactorily.

### S0032 · 第 63–63 行 · P0015

## P0015

### S0033 · 第 65–65 行 · P0015

Now as to the spacing: First, the ‘face’ of the letter should be as nearly conterminous with the ‘body’ as possible, so as to avoid undue whites between the letters. Next, the lateral spaces between the words should be (a) no more than is necessary to distinguish clearly the division into words, and (b) should be as nearly equal as possible. Modern printers, even the best, pay very little heed to these two essentials of seemly composition, and the inferior ones run riot in licentious spacing, thereby producing, inter alia, those ugly rivers of lines running about the page which are such a blemish to decent printing. Third, the whites between the lines should not be excessive; the modern practice of ‘leading’ should be used as little as possible, and never without some definite reason, such as marking some special piece of printing. The only leading I have allowed myself is in some cases a ‘thin’ lead between the lines of my Gothic pica type: in the Chaucer and the double-columned books I have used a ‘hair’ lead, and not even this in the 16mo books. Lastly, but by no means least, comes the position of the printed matter on the page. This should always leave the inner margin the narrowest, the top somewhat wider, the outside (fore-edge) wider still, and the bottom widest of all. This rule is never departed from in mediæval books, written or printed. Modern printers systematically transgress against it; thus apparently contradicting the fact that the unit of a book is not one page, but a pair of pages. A friend, the librarian of one of our most important private libraries, tells me that after careful testing he has come to the conclusion that the mediæval rule was to make a difference of 20 per cent. from margin to margin. Now these matters of spacing and position are of the greatest importance in the production of beautiful books; if they are properly considered they will make a book printed in quite ordinary type at least decent and pleasant to the eye. The disregard of them will spoil the effect of the best designed type.

### S0034 · 第 67–67 行 · P0016

## P0016

### S0035 · 第 69–69 行 · P0016

It was only natural that I, a decorator by profession, should attempt to ornament my books suitably: about this matter, I will only say that I have always tried to keep in mind the necessity for making my decoration a part of the page of type. I may add that in designing the magnificent and inimitable woodcuts which have adorned several of my books, and will above all adorn the Chaucer which is now drawing near completion, my friend Sir Edward Burne-Jones has never lost sight of this important point, so that his work will not only give us a series of most beautiful and imaginative pictures, but form the most harmonious decoration possible to the printed book.

### S0036 · 第 71–71 行 · P0017

## P0017

### S0037 · 第 73–73 行 · P0017

Kelmscott House, Upper Mall, Hammersmith. Nov. 11, 1895

### S0038 · 第 75–75 行 · P0018

## P0018

### S0039 · 第 77–77 行 · P0018

A SHORT HISTORY AND DESCRIPTION OF THE KELMSCOTT PRESS.

### S0040 · 第 79–79 行 · P0019

## P0019

### S0041 · 第 81–81 行 · P0019

The foregoing article was written at the request of a London bookseller for an American client who was about to read a paper on the Kelmscott Press. As the Press is now closing, and its seven years’ existence will soon be a matter of history, it seems fitting to set down some other facts concerning it while they can still be verified; the more so as statements founded on imperfect information have appeared from time to time in newspapers and reviews.

### S0042 · 第 83–83 行 · P0020

## P0020

### S0043 · 第 85–85 行 · P0020

As early as 1866 an edition of The Earthly Paradise was projected, which was to have been a folio in double columns, profusely illustrated by Sir Edward Burne-Jones, and typographically superior to the books of that time. The designs for the stories of Cupid and Psyche, Pygmalion and the Image, The Ring given to Venus, and the Hill of Venus, were finished, and forty-four of those for Cupid and Psyche were engraved on wood in line, somewhat in the manner of the early German masters. About thirty-five of the blocks were executed by William Morris himself, and the remainder by George Y. Wardle, G. F. Campfield, C. J. Faulkner, and Miss Elizabeth Burden. Specimen pages were set up in Caslon type, and in the Chiswick Press type afterwards used in The House of the Wolfings, but for various reasons the project went no further. Four or five years later there was a plan for an illustrated edition of Love is Enough, for which two initial L’s and seven side ornaments were drawn and engraved by William Morris. Another marginal ornament was engraved by him from a design by Sir E. Burne-Jones, who also drew a picture for the frontispiece, which has now been engraved by W. H. Hooper for the final page of the Kelmscott Press edition of the work. These side ornaments, three of which appear on the opposite page, are more delicate than any that were designed for the Kelmscott Press, but they show that when the Press was started the idea of reviving some of the decorative features of the earliest printed books had been long in its founder’s mind. At this same period, in the early seventies, he was much absorbed in the study of ancient manuscripts, and in writing out and illuminating various books, including a Horace and an Omar Khayyám, which may have led his thoughts away from printing. In any case, the plan of an illustrated Love is Enough, like that of the folio Earthly Paradise, was abandoned.

### S0044 · 第 87–87 行 · P0021

## P0021

### S0045 · 第 89–89 行 · P0021

Although the books written by William Morris continued to be reasonably printed, it was not until about 1888 that he again paid much attention to typography. He was then, and for the rest of his life, when not away from Hammersmith, in daily communication with his friend and neighbour Emery Walker, whose views on the subject coincided with his own, and who had besides a practical knowledge of the technique of printing. These views were first expressed in an article by Mr. Walker in the catalogue of the exhibition of the Arts and Crafts Exhibition Society, held at the New Gallery in the autumn of 1888. As a result of many conversations, The House of the Wolfings was printed at the Chiswick Press at this time, with a special type modelled on an old Basel fount, unleaded, and with due regard to proportion in the margins. The title-page was also carefully arranged. In the following year The Roots of the Mountains was printed with the same type (except the lower case e), but with a differently proportioned page, and with shoulder-notes instead of head-lines. This book was published in November, 1889, and its author declared it to be the best-looking book issued since the seventeenth century. Instead of large paper copies, which had been found unsatisfactory in the case of The House of the Wolfings, two hundred and fifty copies were printed on Whatman paper of about the same size as the paper of the ordinary copies. A small stock of this paper remained over, and in order to dispose of it seventy-five copies of the translation of the Gunnlaug Saga, which first appeared in the Fortnightly Review of January, 1869, and afterwards in Three Northern Love Stories, were printed at the Chiswick Press. The type used was a black-letter copied from one of Caxton’s founts, and the initials were left blank to be rubricated by hand. Three copies were printed on vellum. This little book was not however finished until November, 1890.

### S0046 · 第 91–91 行 · P0022

## P0022

### S0047 · 第 93–93 行 · P0022

Meanwhile William Morris had resolved to design a type of his own. Immediately after The Roots of the Mountains appeared, he set to work upon it, and in December, 1889, he asked Mr. Walker to go into partnership with him as a printer. This offer was declined by Mr. Walker; but, though not concerned with the financial side of the enterprise, he was virtually a partner in the Kelmscott Press from its first beginnings to its end, and no important step was taken without his advice and approval. Indeed, the original intention was to have the books set up in Hammersmith and printed at his office in Clifford’s Inn. It was at this time that William Morris began to collect the mediæval books of which he formed so fine a library in the next six years. He had made a small collection of such books years before, but had parted with most of them, to his great regret. He now bought with the definite purpose of studying the type and methods of the early printers. Among the first books so acquired was a copy of Leonard of Arezzo’s History of Florence, printed at Venice by Jacobus Rubeus in 1476, in a Roman type very similar to that of Nicholas Jenson. Parts of this book and of Jenson’s Pliny of 1476 were enlarged by photography in order to bring out more clearly the characteristics of the various letters; and having mastered both their virtues and defects, William Morris proceeded to design the fount of type which, in the list of December, 1892, he named the Golden type, from The Golden Legend, which was to have been the first book printed with it. This fount consists of eighty-one designs, including stops, figures, and tied letters. The lower case alphabet was finished in a few months. The first letter having been cut in Great Primer size by Mr. Prince, was thought too large, and ‘English’ was the size resolved upon. By the middle of August, 1890, eleven punches had been cut. At the end of the year the fount was all but complete.

### S0048 · 第 95–95 行 · P0023

## P0023

### S0049 · 第 97–97 行 · P0023

On Jan. 12th, 1891, a cottage, No. 16, Upper Mall, was taken. Mr. William Bowden, a retired master-printer, had already been engaged to act as compositor and pressman. Enough type was then cast for a trial page, which was set up and printed on Saturday, Jan. 31st, on a sample of the paper that was being made for the Press by J. Batchelor and Son. About a fortnight later ten reams of paper were delivered. On Feb. 18th a good supply of type followed. Mr. W. H. Bowden, who subsequently became overseer, then joined his father as compositor, and the first chapters of The Glittering Plain were set up. The first sheet appears to have been printed on March 2nd, when the staff was increased to three by the addition of a pressman named Giles, who left as soon as the book was finished. A friend who saw William Morris on the day after the printing of the page above mentioned recalls his elation at the success of his new type. The first volume of the Saga Library, a creditable piece of printing, was brought out and put beside this trial page, which much more than held its own. The poet then declared his intention to set to work immediately on a black-letter fount; illness, however, intervened and it was not begun until June. The lower case alphabet was finished by the beginning of August, with the exception of the tied letters, the designs for which, with those for the capitals, were sent to Mr. Prince on September 11th. Early in November enough type was cast for two trial pages, the one consisting of twenty-six lines of Chaucer’s Franklin’s Tale and the other of sixteen lines of Sigurd the Volsung. In each of these a capital I is used that was immediately discarded. On the last day of 1891 the full stock of Troy type was despatched from the foundry. Its first appearance was in a paragraph, announcing the book from which it took its name, in the list dated May, 1892.

### S0050 · 第 99–99 行 · P0024

## P0024

### S0051 · 第 101–101 行 · P0024

This Troy type, which its designer preferred to either of the others, shows the influence of the beautiful early types of Peter Schoeffer of Mainz, Gunther Zainer of Augsburg, and Anthony Koburger of Nuremberg; but, even more than the Golden type, it has a strong character of its own, which differs largely from that of any mediæval fount. It has recently been pirated abroad, and is advertised by an enterprising German firm as ‘Die amerikanische Triumph-Gothisch.’ The Golden type has perhaps fared worse in being remodelled in the United States, whence, with much of its character lost, it has found its way back to England under the names ‘Venetian,’ ‘Italian,’ and ‘Jenson.’ It is strange that no one has yet had the good sense to have the actual type of Nicholas Jenson reproduced.

### S0052 · 第 103–103 行 · P0025

## P0025

### S0053 · 第 105–105 行 · P0025

The third type used at the Kelmscott Press, called the ‘Chaucer,’ differs from the Troy type only in size, being Pica instead of Great Primer. It was cut by Mr. Prince between February and May, 1892, and was ready in June. Its first appearance is in the list of chapters and glossary of The Recuyell of the Historyes of Troye, which was issued on November 24th, 1892.

### S0054 · 第 107–107 行 · P0026

## P0026

### S0055 · 第 109–109 行 · P0026

On June 2nd of that year, William Morris wrote to Mr. Prince: ‘I believe in about three months’ time I shall be ready with a new set of sketches for a fount of type on English body.’ These sketches were not forthcoming; but on Nov. 5th, 1892, he bought a copy of Augustinus De Civitate Dei, printed at the Monastery of Subiaco near Rome by Sweynheym and Pannartz, with a rather compressed type, which appears in only three known books. He at once designed a lower case alphabet on this model, but was not satisfied with it and did not have it cut. This was his last actual experiment in the designing of type, though he sometimes talked of designing a new fount, and of having the Golden type cut in a larger size.

### S0056 · 第 111–111 行 · P0027

## P0027

### S0057 · 第 113–113 行 · P0027

Next in importance to the type are the initials, borders, and ornaments designed by William Morris. The first book contains a single recto border and twenty different initials. In the next book, Poems by the Way, the number of different initials is fifty-nine. These early initials, many of which were soon discarded, are for the most part suggestive, like the first border, of the ornament in Italian manuscripts of the fifteenth century. In Blunt’s Love Lyrics there are seven letters of a new alphabet, with backgrounds of naturalesque grapes and vine leaves, the result of a visit to Beauvais, where the great porches are carved with vines, in August, 1891. From that time onwards fresh designs were constantly added, the tendency being always towards larger foliage and lighter backgrounds, as the early initials were found to be sometimes too dark for the type. The total number of initials of various sizes designed for the Kelmscott Press, including a few that were engraved but never used, is three hundred and eighty-four. Of the letter T alone there are no less than thirty-four varieties.

### S0058 · 第 115–115 行 · P0028

## P0028

### S0059 · 第 117–117 行 · P0028

The total number of different borders engraved for the Press, including one that was not used, but excluding the three borders designed for The Earthly Paradise by R. Catterson-Smith, is fifty-seven. The first book to contain a marginal ornament, other than these full borders, was The Defence of Guenevere, which has a half-border on p. 74. There are two others in the preface to The Golden Legend. The Recuyell of the Historyes of Troye is the first book in which there is a profusion of such ornament. One hundred and eight different designs for marginal ornaments were engraved. Besides the above-named designs, there are seven frames for the pictures in The Glittering Plain, one frame for those in a projected edition of The House of the Wolfings, nineteen frames for the pictures in the Chaucer (one of which was not used in the book), twenty-eight title-pages and inscriptions, twenty-six large initial words for the Chaucer, seven initial words for The Well at the World’s End and The Water of the Wondrous Isles, four line-endings, and three printer’s marks, making a total of six hundred and forty-four designs by William Morris, drawn and engraved within seven years. All the initials and ornaments that recur were printed from electrotypes, while most of the title-pages and initial words were printed direct from the wood. The illustrations by Sir Edward Burne-Jones, Walter Crane, and C. M. Gere were also, with one or two exceptions, printed from the wood. The original designs by Sir E. Burne-Jones were nearly all in pencil, and were redrawn in ink by R. Catterson-Smith, and in a few cases by C. Fairfax Murray; they were then revised by the artist and transferred to the wood by means of photography. The twelve designs by A. J. Gaskin for Spenser’s Shepheardes Calender , the map in The Sundering Flood, and the thirty-five reproductions in Some German Woodcuts of the Fifteenth Century, were printed from process blocks.

### S0060 · 第 119–119 行 · P0029

## P0029

### S0061 · 第 121–121 行 · P0029

All the wood blocks for initials, ornaments, and illustrations, were engraved by W. H. Hooper, C. E. Keates, and W. Spielmeyer, except the twenty-three blocks for The Glittering Plain, which were engraved by A. Leverett, and a few of the earliest initials, engraved by G. F. Campfield. The whole of these wood blocks have been sent to the British Museum, and have been accepted with a condition that they shall not be reproduced or printed from for the space of a hundred years. The electrotypes have been destroyed. In taking this course, which was sanctioned by William Morris when the matter was talked of shortly before his death, the aim of the trustees has been to keep the series of Kelmscott Press books as a thing apart, and to prevent the designs becoming stale by constant repetition. Many of them have been stolen and parodied in America, but in this country they are fortunately copyright. The type remains in the hands of the trustees, and will be used for the printing of its designer’s works, should special editions be called for. Other books of which he would have approved may also be printed with it; the absence of initials and ornament will always distinguish them sufficiently from the books printed at the Kelmscott Press.

### S0062 · 第 123–123 行 · P0030

## P0030

### S0063 · 第 125–125 行 · P0030

The nature of the English hand-made paper used at the Press has been described by William Morris in the foregoing article. It was at first supplied in sheets of which the dimensions were sixteen inches by eleven. Each sheet had as a watermark a conventional primrose between the initials W. M. As stated above, The Golden Legend was to have been the first book put in hand, but as only two pages could have been printed at a time, and this would have made it very costly, paper of double the size was ordered for this work, and The Story of the Glittering Plain was begun instead. This book is a small quarto, as are its five immediate successors, each sheet being folded twice. The last ream of the smaller size of paper was used on The Order of Chivalry. All the other volumes of that series are printed in octavo, on paper of the double size. For the Chaucer a stouter and slightly larger paper was needed. This has for its watermark a Perch with a spray in its mouth. Many of the large quarto books were printed on this paper, of which the first two reams were delivered in February, 1893. Only one other size of paper was used at the Kelmscott Press. The watermark of this is an Apple, with the initials W. M., as in the other two watermarks. The books printed on this paper are The Earthly Paradise, The Floure and the Leafe, The Shepheardes Calender, and Sigurd the Volsung. The last-named is a folio, and the open book shows the size of the sheet, which is about eighteen inches by thirteen. The first supply of this Apple paper was delivered on March 15, 1895.

### S0064 · 第 127–127 行 · P0031

## P0031

### S0065 · 第 129–129 行 · P0031

Except in the case of Blunt’s Love Lyrics, The Nature of Gothic, Biblia Innocentium, The Golden Legend, and The Book of Wisdom and Lies, a few copies of all the books were printed on vellum. The six copies of The Glittering Plain were printed on very fine vellum obtained from Rome, of which it was impossible to get a second supply as it was all required by the Vatican. The vellum for the other books, except for two or three copies of Poems by the Way, which were on the Roman vellum, was supplied by H. Band of Brentford, and by W. J. Turney & Co. of Stourbridge. There are three complete vellum sets in existence, and the extreme difficulty of completing a set after the copies are scattered, makes it unlikely that there will ever be a fourth.

### S0066 · 第 131–131 行 · P0032

## P0032

### S0067 · 第 133–133 行 · P0032

The black ink which proved most satisfactory, after that of more than one English firm had been tried, was obtained from Hanover. William Morris often spoke of making his own ink, in order to be certain of the ingredients, but his intention was never carried out.

### S0068 · 第 135–135 行 · P0033

## P0033

### S0069 · 第 137–137 行 · P0033

The binding of the books in vellum and in half-holland was from the first done by J. & J. Leighton. Most of the vellum used was white, or nearly so, but William Morris himself preferred it dark, and the skins showing brown hair-marks were reserved for the binding of his own copies of the books. The silk ties of four colours, red, blue, yellow, and green, were specially woven and dyed.

### S0070 · 第 139–139 行 · P0034

## P0034

### S0071 · 第 141–141 行 · P0034

In the following section fifty-two works, in sixty-six volumes, are described as having been printed at the Kelmscott Press, besides the two pages of Froissart’s Chronicles. It is scarcely necessary to add that only hand presses have been used, of the type known as ‘Albion.’ In the early days there was only one press on which the books were printed, besides a small press for taking proofs. At the end of May, 1891, larger premises were taken at 14, Upper Mall, next door to the cottage already referred to, which was given up in June. In November, 1891, a second press was bought, as The Golden Legend was not yet half finished, and it seemed as though the last of its 1286 pages would never be reached. Three years later another small house was taken, No. 14 being still retained. This was No. 21, Upper Mall, overlooking the river, which acted as a reflector, so that there was an excellent light for printing. In January, 1895, a third press, specially made for the work, was set up here in order that two presses might be employed on the Chaucer. This press has already passed into other hands, and the little house, with its many associations, and its pleasant outlook towards Chiswick and Mortlake, is now being transformed into a granary. The last sheet printed there was that on which are the frontispiece and title of this book.

### S0072 · 第 143–143 行 · P0035

## P0035

### S0073 · 第 145–145 行 · P0035

14, Upper Mall, Hammersmith, January 4, 1898.

### S0074 · 第 147–147 行 · P0036

## P0036

### S0075 · 第 149–149 行 · P0036

AN ANNOTATED LIST OF ALL THE BOOKS PRINTED AT THE KELMSCOTT PRESS IN THE ORDER IN WHICH THEY WERE ISSUED.

### S0076 · 第 151–151 行 · P0037

## P0037

### S0077 · 第 153–153 行 · P0037

Note: The borders are numbered as far as possible in the order of their first appearance, those which appear on a verso or left hand page being distinguished by the addition of the letter ‘a’ to the numbers of the recto borders of similar design.

### S0078 · 第 155–155 行 · P0038

## P0038

### S0079 · 第 157–157 行 · P0038

1. THE STORY OF THE GLITTERING PLAIN. WHICH HAS BEEN ALSO CALLED THE LAND OF LIVING MEN OR THE ACRE OF THE UNDYING. WRITTEN BY WILLIAM MORRIS. Small 4to. Golden type. Border 1. 200 paper copies at two guineas, and 6 on vellum. Dated April 4, issued May 8, 1891. Sold by Reeves & Turner. Bound in stiff vellum with washleather ties.

### S0080 · 第 159–159 行 · P0039

## P0039

### S0081 · 第 161–161 行 · P0039

This book was set up from Nos. 81-4 of the English Illustrated Magazine, in which it first appeared; some of the chapter headings were re-arranged, and a few small corrections were made in the text. A trial page, the first printed at the Press, was struck off on January 31, 1891, but the first sheet was not printed until about a month later. The border was designed in January of the same year, and engraved by W. H. Hooper. Mr. Morris had four of the vellum copies bound in green vellum, three of which he gave to friends. Only two copies on vellum were sold, at twelve and fifteen guineas. This was the only book with washleather ties. All the other vellum-bound books have silk ties, except Shelley’s Poems and Hand and Soul, which have no ties.

### S0082 · 第 163–163 行 · P0040

## P0040

### S0083 · 第 165–165 行 · P0040

2. POEMS BY THE WAY. WRITTEN BY WILLIAM MORRIS. Small 4to. Golden type. In black and red. Border 1. 300 paper copies at two guineas, 13 on vellum at about twelve guineas. Dated Sept. 24, issued Oct. 20, 1891. Sold by Reeves & Turner. Bound in stiff vellum.

### S0084 · 第 167–167 行 · P0041

## P0041

### S0085 · 第 169–169 行 · P0041

This was the first book printed at the Kelmscott Press in two colours, and the first book in which the smaller printer’s mark appeared. After The Glittering Plain was finished, at the beginning of April, no printing was done until May 11. In the meanwhile the compositors were busy setting up the early sheets of The Golden Legend. The printing of Poems by the Way, which its author first thought of calling Flores Atramenti, was not begun until July. The poems in it were written at various times. In the manuscript, Hafbur and Signy is dated February 4, 1870; Hildebrand and Hillilel, March 1, 1871; and Love’s Reward, Kelmscott, April 21, 1871. Meeting in Winter is a song from The Story of Orpheus, an unpublished poem intended for The Earthly Paradise. The last poem in the book, Goldilocks and Goldilocks, was written on May 20, 1891, for the purpose of adding to the bulk of the volume, which was then being prepared. A few of the vellum covers were stained at Merton red, yellow, indigo, and dark green, but the experiment was not successful.

### S0086 · 第 171–171 行 · P0042

## P0042

### S0087 · 第 173–173 行 · P0042

3. THE LOVE-LYRICS AND SONGS OF PROTEUS BY WILFRID SCAWEN BLUNT WITH THE LOVE-SONNETS OF PROTEUS BY THE SAME AUTHOR NOW REPRINTED IN THEIR FULL TEXT WITH MANY SONNETS OMITTED FROM THE EARLIER EDITIONS. LONDON MDCCCXCII. Small 4to. Golden type. In black and red. Border 1. 300 paper copies at two guineas, none on vellum. Dated Jan. 26, issued Feb. 27, 1892. Sold by Reeves & Turner. Bound in stiff vellum.

### S0088 · 第 175–175 行 · P0043

## P0043

### S0089 · 第 177–177 行 · P0043

This is the only book in which the initials are printed in red. This was done by the author’s wish.

### S0090 · 第 179–179 行 · P0044

## P0044

### S0091 · 第 181–181 行 · P0044

4. THE NATURE OF GOTHIC A CHAPTER OF THE STONES OF VENICE. BY JOHN RUSKIN. With a preface by William Morris. Small 4to. Golden type. Border 1. Diagrams in text. 500 paper copies at thirty shillings, none on vellum. Dated in preface February 15, issued March 22, 1892. Published by George Allen. Bound in stiff vellum.

### S0092 · 第 183–183 行 · P0045

## P0045

### S0093 · 第 185–185 行 · P0045

This chapter of the Stones of Venice, which Ruskin always considered the most important in the book, was first printed separately in 1854 as a sixpenny pamphlet. Mr. Morris paid more than one tribute to it in Hopes and Fears for Art. Of him Ruskin said in 1887, ‘Morris is beaten gold.’

### S0094 · 第 187–187 行 · P0046

## P0046

### S0095 · 第 189–189 行 · P0046

5. THE DEFENCE OF GUENEVERE, AND OTHER POEMS. BY WILLIAM MORRIS. Small 4to. Golden type. In black and red. Borders 2 and 1. 300 paper copies at two guineas, ten on vellum at about twelve guineas. Dated April 2, issued May 19, 1892. Sold by Reeves & Turner. Bound in limp vellum.

### S0096 · 第 191–191 行 · P0047

## P0047

### S0097 · 第 193–193 行 · P0047

This book was set up from a copy of the edition published by Reeves & Turner in 1889, the only alteration, except a few corrections, being in the 11th line of Summer Dawn. It is divided into three parts, the poems suggested by Malory’s Morte d’Arthur, the poems inspired by Froissart’s Chronicles, and poems on various subjects. The two first sections have borders, and the last has a half-border. The first sheet was printed on February 17, 1892. It was the first book bound in limp vellum, and the only one of which the title was inscribed by hand on the back.

### S0098 · 第 195–195 行 · P0048

## P0048

### S0099 · 第 197–197 行 · P0048

6. A DREAM OF JOHN BALL AND A KING’S LESSON. BY WILLIAM MORRIS. Small 4to. Golden type. In black and red. Borders 3a, 4, and 2. With a woodcut designed by Sir E. Burne-Jones. 300 paper copies at thirty shillings, eleven on vellum at ten guineas. Dated May 13, issued Sept. 24, 1892. Sold by Reeves & Turner. Bound in limp vellum.

### S0100 · 第 199–199 行 · P0049

## P0049

### S0101 · 第 201–201 行 · P0049

This was set up with a few alterations from a copy of Reeves & Turner’s third edition, and the printing was begun on April 4, 1892. The frontispiece was redrawn from that to the first edition, and engraved on wood by W. H. Hooper, who engraved all Sir E. Burne-Jones’ designs for the Kelmscott Press, except those for The Wood beyond the World and The Life and Death of Jason. The inscription below the figures, and the narrow border, were designed by Mr. Morris, and engraved with the picture on one block, which was afterwards used on a leaflet printed for the Ancoats Brotherhood in February, 1894.

### S0102 · 第 203–203 行 · P0050

## P0050

### S0103 · 第 205–205 行 · P0050

7. THE GOLDEN LEGEND. By Jacobus de Voragine. Translated by William Caxton. Edited by F. S. Ellis. 3 vols. Large 4to. Golden type. Borders 5a, 5, 6a, and 7. Woodcut title and two woodcuts designed by Sir E. Burne-Jones. 500 paper copies at five guineas, none on vellum. Dated Sept. 12, issued Nov. 3, 1892. Published by Bernard Quaritch. Bound in half-holland, with paper labels printed in the Troy type.

### S0104 · 第 207–207 行 · P0051

## P0051

### S0105 · 第 209–209 行 · P0051

In July, 1890, when only a few letters of the Golden type had been cut, Mr. Morris bought a copy of this book, printed by Wynkyn de Worde in 1527. He soon afterwards determined to print it, and on Sept. 11 entered into a formal agreement with Mr. Quaritch for its publication. It was only an unforeseen difficulty about the size of the first stock of paper that led to The Golden Legend not being the first book put in hand. It was set up from a transcript of Caxton’s first edition, lent by the Syndics of the Cambridge University Library for the purpose. A trial page was got out in March, 1891, and 50 pages were in type by May 11, the day on which the first sheet was printed. The first volume was finished, with the exception of the illustrations and the preliminary matter, in Oct., 1891. The two illustrations and the title (which was the first woodcut title designed by Mr. Morris) were not engraved until June and August, 1892, when the third volume was approaching completion. About half a dozen impressions of the illustrations were pulled on vellum. A slip asking owners of the book not to have it bound with pressure, nor to have the edges cut instead of merely trimmed, was inserted in each copy.

### S0106 · 第 211–211 行 · P0052

## P0052

### S0107 · 第 213–213 行 · P0052

8. THE RECUYELL OF THE HISTORYES OF TROYE. By Raoul Lefevre. Translated by William Caxton. Edited by H. Halliday Sparling. 2 vols. Large 4to. Troy type, with table of chapters and glossary in Chaucer type. In black and red. Borders 5a, 5, and 8. Woodcut title. 300 paper copies at nine guineas, five on vellum at eighty pounds. Dated Oct. 14, issued Nov. 24, 1892. Published by Bernard Quaritch. Bound in limp vellum.

### S0108 · 第 215–215 行 · P0053

## P0053

### S0109 · 第 217–217 行 · P0053

This book, begun in February, 1892, is the first book printed in Troy type, and the first in which Chaucer type appears. It is a reprint of the first book printed in English. It had long been a favourite with William Morris, who designed a great quantity of initials and ornaments for it, and wrote the following note for Mr. Quaritch’s catalogue: ‘As to the matter of the book, it makes a thoroughly amusing story, instinct with mediæval thought and manners. For though written at the end of the Middle Ages and dealing with classical mythology, it has in it no token of the coming Renaissance, but is merely mediæval. It is the last issue of that story of Troy which through the whole of the Middle Ages had such a hold on men’s imaginations; the story built up from a rumour of the Cyclic Poets, of the heroic City of Troy, defended by Priam and his gallant sons, led by Hector the Preux Chevalier, and beset by the violent and brutal Greeks, who were looked on as the necessary machinery for bringing about the undeniable tragedy of the fall of the city. Surely this is well worth reading, if only as a piece of undiluted mediævalism.’ 2000 copies of a 4to announcement, with specimen pages, were printed at the Kelmscott Press in December, 1892, for distribution by the publisher.

### S0110 · 第 219–219 行 · P0054

## P0054

### S0111 · 第 221–221 行 · P0054

9. BIBLIA INNOCENTIUM: BEING THE STORY OF GOD’S CHOSEN PEOPLE BEFORE THE COMING OF OUR LORD JESUS CHRIST UPON EARTH, WRITTEN ANEW FOR CHILDREN BY J. W. MACKAIL, SOMETIME FELLOW OF BALLIOL COLLEGE, OXFORD. 8vo. Border 2. 200 on paper at a guinea, none on vellum. Dated Oct. 22, issued Dec. 9, 1892. Sold by Reeves & Turner. Bound in stiff vellum.

### S0112 · 第 223–223 行 · P0055

## P0055

### S0113 · 第 225–225 行 · P0055

This was the last book issued in stiff vellum except Hand and Soul, and the last with untrimmed edges. It was the first book printed in 8vo.

### S0114 · 第 227–227 行 · P0056

## P0056

### S0115 · 第 229–229 行 · P0056

10. THE HISTORY OF REYNARD THE FOXE BY WILLIAM CAXTON. Reprinted from his edition of 1481. Edited by H. Halliday Sparling. Large 4to. Troy type, with glossary in Chaucer type. In black and red. Borders 5a and 7. Woodcut title. 300 on paper at three guineas, 10 on vellum at fifteen guineas. Dated Dec. 15, 1892, issued Jan. 25, 1893. Published by Bernard Quaritch. Bound in limp vellum.

### S0116 · 第 231–231 行 · P0057

## P0057

### S0117 · 第 233–233 行 · P0057

About this book, which was first announced as in the press in the list dated July, 1892, William Morris wrote the following note for Mr. Quaritch’s catalogue: ‘This translation of Caxton’s is one of the very best of his works as to style; and being translated from a kindred tongue is delightful as mere language. In its rude joviality, and simple and direct delineation of character, it is a thoroughly good representative of the famous ancient Beast Epic.’ The edges of this book, and of all subsequent books, were trimmed in accordance with the invariable practice of the early printers. Mr. Morris much preferred the trimmed edges.

### S0118 · 第 235–235 行 · P0058

## P0058

### S0119 · 第 237–237 行 · P0058

11. THE POEMS OF WILLIAM SHAKESPEARE, PRINTED AFTER THE ORIGINAL COPIES OF VENUS AND ADONIS, 1593. THE RAPE OF LUCRECE, 1594. SONNETS, 1609. THE LOVER’S COMPLAINT. Edited by F. S. Ellis. 8vo. Golden type. In black and red. Borders 1 and 2. 500 paper copies at 25 shillings, 10 on vellum at ten guineas. Dated Jan. 17, issued Feb. 13, 1893. Sold by Reeves & Turner. Bound in limp vellum.

### S0120 · 第 239–239 行 · P0059

## P0059

### S0121 · 第 241–241 行 · P0059

A trial page of this book was set up on Nov. 1, 1892. Though the number was large, this has become one of the rarest books issued from the Press.

### S0122 · 第 243–243 行 · P0060

## P0060

### S0123 · 第 245–245 行 · P0060

12. NEWS FROM NOWHERE: OR, AN EPOCH OF REST, BEING SOME CHAPTERS FROM A UTOPIAN ROMANCE, BY WILLIAM MORRIS. 8vo. Golden type. In black and red. Borders 9a and 4, and a woodcut engraved by W. H. Hooper from a design by C. M. Gere. 300 on paper at two guineas, 10 on vellum at ten guineas. Dated Nov. 22, 1892, issued March 24, 1893. Sold by Reeves & Turner. Bound in limp vellum.

### S0124 · 第 247–247 行 · P0061

## P0061

### S0125 · 第 249–249 行 · P0061

The text of this book was printed before Shakespeare’s Poems and Sonnets, but it was kept back for the frontispiece, which is a picture of the old manor-house in the village of Kelmscott by the upper Thames, from which the Press took its name. It was set up from a copy of one of Reeves & Turner’s editions, and in reading it for the press the author made a few slight corrections. It was the last except the Savonarola (No. 31) in which he used the old paragraph mark which was discarded in favour of the leaves, which had already been used in the two large 4to books printed in the Troy type.

### S0126 · 第 251–251 行 · P0062

## P0062

### S0127 · 第 253–253 行 · P0062

13. THE ORDER OF CHIVALRY. Translated from the French by William Caxton and reprinted from his edition of 1484. Edited by F. S. Ellis. And L’ORDENE DE CHEVALERIE, WITH TRANSLATION BY WILLIAM MORRIS. Small 4to. Chaucer type, in black and red. Borders 9a and 4, and a woodcut designed by Sir Edward Burne-Jones. 225 on paper at thirty shillings, 10 on vellum at ten guineas. The Order of Chivalry dated Nov. 10, 1892, L’Ordene de Chevalerie dated February 24, 1893, issued April 12, 1893. Sold by Reeves & Turner. Bound in limp vellum.

### S0128 · 第 255–255 行 · P0063

## P0063

### S0129 · 第 257–257 行 · P0063

This was the last book printed in small 4to. The last section is in 8vo. It was the first book printed in Chaucer type. The reprint from Caxton was finished while News from Nowhere was in the press, and before Shakespeare’s Poems and Sonnets was begun. The French poem and its translation were added as an after-thought, and have a separate colophon. Some of the three-line initials, which were designed for The Well at the World’s End, are used in the French poem, and this is their first appearance. The translation was begun on Dec. 3, 1892, and the border round the frontispiece was designed on Feb. 13, 1893.

### S0130 · 第 259–259 行 · P0064

## P0064

### S0131 · 第 261–261 行 · P0064

14. THE LIFE OF THOMAS WOLSEY, CARDINAL ARCHBISHOP OF YORK, WRITTEN BY GEORGE CAVENDISH. Edited by F. S. Ellis from the author’s autograph MS. 8vo. Golden type. Border 1. 250 on paper at two guineas, 6 on vellum at ten guineas. Dated March 30, issued May 3, 1893. Sold by Reeves & Turner. Bound in limp vellum.

### S0132 · 第 263–263 行 · P0065

## P0065

### S0133 · 第 265–265 行 · P0065

15. THE HISTORY OF GODEFREY OF BOLOYNE AND OF THE CONQUEST OF IHERUSALEM. Reprinted from Caxton’s edition of 1481. Edited by H. Halliday Sparling. Large 4to. Troy type, with list of chapter headings and glossary in Chaucer type. In black and red. Borders 5a and 5, and woodcut title. 300 on paper at six guineas, 6 on vellum at 20 guineas. Dated April 27, issued May 24, 1893. Published by William Morris at the Kelmscott Press. Bound in limp vellum.

### S0134 · 第 267–267 行 · P0066

## P0066

### S0135 · 第 269–269 行 · P0066

This was the fifth and last of the Caxton reprints, with many new ornaments and initials, and a new printer’s mark. It was first announced as in the press in the list dated Dec., 1892. It was the first book published and sold at the Kelmscott Press. An announcement and order form, with two different specimen pages, was printed at the Press, besides a special invoice. A few copies were bound in half holland, not for sale.

### S0136 · 第 271–271 行 · P0067

## P0067

### S0137 · 第 273–273 行 · P0067

16. UTOPIA, WRITTEN BY SIR THOMAS MORE. A reprint of the 2nd edition of Ralph Robinson’s translation, with a foreword by William Morris. Edited by F. S. Ellis. 8vo. Chaucer type, with the reprinted title in Troy type. In black and red. Borders 4 and 2. 300 on paper at thirty shillings, 8 on vellum at ten guineas. Dated August 4, issued September 8, 1893. Sold by Reeves & Turner. Bound in limp vellum.

### S0138 · 第 275–275 行 · P0068

## P0068

### S0139 · 第 277–277 行 · P0068

This book was first announced as in the press in the list dated May 20, 1893.

### S0140 · 第 279–279 行 · P0069

## P0069

### S0141 · 第 281–281 行 · P0069

17. MAUD, A MONODRAMA. BY ALFRED LORD TENNYSON. 8vo. Golden type. In black and red. Borders 10a and 10, and woodcut title. 500 on paper at two guineas, 5 on vellum not for sale. Dated Aug. 11, issued Sept. 30, 1893. Published by Macmillan & Co. Bound in limp vellum.

### S0142 · 第 283–283 行 · P0070

## P0070

### S0143 · 第 285–285 行 · P0070

The borders were specially designed for this book. They were both used again in the Keats, and one of them appears in The Sundering Flood. It is the first of the 8vo books with a woodcut title.

### S0144 · 第 287–287 行 · P0071

## P0071

### S0145 · 第 289–289 行 · P0071

18. GOTHIC ARCHITECTURE: A LECTURE FOR THE ARTS AND CRAFTS EXHIBITION SOCIETY, BY WILLIAM MORRIS. 16mo. Golden type. In black and red. 1500 on paper at two shillings and sixpence, 45 on vellum at ten and fifteen shillings. Bound in half holland.

### S0146 · 第 291–291 行 · P0072

## P0072

### S0147 · 第 293–293 行 · P0072

This lecture was set up at Hammersmith and printed at the New Gallery during the Arts and Crafts Exhibition in October and November, 1893. The first copies were ready on October 21, and the book was twice reprinted before the Exhibition closed. It was the first book printed in 16mo. The four-line initials used in it appear here for the first time. The vellum copies were sold during the Exhibition at ten shillings, and the price was subsequently raised to fifteen shillings.

### S0148 · 第 295–295 行 · P0073

## P0073

### S0149 · 第 297–297 行 · P0073

19. SIDONIA THE SORCERESS, BY WILLIAM MEINHOLD, TRANSLATED BY FRANCESCA SPERANZA LADY WILDE. Large 4to. Golden type. In black and red. Border 8. 300 paper copies at four guineas, 10 on vellum at twenty guineas. Dated Sept. 15, issued November 1, 1893. Published by William Morris. Bound in limp vellum.

### S0150 · 第 299–299 行 · P0074

## P0074

### S0151 · 第 301–301 行 · P0074

Before the publication of this book a large 4to announcement and order form was issued, with a specimen page and an interesting description of the book and its author, written and signed by William Morris. Some copies were bound in half holland, not for sale.

### S0152 · 第 303–303 行 · P0075

## P0075

### S0153 · 第 305–305 行 · P0075

20. BALLADS AND NARRATIVE POEMS BY DANTE GABRIEL ROSSETTI. 8vo. Golden type. In black and red. Borders 4a and 4, and woodcut title. 310 on paper at two guineas, 6 on vellum at ten guineas. Dated Oct. 14, issued in November, 1893. Published by Ellis & Elvey. Bound in limp vellum.

### S0154 · 第 307–307 行 · P0076

## P0076

### S0155 · 第 309–309 行 · P0076

This book was announced as in preparation in the list of August 1, 1893.

### S0156 · 第 311–311 行 · P0077

## P0077

### S0157 · 第 313–313 行 · P0077

21. THE TALE OF KING FLORUS AND THE FAIR JEHANE. Translated by William Morris from the French of the 13th century. 16mo. Chaucer type. In black and red. Borders 11a and 11, and woodcut title. 350 on paper at seven shillings and sixpence, 15 on vellum at thirty shillings. Dated Dec. 16, issued Dec. 28, 1893. Published by William Morris. Bound in half holland.

### S0158 · 第 315–315 行 · P0078

## P0078

### S0159 · 第 317–317 行 · P0078

This story, like the three other translations with which it is uniform, was taken from a little volume called Nouvelles Françoises en prose du XIIIe siècle. Paris, Jannet, 1856. They were first announced as in preparation under the heading ‘French Tales’ in the list dated May 20, 1893. Eighty-five copies of King Florus were bought by J. and M. L. Tregaskis, who had them bound in all parts of the world. These are now in the Rylands Library at Manchester.

### S0160 · 第 319–319 行 · P0079

## P0079

### S0161 · 第 321–321 行 · P0079

22. THE STORY OF THE GLITTERING PLAIN WHICH HAS BEEN ALSO CALLED THE LAND OF LIVING MEN OR THE ACRE OF THE UNDYING. WRITTEN BY WILLIAM MORRIS. Large 4to. Troy type, with list of chapters in Chaucer type. In black and red. Borders 12a and 12, 23 designs by Walter Crane, engraved by A. Leverett, and a woodcut title. 250 on paper at five guineas, 7 on vellum at twenty pounds. Dated Jan. 13, issued Feb. 17, 1894. Published by William Morris. Bound in limp vellum.

### S0162 · 第 323–323 行 · P0080

## P0080

### S0163 · 第 325–325 行 · P0080

Neither the borders in this book nor six out of the seven frames round the illustrations appear in any other book. The seventh is used round the second picture in Love is Enough. A few copies were bound in half holland.

### S0164 · 第 327–327 行 · P0081

## P0081

### S0165 · 第 329–329 行 · P0081

23. OF THE FRIENDSHIP OF AMIS AND AMILE. Done out of the ancient French by William Morris. 16mo. Chaucer type. In black and red. Borders 11a and 11, and woodcut title. 500 on paper at seven shillings and sixpence, 15 on vellum at thirty shillings. Dated March 13, issued April 4, 1894. Published by William Morris. Bound in half holland.

### S0166 · 第 331–331 行 · P0082

## P0082

### S0167 · 第 333–333 行 · P0082

A poem entitled Amys and Amillion, founded on this story, was originally to have appeared in the second volume of The Earthly Paradise, but, like some other poems announced at the same time, it was not included in the book.

### S0168 · 第 335–335 行 · P0083

## P0083

### S0169 · 第 337–337 行 · P0083

20a. SONNETS AND LYRICAL POEMS BY DANTE GABRIEL ROSSETTI. 8vo. Golden type. In black and red. Borders 1a and 1, and woodcut title. 310 on paper at two guineas, 6 on vellum at ten guineas. Dated Feb. 20, issued April 21, 1894. Published by Ellis & Elvey. Bound in limp vellum.

### S0170 · 第 339–339 行 · P0084

## P0084

### S0171 · 第 341–341 行 · P0084

This book is uniform with No. 20, to which it forms a sequel. Both volumes were read for the press by Mr. W. M. Rossetti.

### S0172 · 第 343–343 行 · P0085

## P0085

### S0173 · 第 345–345 行 · P0085

24. THE POEMS OF JOHN KEATS. Edited by F. S. Ellis. 8vo. Golden type. In black and red. Borders 10a and 10, and woodcut title. 300 on paper at thirty shillings, 7 on vellum at nine guineas. Dated March 7, issued May 8, 1894. Published by William Morris. Bound in limp vellum.

### S0174 · 第 347–347 行 · P0086

## P0086

### S0175 · 第 349–349 行 · P0086

This is now (Jan., 1898) the most sought after of all the smaller Kelmscott Press books. It was announced as in preparation in the lists of May 27 and August 1, 1893, and as in the press in that of March 31, 1894, when the woodcut title still remained to be printed.

### S0176 · 第 351–351 行 · P0087

## P0087

### S0177 · 第 353–353 行 · P0087

25. ATALANTA IN CALYDON: A TRAGEDY. BY ALGERNON CHARLES SWINBURNE. Large 4to. Troy type, with argument and dramatis personæ in Chaucer type; the dedication and quotation from Euripides in Greek type designed by Selwyn Image. In black and red. Borders 5a and 5, and woodcut title. 250 on paper at two guineas, 8 on vellum at twelve guineas. Dated May 4, issued July 24, 1894. Published by William Morris. Bound in limp vellum.

### S0178 · 第 355–355 行 · P0088

## P0088

### S0179 · 第 357–357 行 · P0088

In the vellum copies of this book the colophon is not on the 82nd page as in the paper copies, but on the following page.

### S0180 · 第 359–359 行 · P0089

## P0089

### S0181 · 第 361–361 行 · P0089

26. THE TALE OF THE EMPEROR COUSTANS AND OF OVER SEA. Done out of ancient French by William Morris. 16mo. Chaucer type. In black and red. Borders 11a and 11, both twice, and two woodcut titles. 525 on paper at seven shillings and sixpence, 20 on vellum at two guineas. Dated August 30, issued Sept. 26, 1894. Published by William Morris. Bound in half holland.

### S0182 · 第 363–363 行 · P0090

## P0090

### S0183 · 第 365–365 行 · P0090

The first of these stories, which was the source of The Man born to be King, in The Earthly Paradise, was announced as in preparation in the list of March 31, 1894.

### S0184 · 第 367–367 行 · P0091

## P0091

### S0185 · 第 369–369 行 · P0091

27. THE WOOD BEYOND THE WORLD. BY WILLIAM MORRIS. 8vo. Chaucer type. In black and red. Borders 13a and 13, and a frontispiece designed by Sir E. Burne-Jones, and engraved on wood by W. Spielmeyer. 350 on paper at two guineas, 8 on vellum at ten guineas. Dated May 30, issued Oct. 16, 1894. Published by William Morris. Bound in limp vellum.

### S0186 · 第 371–371 行 · P0092

## P0092

### S0187 · 第 373–373 行 · P0092

The borders in this book, as well as the ten half-borders, are here used for the first time. It was first announced as in the press in the list of March 31, 1894. Another edition was published by Lawrence & Bullen in 1895.

### S0188 · 第 375–375 行 · P0093

## P0093

### S0189 · 第 377–377 行 · P0093

28. THE BOOK OF WISDOM AND LIES. A book of traditional stories from Georgia in Asia. Translated by Oliver Wardrop from the original of Sulkhan-Saba Orbeliani. 8vo. Golden type. In black and red. Borders 4a and 4, and woodcut title. 250 on paper at two guineas, none on vellum. Finished Sept. 29, issued Oct. 29, 1894. Published by Bernard Quaritch. Bound in limp vellum.

### S0190 · 第 379–379 行 · P0094

## P0094

### S0191 · 第 381–381 行 · P0094

The arms of Georgia, consisting of the Holy Coat, appear in the woodcut title of this book.

### S0192 · 第 383–383 行 · P0095

## P0095

### S0193 · 第 385–385 行 · P0095

29. THE POETICAL WORKS OF PERCY BYSSHE SHELLEY. VOLUME I. Edited by F. S. Ellis. 8vo. Golden type. Borders 1a and 1, and woodcut title. 250 on paper at twenty-five shillings, 6 on vellum at eight guineas. Not dated, issued Nov. 29, 1894. Published by William Morris. Bound in limp vellum without ties.

### S0194 · 第 387–387 行 · P0096

## P0096

### S0195 · 第 389–389 行 · P0096

Red ink is not used in this volume, though it is used in the second volume, and more sparingly in the third. Some of the half-borders designed for The Wood beyond the World reappear before the longer poems. The Shelley was first announced as in the press in the list of March 31, 1894.

### S0196 · 第 391–391 行 · P0097

## P0097

### S0197 · 第 393–393 行 · P0097

30. PSALMI PENITENTIALES. An English rhymed version of the Seven Penitential Psalms. Edited by F. S. Ellis. 8vo. Chaucer type. In black and red. 300 on paper at seven shillings and sixpence, 12 on vellum at three guineas. Dated Nov. 15, issued Dec. 10, 1894. Published by William Morris. Bound in half holland.

### S0198 · 第 395–395 行 · P0098

## P0098

### S0199 · 第 397–397 行 · P0098

These verses were taken from a manuscript Book of Hours written at Gloucester in the first half of the fifteenth century, but the Rev. Professor Skeat has pointed out that the scribe must have copied them from an older manuscript, as they are in the Kentish dialect of about a century earlier. The half-border on p. 34 appears for the first time in this book.

### S0200 · 第 399–399 行 · P0099

## P0099

### S0201 · 第 401–401 行 · P0099

31. EPISTOLA DE CONTEMPTU MUNDI DI FRATE HIERONYMO DA FERRARA DELLORDINE DE FRATI PREDICATORI LA QUALE MANDA AD ELENA BUONACCORSI SUA MADRE, PER CONSOLARLA DELLA MORTE DEL FRATELLO, SUO ZIO. Edited by Charles Fairfax Murray from the original autograph letter. 8vo. Chaucer type. In black and red. Border 1. Woodcut on title designed by C. F. Murray and engraved by W. H. Hooper . 150 on paper, and 6 on vellum. Dated Nov. 30, ready Dec. 12, 1894. Bound in half holland.

### S0202 · 第 403–403 行 · P0100

## P0100

### S0203 · 第 405–405 行 · P0100

This little book was printed for Mr. C. Fairfax Murray, the owner of the manuscript, and was not for sale in the ordinary way. The colophon is in Italian, and the printer’s mark is in red.

### S0204 · 第 407–407 行 · P0101

## P0101

### S0205 · 第 409–409 行 · P0101

32. THE TALE OF BEOWULF. Done out of the Old English tongue by William Morris and A. J. Wyatt. Large 4to. Troy type, with argument, side-notes, list of persons and places, and glossary in Chaucer type. In black and red. Borders 14a and 14, and woodcut title. 300 on paper at two guineas, 8 on vellum at ten pounds. Dated Jan. 10, issued Feb. 2, 1895. Published by William Morris. Bound in limp vellum.

### S0206 · 第 411–411 行 · P0102

## P0102

### S0207 · 第 413–413 行 · P0102

The borders in this book were only used once again, in the Jason. A Note to the Reader printed on a slip in the Golden type was inserted in each copy. Beowulf was first announced as in preparation in the list of May 20, 1893. The verse translation was begun by Mr. Morris, with the aid of Mr. Wyatt’s careful paraphrase of the text, on Feb. 21, 1893, and finished on April 10, 1894, but the argument was not written by Mr. Morris until Dec. 10, 1894.

### S0208 · 第 415–415 行 · P0103

## P0103

### S0209 · 第 417–417 行 · P0103

33. SYR PERECYVELLE OF GALES. Overseen by F. S. Ellis, after the edition edited by J. O. Halliwell from the Thornton MS. in the Library of Lincoln Cathedral. 8vo. Chaucer type. In black and red. Borders 13a and 13, and a woodcut designed by Sir E. Burne-Jones. 350 on paper at fifteen shillings, 8 on vellum at four guineas. Dated Feb. 16, issued May 2, 1895. Published by William Morris. Bound in limp vellum.

### S0210 · 第 419–419 行 · P0104

## P0104

### S0211 · 第 421–421 行 · P0104

This is the first of the series to which Sire Degrevaunt and Syr Isumbrace belong. They were all reprinted from the Camden Society’s volume of 1844, which was a favourite with Mr. Morris from his Oxford days. Syr Perecyvelle was first announced in the list of Dec. 1, 1894. The shoulder-notes were added by Mr. Morris.

### S0212 · 第 423–423 行 · P0105

## P0105

### S0213 · 第 425–425 行 · P0105

34. THE LIFE AND DEATH OF JASON, A POEM. BY WILLIAM MORRIS. Large 4to. Troy type, with a few words in Chaucer type. In black and red. Borders 14a and 14, and two woodcuts designed by Sir E. Burne-Jones and engraved on wood by W. Spielmeyer. 200 on paper at five guineas, 6 on vellum at twenty guineas. Dated May 25, issued July 5, 1895. Published by William Morris. Bound in limp vellum.

### S0214 · 第 427–427 行 · P0106

## P0106

### S0215 · 第 429–429 行 · P0106

This book, announced as in the press in the list of April 21, 1894, proceeded slowly, as several other books, notably the Chaucer, were being printed at the same time. The text, which had been corrected for the second edition of 1868, and for the edition of 1882, was again revised by the author. The line-fillings on the last page were cut on metal for this book, and cast like type.

### S0216 · 第 431–431 行 · P0107

## P0107

### S0217 · 第 433–433 行 · P0107

29a. THE POETICAL WORKS OF PERCY BYSSHE SHELLEY. VOLUME II. Edited by F. S. Ellis. 8vo. Golden type. In black and red. 250 on paper at twenty-five shillings, 6 on vellum at eight guineas. Not dated, issued March 25, 1895. Published by William Morris. Bound in limp vellum without ties.

### S0218 · 第 435–435 行 · P0108

## P0108

### S0219 · 第 437–437 行 · P0108

35. CHILD CHRISTOPHER AND GOLDILIND THE FAIR. BY WILLIAM MORRIS. 2 vols. 16mo. Chaucer type. In black and red. Borders 15a and 15, and woodcut title. 600 on paper at fifteen shillings, 12 on vellum at four guineas. Dated July 25, issued Sept. 25, 1895. Published by William Morris. Bound in half holland, with labels printed in the Golden type.

### S0220 · 第 439–439 行 · P0109

## P0109

### S0221 · 第 441–441 行 · P0109

The borders designed for this book were only used once again, in Hand and Soul. The plot of the story was suggested by that of Havelok the Dane, printed by the Early English Text Society.

### S0222 · 第 443–443 行 · P0110

## P0110

### S0223 · 第 445–445 行 · P0110

29b. THE POETICAL WORKS OF PERCY BYSSHE SHELLEY. VOLUME III. Edited by F. S. Ellis. 8vo. Golden type. In black and red. 250 on paper at twenty-five shillings, 6 on vellum at eight guineas. Dated August 21, issued October 28, 1895. Published by William Morris. Bound in limp vellum without ties.

### S0224 · 第 447–447 行 · P0111

## P0111

### S0225 · 第 449–449 行 · P0111

36. HAND AND SOUL. BY DANTE GABRIEL ROSSETTI. Reprinted from The Germ for Messrs. Way & Williams, of Chicago. 16mo. Golden type. In black and red. Borders 15a and 15, and woodcut title. 300 paper copies and 11 vellum copies for America. 225 paper copies for sale in England at ten shillings, and 10 on vellum at thirty shillings. Dated Oct. 24, issued Dec. 12, 1895. Bound in stiff vellum without ties.

### S0226 · 第 451–451 行 · P0112

## P0112

### S0227 · 第 453–453 行 · P0112

This was the only 16mo book bound in vellum. The English and American copies have a slightly different colophon. The shoulder-notes were added by Mr. Morris.

### S0228 · 第 455–455 行 · P0113

## P0113

### S0229 · 第 457–457 行 · P0113

37. POEMS CHOSEN OUT OF THE WORKS OF ROBERT HERRICK. Edited by F. S. Ellis, 8vo. Golden type. In black and red. Borders 4a and 4, and woodcut title. 250 on paper at thirty shillings, 8 on vellum at eight guineas. Dated Nov. 21, 1895, issued Feb. 6, 1896. Published by William Morris. Bound in limp vellum.

### S0230 · 第 459–459 行 · P0114

## P0114

### S0231 · 第 461–461 行 · P0114

This book was first announced as in preparation in the list of Dec. 1, 1894, and as in the press in that of July 1, 1895.

### S0232 · 第 463–463 行 · P0115

## P0115

### S0233 · 第 465–465 行 · P0115

38. POEMS CHOSEN OUT OF THE WORKS OF SAMUEL TAYLOR COLERIDGE. Edited by F. S. Ellis. 8vo. Golden type. In black and red. Borders 13a and 13. 300 on paper at a guinea, 8 on vellum at five guineas. Dated Feb. 5, issued April 12, 1896. Published by William Morris. Bound in limp vellum.

### S0234 · 第 467–467 行 · P0116

## P0116

### S0235 · 第 469–469 行 · P0116

This book contains thirteen poems. It was first announced as in preparation in the list of Dec. 1, 1894, and as in the press in that of Nov. 26, 1895. It is the last of the series to which Tennyson’s Maud, and the poems of Rossetti, Keats, Shelley, and Herrick belong.

### S0236 · 第 471–471 行 · P0117

## P0117

### S0237 · 第 473–473 行 · P0117

39. THE WELL AT THE WORLD’S END. BY WILLIAM MORRIS. Large 4to. Double columns. Chaucer type. In black and red. Borders 16a, 16, 17a, 17, 18a, 18, 19a and 19, and 4 woodcuts designed by Sir E. Burne-Jones. 350 on paper at five guineas, 8 on vellum at twenty guineas. Dated March 2, issued June 4, 1896. Sold by William Morris. Bound in limp vellum.

### S0238 · 第 475–475 行 · P0118

## P0118

### S0239 · 第 477–477 行 · P0118

This book, delayed for various reasons, was longer on hand than any other. It appears in no less than twelve lists, from that of Dec., 1892, to that of Nov. 26, 1895, as ‘in the press.’ Trial pages, including one in a single column, were ready as early as September, 1892, and the printing began on December 16 of that year. The edition of The Well at the World’s End published by Longmans was then being printed from the author’s manuscript at the Chiswick Press, and the Kelmscott Press edition was set up from the sheets of that edition, which, though not issued until October, 1896, was finished in 1894. The eight borders and the six different ornaments between the columns, appear here for the first time, but are used again in The Water of the Wondrous Isles, with the exception of two borders.

### S0240 · 第 479–479 行 · P0119

## P0119

### S0241 · 第 481–481 行 · P0119

40. THE WORKS OF GEOFFREY CHAUCER. Edited by F. S. Ellis. Folio. Chaucer type, with headings to the longer poems in Troy type. In black and red. Borders 20a to 26, woodcut title, and 87 woodcut illustrations designed by Sir E. Burne-Jones. 425 on paper at twenty pounds, 13 on vellum at 120 guineas. Dated May 8, issued June 26, 1893 . Published by William Morris. Bound in half holland.

### S0242 · 第 483–483 行 · P0120

## P0120

### S0243 · 第 485–485 行 · P0120

The history of this book, which is by far the most important achievement of the Kelmscott Press, is as follows. As far back as June 11, 1891, Mr. Morris spoke of printing a Chaucer with a black-letter fount which he hoped to design. Four months later, when most of the Troy type was designed and cut, he expressed his intention to use it first on John Ball, and then on a Chaucer and perhaps a Gesta Romanorum. By January 1, 1892, the Troy type was delivered, and early in that month two trial pages, one from The Cook’s Tale and one from Sir Thopas, the latter in double columns, were got out. It then became evident that the type was too large for a Chaucer, and Mr. Morris decided to have it re-cut in the size known as pica. By the end of June he was thus in possession of the type which in the list issued in December, 1892, he named the Chaucer type. In July, 1892, another trial page, a passage from The Knight’s Tale in double columns of 58 lines, was got out, and found to be satisfactory. The idea of the Chaucer as it now exists, with illustrations by Sir Edward Burne-Jones, then took definite shape.

### S0244 · 第 487–487 行 · P0121

## P0121

### S0245 · 第 489–489 行 · P0121

In a proof of the first list, dated April, 1892, there is an announcement of the book as in preparation, in black-letter, large quarto, but this was struck out, and does not appear in the list as printed in May, nor yet in the July list. In that for Dec., 1892, it is announced for the first time as to be in Chaucer type ‘with about sixty designs by E. Burne-Jones.’ The next list, dated March 9, 1893, states that it will be a folio and that it is in the press, by which was meant that a few pages were in type. In the list dated Aug. 1, 1893, the probable price is given as twenty pounds. The next four lists contain no fresh information, but on Aug. 17, 1894, nine days after the first sheet was printed, a notice was sent to the trade that there would be 325 copies at twenty pounds and about sixty woodcuts designed by Sir Edward Burne-Jones. Three months later it was decided to increase the number of illustrations to upwards of seventy, and to print another 100 copies of the book. A circular letter was sent to subscribers on Nov. 14, stating this and giving them an opportunity of cancelling their orders. Orders were not withdrawn, the extra copies were immediately taken up, and the list for Dec. 1, 1894, which is the first containing full particulars, announces that all paper copies are sold.

### S0246 · 第 491–491 行 · P0122

## P0122

### S0247 · 第 493–493 行 · P0122

Mr. Morris began designing his first folio border on Feb. 1, 1893, but was dissatisfied with the design and did not finish it. Three days later he began the vine border for the first page, and finished it in about a week, together with the initial word ‘Whan,’ the two lines of heading, and the frame for the first picture, and Mr. Hooper engraved the whole of these on one block. The first picture was engraved at about the same time. A specimen of the first page (differing slightly from the same page as it appears in the book) was shown at the Arts and Crafts Exhibition in October and November, 1893, and was issued to a few leading booksellers, but it was not until August 8, 1894, that the first sheet was printed at 14, Upper Mall. On Jan. 8, 1895, another press was started at 21, Upper Mall, and from that time two presses were almost exclusively at work on the Chaucer. By Sept. 10 the last page of The Romaunt of the Rose was printed. In the middle of Feb., 1896, Mr. Morris began designing the title. It was finished on the 27th of the same month and engraved by Mr. Hooper in March. On May 8, a year and nine months after the printing of the first sheet, the book was completed. On June 2 the first two copies were delivered to Sir Edward Burne-Jones and Mr. Morris. Mr. Morris’s copy is now at Exeter College, Oxford, with other books printed at the Kelmscott Press.

### S0248 · 第 495–495 行 · P0123

## P0123

### S0249 · 第 497–497 行 · P0123

Besides the eighty-seven illustrations designed by Sir Edward Burne-Jones, and engraved by W. H. Hooper, the Chaucer contains a woodcut title, fourteen large borders, eighteen different frames round the illustrations, and twenty-six large initial words designed for the book by William Morris. Many of these were engraved by C. E. Keates, and others by W. H. Hooper and W. Spielmeyer.

### S0250 · 第 499–499 行 · P0124

## P0124

### S0251 · 第 501–501 行 · P0124

In Feb., 1896, a notice was issued respecting special bindings, of which Mr. Morris intended to design four. Two of these were to have been executed under Mr. Cobden-Sanderson’s direction at the Doves Bindery, and two by Messrs. J. & J. Leighton. But the only design that he was able to complete was for a full white pigskin binding, which has now been carried out at the Doves Bindery on forty-eight copies, including two on vellum.

### S0252 · 第 503–503 行 · P0125

## P0125

### S0253 · 第 505–505 行 · P0125

41. THE EARTHLY PARADISE. BY WILLIAM MORRIS. VOLUME I. PROLOGUE: THE WANDERERS. MARCH: ATALANTA’S RACE. THE MAN BORN TO BE KING. Medium 4to. Golden type. In black and red. Borders 27a, 27, 28a, and 28, and woodcut title. 225 on paper at thirty shillings, 6 on vellum at seven guineas. Dated May 7, issued July 24, 1896. Published by William Morris. Bound in limp vellum.

### S0254 · 第 507–507 行 · P0126

## P0126

### S0255 · 第 509–509 行 · P0126

This was the first book printed on the paper with the apple watermark . The seven other volumes followed it at intervals of a few months. None of the ten borders used in The Earthly Paradise appear in any other book. The four different half-borders round the poems to the months are also not used elsewhere. The first border was designed in June, 1895.

### S0256 · 第 511–511 行 · P0127

## P0127

### S0257 · 第 513–513 行 · P0127

42. LAUDES BEATAE MARIAE VIRGINIS. Latin poems taken from a Psalter written in England about A. D. 1220. Edited by S. C. Cockerell. Large 4to. Troy type. In black, red, and blue. 250 on paper at ten shillings, 10 on vellum at two guineas. Dated July 7, issued August 7, 1896. Published by William Morris. Bound in half holland.

### S0258 · 第 515–515 行 · P0128

## P0128

### S0259 · 第 517–517 行 · P0128

This was the first book printed at the Kelmscott Press in three colours. The manuscript from which the poems were taken was one of the most beautiful of the English books in Mr. Morris’s possession, both as regards writing and ornament. No author’s name is given to the poems, but after this book was issued the Rev. E. S. Dewick pointed out that they had already been printed at Tegernsee in 1579, in a 16mo volume in which they are ascribed to Stephen Langton. A note to this effect was printed in the Chaucer type in Dec. 28, 1896, and distributed to the subscribers.

### S0260 · 第 519–519 行 · P0129

## P0129

### S0261 · 第 521–521 行 · P0129

41a. THE EARTHLY PARADISE. BY WILLIAM MORRIS. VOLUME II. APRIL: THE DOOM OF KING ACRISIUS. THE PROUD KING. Medium 4to. Golden type. In black and red. Borders 29a, 29, 28a, and 28. 225 on paper at thirty shillings, 6 on vellum at seven guineas. Dated June 24, issued Sept. 17, 1896. Published by William Morris. Bound in limp vellum.

### S0262 · 第 523–523 行 · P0130

## P0130

### S0263 · 第 525–525 行 · P0130

43. THE FLOURE AND THE LEAFE, AND THE BOKE OF CUPIDE, GOD OF LOVE, OR THE CUCKOW AND THE NIGHTINGALE. Edited by F. S. Ellis. Medium 4to. Troy type, with note and colophon in Chaucer type. In black and red. 300 on paper at ten shillings, 10 on vellum at two guineas. Dated Aug. 21, issued Nov. 2, 1896. Published at the Kelmscott Press. Bound in half holland.

### S0264 · 第 527–527 行 · P0131

## P0131

### S0265 · 第 529–529 行 · P0131

Two of the initial words from the Chaucer are used in this book, one at the beginning of each poem. These poems were formerly attributed to Chaucer, but recent scholarship has proved that The Floure and the Leafe is much later than Chaucer, and that The Cuckow and the Nightingale was written by Sir Thomas Clanvowe about A. D. 1405-10.

### S0266 · 第 531–531 行 · P0132

## P0132

### S0267 · 第 533–533 行 · P0132

44. THE SHEPHEARDES CALENDER: CONTEYNING TWELVE ÆGLOGUES, PROPORTIONABLE TO THE TWELVE MONETHES. By Edmund Spenser. Edited by F. S. Ellis. Medium 4to. Golden type. In black and red. With twelve full-page illustrations by A. J. Gaskin. 225 on paper at a guinea, 6 on vellum at three guineas. Dated Oct. 14, issued Nov. 26, 1896. Published at the Kelmscott Press. Bound in half holland.

### S0268 · 第 535–535 行 · P0133

## P0133

### S0269 · 第 537–537 行 · P0133

The illustrations in this book were printed from process blocks by Walker & Boutall. By an oversight the names of author, editor, and artist were omitted from the colophon.

### S0270 · 第 539–539 行 · P0134

## P0134

### S0271 · 第 541–541 行 · P0134

41b. THE EARTHLY PARADISE. BY WILLIAM MORRIS. VOLUME III. MAY: THE STORY OF CUPID AND PSYCHE. THE WRITING ON THE IMAGE. JUNE: THE LOVE OF ALCESTIS. THE LADY OF THE LAND. Medium 4to. Golden type. In black and red. Borders 30a, 30, 27a, 27, 28a, 28, 29a, and 29. 225 on paper at thirty shillings, 6 on vellum at seven guineas. Dated Aug. 24, issued Dec. 5, 1896. Published at the Kelmscott Press. Bound in limp vellum.

### S0272 · 第 543–543 行 · P0135

## P0135

### S0273 · 第 545–545 行 · P0135

41c. THE EARTHLY PARADISE. BY WILLIAM MORRIS. VOLUME IV. JULY: THE SON OF CRŒSUS. THE WATCHING OF THE FALCON. AUGUST: PYGMALION AND THE IMAGE. OGIER THE DANE. Medium 4to. Golden type. In black and red. Borders 31a, 31, 29a, 29, 28a, 28, 30a, and 30. Dated Nov. 25, 1896, issued Jan. 22, 1897. Published at the Kelmscott Press. Bound in limp vellum.

### S0274 · 第 547–547 行 · P0136

## P0136

### S0275 · 第 549–549 行 · P0136

41d. THE EARTHLY PARADISE. BY WILLIAM MORRIS. VOLUME V. SEPTEMBER: THE DEATH OF PARIS. THE LAND EAST OF THE SUN AND WEST OF THE MOON. OCTOBER: THE STORY OF ACONTIUS AND CYDIPPE. THE MAN WHO NEVER LAUGHED AGAIN. Medium 4to. Golden type. In black and red. Borders 29a, 29, 27a, 27, 28a, 28, 31a, and 31. Finished Dec. 24, 1896, issued Mar. 9, 1897. Published at the Kelmscott Press. Bound in limp vellum.

### S0276 · 第 551–551 行 · P0137

## P0137

### S0277 · 第 553–553 行 · P0137

41e. THE EARTHLY PARADISE. BY WILLIAM MORRIS. VOLUME VI. NOVEMBER: THE STORY OF RHODOPE. THE LOVERS OF GUDRUN. Medium 4to. Golden type. In black and red. Borders 27a, 27, 30a, and 30. Finished Feb. 18, issued May 11, 1897. Published at the Kelmscott Press. Bound in limp vellum.

### S0278 · 第 555–555 行 · P0138

## P0138

### S0279 · 第 557–557 行 · P0138

41f. THE EARTHLY PARADISE. BY WILLIAM MORRIS. VOLUME VII. DECEMBER: THE GOLDEN APPLES. THE FOSTERING OF ASLAUG. JANUARY: BELLEROPHON AT ARGOS. THE RING GIVEN TO VENUS. Medium 4to. Golden type. In black and red. Borders 29a, 29, 31a, 31, 30a, 30, 27a, and 27. Finished March 17, issued July 29, 1897. Published at the Kelmscott Press. Bound in limp vellum.

### S0280 · 第 559–559 行 · P0139

## P0139

### S0281 · 第 561–561 行 · P0139

45. THE WATER OF THE WONDROUS ISLES. BY WILLIAM MORRIS. Large 4to. Chaucer type, in double columns, with a few lines in Troy type at the end of each of the seven parts. In black and red. Borders 16a, 17a, 18a, 19, and 19a. 250 on paper at three guineas, 6 on vellum at twelve guineas. Dated April 1, issued July 29, 1897. Published at the Kelmscott Press. Bound in limp vellum.

### S0282 · 第 563–563 行 · P0140

## P0140

### S0283 · 第 565–565 行 · P0140

Unlike The Well at the World’s End, with which it is mainly uniform, this book has red shoulder-notes and no illustrations. Mr. Morris began the story in verse on Feb. 4, 1895. A few days later he began it afresh in alternate prose and verse; but he was again dissatisfied, and finally began it a third time in prose alone, as it now stands. It was first announced as in the press in the list of June 1, 1896, at which date the early chapters were in type, although they were not printed until about a month later. The designs for the initial words ‘Whilom’ and ‘Empty’ were begun by William Morris shortly before his death, and were finished by R. Catterson-Smith. Another edition was published by Longmans on Oct. 1, 1897.

### S0284 · 第 567–567 行 · P0141

## P0141

### S0285 · 第 569–569 行 · P0141

41g. THE EARTHLY PARADISE. BY WILLIAM MORRIS. VOLUME VIII. FEBRUARY: BELLEROPHON IN LYCIA. THE HILL OF VENUS. EPILOGUE. L’ENVOI. Medium 4to. Golden type. In black and red. Borders 28a, 28, 29a, and 29. Finished June 10, issued Sept. 27, 1897. Published at the Kelmscott Press. Bound in limp vellum.

### S0286 · 第 571–571 行 · P0142

## P0142

### S0287 · 第 573–573 行 · P0142

The colophon of this final volume of The Earthly Paradise contains the following note: ‘The borders in this edition of The Earthly Paradise were designed by William Morris, except those on page 4 of volumes ii., iii., and iv., afterwards repeated, which were designed to match the opposite borders, under William Morris’s direction, by R. Catterson-Smith; who also finished the initial words ‘Whilom’ and ‘Empty’ for The Water of the Wondrous Isles. All the other letters, borders, title-pages and ornaments used at the Kelmscott Press, except the Greek type in Atalanta in Calydon, were designed by William Morris.’

### S0288 · 第 575–575 行 · P0143

## P0143

### S0289 · 第 577–577 行 · P0143

46. TWO TRIAL PAGES OF THE PROJECTED EDITION OF LORD BERNERS’ TRANSLATION OF FROISSART’S CHRONICLES. Folio. Chaucer type, with heading in Troy type. In black and red. Border 32, containing the shields of France, the Empire, and England and a half-border containing those of Reginald Lord Cobham, Sir John Chandos, and Sir Walter Manny. 160 on vellum at a guinea, none on paper. Dated September, issued October 7, 1897. Published at the Kelmscott Press. Not bound.

### S0290 · 第 579–579 行 · P0144

## P0144

### S0291 · 第 581–581 行 · P0144

It was the intention of Mr. Morris to make this edition of what was since his college days almost his favourite book, a worthy companion to the Chaucer. It was to have been in two volumes folio, with new cusped initials and heraldic ornament throughout. Each volume was to have had a large frontispiece designed by Sir E. Burne-Jones; the subject of the first was to have been St. George, that of the second, Fame. A trial page was set up in the Troy type soon after it came from the foundry, in Jan., 1892. Early in 1893 trial pages were set up in the Chaucer type, and in the list for March 9 of that year the book is erroneously stated to be in the press. In the three following lists it is announced as in preparation. In the list dated Dec. 1, 1893, and in the three next lists, it is again announced as in the press, and the number to be printed is given as 150. Meanwhile the printing of the Chaucer had been begun, and as it was not feasible to carry on two folios at the same time, the Froissart again comes under the heading ‘in preparation’ in the lists from Dec. 1, 1894, to June 1, 1896. In the prospectus of the Shepheardes Calender, dated Nov. 12, 1896, it is announced as abandoned. At that time about thirty-four pages were in type, but no sheet had been printed. Before the type was broken up, on Dec. 24, 1896, 32 copies of sixteen of these pages were printed and given as a memento to personal friends of the poet and printer whose death now made the completion of the book impossible. This suggested the idea of printing two pages for wider distribution. The half-border had been engraved in April, 1894, by W. Spielmeyer, but the large border only existed as a drawing. It was engraved with great skill and spirit by C. E. Keates, and the two pages were printed by Stephen Mowlem, with the help of an apprentice, in a manner worthy of the designs.

### S0292 · 第 583–583 行 · P0145

## P0145

### S0293 · 第 585–585 行 · P0145

47. SIRE DEGREVAUNT. Edited by F. S. Ellis after the edition printed by J. O. Halliwell. 8vo. Chaucer type. In black and red. Borders 1a and 1, and a woodcut designed by Sir Edward Burne-Jones. 350 on paper at fifteen shillings, 8 on vellum at four guineas. Dated Mar. 14, 1896, issued Nov. 12, 1897. Published at the Kelmscott Press. Bound in half holland.

### S0294 · 第 587–587 行 · P0146

## P0146

### S0295 · 第 589–589 行 · P0146

This book, subjects from which were painted by Sir Edward Burne-Jones on the walls of The Red House, Upton, Bexley Heath, many years ago, was always a favourite with Mr. Morris. The frontispiece was not printed until October, 1897, eighteen months after the text was finished.

### S0296 · 第 591–591 行 · P0147

## P0147

### S0297 · 第 593–593 行 · P0147

48. SYR YSAMBRACE. Edited by F. S. Ellis after the edition printed by J. O. Halliwell from the MS. in the Library of Lincoln Cathedral, with some corrections. 8vo. Chaucer type. In black and red. Borders 4a and 4, and a woodcut designed by Sir Edward Burne-Jones. 350 on paper at twelve shillings, 8 on vellum at four guineas. Dated July 14, issued Nov. 11, 1897. Published at the Kelmscott Press. Bound in half holland.

### S0298 · 第 595–595 行 · P0148

## P0148

### S0299 · 第 597–597 行 · P0148

This is the third and last of the reprints from the Camden Society’s volume of Thornton Romances. The text was all set up and partly printed by June, 1896, at which time it was intended to include ‘Sir Eglamour’ in the same volume.

### S0300 · 第 599–599 行 · P0149

## P0149

### S0301 · 第 601–601 行 · P0149

49. SOME GERMAN WOODCUTS OF THE FIFTEENTH CENTURY. Being thirty-five reproductions from books that were in the library of the late William Morris. Edited, with a list of the principal woodcut books in that library, by S. C. Cockerell. Large 4to. Golden type. In red and black. 225 on paper at thirty shillings, 8 on vellum at five guineas. Dated Dec. 15, 1897, issued January 6, 1898. Published at the Kelmscott Press. Bound in half holland.

### S0302 · 第 603–603 行 · P0150

## P0150

### S0303 · 第 605–605 行 · P0150

Of these thirty-five reproductions twenty-nine were all that were done of a series chosen by Mr. Morris to illustrate a catalogue of his library, and the other six were prepared by him for an article in the 4th number of Bibliographica, part of which is reprinted as an introduction to the book. The process blocks (with one exception) were made by Walker & Boutall, and are of the same size as the original cuts.

### S0304 · 第 607–607 行 · P0151

## P0151

### S0305 · 第 609–609 行 · P0151

50. THE STORY OF SIGURD THE VOLSUNG AND THE FALL OF THE NIBLUNGS. BY WILLIAM MORRIS. Small folio. Chaucer type, with title and headings to the four books in Troy type. In black and red. Borders 33a and 33, and two illustrations designed by Sir Edward Burne-Jones. 160 on paper at six guineas, 6 on vellum at twenty guineas. Dated January 19, issued February 25, 1898. Published at the Kelmscott Press. Bound in limp vellum.

### S0306 · 第 611–611 行 · P0152

## P0152

### S0307 · 第 613–613 行 · P0152

The two borders used in this book were almost the last that Mr. Morris designed. They were intended for an edition of The Hill of Venus, which was to have been written in prose by him and illustrated by Sir E. Burne-Jones. The foliage was suggested by the ornament in two Psalters of the last half of the thirteenth century in the library at Kelmscott House. The initial A at the beginning of the 3rd book was designed in March, 1893, for the Froissart, and does not appear elsewhere.

### S0308 · 第 615–615 行 · P0153

## P0153

### S0309 · 第 617–617 行 · P0153

An edition of Sigurd the Volsung, which Mr. Morris justly considered his masterpiece, was contemplated early in the history of the Kelmscott Press. An announcement appears in a proof of the first list, dated April, 1892, but it was excluded from the list as issued in May. It did not reappear until the list of November 26, 1895, in which, the Chaucer being near its completion, Sigurd comes under the heading ‘in preparation,’ as a folio in Troy type, ‘with about twenty-five illustrations by Sir E. Burne-Jones.’ In the list of June 1, 1896, it is finally announced as ‘in the press,’ the number of illustrations is increased to forty, and other particulars are given. Four borders had then been designed for it, two of which were used on pages 470 and 471 of the Chaucer. The other two have not been used, though one of them has been engraved. Two pages only were in type, thirty-two copies of which were struck off on Jan. 11, 1897, and given to friends, with the sixteen pages of Froissart mentioned above.

### S0310 · 第 619–619 行 · P0154

## P0154

### S0311 · 第 621–621 行 · P0154

51. THE SUNDERING FLOOD WRITTEN BY WILLIAM MORRIS. Overseen for the press by May Morris. 8vo. Chaucer type. In black and red. Border 10, and a map. 300 on paper at two guineas. Dated Nov. 15, 1897, issued Feb. 25, 1898. Published at the Kelmscott Press. Bound in half holland.

### S0312 · 第 623–623 行 · P0155

## P0155

### S0313 · 第 625–625 行 · P0155

This was the last romance by William Morris. He began to write it on Dec. 21, 1895, and dictated the final words on Sept. 8, 1896. The map pasted into the cover was drawn by H. Cribb for Walker & Boutall, who prepared the block. In the edition that Longmans are about to issue the bands of robbers called in the Kelmscott edition Red and Black Skinners appear correctly as Red and Black Skimmers. The name was probably suggested by that of the pirates called ‘escumours of the sea’ on page 154 of Godefrey of Boloyne.

### S0314 · 第 627–627 行 · P0156

## P0156

### S0315 · 第 629–629 行 · P0156

52. LOVE IS ENOUGH, OR THE FREEING OF PHARAMOND: A MORALITY. WRITTEN BY WILLIAM MORRIS. Large 4to. Troy type, with stage directions in Chaucer type. In black, red, and blue. Borders 6a and 7, and two illustrations designed by Sir Edward Burne-Jones. 300 on paper at two guineas, 8 on vellum at ten guineas. Dated Dec. 11, 1897, issued Mar. 24, 1898. Published at the Kelmscott Press. Bound in limp vellum.

### S0316 · 第 631–631 行 · P0157

## P0157

### S0317 · 第 633–633 行 · P0157

This was the second book printed in three colours at the Kelmscott Press. As explained in the colophon, the final picture was not designed for this edition of Love is Enough, but for the projected edition referred to above, on page 5 .

### S0318 · 第 635–635 行 · P0158

## P0158

### S0319 · 第 637–637 行 · P0158

53. A NOTE BY WILLIAM MORRIS ON HIS AIMS IN FOUNDING THE KELMSCOTT PRESS, TOGETHER WITH A SHORT DESCRIPTION OF THE PRESS BY S. C. COCKERELL, AND AN ANNOTATED LIST OF THE BOOKS PRINTED THEREAT. Octavo. Golden type, with five pages in the Troy and Chaucer types. In black and red. Borders 4a and 4, and a woodcut designed by Sir E. Burne-Jones. 525 on paper at ten shillings, 12 on vellum at two guineas. Dated March 1, issued March 24, 1898. Published at the Kelmscott Press. Bound in half holland.

### S0320 · 第 639–639 行 · P0159

## P0159

### S0321 · 第 641–641 行 · P0159

The frontispiece to this book was engraved by William Morris for the projected edition of The Earthly Paradise described on page 5 . This block and the blocks for the three ornaments on page 7 are not included among those mentioned on page 12 as having been sent to the British Museum.

### S0322 · 第 643–643 行 · P0160

## P0160

### S0323 · 第 645–645 行 · P0160

VARIOUS LISTS, LEAFLETS AND ANNOUNCEMENTS PRINTED AT THE KELMSCOTT PRESS.

### S0324 · 第 647–647 行 · P0161

## P0161

### S0325 · 第 649–649 行 · P0161

Eighteen lists of the books printed or in preparation at the Kelmscott Press were issued to booksellers and subscribers. The dates of these are May, July, and Dec., 1892; March 9, May 20, May 27, Aug. 1, and Dec. 1, 1893; March 31, April 21, July 2, Oct. 1 (a leaflet), and Dec. 1, 1894; July 1, and Nov. 26, 1895; June 1, 1896; Feb. 16, and July 28, 1897. The three lists for 1892, and some copies of that for Mar. 9, 1893, were printed on Whatman paper, the last of the stock bought for the first edition of The Roots of the Mountains (see p. 6 ). Besides these, twenty-nine announcements, relating mainly to individual books, were issued; and eight leaflets , containing extracts from the lists, were printed for distribution by Messrs. Morris & Co.

### S0326 · 第 651–651 行 · P0162

## P0162

### S0327 · 第 653–653 行 · P0162

The following items, as having a more permanent interest than most of these announcements, merit a full description:

### S0328 · 第 655–655 行 · P0163

## P0163

### S0329 · 第 657–657 行 · P0163

1. Two forms of invitation to the annual gatherings of The Hammersmith Socialist Society on Jan. 30, 1892, and Feb. 11, 1893. Golden type.

### S0330 · 第 659–659 行 · P0164

## P0164

### S0331 · 第 661–661 行 · P0164

2. A four-page leaflet for the Ancoats Brotherhood, with the frontispiece from the Kelmscott Press edition of A Dream of John Ball on the first page. March, 1894. Golden type. 2500 copies.

### S0332 · 第 663–663 行 · P0165

## P0165

### S0333 · 第 665–665 行 · P0165

3. An address to Sir Lowthian Bell, Bart., from his employés, dated 30th June, 1894. 8 pages. Golden type. 250 on paper and 2 on vellum.

### S0334 · 第 667–667 行 · P0166

## P0166

### S0335 · 第 669–669 行 · P0166

4. A leaflet, with fly-leaf, headed An American Memorial to Keats, together with a form of invitation to the unveiling of his bust in Hampstead Parish Church on July 16, 1894. Golden type. 750 copies.

### S0336 · 第 671–671 行 · P0167

## P0167

### S0337 · 第 673–673 行 · P0167

5. A slip giving the text of a memorial tablet to Dr. Thomas Sadler, for distribution at the unveiling of it in Rosslyn Hill Chapel, Hampstead. Nov., 1894. Golden type. 450 copies.

### S0338 · 第 675–675 行 · P0168

## P0168

### S0339 · 第 677–677 行 · P0168

6. Scholarship certificates for the Technical Education Board of the London County Council, printed in the oblong borders designed for the pictures in Chaucer’s Works. One of these borders was not used in the book, and this is its only appearance. The first certificate was printed in Nov., 1894, and was followed in Jan., 1896, by eleven certificates; in Jan., 1897, by six certificates; and in Feb., 1898, by eleven certificates, all differently worded. Golden type. The numbers varied from 12 to 2500 copies.

### S0340 · 第 679–679 行 · P0169

## P0169

### S0341 · 第 681–681 行 · P0169

7. Programmes of the Kelmscott Press annual wayzgoose for the years 1892-5. These were printed without supervision from Mr. Morris.

### S0342 · 第 683–683 行 · P0170

## P0170

### S0343 · 第 685–685 行 · P0170

8. Specimen showing the three types used at the Press for insertion in the first edition of Strange’s Alphabets. March, 1895. 2000 ordinary copies and 60 on large paper.

### S0344 · 第 687–687 行 · P0171

## P0171

### S0345 · 第 689–689 行 · P0171

9. Card for Associates of the Deaconess Institution for the Diocese of Rochester. One side of this card is printed in Chaucer type; on the other there is a prayer in the Troy type enclosed in a small border which was not used elsewhere. It was designed for the illustrations of a projected edition of The House of the Wolfings. April, 1897. 250 copies.

### S0346 · 第 691–691 行 · P0172

## P0172

### S0347 · 第 693–693 行 · P0172

A LIST OF THE BOOKS DESCRIBED ABOVE.

### S0348 · 第 695–695 行 · P0173

## P0173

### S0349 · 第 697–697 行 · P0173

page

### S0350 · 第 699–699 行 · P0174

## P0174

### S0351 · 第 701–701 行 · P0174

1

### S0352 · 第 703–703 行 · P0175

## P0175

### S0353 · 第 705–705 行 · P0175

The Glittering Plain (without illustrations)

### S0354 · 第 707–707 行 · P0176

## P0176

### S0355 · 第 709–709 行 · P0176

15

### S0356 · 第 711–711 行 · P0177

## P0177

### S0357 · 第 713–713 行 · P0177

2

### S0358 · 第 715–715 行 · P0178

## P0178

### S0359 · 第 717–717 行 · P0178

Poems by the Way

### S0360 · 第 719–719 行 · P0179

## P0179

### S0361 · 第 721–721 行 · P0179

15

### S0362 · 第 723–723 行 · P0180

## P0180

### S0363 · 第 725–725 行 · P0180

3

### S0364 · 第 727–727 行 · P0181

## P0181

### S0365 · 第 729–729 行 · P0181

Blunt’s Love Lyrics and Songs of Proteus

### S0366 · 第 731–731 行 · P0182

## P0182

### S0367 · 第 733–733 行 · P0182

16

### S0368 · 第 735–735 行 · P0183

## P0183

### S0369 · 第 737–737 行 · P0183

4

### S0370 · 第 739–739 行 · P0184

## P0184

### S0371 · 第 741–741 行 · P0184

Ruskin’s Nature of Gothic

### S0372 · 第 743–743 行 · P0185

## P0185

### S0373 · 第 745–745 行 · P0185

16

### S0374 · 第 747–747 行 · P0186

## P0186

### S0375 · 第 749–749 行 · P0186

5

### S0376 · 第 751–751 行 · P0187

## P0187

### S0377 · 第 753–753 行 · P0187

The Defence of Guenevere

### S0378 · 第 755–755 行 · P0188

## P0188

### S0379 · 第 757–757 行 · P0188

16

### S0380 · 第 759–759 行 · P0189

## P0189

### S0381 · 第 761–761 行 · P0189

6

### S0382 · 第 763–763 行 · P0190

## P0190

### S0383 · 第 765–765 行 · P0190

A Dream of John Ball

### S0384 · 第 767–767 行 · P0191

## P0191

### S0385 · 第 769–769 行 · P0191

17

### S0386 · 第 771–771 行 · P0192

## P0192

### S0387 · 第 773–773 行 · P0192

7

### S0388 · 第 775–775 行 · P0193

## P0193

### S0389 · 第 777–777 行 · P0193

The Golden Legend

### S0390 · 第 779–779 行 · P0194

## P0194

### S0391 · 第 781–781 行 · P0194

17

### S0392 · 第 783–783 行 · P0195

## P0195

### S0393 · 第 785–785 行 · P0195

8

### S0394 · 第 787–787 行 · P0196

## P0196

### S0395 · 第 789–789 行 · P0196

The Recuyell of the Historyes of Troye

### S0396 · 第 791–791 行 · P0197

## P0197

### S0397 · 第 793–793 行 · P0197

18

### S0398 · 第 795–795 行 · P0198

## P0198

### S0399 · 第 797–797 行 · P0198

9

### S0400 · 第 799–799 行 · P0199

## P0199

### S0401 · 第 801–801 行 · P0199

Mackail’s Biblia Innocentium

### S0402 · 第 803–803 行 · P0200

## P0200

### S0403 · 第 805–805 行 · P0200

19

### S0404 · 第 807–807 行 · P0201

## P0201

### S0405 · 第 809–809 行 · P0201

10

### S0406 · 第 811–811 行 · P0202

## P0202

### S0407 · 第 813–813 行 · P0202

Reynard the Foxe

### S0408 · 第 815–815 行 · P0203

## P0203

### S0409 · 第 817–817 行 · P0203

19

### S0410 · 第 819–819 行 · P0204

## P0204

### S0411 · 第 821–821 行 · P0204

11

### S0412 · 第 823–823 行 · P0205

## P0205

### S0413 · 第 825–825 行 · P0205

Shakespeare’s Poems and Sonnets

### S0414 · 第 827–827 行 · P0206

## P0206

### S0415 · 第 829–829 行 · P0206

20

### S0416 · 第 831–831 行 · P0207

## P0207

### S0417 · 第 833–833 行 · P0207

12

### S0418 · 第 835–835 行 · P0208

## P0208

### S0419 · 第 837–837 行 · P0208

News from Nowhere

### S0420 · 第 839–839 行 · P0209

## P0209

### S0421 · 第 841–841 行 · P0209

20

### S0422 · 第 843–843 行 · P0210

## P0210

### S0423 · 第 845–845 行 · P0210

13

### S0424 · 第 847–847 行 · P0211

## P0211

### S0425 · 第 849–849 行 · P0211

The Order of Chivalry

### S0426 · 第 851–851 行 · P0212

## P0212

### S0427 · 第 853–853 行 · P0212

20

### S0428 · 第 855–855 行 · P0213

## P0213

### S0429 · 第 857–857 行 · P0213

14

### S0430 · 第 859–859 行 · P0214

## P0214

### S0431 · 第 861–861 行 · P0214

Cavendish’s Life of Wolsey

### S0432 · 第 863–863 行 · P0215

## P0215

### S0433 · 第 865–865 行 · P0215

21

### S0434 · 第 867–867 行 · P0216

## P0216

### S0435 · 第 869–869 行 · P0216

15

### S0436 · 第 871–871 行 · P0217

## P0217

### S0437 · 第 873–873 行 · P0217

Godefrey of Boloyne

### S0438 · 第 875–875 行 · P0218

## P0218

### S0439 · 第 877–877 行 · P0218

21

### S0440 · 第 879–879 行 · P0219

## P0219

### S0441 · 第 881–881 行 · P0219

16

### S0442 · 第 883–883 行 · P0220

## P0220

### S0443 · 第 885–885 行 · P0220

More’s Utopia

### S0444 · 第 887–887 行 · P0221

## P0221

### S0445 · 第 889–889 行 · P0221

22

### S0446 · 第 891–891 行 · P0222

## P0222

### S0447 · 第 893–893 行 · P0222

17

### S0448 · 第 895–895 行 · P0223

## P0223

### S0449 · 第 897–897 行 · P0223

Tennyson’s Maud

### S0450 · 第 899–899 行 · P0224

## P0224

### S0451 · 第 901–901 行 · P0224

22

### S0452 · 第 903–903 行 · P0225

## P0225

### S0453 · 第 905–905 行 · P0225

18

### S0454 · 第 907–907 行 · P0226

## P0226

### S0455 · 第 909–909 行 · P0226

Gothic Architecture, by William Morris

### S0456 · 第 911–911 行 · P0227

## P0227

### S0457 · 第 913–913 行 · P0227

22

### S0458 · 第 915–915 行 · P0228

## P0228

### S0459 · 第 917–917 行 · P0228

19

### S0460 · 第 919–919 行 · P0229

## P0229

### S0461 · 第 921–921 行 · P0229

Sidonia the Sorceress

### S0462 · 第 923–923 行 · P0230

## P0230

### S0463 · 第 925–925 行 · P0230

23

### S0464 · 第 927–927 行 · P0231

## P0231

### S0465 · 第 929–929 行 · P0231

20

### S0466 · 第 931–931 行 · P0232

## P0232

### S0467 · 第 933–933 行 · P0232

Rossetti’s Ballads and Narrative Poems

### S0468 · 第 935–935 行 · P0233

## P0233

### S0469 · 第 937–937 行 · P0233

23

### S0470 · 第 939–939 行 · P0234

## P0234

### S0471 · 第 941–941 行 · P0234

20a

### S0472 · 第 943–943 行 · P0235

## P0235

### S0473 · 第 945–945 行 · P0235

” Sonnets and Lyrical Poems

### S0474 · 第 947–947 行 · P0236

## P0236

### S0475 · 第 949–949 行 · P0236

24

### S0476 · 第 951–951 行 · P0237

## P0237

### S0477 · 第 953–953 行 · P0237

21

### S0478 · 第 955–955 行 · P0238

## P0238

### S0479 · 第 957–957 行 · P0238

King Florus

### S0480 · 第 959–959 行 · P0239

## P0239

### S0481 · 第 961–961 行 · P0239

23

### S0482 · 第 963–963 行 · P0240

## P0240

### S0483 · 第 965–965 行 · P0240

22

### S0484 · 第 967–967 行 · P0241

## P0241

### S0485 · 第 969–969 行 · P0241

The Glittering Plain (illustrated)

### S0486 · 第 971–971 行 · P0242

## P0242

### S0487 · 第 973–973 行 · P0242

23

### S0488 · 第 975–975 行 · P0243

## P0243

### S0489 · 第 977–977 行 · P0243

23

### S0490 · 第 979–979 行 · P0244

## P0244

### S0491 · 第 981–981 行 · P0244

Amis and Amile

### S0492 · 第 983–983 行 · P0245

## P0245

### S0493 · 第 985–985 行 · P0245

24

### S0494 · 第 987–987 行 · P0246

## P0246

### S0495 · 第 989–989 行 · P0246

24

### S0496 · 第 991–991 行 · P0247

## P0247

### S0497 · 第 993–993 行 · P0247

The Poems of Keats

### S0498 · 第 995–995 行 · P0248

## P0248

### S0499 · 第 997–997 行 · P0248

24

### S0500 · 第 999–999 行 · P0249

## P0249

### S0501 · 第 1001–1001 行 · P0249

25

### S0502 · 第 1003–1003 行 · P0250

## P0250

### S0503 · 第 1005–1005 行 · P0250

Swinburne’s Atalanta in Calydon

### S0504 · 第 1007–1007 行 · P0251

## P0251

### S0505 · 第 1009–1009 行 · P0251

25

### S0506 · 第 1011–1011 行 · P0252

## P0252

### S0507 · 第 1013–1013 行 · P0252

26

### S0508 · 第 1015–1015 行 · P0253

## P0253

### S0509 · 第 1017–1017 行 · P0253

The Emperor Coustans

### S0510 · 第 1019–1019 行 · P0254

## P0254

### S0511 · 第 1021–1021 行 · P0254

25

### S0512 · 第 1023–1023 行 · P0255

## P0255

### S0513 · 第 1025–1025 行 · P0255

27

### S0514 · 第 1027–1027 行 · P0256

## P0256

### S0515 · 第 1029–1029 行 · P0256

The Wood beyond the World

### S0516 · 第 1031–1031 行 · P0257

## P0257

### S0517 · 第 1033–1033 行 · P0257

25

### S0518 · 第 1035–1035 行 · P0258

## P0258

### S0519 · 第 1037–1037 行 · P0258

28

### S0520 · 第 1039–1039 行 · P0259

## P0259

### S0521 · 第 1041–1041 行 · P0259

The Book of Wisdom and Lies

### S0522 · 第 1043–1043 行 · P0260

## P0260

### S0523 · 第 1045–1045 行 · P0260

25

### S0524 · 第 1047–1047 行 · P0261

## P0261

### S0525 · 第 1049–1049 行 · P0261

29

### S0526 · 第 1051–1051 行 · P0262

## P0262

### S0527 · 第 1053–1053 行 · P0262

Shelley’s Poems, Vol. I.

### S0528 · 第 1055–1055 行 · P0263

## P0263

### S0529 · 第 1057–1057 行 · P0263

26

### S0530 · 第 1059–1059 行 · P0264

## P0264

### S0531 · 第 1061–1061 行 · P0264

29a

### S0532 · 第 1063–1063 行 · P0265

## P0265

### S0533 · 第 1065–1065 行 · P0265

” ” II.

### S0534 · 第 1067–1067 行 · P0266

## P0266

### S0535 · 第 1069–1069 行 · P0266

28

### S0536 · 第 1071–1071 行 · P0267

## P0267

### S0537 · 第 1073–1073 行 · P0267

29b

### S0538 · 第 1075–1075 行 · P0268

## P0268

### S0539 · 第 1077–1077 行 · P0268

” ” III.

### S0540 · 第 1079–1079 行 · P0269

## P0269

### S0541 · 第 1081–1081 行 · P0269

28

### S0542 · 第 1083–1083 行 · P0270

## P0270

### S0543 · 第 1085–1085 行 · P0270

30

### S0544 · 第 1087–1087 行 · P0271

## P0271

### S0545 · 第 1089–1089 行 · P0271

Psalmi Penitentiales

### S0546 · 第 1091–1091 行 · P0272

## P0272

### S0547 · 第 1093–1093 行 · P0272

26

### S0548 · 第 1095–1095 行 · P0273

## P0273

### S0549 · 第 1097–1097 行 · P0273

31

### S0550 · 第 1099–1099 行 · P0274

## P0274

### S0551 · 第 1101–1101 行 · P0274

Savonarola, De contemptu Mundi

### S0552 · 第 1103–1103 行 · P0275

## P0275

### S0553 · 第 1105–1105 行 · P0275

26

### S0554 · 第 1107–1107 行 · P0276

## P0276

### S0555 · 第 1109–1109 行 · P0276

32

### S0556 · 第 1111–1111 行 · P0277

## P0277

### S0557 · 第 1113–1113 行 · P0277

Beowulf

### S0558 · 第 1115–1115 行 · P0278

## P0278

### S0559 · 第 1117–1117 行 · P0278

27

### S0560 · 第 1119–1119 行 · P0279

## P0279

### S0561 · 第 1121–1121 行 · P0279

33

### S0562 · 第 1123–1123 行 · P0280

## P0280

### S0563 · 第 1125–1125 行 · P0280

Syr Perecyvelle

### S0564 · 第 1127–1127 行 · P0281

## P0281

### S0565 · 第 1129–1129 行 · P0281

27

### S0566 · 第 1131–1131 行 · P0282

## P0282

### S0567 · 第 1133–1133 行 · P0282

34

### S0568 · 第 1135–1135 行 · P0283

## P0283

### S0569 · 第 1137–1137 行 · P0283

The Life and Death of Jason

### S0570 · 第 1139–1139 行 · P0284

## P0284

### S0571 · 第 1141–1141 行 · P0284

27

### S0572 · 第 1143–1143 行 · P0285

## P0285

### S0573 · 第 1145–1145 行 · P0285

35

### S0574 · 第 1147–1147 行 · P0286

## P0286

### S0575 · 第 1149–1149 行 · P0286

Child Christopher

### S0576 · 第 1151–1151 行 · P0287

## P0287

### S0577 · 第 1153–1153 行 · P0287

28

### S0578 · 第 1155–1155 行 · P0288

## P0288

### S0579 · 第 1157–1157 行 · P0288

36

### S0580 · 第 1159–1159 行 · P0289

## P0289

### S0581 · 第 1161–1161 行 · P0289

Rossetti’s Hand and Soul

### S0582 · 第 1163–1163 行 · P0290

## P0290

### S0583 · 第 1165–1165 行 · P0290

28

### S0584 · 第 1167–1167 行 · P0291

## P0291

### S0585 · 第 1169–1169 行 · P0291

37

### S0586 · 第 1171–1171 行 · P0292

## P0292

### S0587 · 第 1173–1173 行 · P0292

Herrick’s Poems

### S0588 · 第 1175–1175 行 · P0293

## P0293

### S0589 · 第 1177–1177 行 · P0293

29

### S0590 · 第 1179–1179 行 · P0294

## P0294

### S0591 · 第 1181–1181 行 · P0294

38

### S0592 · 第 1183–1183 行 · P0295

## P0295

### S0593 · 第 1185–1185 行 · P0295

Coleridge’s Poems

### S0594 · 第 1187–1187 行 · P0296

## P0296

### S0595 · 第 1189–1189 行 · P0296

29

### S0596 · 第 1191–1191 行 · P0297

## P0297

### S0597 · 第 1193–1193 行 · P0297

39

### S0598 · 第 1195–1195 行 · P0298

## P0298

### S0599 · 第 1197–1197 行 · P0298

The Well at the World’s End

### S0600 · 第 1199–1199 行 · P0299

## P0299

### S0601 · 第 1201–1201 行 · P0299

29

### S0602 · 第 1203–1203 行 · P0300

## P0300

### S0603 · 第 1205–1205 行 · P0300

40

### S0604 · 第 1207–1207 行 · P0301

## P0301

### S0605 · 第 1209–1209 行 · P0301

Chaucer’s Works

### S0606 · 第 1211–1211 行 · P0302

## P0302

### S0607 · 第 1213–1213 行 · P0302

30

### S0608 · 第 1215–1215 行 · P0303

## P0303

### S0609 · 第 1217–1217 行 · P0303

41

### S0610 · 第 1219–1219 行 · P0304

## P0304

### S0611 · 第 1221–1221 行 · P0304

The Earthly Paradise, Vol. I.

### S0612 · 第 1223–1223 行 · P0305

## P0305

### S0613 · 第 1225–1225 行 · P0305

32

### S0614 · 第 1227–1227 行 · P0306

## P0306

### S0615 · 第 1229–1229 行 · P0306

41a

### S0616 · 第 1231–1231 行 · P0307

## P0307

### S0617 · 第 1233–1233 行 · P0307

” ” ” II.

### S0618 · 第 1235–1235 行 · P0308

## P0308

### S0619 · 第 1237–1237 行 · P0308

33

### S0620 · 第 1239–1239 行 · P0309

## P0309

### S0621 · 第 1241–1241 行 · P0309

41b

### S0622 · 第 1243–1243 行 · P0310

## P0310

### S0623 · 第 1245–1245 行 · P0310

” ” ” III.

### S0624 · 第 1247–1247 行 · P0311

## P0311

### S0625 · 第 1249–1249 行 · P0311

34

### S0626 · 第 1251–1251 行 · P0312

## P0312

### S0627 · 第 1253–1253 行 · P0312

41c

### S0628 · 第 1255–1255 行 · P0313

## P0313

### S0629 · 第 1257–1257 行 · P0313

” ” ” IV.

### S0630 · 第 1259–1259 行 · P0314

## P0314

### S0631 · 第 1261–1261 行 · P0314

34

### S0632 · 第 1263–1263 行 · P0315

## P0315

### S0633 · 第 1265–1265 行 · P0315

41d

### S0634 · 第 1267–1267 行 · P0316

## P0316

### S0635 · 第 1269–1269 行 · P0316

” ” ” V.

### S0636 · 第 1271–1271 行 · P0317

## P0317

### S0637 · 第 1273–1273 行 · P0317

34

### S0638 · 第 1275–1275 行 · P0318

## P0318

### S0639 · 第 1277–1277 行 · P0318

41e

### S0640 · 第 1279–1279 行 · P0319

## P0319

### S0641 · 第 1281–1281 行 · P0319

” ” ” VI.

### S0642 · 第 1283–1283 行 · P0320

## P0320

### S0643 · 第 1285–1285 行 · P0320

34

### S0644 · 第 1287–1287 行 · P0321

## P0321

### S0645 · 第 1289–1289 行 · P0321

41f

### S0646 · 第 1291–1291 行 · P0322

## P0322

### S0647 · 第 1293–1293 行 · P0322

” ” ” VII.

### S0648 · 第 1295–1295 行 · P0323

## P0323

### S0649 · 第 1297–1297 行 · P0323

35

### S0650 · 第 1299–1299 行 · P0324

## P0324

### S0651 · 第 1301–1301 行 · P0324

41g

### S0652 · 第 1303–1303 行 · P0325

## P0325

### S0653 · 第 1305–1305 行 · P0325

” ” ” VIII.

### S0654 · 第 1307–1307 行 · P0326

## P0326

### S0655 · 第 1309–1309 行 · P0326

35

### S0656 · 第 1311–1311 行 · P0327

## P0327

### S0657 · 第 1313–1313 行 · P0327

42

### S0658 · 第 1315–1315 行 · P0328

## P0328

### S0659 · 第 1317–1317 行 · P0328

Laudes Beatæ Mariæ Virginis

### S0660 · 第 1319–1319 行 · P0329

## P0329

### S0661 · 第 1321–1321 行 · P0329

33

### S0662 · 第 1323–1323 行 · P0330

## P0330

### S0663 · 第 1325–1325 行 · P0330

43

### S0664 · 第 1327–1327 行 · P0331

## P0331

### S0665 · 第 1329–1329 行 · P0331

The Floure and the Leafe

### S0666 · 第 1331–1331 行 · P0332

## P0332

### S0667 · 第 1333–1333 行 · P0332

33

### S0668 · 第 1335–1335 行 · P0333

## P0333

### S0669 · 第 1337–1337 行 · P0333

44

### S0670 · 第 1339–1339 行 · P0334

## P0334

### S0671 · 第 1341–1341 行 · P0334

Spenser’s Shepheardes Calender

### S0672 · 第 1343–1343 行 · P0335

## P0335

### S0673 · 第 1345–1345 行 · P0335

33

### S0674 · 第 1347–1347 行 · P0336

## P0336

### S0675 · 第 1349–1349 行 · P0336

45

### S0676 · 第 1351–1351 行 · P0337

## P0337

### S0677 · 第 1353–1353 行 · P0337

The Water of the Wondrous Isles

### S0678 · 第 1355–1355 行 · P0338

## P0338

### S0679 · 第 1357–1357 行 · P0338

35

### S0680 · 第 1359–1359 行 · P0339

## P0339

### S0681 · 第 1361–1361 行 · P0339

46

### S0682 · 第 1363–1363 行 · P0340

## P0340

### S0683 · 第 1365–1365 行 · P0340

Trial pages of Froissart

### S0684 · 第 1367–1367 行 · P0341

## P0341

### S0685 · 第 1369–1369 行 · P0341

36

### S0686 · 第 1371–1371 行 · P0342

## P0342

### S0687 · 第 1373–1373 行 · P0342

47

### S0688 · 第 1375–1375 行 · P0343

## P0343

### S0689 · 第 1377–1377 行 · P0343

Sire Degrevaunt

### S0690 · 第 1379–1379 行 · P0344

## P0344

### S0691 · 第 1381–1381 行 · P0344

37

### S0692 · 第 1383–1383 行 · P0345

## P0345

### S0693 · 第 1385–1385 行 · P0345

48

### S0694 · 第 1387–1387 行 · P0346

## P0346

### S0695 · 第 1389–1389 行 · P0346

Syr Ysambrace

### S0696 · 第 1391–1391 行 · P0347

## P0347

### S0697 · 第 1393–1393 行 · P0347

37

### S0698 · 第 1395–1395 行 · P0348

## P0348

### S0699 · 第 1397–1397 行 · P0348

49

### S0700 · 第 1399–1399 行 · P0349

## P0349

### S0701 · 第 1401–1401 行 · P0349

Some German Woodcuts

### S0702 · 第 1403–1403 行 · P0350

## P0350

### S0703 · 第 1405–1405 行 · P0350

38

### S0704 · 第 1407–1407 行 · P0351

## P0351

### S0705 · 第 1409–1409 行 · P0351

50

### S0706 · 第 1411–1411 行 · P0352

## P0352

### S0707 · 第 1413–1413 行 · P0352

Sigurd the Volsung

### S0708 · 第 1415–1415 行 · P0353

## P0353

### S0709 · 第 1417–1417 行 · P0353

38

### S0710 · 第 1419–1419 行 · P0354

## P0354

### S0711 · 第 1421–1421 行 · P0354

51

### S0712 · 第 1423–1423 行 · P0355

## P0355

### S0713 · 第 1425–1425 行 · P0355

The Sundering Flood

### S0714 · 第 1427–1427 行 · P0356

## P0356

### S0715 · 第 1429–1429 行 · P0356

39

### S0716 · 第 1431–1431 行 · P0357

## P0357

### S0717 · 第 1433–1433 行 · P0357

52

### S0718 · 第 1435–1435 行 · P0358

## P0358

### S0719 · 第 1437–1437 行 · P0358

Love is Enough

### S0720 · 第 1439–1439 行 · P0359

## P0359

### S0721 · 第 1441–1441 行 · P0359

39

### S0722 · 第 1443–1443 行 · P0360

## P0360

### S0723 · 第 1445–1445 行 · P0360

53

### S0724 · 第 1447–1447 行 · P0361

## P0361

### S0725 · 第 1449–1449 行 · P0361

A Note by William Morris

### S0726 · 第 1451–1451 行 · P0362

## P0362

### S0727 · 第 1453–1453 行 · P0362

40

### S0728 · 第 1455–1455 行 · P0363

## P0363

### S0729 · 第 1457–1457 行 · P0363

LEAFLETS, &c.

### S0730 · 第 1459–1459 行 · P0364

## P0364

### S0731 · 第 1461–1461 行 · P0364

Various lists and announcements relating to the Kelmscott Press

### S0732 · 第 1463–1463 行 · P0365

## P0365

### S0733 · 第 1465–1465 行 · P0365

40

### S0734 · 第 1467–1467 行 · P0366

## P0366

### S0735 · 第 1469–1469 行 · P0366

1.

### S0736 · 第 1471–1471 行 · P0367

## P0367

### S0737 · 第 1473–1473 行 · P0367

Hammersmith Socialist Society, invitations

### S0738 · 第 1475–1475 行 · P0368

## P0368

### S0739 · 第 1477–1477 行 · P0368

40

### S0740 · 第 1479–1479 行 · P0369

## P0369

### S0741 · 第 1481–1481 行 · P0369

2.

### S0742 · 第 1483–1483 行 · P0370

## P0370

### S0743 · 第 1485–1485 行 · P0370

Ancoats Brotherhood leaflet

### S0744 · 第 1487–1487 行 · P0371

## P0371

### S0745 · 第 1489–1489 行 · P0371

41

### S0746 · 第 1491–1491 行 · P0372

## P0372

### S0747 · 第 1493–1493 行 · P0372

3.

### S0748 · 第 1495–1495 行 · P0373

## P0373

### S0749 · 第 1497–1497 行 · P0373

Address to Sir Lowthian Bell

### S0750 · 第 1499–1499 行 · P0374

## P0374

### S0751 · 第 1501–1501 行 · P0374

41

### S0752 · 第 1503–1503 行 · P0375

## P0375

### S0753 · 第 1505–1505 行 · P0375

4.

### S0754 · 第 1507–1507 行 · P0376

## P0376

### S0755 · 第 1509–1509 行 · P0376

An American Memorial to Keats

### S0756 · 第 1511–1511 行 · P0377

## P0377

### S0757 · 第 1513–1513 行 · P0377

41

### S0758 · 第 1515–1515 行 · P0378

## P0378

### S0759 · 第 1517–1517 行 · P0378

5.

### S0760 · 第 1519–1519 行 · P0379

## P0379

### S0761 · 第 1521–1521 行 · P0379

Memorial to Dr. Thomas Sadler

### S0762 · 第 1523–1523 行 · P0380

## P0380

### S0763 · 第 1525–1525 行 · P0380

41

### S0764 · 第 1527–1527 行 · P0381

## P0381

### S0765 · 第 1529–1529 行 · P0381

6.

### S0766 · 第 1531–1531 行 · P0382

## P0382

### S0767 · 第 1533–1533 行 · P0382

L. C. C. Scholarship Certificates

### S0768 · 第 1535–1535 行 · P0383

## P0383

### S0769 · 第 1537–1537 行 · P0383

41

### S0770 · 第 1539–1539 行 · P0384

## P0384

### S0771 · 第 1541–1541 行 · P0384

7.

### S0772 · 第 1543–1543 行 · P0385

## P0385

### S0773 · 第 1545–1545 行 · P0385

Wayzgoose Programmes

### S0774 · 第 1547–1547 行 · P0386

## P0386

### S0775 · 第 1549–1549 行 · P0386

41

### S0776 · 第 1551–1551 行 · P0387

## P0387

### S0777 · 第 1553–1553 行 · P0387

8.

### S0778 · 第 1555–1555 行 · P0388

## P0388

### S0779 · 第 1557–1557 行 · P0388

Specimen in Strange’s Alphabets

### S0780 · 第 1559–1559 行 · P0389

## P0389

### S0781 · 第 1561–1561 行 · P0389

41

### S0782 · 第 1563–1563 行 · P0390

## P0390

### S0783 · 第 1565–1565 行 · P0390

9.

### S0784 · 第 1567–1567 行 · P0391

## P0391

### S0785 · 第 1569–1569 行 · P0391

Card for Associates of the Deaconess Institution for the Diocese of Rochester

### S0786 · 第 1571–1571 行 · P0392

## P0392

### S0787 · 第 1573–1573 行 · P0392

41

### S0788 · 第 1575–1575 行 · P0393

## P0393

### S0789 · 第 1577–1577 行 · P0393

Other works announced in the lists as in preparation, but afterwards abandoned, were The Tragedies, Histories, and Comedies of William Shakespeare; Caxton’s Vitas Patrum; The Poems of Theodore Watts-Dunton; and A Catalogue of the Collection of Woodcut Books, Early Printed Books, and Manuscripts at Kelmscott House. The text of the Shakespeare was to have been prepared by Dr. Furnivall. The original intention, as first set out in the list of May 20, 1893, was to print it in three vols. folio. A trial page from Lady Macbeth, printed at this time, is in existence. The same information is repeated until the list of July 2, 1895, in which the book is announced as to be a ‘small 4to (special size),’ i. e., the size afterwards adopted for The Earthly Paradise. It was not, however, begun, nor was the volume of Mr. Watts-Dunton’s poems. Of the Vitas Patrum, which was to have been uniform with The Golden Legend, a prospectus and specimen page were issued in March, 1894, but the number of subscribers did not justify its going beyond this stage. Two trial pages of the Catalogue were set up; some of the material prepared for it has now appeared in Some German Woodcuts of the Fifteenth Century. In addition to these books, The Hill of Venus, as stated on p. 38 , was in preparation. Among works that Mr. Morris had some thought of printing may also be mentioned The Bible, Gesta Romanorum, Malory’s Morte Darthur, The High History of the San Graal (translated by Dr. Sebastian Evans), Piers Ploughman, Huon of Bordeaux, Caxton’s Jason, a Latin Psalter, The Prymer or Lay Folk’s Prayer-Book, Some Mediæval English Songs and Music, The Pilgrim’s Progress, and a Book of Romantic Ballads. He was engaged on the selection of the Ballads, which he spoke of as the finest poems in our language, during his last illness.

### S0790 · 第 1579–1579 行 · P0394

## P0394

### S0791 · 第 1581–1581 行 · P0394

THE IDEAL BOOK: AN ADDRESS BY WILLIAM MORRIS, DELIVERED BEFORE THE BIBLIOGRAPHICAL SOCIETY OF LONDON, MDCCCXCIII.

### S0792 · 第 1583–1583 行 · P0395

## P0395

### S0793 · 第 1585–1585 行 · P0395

By the Ideal Book, I suppose we are to understand a book not limited by commercial exigencies of price: we can do what we like with it, according to what its nature, as a book, demands of art. But we may conclude, I think, that its matter will limit us somewhat; a work on differential calculus, a medical work, a dictionary, a collection of a statesman’s speeches, or a treatise on manures, such books, though they might be handsomely and well printed, would scarcely receive ornament with the same exuberance as a volume of lyrical poems, or a standard classic, or such like. A work on Art, I think, bears less of ornament than any other kind of book (“non bis in idem” is a good motto); again, a book that must have illustrations, more or less utilitarian, should, I think, have no actual ornament at all, because the ornament and the illustration must almost certainly fight.

### S0794 · 第 1587–1587 行 · P0396

## P0396

### S0795 · 第 1589–1589 行 · P0396

Still whatever the subject matter of the book may be, and however bare it may be of decoration, it can still be a work of art, if the type be good and attention be paid to its general arrangement. All here present, I should suppose, will agree in thinking an opening of Schœffer’s 1462 Bible beautiful, even when it has neither been illuminated nor rubricated; the same may be said of Schussler, or Jenson, or, in short, of any of the good old printers; their books, without any further ornament than they derived from the design and arrangement of the letters, were definite works of art. In fact a book, printed or written, has a tendency to be a beautiful object, and that we of this age should generally produce ugly books, shows, I fear, something like malice prepense—a determination to put our eyes in our pockets wherever we can.

### S0796 · 第 1591–1591 行 · P0397

## P0397

### S0797 · 第 1593–1593 行 · P0397

Well, I lay it down, first, that a book quite unornamented can look actually and positively beautiful, and not merely un-ugly, if it be, so to say, architecturally good, which, by the by, need not add much to its price, since it costs no more to pick up pretty stamps than ugly ones, and the taste and forethought that goes to the proper setting, position, and so on, will soon grow into a habit, if cultivated, and will not take up much of the master printer’s time when taken with his other necessary business.

### S0798 · 第 1595–1595 行 · P0398

## P0398

### S0799 · 第 1597–1597 行 · P0398

Now, then, let us see what this architectural arrangement claims of us. First, the pages must be clear and easy to read; which they can hardly be unless, Secondly, the type is well designed; and Thirdly, whether the margins be small or big, they must be in due proportion to the page of the letter.

### S0800 · 第 1599–1599 行 · P0399

## P0399

### S0801 · 第 1601–1601 行 · P0399

For clearness of reading the things necessary to be heeded are, first, that the letters should be properly put on their bodies, and, I think, especially that there should be small whites between them; it is curious, but to me certain, that the irregularity of some early type, notably the roman letter of the early printers of Rome, which is, of all roman type, the rudest, does not tend toward illegibility: what does so is the lateral compression of the letter, which necessarily involves the over thinning out of its shape. Of course I do not mean to say that the above-mentioned irregularity is other than a fault to be corrected. One thing should never be done in ideal printing, the spacing out of letters—that is, putting an extra white between them; except in such hurried and unimportant work as newspaper printing, it is inexcusable.

### S0802 · 第 1603–1603 行 · P0400

## P0400

### S0803 · 第 1605–1605 行 · P0400

This leads to the second matter on this head, the lateral spacing of words (the whites between them); to make a beautiful page great attention should be paid to this, which, I fear, is not often done. No more white should be used between the words than just clearly cuts them off from one another; if the whites are bigger than this it both tends to illegibility and makes the page ugly. I remember once buying a handsome fifteenth-century Venetian book, and I could not tell at first why some of its pages were so worrying to read, and so commonplace and vulgar to look at, for there was no fault to find with the type. But presently it was accounted for by the spacing: for the said pages were spaced like a modern book, i. e., the black and white nearly equal. Next, if you want a legible book, the white should be clear and the black black. When that excellent journal, the Westminster Gazette, first came out, there was a discussion on the advantages of its green paper, in which a good deal of nonsense was talked. My friend, Mr. Jacobi, being a practical printer, set these wise men right, if they noticed his letter, as I fear they did not, by pointing out that what they had done was to lower the tone (not the moral tone) of the paper, and that, therefore, in order to make it as legible as ordinary black and white, they should make their black blacker—which of course they do not do. You may depend upon it that a gray page is very trying to the eyes.

### S0804 · 第 1607–1607 行 · P0401

## P0401

### S0805 · 第 1609–1609 行 · P0401

As above said, legibility depends also much on the design of the letter: and again I take up the cudgels against compressed type, and that especially in roman letter: the full-sized lower-case letters “a,” “b,” “d,” and “c,” should be designed on something like a square to get good results: otherwise one may fairly say that there is no room for the design; furthermore, each letter should have its due characteristic drawing, the thickening out for a “b,” “e,” “g,” should not be of the same kind as that for a “d”; a “u” should not merely be an “n” turned upside down; the dot of the “i” should not be a circle drawn with compasses; but a delicately drawn diamond, and so on. To be short, the letters should be designed by an artist, and not an engineer. As to the forms of letters in England (I mean Great Britain), there has been much progress within the last forty years. The sweltering hideousness of the Bodoni letter, the most illegible type that was ever cut, with its preposterous thicks and thins, has been mostly relegated to works that do not profess anything but the baldest utilitarianism (though why even utilitarianism should use illegible types, I fail to see), and Caslon’s letter and the somewhat wiry, but in its way, elegant old-faced type cut in our own days, has largely taken its place. It is rather unlucky, however, that a somewhat low standard of excellence has been accepted for the design of modern roman type at its best, the comparatively poor and wiry letter of Plantin and the Elzevirs having served for the model, rather than the generous and logical designs of the fifteenth-century Venetian printers, at the head of whom stands Nicholas Jenson; when it is so obvious that this is the best and clearest roman type yet struck, it seems a pity that we should make our starting-point for a possible new departure at any period worse than the best. If any of you doubt the superiority of this type over that of the seventeenth century, the study of a specimen enlarged about five times will convince him, I should think. I must admit, however, that a commercial consideration comes in here, to wit, that the Jenson letters take up more room than the imitations of the seventeenth century; and that touches on another commercial difficulty, to wit, that you cannot have a book either handsome or clear to read which is printed in small characters. For my part, except where books smaller than an ordinary octavo are wanted, I would fight against anything smaller than pica; but at any rate small pica seems to me the smallest type that should be used in the body of any book. I might suggest to printers that if they want to get more in they can reduce the size of the leads, or leave them out altogether. Of course this is more desirable in some types than in others; Caslon’s letter, e. g., which has long ascenders and descenders, never needs leading, except for special purposes.

### S0806 · 第 1611–1611 行 · P0402

## P0402

### S0807 · 第 1613–1613 行 · P0402

I have hitherto had a fine and generous roman type in my mind, but after all a certain amount of variety is desirable, and when you have gotten your roman letter as good as the best that has been, I do not think you will find much scope for development of it; I would therefore put in a word for some form of gothic letter for use in our improved printed book. This may startle some of you, but you must remember that except for a very remarkable type used very seldom by Berthelette (I have only seen two books in this type. Bartholomew, the Englishman, and the Gower, of 1532), English black-letter, since the days of Wynkin de Worde, has been always the letter which was introduced from Holland about that time (I except again, of course, the modern imitations of Caxton). Now this, though a handsome and stately letter, is not very easy reading; it is too much compressed, too spiky, and so to say, too prepensely gothic. But there are many types which are of a transitional character and of all degrees of transition, from those which do little more than take in just a little of the crisp floweriness of the gothic, like some of the Mentelin or quasi-Mentelin ones (which, indeed, are models of beautiful simplicity), or say like the letter of the Ulm Ptolemy, of which it is difficult to say whether it is gothic or roman, to the splendid Mainz type, of which, I suppose, the finest specimen is the Schœffer Bible of 1462, which is almost wholly gothic. This gives us a wide field for variety, I think, so I make the suggestion to you, and leave this part of the subject with two remarks: first, that a good deal of the difficulty of reading gothic books is caused by the numerous contractions in them, which were a survival of the practice of the scribes; and in a lesser degree by the over-abundance of tied letters, both of which drawbacks, I take it for granted, would be absent in modern types founded on these semi-gothic letters. And, secondly, that in my opinion the capitals are the strong side of roman and the lower-case of gothic letter, which is but natural, since the roman was originally an alphabet of capitals, and the lower case a gradual deduction from them.

### S0808 · 第 1615–1615 行 · P0403

## P0403

### S0809 · 第 1617–1617 行 · P0403

We now come to the position of the page of print on the paper, which is a most important point, and one that till quite lately has been wholly misunderstood by modern, and seldom done wrong by ancient printers, or indeed by producers of books of any kind. On this head I must begin by reminding you that we only occasionally see one page of a book at a time; the two pages making an opening are really the unit of the book, and this was thoroughly understood by the old book producers. I think you will seldom find a book produced before the eighteenth century, and which has not been cut down by that enemy of books (and of the human race), the binder, in which this rule is not adhered to: that the binder edge (that which is bound in) must be the smallest member of the margins, the head margin must be larger than this, the fore larger still, and the tail largest of all. I assert that, to the eye of any man who knows what proportion is, this looks satisfactory, and that no other does so look. But the modern printer, as a rule, dumps down the page in what he calls the middle of the paper, which is often not even really the middle, as he measures his page from the head line, if he has one, though it is not really a part of the page, but a spray of type only faintly staining the head of the paper. Now I go so far as to say that any book in which the page is properly put on the paper is tolerable to look at, however poor the type may be (always so long as there is no “ornament” which may spoil the whole thing), whereas any book in which the page is wrongly set on the paper is intolerable to look at, however good the type and ornaments may be. I have got on my shelves now a Jenson’s Latin Pliny, which, in spite of its beautiful type and handsome painted ornaments, I dare scarcely look at, because the binder (adjectives fail me here) has chopped off two-thirds of the tail margin: such stupidities are like a man with his coat buttoned up behind, or a lady with her bonnet on hind-side foremost.

### S0810 · 第 1619–1619 行 · P0404

## P0404

### S0811 · 第 1621–1621 行 · P0404

Before I finish I should like to say a word concerning large-paper copies. I am clean against them, though I have sinned a good deal in that way myself, but that was in the days of ignorance, and I petition for pardon on that ground only. If you want to publish a handsome edition of a book, as well as a cheap one, do so, but let them be two books, and if you (or the public) cannot afford this, spend your ingenuity and your money in making the cheap book as sightly as you can. Your making a large-paper copy out of the small one lands you in a dilemma even if you re-impose the pages for the large paper, which is not often done, I think. If the margins are right for the smaller book they must be wrong for the larger, and you have to offer the public the worse book at the bigger price; if they are right for the large paper they are wrong for the small, and thus spoil it, as we have seen above that they must do; and that seems scarcely fair to the general public (from the point of view of artistic morality) who might have had a book that was sightly, though not high-priced.

### S0812 · 第 1623–1623 行 · P0405

## P0405

### S0813 · 第 1625–1625 行 · P0405

As to the paper of our ideal book, we are at a great disadvantage compared with past times. Up to the end of the fifteenth, or indeed, the first quarter of the sixteenth centuries, no bad paper was made, and the greater part was very good indeed. At present there is very little good paper made and most of it is very bad. Our ideal book must, I think, be printed on hand-made paper as good as it can be made; penury here will make a poor book of it. Yet if machine-made paper must be used, it should not profess fineness or luxury, but should show itself for what it is: for my part I decidedly prefer the cheaper papers that are used for the journals, so far as appearance is concerned, to the thick, smooth, sham-fine papers on which respectable books are printed, and the worst of these are those which imitate the structure of hand-made papers.

### S0814 · 第 1627–1627 行 · P0406

## P0406

### S0815 · 第 1629–1629 行 · P0406

But, granted your hand-made paper, there is something to be said about the substance. A small book should not be printed on thick paper, however good it may be. You want a book to turn over easily, and to lie quiet while you are reading it, which is impossible, unless you keep heavy paper for big books.

### S0816 · 第 1631–1631 行 · P0407

## P0407

### S0817 · 第 1633–1633 行 · P0407

And, by the way, I wish to make a protest against the superstition that only small books are comfortable to read; some small books are tolerably comfortable, but the best of them are not so comfortable as a fairly big folio, the size, say, of an uncut Polyphilus or somewhat bigger. The fact is, a small book seldom does lie quiet, and you have to cramp your hand by holding it or else put it on the table with a paraphernalia of matters to keep it down, a tablespoon on one side, a knife on another, and so on, which things always tumble off at a critical moment, and fidget you out of the repose which is absolutely necessary to reading; whereas, a big folio lies quiet and majestic on the table, waiting kindly till you please to come to it, with its leaves flat and peaceful, giving you no trouble of body, so that your mind is free to enjoy the literature which its beauty enshrines.

### S0818 · 第 1635–1635 行 · P0408

## P0408

### S0819 · 第 1637–1637 行 · P0408

So far then, I have been speaking of books whose only ornament is the necessary and essential beauty which arises out of the fitness of a piece of craftsmanship for the use which it is made for. But if we get as far as that, no doubt from such craftsmanship definite ornament will arise, and will be used, sometimes with wise forbearance, sometimes with prodigality equally wise. Meantime, if we really feel impelled to ornament our books, no doubt we ought to try what we can do; but in this attempt we must remember one thing, that if we think the ornament is ornamentally a part of the book merely because it is printed with it, and bound up with it, we shall be much mistaken. The ornament must form as much a part of the book as the type itself, or it will miss its mark, and in order to succeed, and to be ornament, it must submit to certain limitations, and become architectural; a mere black and white picture, however interesting it may be as a picture, may be far from an ornament in a book; while on the other hand a book ornamented with pictures that are suitable for that, and that alone, may become a work of art second to none, save a fine building duly decorated, or a fine piece of literature.

### S0820 · 第 1639–1639 行 · P0409

## P0409

### S0821 · 第 1641–1641 行 · P0409

These two latter things are, indeed, the one absolutely necessary gift that we should claim of art. The picture-book is not, perhaps, absolutely necessary to man’s life, but it gives us such endless pleasure, and is so intimately connected with the other absolutely necessary art of imaginative literature that it must remain one of the very worthiest things toward the production of which reasonable men should strive.

### S0822 · 第 1643–1643 行 · P0410

## P0410

### S0823 · 第 1645–1645 行 · P0410

AN ESSAY ON PRINTING, BY WILLIAM MORRIS AND EMERY WALKER, FROM ARTS AND CRAFTS ESSAYS BY MEMBERS OF THE ARTS AND CRAFTS EXHIBITION SOCIETY.

### S0824 · 第 1647–1647 行 · P0411

## P0411

### S0825 · 第 1649–1649 行 · P0411

Printing, in the only sense with which we are at present concerned, differs from most if not from all the arts and crafts represented in the exhibition in being comparatively modern. For although the Chinese took impressions from wood blocks engraved in relief for centuries before the wood-cutters of the Netherlands, by a similar process, produced the block books, which were the immediate predecessors of the true printed book, the invention of movable metal letters in the middle of the fifteenth century may justly be considered as the invention of the art of printing. And it is worth mention in passing that, as an example of fine typography, the earliest book printed with movable types, the Gutenberg, or “forty-two line Bible” of about 1455, has never been surpassed.

### S0826 · 第 1651–1651 行 · P0412

## P0412

### S0827 · 第 1653–1653 行 · P0412

Printing, then, for our purpose, may be considered as the art of making books by means of movable types. Now, as all books not primarily intended as picture-books consist principally of types composed to form letterpress, it is of the first importance that the letter used should be fine in form; especially as no more time is occupied, or cost incurred, in casting, setting, or printing beautiful letters than in the same operations with ugly ones. And it was a matter of course that in the Middle Ages, when the craftsmen took care that beautiful form should always be a part of their productions whatever they were, the forms of printed letters should be beautiful, and that their arrangement on the page should be reasonable and a help to the shapeliness of the letters themselves. The Middle Ages brought caligraphy to perfection, and it was natural therefore that the forms of printed letters should follow more or less closely those of the written character, and they followed them very closely. The first books were printed in black letter, i. e., the letter which was a Gothic development of the ancient Roman character, and which developed more completely and satisfactorily on the side of the “lower-case” than the capital letters; the “lower-case” being in fact invented in the early Middle Ages. The earliest book printed with movable type, the aforesaid Gutenberg Bible, is printed in letters which are an exact imitation of the more formal ecclesiastical writing which obtained at that time; this has since been called “missal type,” and was in fact the kind of letter used in the many splendid missals, psalters, etc., produced by printing in the fifteenth century. But the first Bible actually dated (which also was printed at Mainz by Peter Schœffer in the year 1462) imitates a much freer hand, simpler, rounder, and less spiky, and therefore far pleasanter and easier to read. On the whole the type of this book may be considered the ne-plus-ultra of Gothic type, especially as regards the lower-case letters; and type very similar was used during the next fifteen or twenty years not only by Schœffer, but by printers in Strasburg, Basle, Paris, Lubeck, and other cities. But though on the whole, except in Italy, Gothic letter was most often used, a very few years saw the birth of Roman character not only in Italy, but in Germany and France. In 1465 Sweynheim and Pannartz began printing in the monastery of Subiaco near Rome, and used an exceedingly beautiful type, which is indeed to look at a transition between Gothic and Roman, but which must certainly have come from the study of the twelfth or even the eleventh century MSS. They printed very few books in this type, three only; but in their very first books in Rome, beginning with the year 1468, they discarded this for a more completely Roman and far less beautiful letter. But about the same year Mentelin at Strasburg began to print in a type which is distinctly Roman; and the next year Gunther Zeiner at Augsburg followed suit; while in 1470 at Paris Udalric Gering and his associates turned out the first books printed in France, also in Roman character. The Roman type of all these printers is similar in character, and is very simple and legible, and unaffectedly designed for use; but it is by no means without beauty. It must be said that it is in no way like the transition type of Subiaco, and though more Roman than that, yet scarcely more like the complete Roman type of the earliest printers of Rome.

### S0828 · 第 1655–1655 行 · P0413

## P0413

### S0829 · 第 1657–1657 行 · P0413

A further development of the Roman letter took place at Venice. John of Spires and his brother Vindelin, followed by Nicholas Jenson, began to print in that city, 1469, 1470; their type is on the lines of the German and French rather than of the Roman printers. Of Jenson it must be said that he carried the development of Roman type as far as it can go: his letter is admirably clear and regular, but at least as beautiful as any other Roman type. After his death in the “fourteen eighties,” or at least by 1490, printing in Venice had declined very much; and though the famous family of Aldus restored its technical excellence, rejecting battered letters, and paying great attention to the “press work” or actual process of printing, yet their type is artistically on a much lower level than Jenson’s, and in fact they must be considered to have ended the age of fine printing in Italy. Jenson, however, had many contemporaries who used beautiful type, some of which—as, e. g., that of Jacobus Rubeus or Jacques le Rouge—is scarcely distinguishable from his. It was these great Venetian printers, together with their brethren of Rome, Milan, Parma, and one or two other cities, who produced the splendid editions of the Classics, which are one of the great glories of the printer’s art, and are worthy representatives of the eager enthusiasm for the revived learning of that epoch. By far the greater part of these Italian printers, it should be mentioned, were Germans or Frenchmen, working under the influence of Italian opinion and aims. It must be understood that through the whole of the fifteenth and the first quarter of the sixteenth centuries the Roman letter was used side by side with the Gothic. Even in Italy most of the theological and law books were printed in Gothic letter, which was generally more formally Gothic than the printing of the German workmen, many of whose types, indeed, like that of the Subiaco works, are of a transitional character. This was notably the case with the early works printed at Ulm, and in a somewhat lesser degree at Augsburg. In fact Gunther Zeiner’s first type (afterwards used by Schussler) is remarkably like the type of the before-mentioned Subiaco books.

### S0830 · 第 1659–1659 行 · P0414

## P0414

### S0831 · 第 1661–1661 行 · P0414

In the Low Countries and Cologne, which were very fertile of printed books, Gothic was the favourite. The characteristic Dutch type, as represented by the excellent printer Gerard Leew, is very pronounced and uncompromising Gothic. This type was introduced into England by Wynkyn de Worde, Caxton’s successor, and was used there with very little variation all through the sixteenth and seventeenth centuries, and indeed into the eighteenth. Most of Caxton’s own types are of an earlier character, though they also much resemble Flemish or Cologne letter. After the end of the fifteenth century the degradation of printing, especially in Germany and Italy, went on apace; and by the end of the sixteenth century there was no really beautiful printing done: the best, mostly French or Low-Country, was neat and clear, but without any distinction; the worst, which perhaps was the English, was a terrible falling-off from the work of the earlier presses; and things got worse and worse through the whole of the seventeenth century, so that in the eighteenth printing was very miserably performed. In England about this time, an attempt was made (notably by Caslon, who started business in London as a type-founder in 1720) to improve the letter in form. Caslon’s type is clear and neat, and fairly well designed; he seems to have taken the letter of the Elzevirs of the seventeenth century for his model: type cast from his matrices is still in everyday use.

### S0832 · 第 1663–1663 行 · P0415

## P0415

### S0833 · 第 1665–1665 行 · P0415

In spite, however, of his praiseworthy efforts, printing had still one last degradation to undergo. The seventeenth century founts were bad rather negatively than positively. But for the beauty of the earlier work they might have seemed tolerable. It was reserved for the founders of the later eighteenth century to produce letters which are positively ugly, and which, it may be added, are dazzling and unpleasant to the eye owing to the clumsy thickening and vulgar thinning of the lines: for the seventeenth-century letters are at least pure and simple in line. The Italian, Bodoni, and the Frenchman, Didot, were the leaders in this luckless change, though our own Baskerville, who was at work some years before them, went much on the same lines; but his letters, though uninteresting and poor, are not nearly so gross and vulgar as those of either the Italian or the Frenchman.

### S0834 · 第 1667–1667 行 · P0416

## P0416

### S0835 · 第 1669–1669 行 · P0416

With this change the art of printing touched bottom, so far as fine printing is concerned, though paper did not get to its worst till about 1840. The Chiswick press in 1844 revived Caslon’s founts, printing for Messrs. Longman the Diary of Lady Willoughby. This experiment was so far successful that about 1850 Messrs. Miller and Richard of Edinburgh were induced to cut punches for a series of “old style” letters. These and similar founts, cast by the above firm and others, have now come into general use and are obviously a great improvement on the ordinary “modern style” in use in England, which is in fact the Bodoni type a little reduced in ugliness. The design of the letters of this modern “old style” leaves a good deal to be desired, and the whole effect is a little too gray, owing to the thinness of the letters. It must be remembered, however, that most modern printing is done by machinery on soft paper, and not by the hand press, and these somewhat wiry letters are suitable for the machine process, which would not do justice to letters of more generous design.

### S0836 · 第 1671–1671 行 · P0417

## P0417

### S0837 · 第 1673–1673 行 · P0417

It is discouraging to note that the improvement of the last fifty years is almost wholly confined to Great Britain. Here and there a book is printed in France or Germany with some pretension to good taste, but the general revival of the old forms has made no way in those countries. Italy is contentedly stagnant. America has produced a good many showy books, the typography, paper, and illustrations of which are, however, all wrong, oddity rather than rational beauty and meaning being apparently the thing sought for both in the letters and the illustrations.

### S0838 · 第 1675–1675 行 · P0418

## P0418

### S0839 · 第 1677–1677 行 · P0418

To say a few words on the principles of design in typography: it is obvious that legibility is the first thing to be aimed at in the forms of the letters; this is best furthered by the avoidance of irrational swellings and spiky projections, and by the using of careful purity of line. Even the Caslon type when enlarged shows great shortcomings in this respect: the ends of many of the letters such as the t and e are hooked up in a vulgar and meaningless way, instead of ending in the sharp and clear stroke of Jenson’s letters; there is a grossness in the upper finishings of letters like the c, the a, and so on, an ugly pear-shaped swelling defacing the form of the letter: in short, it happens to this craft, as to others, that the utilitarian practice, though it professes to avoid ornament, still clings to a foolish, because misunderstood conventionality, deduced from what was once ornament, and is by no means useful; which title can only be claimed by artistic practice, whether the art in it be conscious or unconscious.

### S0840 · 第 1679–1679 行 · P0419

## P0419

### S0841 · 第 1681–1681 行 · P0419

In no characters is the contrast between the ugly and vulgar illegibility of the modern type and the elegance and legibility of the ancient more striking than in the Arabic numerals. In the old print each figure has its definite individuality, and one cannot be mistaken for the other; in reading the modern figures the eyes must be strained before the reader can have any reasonable assurance that he has a 5, an 8, or a 3 before him, unless the press work is of the best; this is awkward if you have to read Bradshaw’s Guide in a hurry.

### S0842 · 第 1683–1683 行 · P0420

## P0420

### S0843 · 第 1685–1685 行 · P0420

One of the differences between the fine type and the utilitarian must probably be put down to a misapprehension of a commercial necessity: this is the narrowing of the modern letters. Most of Jenson’s letters are designed within a square, the modern letters are narrowed by a third or thereabout; but while this gain of space very much hampers the possibility of beauty of design, it is not a real gain, for the modern printer throws the gain away by putting inordinately wide spaces between his lines, which, probably, the lateral compression of his letters renders necessary. Commercialism again compels the use of type too small in size to be comfortable reading: the size known as “Long primer” ought to be the smallest size used in a book meant to be read. Here, again, if the practice of “leading” were retrenched larger type could be used without enhancing the price of a book.

### S0844 · 第 1687–1687 行 · P0421

## P0421

### S0845 · 第 1689–1689 行 · P0421

One very important matter in “setting up” for fine printing is the “spacing,” that is, the lateral distance of words from one another. In good printing the spaces between the words should be as near as possible equal (it is impossible that they should be quite equal except in lines of poetry); modern printers understand this, but it is only practised in the very best establishments. But another point which they should attend to they almost always disregard; this is the tendency to the formation of ugly meandering white lines or “rivers” in the page, a blemish which can be nearly, though not wholly, avoided by care and forethought, the desirable thing being “the breaking of the line” as in bonding masonry or brickwork, thus: The general solidity of a page is much to be sought for: modern printers generally overdo the “whites” in the spacing, a defect probably forced on them by the characterless quality of the letters. For where these are boldly and carefully designed, and each letter is thoroughly individual in form, the words may be set much closer together, without loss of clearness. No definite rules, however, except the avoidance of “rivers” and excess of white, can be given for the spacing, which requires the constant exercise of judgment and taste on the part of the printer.

### S0846 · 第 1691–1691 行 · P0422

## P0422

### S0847 · 第 1693–1693 行 · P0422

The position of the page on the paper should be considered if the book is to have a satisfactory look. Here once more the almost invariable modern practice is in opposition to a natural sense of proportion. From the time when books first took their present shape till the end of the sixteenth century, or indeed later, the page so lay on the paper that there was more space allowed to the bottom and fore margin than to the top and back of the paper, thus:

### S0848 · 第 1695–1695 行 · P0423

## P0423

### S0849 · 第 1697–1697 行 · P0423

the unit of the book being looked on as the two pages forming an opening. The modern printer, in the teeth of the evidence given by his own eyes, considers the single page as the unit, and prints the page in the middle of his paper—only nominally so, however, in many cases, since when he uses a headline he counts that in, the result as measured by the eye being that the lower margin is less than the top one, and that the whole opening has an upside-down look vertically, and that laterally the page looks as if it were being driven off the paper.

### S0850 · 第 1699–1699 行 · P0424

## P0424

### S0851 · 第 1701–1701 行 · P0424

The paper on which the printing is to be done is a necessary part of our subject: of this it may be said that though there is some good paper made now, it is never used except for very expensive books, although it would not materially increase the cost in all but the very cheapest. The paper that is used for ordinary books is exceedingly bad even in this country, but is beaten in the race for vileness by that made in America, which is the worst conceivable. There seems to be no reason why ordinary paper should not be better made, even allowing the necessity for a very low price; but any improvement must be based on showing openly that the cheap article is cheap, e. g., the cheap paper should not sacrifice toughness and durability to a smooth and white surface, which should be indications of a delicacy of material and manufacture which would of necessity increase its cost. One fruitful source of badness in paper is the habit that publishers have of eking out a thin volume by printing it on thick paper almost of the substance of cardboard, a device which deceives nobody, and makes a book very unpleasant to read. On the whole, a small book should be printed on paper which is as thin as may be without being transparent. The paper used for printing the small highly ornamented French service-books about the beginning of the sixteenth century is a model in this respect, being thin, tough, and opaque. However, the fact must not be blinked that machine-made paper cannot in the nature of things be made of so good a texture as that made by hand.

### S0852 · 第 1703–1703 行 · P0425

## P0425

### S0853 · 第 1705–1705 行 · P0425

The ornamentation of printed books is too wide a subject to be dealt with fully here; but one thing must be said on it. The essential point to be remembered is that the ornament, whatever it is, whether picture or pattern-work, should form part of the page, should be a part of the whole scheme of the book. Simple as this proposition is, it is necessary to be stated, because the modern practice is to disregard the relation between the printing and the ornament altogether, so that if the two are helpful to one another it is a mere matter of accident. The due relation of letter to pictures and other ornament was thoroughly understood by the old printers; so that even when the woodcuts are very rude indeed, the proportions of the page still give pleasure by the sense of richness that the cuts and letter together convey. When, as is most often the case, there is actual beauty in the cuts, the books so ornamented are amongst the most delightful works of art that have ever been produced. Therefore, granted well-designed type, due spacing of the lines and words, and proper position of the page on the paper, all books might be at least comely and well-looking: and if to these good qualities were added really beautiful ornament and pictures, printed books might once again illustrate to the full the position of our Society that a work of utility might be also a work of art, if we cared to make it so.

### S0854 · 第 1707–1707 行 · P0426

## P0426

### S0855 · 第 1709–1709 行 · P0426

NOTE TO THE PRESENT EDITION : The following pages showing the Troy and Chaucer types are printed from process blocks to insure fidelity to the originals. The frontispiece and first page of text are also reproduced in the same manner; page one, within the border, showing the Golden type, the only other type used by William Morris.

### S0856 · 第 1711–1711 行 · P0427

## P0427

### S0857 · 第 1713–1713 行 · P0427

The following passages are given to show the Troy & Chaucer types, and four initials that were designed for the Froissart, but never used. The land is a little land, Sirs, too much shut up within the narrow seas, as it seems, to have much space for swelling into hugeness: there are no great wastes overwhelming in their dreariness, no great solitudes of forests, no terrible untrodden mountain-walls: all is measured, mingled, varied, gliding easily one thing into another: little rivers, little plains, swelling, speedily-changing uplands, all beset with handsome orderly trees; little hills, little mountains, netted over with the walls of sheep-walks: all is little; yet not foolish and blank, but serious rather, and abundant of meaning for

### S0858 · 第 1715–1715 行 · P0428

## P0428

### S0859 · 第 1717–1717 行 · P0428

such as choose to seek it: it is neither prison, nor palace, but a decent home. All which I neither praise nor blame, but say that so it is: some people praise this homeliness overmuch, as if the land were the very axle-tree of the world; so do not I, nor any unblinded by pride in themselves and all that belongs to them: others there are who scorn it and the tameness of it: not I any the more: though it would indeed be hard if there were nothing else in the world, no wonders, no terrors, no unspeakable beauties. Yet when we think what a small part of the world’s history, past, present, & to come, is this land we live in, and how much smaller still in the history of the arts, & yet how our forefathers clung to it, and with what care and

### S0860 · 第 1719–1719 行 · P0429

## P0429

### S0861 · 第 1721–1721 行 · P0429

pains they adorned it, this unromantic, uneventful-looking land of England, surely by this too our hearts may be touched and our hope quickened. For as was the land, such was the art of it while folk yet troubled themselves about such things; it strove little to impress people either by pomp or ingenuity: not unseldom it fell into commonplace, rarely it rose into majesty; yet was it never oppressive, never a slave’s nightmare or an insolent boast: & at its best it had an inventiveness, an individuality, that grander styles have never overpassed: its best too, and that was in its very heart, was given as freely to the yeoman’s house, and the humble village church, as to the lord’s palace or the mighty cathedral: never coarse, though often rude enough, sweet, natural & unaffected, an art of peasants rather than of merchant princes or courtiers, it must be a hard heart, I think, that does not love it: whether a man has been born among it like ourselves, or has come wonderingly

### S0862 · 第 1723–1723 行 · P0430

## P0430

### S0863 · 第 1725–1725 行 · P0430

on its simplicity from all the grandeur over-seas. And Science, we have loved her well, and followed her diligently, what will she do? I fear she is so much in the pay of the counting-house, the counting-house and the drill-sergeant, that she is too busy, and will for the present do nothing. Yet there are matters which I should have thought easy for her, say for example teaching Manchester how to consume its own smoke, or Leeds how to get rid of its superfluous black dye without turning it into the river, which would be as much worth her attention as the production of the heaviest of heavy black silks, or the biggest of useless guns. Anyhow, however it be done, unless people care about carrying on their business without making the world hideous, how can they care about art? I know it will cost much both of time and money to better these things even a little; but I do

### S0864 · 第 1727–1727 行 · P0431

## P0431

### S0865 · 第 1729–1729 行 · P0431

not see how these can be better spent than in making life cheerful & honourable for others and for ourselves; and the gain of good life to the country at large that would result from men seriously setting about the bettering of the decency of our big towns would be priceless, even if nothing specially good befell the arts in consequence: I do not know that it would; but I should begin to think matters hopeful if men turned their attention to such things, and I repeat that, unless they do so, we can scarcely even begin with any hope our endeavours for the bettering of the Arts. (From the lecture called The Lesser Arts, in Hopes and Fears for Art, by William Morris, pages 22 and 33.)

### S0866 · 第 1731–1731 行 · P0432

## P0432

### S0867 · 第 1733–1733 行 · P0432

The “Note by William Morris on his Aims in Founding the Kelmscott Press,” the last book printed at the Kelmscott Press, contains a few errors in the “Bibliography.” These errors have been allowed to stand in reprinting the “Note” here, in order that the reprint shall be a literal one.

### S0868 · 第 1735–1735 行 · P0433

## P0433

### S0869 · 第 1737–1737 行 · P0433

Mr. S. C. Cockerell, the former Secretary of the Kelmscott Press, has kindly sent a list of these corrections, which appear below:

### S0870 · 第 1739–1739 行 · P0434

## P0434

### S0871 · 第 1741–1741 行 · P0434

Page 19, line 21—“Golden type” should be inserted after “ 8vo .”

### S0872 · 第 1743–1743 行 · P0435

## P0435

### S0873 · 第 1745–1745 行 · P0435

Page 30, line 16—“June 26, 1893 ,” should be “June 26, 1896.”

### S0874 · 第 1747–1747 行 · P0436

## P0436

### S0875 · 第 1749–1749 行 · P0436

Page 39, line 17—after “ guineas ” insert “ten on vellum at ten guineas.”

### S0876 · 第 1751–1751 行 · P0437

## P0437

### S0877 · 第 1753–1753 行 · P0437

Page 40, line 31—for “ eight leaflets ” read, “nine or ten leaflets.”

### S0878 · 第 1755–1755 行 · P0438

## P0438

### S0879 · 第 1757–1757 行 · P0438

Page 44, line 12—omit “ Lady .”

### S0880 · 第 1759–1759 行 · P0439

## P0439

### S0881 · 第 1761–1761 行 · P0439

Here ends The Art And Craft Of Printing; Collected Essays By William Morris. Of this book there have been printed two hundred and ten copies by Clarke Conwell at The Elston Press: Finished this thirtieth day of January MDCCCCII. Sold by Clarke Conwell at The Elston Press, Pelham Road, New Rochelle, New York.

### S0882 · 第 1763–1763 行 · P0440

## P0440

### S0883 · 第 1765–1765 行 · P0440

Additional Transcriber’s Notes

### S0884 · 第 1767–1767 行 · P0441

## P0441

### S0885 · 第 1769–1769 行 · P0441

For “A Note on Founding the Kelmscott Press”

### S0886 · 第 1771–1771 行 · P0442

## P0442

### S0887 · 第 1773–1773 行 · P0442

Page 4: “trangress” changed to “ transgress ”: “Modern printers systematically transgress against it”

### S0888 · 第 1775–1775 行 · P0443

## P0443

### S0889 · 第 1777–1777 行 · P0443

Page 5: “artitcle” changed to “ article ”: “the foregoing article was written”

### S0890 · 第 1779–1779 行 · P0444

## P0444

### S0891 · 第 1781–1781 行 · P0444

Page 5: “Pysche” changed to “ Psyche ”: “Cupid and Psyche”

### S0892 · 第 1783–1783 行 · P0445

## P0445

### S0893 · 第 1785–1785 行 · P0445

Page 7: “rubicated” changed to “ rubricated ”: “left blank to be rubricated by hand”

### S0894 · 第 1787–1787 行 · P0446

## P0446

### S0895 · 第 1789–1789 行 · P0446

Page 12: “handmade” changed to “ hand-made ”: “English hand-made paper”

### S0896 · 第 1791–1791 行 · P0447

## P0447

### S0897 · 第 1793–1793 行 · P0447

Page 12: “Calendar” changed to “ Calender ”: “Spenser’s Shepheardes Calender”

### S0898 · 第 1795–1795 行 · P0448

## P0448

### S0899 · 第 1797–1797 行 · P0448

Page 26: “H. W. Hooper” changed to “ W. H. Hooper ”

### S0900 · 第 1799–1799 行 · P0449

## P0449

### S0901 · 第 1801–1801 行 · P0449

Page 32: “water-mark” changed to “ watermark ”: “with the apple watermark”

### S0902 · 第 1803–1803 行 · P0450

## P0450

### S0903 · 第 1805–1805 行 · P0450

Page 40: The reference in item 52 to page 8 for "Love is Enough" was corrected to page 5.

### S0904 · 第 1807–1807 行 · P0451

## P0451

### S0905 · 第 1809–1809 行 · P0451

Page 40: The reference in item 53 to page 7 for "The Earthly Paradise" was corrected to page 5. The reference to the ornaments on page 9 was corrected to page 7. The reference to page 17 was corrected to page 12.

### S0906 · 第 1811–1811 行 · P0452

## P0452

### S0907 · 第 1813–1813 行 · P0452

Page 40: The reference in "Various Lists" to page 10 was corrected to page 6.

### S0908 · 第 1815–1815 行 · P0453

## P0453

### S0909 · 第 1817–1817 行 · P0453

Page 43: “Milliam” changed to “ William ” in item 53

### S0910 · 第 1819–1819 行 · P0454

## P0454

### S0911 · 第 1821–1821 行 · P0454

Page 44: The reference in "Various Lists" to page 57 was corrected to page 38.

### S0912 · 第 1823–1823 行 · P0455

## P0455

### S0913 · 第 1825–1825 行 · P0455

For “The Ideal Book”

### S0914 · 第 1827–1827 行 · P0456

## P0456

### S0915 · 第 1829–1829 行 · P0456

Page 1: “determation” changed to “ determination ”: “a determination to put our eyes”

### S0916 · 第 1831–1831 行 · P0457

## P0457

### S0917 · 第 1833–1833 行 · P0457

For “An Essay on Printing”

### S0918 · 第 1835–1835 行 · P0458

## P0458

### S0919 · 第 1837–1837 行 · P0458

Page 12: “Maintz” changed to “ Mainz ”: “printed at Mainz by”

### S0920 · 第 1839–1839 行 · P0459

## P0459

### S0921 · 第 1841–1841 行 · P0459

Page 15: “Calson” changed to “ Caslon ”: “Even the Caslon type when”

### S0922 · 第 1843–1843 行 · P0460

## P0460

### S0923 · 第 1845–1845 行 · P0460

Page 16: “witout” changed to “ without ”: “without enhancing the price”

### S0924 · 第 1847–1847 行 · P0461

## P0461

### S0925 · 第 1849–1849 行 · P0461

Page 23: Period added after “ over-seas ”: “all the grandeur over-seas.”

### S0926 · 第 1851–1851 行 · P0462

## P0462

### S0927 · 第 1853–1853 行 · P0462

General notes:

### S0928 · 第 1855–1855 行 · P0463

## P0463

### S0929 · 第 1857–1857 行 · P0463

Paragraph breaks have been assumed in some cases based on usage elsewhere in the text.

### S0930 · 第 1859–1859 行 · P0464

## P0464

### S0931 · 第 1861–1861 行 · P0464

Both “caligraphy” and “calligraphy” are used in different parts of this book, and both forms were retained. This is also true for “d’Arthur” and “Darthur”, “head-line” and “headline”, “Sweynheim” and “Sweynheym”, and “Zainer” and “Zeiner”.

### S0932 · 第 1863–1863 行 · P0465

## P0465

### S0933 · 第 1865–1865 行 · P0465

This book displays page numbers only for those pages which had visible numbers in the original book, and has retained the original page numbers.


## 1b 本文件的破损点（引文不得跨越）

（本文件未登记破损点。）

## 2 机械候选（只是线索，不是判定）

下面这些提法是正则从块里捞出来的，用来防止漏读。它们**没有类型判断力**：
「××博物馆」可能该建 building 也可能该建 institution，也可能只是 mention。

- S0001：The Art（线索:person）
- S0011：Additional Transcriber（线索:person）
- S0013：Online Distributed Proofreading（线索:person）
- S0025：Middle Ages（线索:person）、Little Chart（线索:person）
- S0027：Nicholas Jenson（线索:person）
- S0029：Great Primer（线索:person）、Gunther Zainer（线索:person）
- S0035：Sir Edward Burne（线索:person）
- S0037：Upper Mall（线索:person）、Kelmscott House（线索:person）
- S0041：Kelmscott Press（线索:person）
- S0043：William Morris（线索:person）、Kelmscott Press（线索:person）、Sir Edward Burne（线索:person）、The Earthly Paradise（线索:person）、The House（线索:person）、Chiswick Press（线索:person）、Earthly Paradise（线索:person）、Miss Elizabeth Burden（线索:person）、The Ring（线索:person）
- S0045：William Morris（线索:person）、The House（线索:person）、Chiswick Press（线索:person）、The Roots（线索:person）、New Gallery（线索:person）、Crafts Exhibition Society（线索:person）、Emery Walker（线索:person）、Fortnightly Review（线索:person）、Gunnlaug Saga（线索:person）、Three Northern Love（线索:person）
- S0047：William Morris（线索:person）、Kelmscott Press（线索:person）、The Golden Legend（线索:person）、Nicholas Jenson（线索:person）、Great Primer（线索:person）、The Roots（线索:person）、Jacobus Rubeus（线索:person）、Meanwhile William Morris（线索:person）
- S0049：William Morris（线索:person）、Upper Mall（线索:person）、The Glittering Plain（线索:person）、Saga Library（线索:person）、William Bowden（线索:person）
- S0051：Nicholas Jenson（线索:person）、Gunther Zainer（线索:person）、Anthony Koburger（线索:person）、Peter Schoeffer（线索:person）、The Golden（线索:person）、This Troy（线索:person）、United States（线索:person）
- S0053：Kelmscott Press（线索:person）、Great Primer（线索:person）、The Recuyell（线索:person）
- S0055：William Morris（线索:person）、Civitate Dei（线索:person）
- S0057：William Morris（线索:person）、Kelmscott Press（线索:person）、Love Lyrics（线索:person）
- S0059：William Morris（线索:person）、Sir Edward Burne（线索:person）、The Earthly Paradise（线索:person）、The Golden Legend（线索:person）、The Glittering Plain（线索:person）、The House（线索:person）、Shepheardes Calender（线索:person）、The Water（线索:person）、The Well（线索:person）、Wondrous Isles（线索:person）、Some German Woodcuts（线索:person）、The Recuyell（线索:person）、The Sundering Flood（线索:person）、Fairfax Murray（线索:person）、Fifteenth Century（线索:person）、The Defence（线索:person）、Walter Crane（线索:person）
- S0061：William Morris（线索:person）、Kelmscott Press（线索:person）、The Glittering Plain（线索:person）、British Museum（线索:person）
- S0063：William Morris（线索:person）、Kelmscott Press（线索:person）、The Earthly Paradise（线索:person）、The Golden Legend（线索:person）、The Floure（线索:person）、The Order（线索:person）、The Story（线索:person）、Glittering Plain（线索:person）、The Shepheardes Calender（线索:person）
- S0065：The Golden Legend（线索:person）、The Glittering Plain（线索:person）、Love Lyrics（线索:person）、Biblia Innocentium（线索:person）、The Book（线索:person）、The Nature（线索:person）
- S0067：William Morris（线索:person）
- S0069：William Morris（线索:person）
- S0071：Kelmscott Press（线索:person）、The Golden Legend（线索:person）、Upper Mall（线索:person）
- S0073：Upper Mall（线索:person）
- S0079：Dated April（线索:person）
- S0081：English Illustrated Magazine（线索:person）
- S0083：Dated Sept（线索:person）
- S0085：Kelmscott Press（线索:person）、The Earthly Paradise（线索:person）、The Golden Legend（线索:person）、The Story（线索:person）、After The Glittering（线索:person）、Flores Atramenti（线索:person）
- S0087：Dated Jan（线索:person）
- S0091：William Morris（线索:person）、George Allen（线索:person）
- S0095：Dated April（线索:person）
- S0097：Summer Dawn（线索:person）
- S0099：Dated May（线索:person）
- S0101：Kelmscott Press（线索:person）、Ancoats Brotherhood（线索:person）、The Wood（线索:person）、The Life（线索:person）
- S0103：Bernard Quaritch（线索:person）、Dated Sept（线索:person）、William Caxton（线索:person）
- S0105：The Golden Legend（线索:person）、Cambridge University Library（线索:person）
- S0107：Dated Oct（线索:person）、Bernard Quaritch（线索:person）、Halliday Sparling（线索:person）、William Caxton（线索:person）、Raoul Lefevre（线索:person）
- S0109：William Morris（线索:person）、Kelmscott Press（线索:person）、Middle Ages（线索:person）、Cyclic Poets（线索:person）、Preux Chevalier（线索:person）
- S0111：Dated Oct（线索:person）
- S0115：Bernard Quaritch（线索:person）、Dated Dec（线索:person）、Halliday Sparling（线索:person）
- S0117：William Morris（线索:person）、Beast Epic（线索:person）
- S0119：Dated Jan（线索:person）
- S0123：Dated Nov（线索:person）
- S0127：Sir Edward Burne（线索:person）、The Order（线索:person）、William Caxton（线索:person）
- S0129：The Well（线索:person）、The French（线索:person）
- S0131：Dated March（线索:person）
- S0133：William Morris（线索:person）、Kelmscott Press（线索:person）、Dated April（线索:person）、Halliday Sparling（线索:person）
- S0135：Kelmscott Press（线索:person）
- S0137：William Morris（线索:person）、Dated August（线索:person）、Ralph Robinson（线索:person）
- S0141：Dated Aug（线索:person）
- S0143：The Sundering Flood（线索:person）
- S0147：Crafts Exhibition（线索:person）、New Gallery（线索:person）
- S0149：William Morris（线索:person）、Dated Sept（线索:person）
- S0151：William Morris（线索:person）
- S0153：Dated Oct（线索:person）
- S0157：William Morris（线索:person）、Dated Dec（线索:person）
- S0159：King Florus（线索:person）、French Tales（线索:person）、Rylands Library（线索:person）
- S0161：William Morris（线索:person）、Dated Jan（线索:person）、Walter Crane（线索:person）
- S0165：William Morris（线索:person）、Dated March（线索:person）
- S0167：The Earthly Paradise（线索:person）
- S0169：Dated Feb（线索:person）
- S0173：William Morris（线索:person）、Dated March（线索:person）
- S0175：Kelmscott Press（线索:person）
- S0177：William Morris（线索:person）、Dated May（线索:person）、Selwyn Image（线索:person）
- S0181：William Morris（线索:person）、Dated August（线索:person）
- S0183：The Earthly Paradise（线索:person）、The Man（线索:person）
- S0185：William Morris（线索:person）、Dated May（线索:person）
- S0189：Bernard Quaritch（线索:person）、Finished Sept（线索:person）、Oliver Wardrop（线索:person）、Saba Orbeliani（线索:person）
- S0191：Holy Coat（线索:person）
- S0193：William Morris（线索:person）
- S0195：The Wood（线索:person）、The Shelley（线索:person）
- S0197：William Morris（线索:person）、Dated Nov（线索:person）、Seven Penitential Psalms（线索:person）
- S0199：Professor Skeat（线索:person）
- S0201：Dated Nov（线索:person）、Charles Fairfax Murray（线索:person）
- S0203：Fairfax Murray（线索:person）
- S0205：William Morris（线索:person）、Dated Jan（线索:person）、Old English（线索:person）
- S0209：William Morris（线索:person）、Dated Feb（线索:person）、Lincoln Cathedral（线索:person）
- S0211：Camden Society（线索:person）、Sire Degrevaunt（线索:person）、Syr Perecyvelle（线索:person）、Syr Isumbrace（线索:person）
- S0213：William Morris（线索:person）、Dated May（线索:person）
- S0217：William Morris（线索:person）
- S0219：William Morris（线索:person）、Dated July（线索:person）
- S0221：Early English Text（线索:person）
- S0223：William Morris（线索:person）、Dated August（线索:person）
- S0225：Dated Oct（线索:person）、The Germ（线索:person）
- S0227：The English（线索:person）
- S0229：William Morris（线索:person）、Dated Nov（线索:person）
- S0233：William Morris（线索:person）、Dated Feb（线索:person）
- S0237：William Morris（线索:person）、Dated March（线索:person）
- S0239：Kelmscott Press（线索:person）、Chiswick Press（线索:person）、The Water（线索:person）、The Well（线索:person）、Wondrous Isles（线索:person）
- S0241：William Morris（线索:person）、Dated May（线索:person）
- S0243：Kelmscott Press（线索:person）、Sir Edward Burne（线索:person）、John Ball（线索:person）、Gesta Romanorum（线索:person）、Sir Thopas（线索:person）、The Cook（线索:person）、The Knight（线索:person）
- S0245：Sir Edward Burne（线索:person）
- S0247：Kelmscott Press（线索:person）、Sir Edward Burne（线索:person）、Upper Mall（线索:person）、Crafts Exhibition（线索:person）、Exeter College（线索:person）、The Romaunt（线索:person）
- S0249：William Morris（线索:person）、Sir Edward Burne（线索:person）
- S0251：Doves Bindery（线索:person）
- S0253：William Morris（线索:person）、Dated May（线索:person）
- S0255：The Earthly Paradise（线索:person）
- S0257：William Morris（线索:person）、Dated July（线索:person）
- S0259：Kelmscott Press（线索:person）、Stephen Langton（线索:person）
- S0261：William Morris（线索:person）、Dated June（线索:person）
- S0263：Kelmscott Press（线索:person）、Dated Aug（线索:person）
- S0265：The Floure（线索:person）、Sir Thomas Clanvowe（线索:person）、The Cuckow（线索:person）
- S0267：Kelmscott Press（线索:person）、Dated Oct（线索:person）、Edmund Spenser（线索:person）
- S0271：Kelmscott Press（线索:person）、Dated Aug（线索:person）
- S0273：Kelmscott Press（线索:person）、Dated Nov（线索:person）
- S0275：Kelmscott Press（线索:person）、Finished Dec（线索:person）
- S0277：Kelmscott Press（线索:person）、Finished Feb（线索:person）
- S0279：Kelmscott Press（线索:person）、Finished March（线索:person）
- S0281：Kelmscott Press（线索:person）、Dated April（线索:person）
- S0283：William Morris（线索:person）、Unlike The Well（线索:person）
- S0285：Kelmscott Press（线索:person）、Finished June（线索:person）
- S0287：William Morris（线索:person）、Kelmscott Press（线索:person）、The Earthly Paradise（线索:person）、The Water（线索:person）、Wondrous Isles（线索:person）
- S0289：Kelmscott Press（线索:person）、Dated September（线索:person）、Reginald Lord Cobham（线索:person）、Sir John Chandos（线索:person）、Sir Walter Manny（线索:person）
- S0291：Shepheardes Calender（线索:person）、Stephen Mowlem（线索:person）
- S0293：Kelmscott Press（线索:person）、Sir Edward Burne（线索:person）、Dated Mar（线索:person）
- S0295：Sir Edward Burne（线索:person）、Bexley Heath（线索:person）、The Red House（线索:person）
- S0297：Kelmscott Press（线索:person）、Sir Edward Burne（线索:person）、Dated July（线索:person）、Lincoln Cathedral（线索:person）
- S0299：Camden Society（线索:person）、Sir Eglamour（线索:person）、Thornton Romances（线索:person）
- S0301：William Morris（线索:person）、Kelmscott Press（线索:person）、Dated Dec（线索:person）
- S0305：Kelmscott Press（线索:person）、Sir Edward Burne（线索:person）、Dated January（线索:person）
- S0307：Kelmscott House（线索:person）、The Hill（线索:person）
- S0309：Kelmscott Press（线索:person）
- S0311：Kelmscott Press（线索:person）、Dated Nov（线索:person）、May Morris（线索:person）
- S0313：William Morris（线索:person）、Black Skimmers（线索:person）、Black Skinners（线索:person）
- S0315：Kelmscott Press（线索:person）、Sir Edward Burne（线索:person）、Dated Dec（线索:person）
- S0317：Kelmscott Press（线索:person）
- S0319：Kelmscott Press（线索:person）、Dated March（线索:person）
- S0321：William Morris（线索:person）、The Earthly Paradise（线索:person）、British Museum（线索:person）
- S0325：Kelmscott Press（线索:person）、The Roots（线索:person）
- S0329：The Hammersmith Socialist（线索:person）
- S0331：Kelmscott Press（线索:person）、Ancoats Brotherhood（线索:person）、John Ball（线索:person）
- S0333：Sir Lowthian Bell（线索:person）
- S0335：American Memorial（线索:person）、Hampstead Parish Church（线索:person）
- S0337：Thomas Sadler（线索:person）、Rosslyn Hill Chapel（线索:person）
- S0339：London County Council（线索:person）、Technical Education Board（线索:person）
- S0341：Kelmscott Press（线索:person）
- S0345：The House（线索:person）、Deaconess Institution（线索:person）
- S0353：The Glittering Plain（线索:person）
- S0365：Love Lyrics（线索:person）
- S0377：The Defence（线索:person）
- S0383：John Ball（线索:person）
- S0389：The Golden Legend（线索:person）
- S0395：The Recuyell（线索:person）
- S0401：Biblia Innocentium（线索:person）
- S0425：The Order（线索:person）
- S0455：William Morris（线索:person）、Gothic Architecture（线索:person）
- S0467：Narrative Poems（线索:person）
- S0473：Lyrical Poems（线索:person）
- S0479：King Florus（线索:person）
- S0485：The Glittering Plain（线索:person）
- S0497：The Poems（线索:person）
- S0509：The Emperor Coustans（线索:person）
- S0515：The Wood（线索:person）
- S0521：The Book（线索:person）
- S0545：Psalmi Penitentiales（线索:person）
- S0563：Syr Perecyvelle（线索:person）
- S0569：The Life（线索:person）
- S0575：Child Christopher（线索:person）
- S0599：The Well（线索:person）
- S0611：The Earthly Paradise（线索:person）
- S0665：The Floure（线索:person）
- S0671：Shepheardes Calender（线索:person）
- S0677：The Water（线索:person）、Wondrous Isles（线索:person）
- S0689：Sire Degrevaunt（线索:person）
- S0695：Syr Ysambrace（线索:person）
- S0701：Some German Woodcuts（线索:person）
- S0713：The Sundering Flood（线索:person）
- S0725：William Morris（线索:person）
- S0731：Kelmscott Press（线索:person）
- S0737：Hammersmith Socialist Society（线索:person）
- S0743：Ancoats Brotherhood（线索:person）
- S0749：Sir Lowthian Bell（线索:person）
- S0755：American Memorial（线索:person）
- S0761：Thomas Sadler（线索:person）
- S0767：Scholarship Certificates（线索:person）
- S0773：Wayzgoose Programmes（线索:person）
- S0785：Deaconess Institution（线索:person）
- S0789：The Earthly Paradise（线索:person）、The Golden Legend（线索:person）、Kelmscott House（线索:person）、Some German Woodcuts（线索:person）、Fifteenth Century（线索:person）、Gesta Romanorum（线索:person）、The Hill（线索:person）、The Poems（线索:person）、Vitas Patrum（线索:person）、Early Printed Books（线索:person）、English Songs（线索:person）、Lady Macbeth（线索:person）、Latin Psalter（线索:person）、Lay Folk（线索:person）、Morte Darthur（线索:person）、Piers Ploughman（线索:person）、Romantic Ballads（线索:person）、San Graal（线索:person）、Sebastian Evans（线索:person）、The Bible（线索:person）、The High History（线索:person）、The Pilgrim（线索:person）、The Prymer（线索:person）、The Tragedies（线索:person）、Theodore Watts（线索:person）、William Shakespeare（线索:person）、Woodcut Books（线索:person）
- S0793：Ideal Book（线索:person）
- S0803：Westminster Gazette（线索:person）
- S0805：Nicholas Jenson（线索:person）、Great Britain（线索:person）
- S0807：Ulm Ptolemy（线索:person）
- S0809：Latin Pliny（线索:person）
- S0827：Middle Ages（线索:person）、Gunther Zeiner（线索:person）、Gutenberg Bible（线索:person）、Paris Udalric Gering（线索:person）、The Middle Ages（线索:person）、The Roman（线索:person）
- S0829：Nicholas Jenson（线索:person）、Gunther Zeiner（线索:person）、Jacobus Rubeus（线索:person）
- S0831：Gerard Leew（线索:person）、Low Countries（线索:person）
- S0833：The Italian（线索:person）
- S0835：Lady Willoughby（线索:person）、The Chiswick（线索:person）
- S0837：Great Britain（线索:person）
- S0855：William Morris（线索:person）
- S0863：And Science（线索:person）
- S0865：William Morris（线索:person）、The Lesser Arts（线索:person）
- S0867：William Morris（线索:person）、Kelmscott Press（线索:person）
- S0869：Kelmscott Press（线索:person）
- S0881：William Morris（线索:person）、Clarke Conwell（线索:person）、The Elston Press（线索:person）、Collected Essays（线索:person）、New Rochelle（线索:person）、New York（线索:person）、Pelham Road（线索:person）、The Art And（线索:person）
- S0883：Additional Transcriber（线索:person）
- S0885：Kelmscott Press（线索:person）
- S0897：Shepheardes Calender（线索:person）
- S0905：The Earthly Paradise（线索:person）
- S0907：Various Lists（线索:person）
- S0911：Various Lists（线索:person）
- S0913：The Ideal Book（线索:person）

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
  "doc_id": "pg-31596-printing-1902",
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

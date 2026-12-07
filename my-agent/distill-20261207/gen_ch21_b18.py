# -*- coding: utf-8 -*-
"""第 21 章 批次 18：奇肖尔德《新版式》与批判、明岑贝格宣传体系、哈特菲尔德 AIZ 蒙太奇。"""
import sys
sys.path.insert(0, '.')
from chlib import ctx, U, finish

DOC = '2026-design-history-ch21-weimar-germany'
F, B = ctx(DOC)
U_ = []

# ── 1. 奇肖尔德的十项准则 ──────────────────
U_.append(U(
    'idea', 'method_creed', 'subject',
    'idea-tschichold-ten-rules-ch21',
    '奇肖尔德的十项排版准则',
    '奇肖尔德把李西茨基与莫霍利的版式思想并入自己的基本法则，1925 年 10 月在《版式传播》特刊上首次公开：其十项准则呼应“新版式当有目的”，并额外规定禁止使用装饰、所有字体应无衬线、按非对称方式排列。',
    [
        F('idea_statement', '版式法则可以是可列举、可传授的条文',
          [('S0227', '奇肖尔德的十项准则是对莫霍利·纳吉有关于“新版式当有目的”之说发出的回声')]),
        F('original_formulation', '三条硬规则：禁装饰、皆无衬线、非对称排列',
          [('S0227', '在此之外，他还添加了几条特别的规则：禁止使用装饰；所有字体都应无衬线；按照非对称的方式排列')]),
        F('first_stated', '1925 年 10 月，《版式传播》（Typographic Communication）特刊',
          [('S0227', '这个结论第一次公开于1925年10月出版的德国印刷期刊《版式传播》（Typographic Communication）特刊上')]),
        F('proponents', '扬·奇肖尔德；莫霍利·纳吉；艾尔·李西茨基',
          [('S0227', '奇肖尔德在他的基本排版法则中同时引入了李西茨基和莫霍利·纳吉的思想')]),
        F('key_terms', '新版式；无衬线；非对称',
          [('S0227', '所有字体都应无衬线；按照非对称的方式排列')]),
        F('research_boundary', '本章未记十项准则的逐条原文',
          [('S0227', '奇肖尔德的十项准则是对莫霍利·纳吉有关于“新版式当有目的”之说发出的回声')],
          state='not_found', scope='逐条原文本章无据'),
    ],
    '把版式写成条文，是它能够被传播、被反对的前提。',
    ''))

# ── 2. 奇肖尔德的福玻斯皇宫影院海报 ────────
U_.append(U(
    'work', 'graphic', 'subject',
    'work-tschichold-phoebus-posters-ch21',
    '福玻斯皇宫影院海报系列',
    '奇肖尔德 1927 年在慕尼黑期间为福玻斯皇宫（Phoebus Palast）电影院设计的系列海报；其中《无名女人》一幅以折角线与影片截图构成，线条自消失点扩散以传达动感与戏剧性，色彩仅限黑、红、白。',
    [
        F('title_original', '福玻斯皇宫（Phoebus Palast）影院海报系列',
          [('S0228', '于1927年为福玻斯皇宫（Phoebus Palast）电影院设计的系列海报')]),
        F('object_type', '电影海报',
          [('S0228', '于1927年为福玻斯皇宫（Phoebus Palast）电影院设计的系列海报')]),
        F('designers', '扬·奇肖尔德',
          [('S0228', '他在慕尼黑期间承担的众多设计委托中有一项是于1927年为福玻斯皇宫（Phoebus Palast）电影院设计的系列海报')]),
        F('design_date', '1927',
          [('S0228', '于1927年为福玻斯皇宫（Phoebus Palast）电影院设计的系列海报')]),
        F('client', '福玻斯皇宫电影院',
          [('S0228', '于1927年为福玻斯皇宫（Phoebus Palast）电影院设计的系列海报')]),
        F('materials', 'not_found',
          [('S0229', '他在为乔格·雅各比（Georg Jacoby）的海报《无名女人》（Die Frau ohne Namen）中运用了折角线与电影中的截图')],
          state='not_found', scope='纸张与印刷材料本章无据'),
        F('design_rationale', '以消失点扩散的折角线传达动感与戏剧性',
          [('S0229', '这些自消失点扩散开来的线条传达出动感与戏剧性')]),
        F('markings', '色彩限于黑、红、白三类',
          [('S0229', '奇肖尔德将他的色彩限制在黑、红、白三类')]),
        F('instance_boundary', '本卡只收该影院系列海报，其中《无名女人》一件为代表例',
          [('S0229', '他在为乔格·雅各比（Georg Jacoby）的海报《无名女人》（Die Frau ohne Namen）中运用了折角线与电影中的截图')]),
        F('research_boundary', '本章未记该系列的件数与印量',
          [('S0228', '于1927年为福玻斯皇宫（Phoebus Palast）电影院设计的系列海报')],
          state='not_found', scope='件数与印量本章无据'),
    ],
    '把照片放进海报，同时把线条当作镜头运动。',
    ''))

# ── 3. 《新版式》（Die Neue Typographie） ──
U_.append(U(
    'publication', 'book', 'source_document',
    'publication-die-neue-typographie-ch21',
    '《新版式》（Die Neue Typographie）',
    '奇肖尔德 1928 年出版的最重要著作，书中解释其准则如何应用于信笺抬头、海报、信封、支票、商务卡与标志等所有图形设计门类的细节问题。',
    [
        F('title_original', 'Die Neue Typographie',
          [('S0230', '1928年，奇肖尔德出版了他最为重要的著作《新版式》（Die Neue Typographie）')]),
        F('publication_type', '著作',
          [('S0230', '奇肖尔德出版了他最为重要的著作《新版式》（Die Neue Typographie）')]),
        F('authors_editors', '扬·奇肖尔德',
          [('S0230', '1928年，奇肖尔德出版了他最为重要的著作')]),
        F('year_range', '1928',
          [('S0230', '1928年，奇肖尔德出版了他最为重要的著作《新版式》（Die Neue Typographie）')]),
        F('contents', '准则在信笺抬头、海报、信封、支票、商务卡与标志中的应用细则',
          [('S0230', '他在这本书里解释了他的准则应当如何被应用于包括信笺抬头、海报、信封、支票、商务卡以及标志在内的所有图形设计门类的细节问题')]),
        F('research_boundary', '本章未记该书出版社与印量',
          [('S0230', '他在这本书里解释了他的准则应当如何被应用')],
          state='not_found', scope='出版社与印量本章无据'),
    ],
    '一本教人怎么排字的书，成了 20 世纪版面的共同语法。',
    ''))

# ── 4. “新版式”的内在矛盾 ─────────────────
U_.append(U(
    'idea', 'critique' if False else 'polemic', 'subject',
    'idea-new-typography-contradiction-ch21',
    '“新版式”的实践落差',
    '奇肖尔德视“新版式”为图像设计的终极手段，但他在版式设计中所强调的远胜于其已完成的实践；其准则具有争议性、存在一些问题，并在许多实践中呈现矛盾的对立状态。',
    [
        F('idea_statement', '准则的强度超过了它的可实现度',
          [('S0231', '尽管他在版式设计中所强调的远胜于其已完成的实践')]),
        F('original_formulation', '把“新版式”当作图像设计的终极手段',
          [('S0231', '奇肖尔德将“新版式”视作图像设计的终极手段')]),
        F('arguments', '准则自身包含争议与问题，实践中出现对立状态',
          [('S0231', '奇肖尔德的准则还是具有一定的争议性的，并且也存在一些问题，同时在许多实践中呈现出矛盾的对立状态')]),
        F('critiques', '本章对“宣言强于实践”的批评',
          [('S0231', '他在版式设计中所强调的远胜于其已完成的实践')]),
        F('research_boundary', '本章未记具体的矛盾案例清单',
          [('S0231', '同时在许多实践中呈现出矛盾的对立状态')],
          state='not_found', scope='案例清单本章无据'),
    ],
    '最强的宣言，往往先于最弱的事实。',
    ''))

# ── 5. “未来体”促销材料 ──────────────────
U_.append(U(
    'work', 'graphic', 'subject',
    'work-futura-promo-sheet-ch21',
    '“未来”字体促销材料',
    '保罗·伦纳 1929 年的“未来”字体促销材料，图 21.24；藏品来源为 Merrill C. Berman 收藏。',
    [
        F('title_original', '未来（Futura）字体促销材料',
          [('S0222', '图 21.24：保罗·伦纳，未来，促销材料，1929 年')]),
        F('object_type', '字体促销印刷品',
          [('S0222', '未来，促销材料，1929 年')]),
        F('designers', '保罗·伦纳',
          [('S0222', '图 21.24：保罗·伦纳，未来，促销材料，1929 年')]),
        F('design_date', '1929',
          [('S0222', '未来，促销材料，1929 年')]),
        F('materials', 'not_found',
          [('S0222', '图 21.24：保罗·伦纳，未来，促销材料，1929 年')],
          state='not_found', scope='纸张与印刷材料本章无据'),
        F('intended_use', '向客户展示“未来”字体的字样与应用',
          [('S0222', '未来，促销材料，1929 年')]),
        F('instances', 'Merrill C. Berman 收藏；摄影 Jim Frank 与 Joelle Jensen，© DACS 2014',
          [('S0223', '版权信息：CollectionMerrill C. Berman. Photo: Jim Frank & Joelle Jensen © DACS 2014.')]),
        F('instance_boundary', '本卡只据图注所记的作者、题名、类型与年份',
          [('S0222', '图 21.24：保罗·伦纳，未来，促销材料，1929 年')]),
        F('research_boundary', '本章未记其页数、印量与发行对象',
          [('S0222', '未来，促销材料，1929 年')],
          state='not_found', scope='页数与印量本章无据'),
    ],
    '字体要先被“演示”，才可能被订购。',
    ''))

# ── 6. 哈丹克的商标与包装 ─────────────────
U_.append(U(
    'work', 'graphic', 'subject',
    'work-hadank-brand-design-ch21',
    '哈丹克的商标与包装设计',
    'O. W. H. 哈丹克以商标与包装设计著称，其特点是为不同委托订单变化的精美字体；长期合作厂商包括香烟生产商豪斯诺伊尔堡与出产冷霜的卡洛德玛公司。',
    [
        F('title_original', '哈丹克为豪斯诺伊尔堡与卡洛德玛所作的商标与包装',
          [('S0210', 'O.W.H. 哈丹克为人所熟知的是在商标和包装设计上的成就')]),
        F('object_type', '商标与包装',
          [('S0210', 'O.W.H. 哈丹克为人所熟知的是在商标和包装设计上的成就')]),
        F('designers', 'O. W. H. 哈丹克',
          [('S0210', 'O.W.H. 哈丹克为人所熟知的是在商标和包装设计上的成就')]),
        F('client', '豪斯诺伊尔堡（Haus Neuerburg）；卡洛德玛（Kaloderma）公司',
          [('S0210', '与他保持长期合作关系的厂商包括有香烟生产商豪斯诺伊尔堡（Haus Neuerburg）以及出产冷霜的卡洛德玛（Kaloderma）公司')]),
        F('materials', 'not_found',
          [('S0210', '他为香烟生产商以及葡萄酒和烈酒制造商提供了大量的设计')],
          state='not_found', scope='印刷与包装材料本章无据'),
        F('design_rationale', '针对不同订单变化字体，以精美字形成立品牌识别',
          [('S0210', '其特点为针对不同委托订单而变化的精美字体')]),
        F('instance_boundary', '本卡只收其商标与包装类设计，不含其海报',
          [('S0210', 'O.W.H. 哈丹克为人所熟知的是在商标和包装设计上的成就')]),
        F('research_boundary', '本章未记具体品牌名目与设计年份',
          [('S0210', '他为香烟生产商以及葡萄酒和烈酒制造商提供了大量的设计')],
          state='not_found', scope='品牌名目与年份本章无据'),
    ],
    '一个商标的“精美字体”，就是魏玛货架上的身份。',
    ''))

# ── 7. 图书行会的视觉身份策略 ──────────────
U_.append(U(
    'idea', 'principle', 'subject',
    'idea-buecherkreis-visual-identity-ch21',
    '以版式为廉价书建立视觉身份',
    '奇肖尔德在图书行会出版物上引入“City”“Signum”等不常见字体，其策略在于为该会出版物建立一个特殊的视觉身份，以此区别于其他早期传统风格的图书。',
    [
        F('idea_statement', '同一社的出版物需要可辨认的版式身份',
          [('S0255', '这种版式选择上的策略在于为图书行会的出版物建立一个特殊的视觉身份')]),
        F('original_formulation', '以不常见字体作为区分手段',
          [('S0255', '以此区别于其他那些早期传统风格的图书')]),
        F('proponents', '扬·奇肖尔德',
          [('S0255', '这种版式选择上的策略在于为图书行会的出版物建立一个特殊的视觉身份')]),
        F('arguments', '身份来自字体选择而非插图或装帧',
          [('S0255', '以此区别于其他那些早期传统风格的图书')]),
        F('research_boundary', '本章未记该策略的设计说明文件',
          [('S0255', '这种版式选择上的策略在于为图书行会的出版物建立一个特殊的视觉身份')],
          state='not_found', scope='设计说明本章无据'),
    ],
    '廉价书靠版式而不是靠纸张建立身份。',
    ''))

# ── 8. 威利·明岑贝格 ─────────────────────
U_.append(U(
    'person', 'administrator', 'actor',
    'person-muenzenberg-ch21',
    '威利·明岑贝格',
    '德国共产党成员、苏联最重要的宣传员；1921 年受列宁要求组织国际支援以救助俄罗斯饥荒灾民，随后成立国际工人救济组织，并以新德国出版社为核心建立包含出版社、电影公司与杂志期刊的宣传体系。',
    [
        F('name_original', 'Willi Münzenberg',
          [('S0256', '威利·明岑贝格（Willi Münzenberg, 1889—1940）')]),
        F('birth_death', '1889—1940',
          [('S0256', '威利·明岑贝格（Willi Münzenberg, 1889—1940）')]),
        F('professional_roles', '宣传组织者；出版人；德国共产党成员',
          [('S0256', '作为德国共产党的一员，他所创立的一系列前沿组织有一个共同的主旨')]),
        F('major_works', '国际工人救济组织；新德国出版社；《工人画报》（AIZ）',
          [('S0256', '明岑贝格的出版冒险发生在新德国出版社（Neue Deutsche Verlag）')]),
        F('employers', '德国共产党；共产国际宣传体系',
          [('S0256', '即在德国的共产主义运动中提高苏联的影响')]),
        F('research_boundary', '本章未记其早年经历与被开除出党的经过',
          [('S0256', '威利·明岑贝格（Willi Münzenberg, 1889—1940）')],
          state='not_found', scope='早年与党籍本章无据'),
    ],
    '一个人同时办出版社、电影公司和杂志——宣传是一种工业。',
    ''))

# ── 9. 国际工人救济组织 ───────────────────
U_.append(U(
    'institution', 'association', 'actor',
    'institution-internationale-arbeiterhilfe-ch21',
    '国际工人救济组织',
    '明岑贝格 1921 年受列宁要求组织国际支援后成立的左翼组织，吸引大量成员参与，并形成围绕他的核心宣传团队，包括出版社、电影公司与各类杂志期刊。',
    [
        F('official_name', 'Internationale Arbeiterhilfe（国际工人救济组织）',
          [('S0256', '成立了国际工人救济组织（Internationale Arbeiterhilfe）')]),
        F('ownership_form', '共产党领导的国际救援与宣传组织',
          [('S0256', '他随后在德国的左翼团体中寻求支持者')]),
        F('founded', '1921 年之后成立',
          [('S0256', '1921年，列宁（Lenin）要求明岑贝格组织一场国际支援以帮助俄罗斯的饥荒灾民')]),
        F('founders', '威利·明岑贝格（受列宁要求）',
          [('S0256', '1921年，列宁（Lenin）要求明岑贝格组织一场国际支援')]),
        F('production_lines', '出版社、电影公司与各类杂志期刊',
          [('S0256', '其中包括出版社、电影公司和各类杂志期刊')]),
        F('key_persons', '威利·明岑贝格',
          [('S0256', '同时也成立了一个围绕明岑贝格的核心宣传团队')]),
        F('research_boundary', '本章未记其会员规模与经费来源',
          [('S0256', '这个组织吸引了大量的成员参与其中')],
          state='not_found', scope='规模与经费本章无据'),
    ],
    '救援组织长出了宣传部——20 世纪政治组织的通用路径。',
    ''))

# ── 10. 《工人画报》（AIZ） ─────────────────
U_.append(U(
    'publication', 'journal', 'source_document',
    'publication-aiz-ch21',
    '《工人画报》（Arbeiter Illustrierte Zeitung, AIZ）',
    '新德国出版社 1924 年起出版、面向工人读者的画报周刊，前身为明岑贝格三年前创办的《苏联画报》；它复制资产阶级画报周刊的格式，但充满针砭资本主义社会的评论性文章，并为供图组织工人阶级摄影师学习班。',
    [
        F('title_original', 'Arbeiter Illustrierte Zeitung',
          [('S0256', '这个项目从一个左翼图书俱乐部画报周刊《工人画报》（Arbeiter Illustrierte Zeitung）起')]),
        F('publication_type', '画报周刊',
          [('S0256', '这个项目从一个左翼图书俱乐部画报周刊《工人画报》（Arbeiter Illustrierte Zeitung）起')]),
        F('publisher', '新德国出版社（Neue Deutsche Verlag）',
          [('S0256', '明岑贝格的出版冒险发生在新德国出版社（Neue Deutsche Verlag）')]),
        F('year_range', '1924 年起出版',
          [('S0256', '自1924年开始出版以来，它已拥有了广泛的工人读者群体')]),
        F('editorial_stance', '针砭资本主义社会，支持苏联与德共',
          [('S0256', '但杂志中充满着针砭资本主义社会的评论性文章')]),
        F('audience', '广泛的工人读者群体',
          [('S0256', '它已拥有了广泛的工人读者群体')]),
        F('illustrations', '由工人阶级摄影师学习班与联合会供图',
          [('S0256', '为了提供照片，他组织了一个工人阶级摄影师学习班')]),
        F('distribution', '1930 年发行量已达 45 万册',
          [('S0258', '1930年，哈特菲尔德开始为发行量已达到45万册的AIZ杂志工作')]),
        F('research_boundary', '本章未记其编辑名单与订价',
          [('S0256', '这个项目从一个左翼图书俱乐部画报周刊《工人画报》（Arbeiter Illustrierte Zeitung）起')],
          state='not_found', scope='编辑与订价本章无据'),
    ],
    '复制对手的版式，换掉对手的立场——这是最经济的传媒策略。',
    ''))

# ── 11. 新德国出版社 ─────────────────────
U_.append(U(
    'institution', 'publisher', 'actor',
    'institution-neue-deutsche-verlag-ch21',
    '新德国出版社（Neue Deutsche Verlag）',
    '明岑贝格宣传体系的出版核心，其项目自左翼图书俱乐部画报周刊《工人画报》起，形成面向工人读者的出版线。',
    [
        F('official_name', 'Neue Deutsche Verlag（新德国出版社）',
          [('S0256', '明岑贝格的出版冒险发生在新德国出版社（Neue Deutsche Verlag）')]),
        F('ownership_form', '共产党宣传体系内的出版社',
          [('S0256', '明岑贝格的出版冒险发生在新德国出版社（Neue Deutsche Verlag）')]),
        F('key_persons', '威利·明岑贝格',
          [('S0256', '明岑贝格的出版冒险发生在新德国出版社（Neue Deutsche Verlag）')]),
        F('production_lines', '左翼图书俱乐部画报周刊《工人画报》',
          [('S0256', '这个项目从一个左翼图书俱乐部画报周刊《工人画报》（Arbeiter Illustrierte Zeitung）起')]),
        F('research_boundary', '本章未记其成立年份与出书目录',
          [('S0256', '这个项目从一个左翼图书俱乐部画报周刊《工人画报》（Arbeiter Illustrierte Zeitung）起')],
          state='not_found', scope='成立与书目本章无据'),
    ],
    '出版社是宣传战里最像工厂的一环。',
    ''))

# ── 12. 前沿阵线式的宣传战略 ──────────────
U_.append(U(
    'idea', 'doctrine', 'subject',
    'idea-front-organization-strategy-ch21',
    '前沿阵线式的宣传战略',
    '明岑贝格的战略是建立一个广泛的左翼前沿阵线，同时在政治上传达对苏联共产国际与德国共产党的支持；他创立的一系列前沿组织共有一个主旨：在德国共产主义运动中提高苏联的影响。',
    [
        F('idea_statement', '以广泛的前沿组织掩盖单一的政治归属',
          [('S0257', '明岑贝格的宣传战略是建立一个广泛的左翼前沿阵线')]),
        F('original_formulation', '前沿组织共同服务于提高苏联影响这一主旨',
          [('S0256', '他所创立的一系列前沿组织有一个共同的主旨，即在德国的共产主义运动中提高苏联的影响')]),
        F('proponents', '威利·明岑贝格；苏联共产国际；德国共产党',
          [('S0257', '同时在政治上传达对苏联共产国际和德国共产党的支持')]),
        F('arguments', '外围组织比党组织更容易进入中产阶级读者群',
          [('S0256', '正如《柏林画报》和《慕尼黑画报》在中产阶级中有着数量不菲的受众群体一样')]),
        F('research_boundary', '本章未记各前沿组织的名录与隶属关系',
          [('S0257', '明岑贝格的宣传战略是建立一个广泛的左翼前沿阵线')],
          state='not_found', scope='组织名录本章无据'),
    ],
    '“前沿”这个词，本身就是一种设计。',
    ''))

# ── 13. 德共视觉政策的约束 ────────────────
U_.append(U(
    'idea', 'polemic', 'subject',
    'idea-kpd-visual-constraint-ch21',
    '德共对前卫版式的约束',
    '哈特菲尔德虽任马利克出版社艺术指导，却更多以共产主义者身份工作：1923 年成为德共嘲讽杂志《棍棒》与党报《红旗》的编辑与设计师；但相较其达达式排版与蒙太奇图像，这些出版物的设计呈现一定约束性，主要原因是保守的德共在视觉宣传政策上的限制。',
    [
        F('idea_statement', '政党纪律会削弱前卫版式的激进程度',
          [('S0257', '在这些出版物中，哈特菲尔德的设计与其达达主义的排版和蒙太奇图像相比呈现出一定的约束性')]),
        F('original_formulation', '以“保守的视觉宣传政策”解释形式收敛',
          [('S0257', '主要原因是保守的KPD政党在视觉宣传政策方面的制约')]),
        F('proponents', '德国共产党（KPD）；约翰·哈特菲尔德',
          [('S0257', '1923年，他成为KPD政党旗下嘲讽类杂志《棍棒》（Der Knüppel）和党报《红旗》（Die Rote Fahne）的编辑及设计师')]),
        F('arguments', '组织的受众越保守，形式越受限制',
          [('S0257', '主要原因是保守的KPD政党在视觉宣传政策方面的制约')]),
        F('research_boundary', '本章未记该政策的具体条文',
          [('S0257', '在视觉宣传政策方面的制约')],
          state='not_found', scope='条文本章无据'),
    ],
    '同一个设计师，在杂志上是达达，在党报上是干部。',
    ''))

# ── 14. “手有五指”选举图像 ────────────────
U_.append(U(
    'work', 'graphic', 'subject',
    'work-heartfield-five-fingers-ch21',
    '1928 年选举报道图像“手有五指”',
    '哈特菲尔德在《红旗》上以“图片下附加文字”的方法设计的 1928 年选举报道主题：图中一只紧握的手，所附文本为“手有五指，以指抗敌。投票名单5”，以此展现德共候选人名单；该图像作为选举政治海报打动了无数读者。',
    [
        F('title_original', '《红旗》1928 年选举报道图像（“投票名单5”）',
          [('S0257', '然而，哈特菲尔德依然在《红旗》上使用并以在图片下附加文字的方法设计了关于1928年选举的报道主题')]),
        F('object_type', '报刊图像／政治选举海报',
          [('S0257', '这幅图像作为关于选举的政治海报打动了无数的读者')]),
        F('designers', '约翰·哈特菲尔德',
          [('S0257', '哈特菲尔德依然在《红旗》上使用并以在图片下附加文字的方法')]),
        F('design_date', '1928',
          [('S0257', '设计了关于1928年选举的报道主题')]),
        F('client', '德国共产党党报《红旗》（Die Rote Fahne）',
          [('S0257', '党报《红旗》（Die Rote Fahne）')]),
        F('materials', 'not_found',
          [('S0257', '图片上有一只紧握的手')],
          state='not_found', scope='印刷材料本章无据'),
        F('procedures', '图片下附加文字的图配文方法',
          [('S0257', '以在图片下附加文字的方法设计了关于1928年选举的报道主题')]),
        F('design_rationale', '以五指喻五名候选人，把名单变成可记忆的图像',
          [('S0257', '图片上有一只紧握的手，所附文本“手有五指，以指抗敌。投票名单5”，展现了KPD候选人名单')]),
        F('instance_boundary', '本卡只收这一幅选举图像，不含《红旗》其他版面',
          [('S0257', '展现了KPD候选人名单')]),
        F('research_boundary', '本章未记该图像的尺寸与刊登期号',
          [('S0257', '这幅图像作为关于选举的政治海报打动了无数的读者')],
          state='not_found', scope='尺寸与期号本章无据'),
    ],
    '五个手指就是五名候选人——政治图像的记忆术。',
    ''))

# ── 15. 《超人阿道夫》 ───────────────────
U_.append(U(
    'work', 'graphic', 'subject',
    'work-heartfield-adolf-superman-ch21',
    '《超人阿道夫，吞下金子并喷出锡》',
    '哈特菲尔德 1932 年发表于 AIZ 的蒙太奇照片：描绘希特勒由金币组成的细弱脊梁的病态形象；文本借用中世纪炼金术士的说法反讽——术士能把锡之类的廉价金属变成黄金，希特勒却把资助者的高额资助变成了几乎毫无价值的项目。',
    [
        F('title_original', 'Adolf der Übermensch, schluckt Gold und redet Blech',
          [('S0258', '在一幅名为《超人阿道夫，吞下金子并喷出锡》（Adolf the Superman. Swallows Gold and Spouts Tin）的蒙太奇照片中')]),
        F('object_type', '蒙太奇照片（AIZ 封面／页面图像）',
          [('S0263', '图 21.27：约翰·哈特菲尔德，超人阿道夫，AIZ 蒙太奇，1932 年')]),
        F('designers', '约翰·哈特菲尔德',
          [('S0263', '图 21.27：约翰·哈特菲尔德，超人阿道夫，AIZ 蒙太奇，1932 年')]),
        F('design_date', '1932',
          [('S0263', '超人阿道夫，AIZ 蒙太奇，1932 年')]),
        F('client', '《工人画报》（AIZ）',
          [('S0258', '1932年，他发表了一系列嘲讽希特勒和纳粹党的蒙太奇图片')]),
        F('materials', 'not_found',
          [('S0258', '哈特菲尔德描绘了希特勒那由金币组成的细弱脊梁的病态形象')],
          state='not_found', scope='印刷材料本章无据'),
        F('procedures', '摄影蒙太奇，以金币构成脊梁',
          [('S0258', '哈特菲尔德描绘了希特勒那由金币组成的细弱脊梁的病态形象')]),
        F('design_rationale', '以炼金术反讽：把资助变成废品',
          [('S0259', '他的文本借用中世纪炼金士的思想对现实进行反讽')]),
        F('markings', '图内德文标题：ADOLF-DER ÜBERMENSCH / SCHLUCKT GOLD UND REDET BLECH',
          [('S0262', 'SCHLUCKT GOLD UND REDET BLECH')]),
        F('instances', 'Photo Scala, Florence/BPK；© The Heartfeld Community of Heirs/VG Bild-Kunst, Bonn and DACS, London 2014',
          [('S0264', 'Photo Scala, Florence/BPK, Bildagentur fuer Kunst, Kultur und Geschichte, Berlin. © The Heartfeld Community of Heirs/VG Bild-Kunst, Bonn and DACS, London 2014.')]),
        F('instance_boundary', '本卡只收这一幅蒙太奇，不含同年系列中的其他作品',
          [('S0258', '在一幅名为《超人阿道夫，吞下金子并喷出锡》（Adolf the Superman. Swallows Gold and Spouts Tin）的蒙太奇照片中')]),
        F('research_boundary', '本章未记该期印量与发行地区',
          [('S0258', '他发表了一系列嘲讽希特勒和纳粹党的蒙太奇图片')],
          state='not_found', scope='印量与发行本章无据'),
    ],
    '把元首的身体画成金币——政治蒙太奇最著名的一次出手。',
    ''))

# ── 16. AIZ 迁布拉格与走私 ────────────────
U_.append(U(
    'event', 'disruption', 'context',
    'event-aiz-prague-exile-ch21',
    'AIZ 迁布拉格与被禁（1933—1939）',
    '希特勒掌权后 AIZ 转移至布拉格，哈特菲尔德继续以更具讽刺意味的蒙太奇图片攻击纳粹；杂志经走私渠道进入德国并捐赠给当地抵抗组织；1939 年纳粹入侵捷克斯洛伐克后不得不停止出版。',
    [
        F('event_type', '刊物流亡与查禁',
          [('S0259', '当希特勒掌握政权之后，AIZ转移至布拉格')]),
        F('date_range', '至 1939 年停刊',
          [('S0259', '然而，AIZ在1939年不得不停止出版')]),
        F('location', '布拉格（编辑部）；德国（走私发行）',
          [('S0259', '当希特勒掌握政权之后，AIZ转移至布拉格')]),
        F('process', '迁馆—继续出版—走私入境—入侵后停刊',
          [('S0259', '杂志通过走私渠道进入德国，并被捐赠给当地抵抗希特勒的地下组织')]),
        F('cause', '纳粹掌权与随后对捷克斯洛伐克的入侵',
          [('S0259', '因为在这一年，纳粹入侵了捷克斯洛伐克')]),
        F('result', '1939 年停刊',
          [('S0259', 'AIZ在1939年不得不停止出版')]),
        F('research_boundary', '本章未记走私数量与被查获情况',
          [('S0259', '杂志通过走私渠道进入德国')],
          state='not_found', scope='走私数量本章无据'),
    ],
    '一份杂志的流亡路线，就是 1930 年代欧洲的政治地图。',
    ''))

finish(DOC, 'batch-18', U_, B)

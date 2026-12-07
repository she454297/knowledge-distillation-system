# -*- coding: utf-8 -*-
import sys; sys.path.insert(0, '.')
from chlib import ctx, U, finish

DOC = '2026-design-history-ch24-western-southern-europe'
F, B = ctx(DOC)
U_ = []

# ── 1. 1888 年巴塞罗那世界博览会 ────────────────
U_.append(U(
    'event', 'fair', 'context',
    'event-barcelona-1888-exhibition-ch24',
    '1888 年巴塞罗那世界博览会',
    '在巴塞罗那举办的世界博览会。本章以它作为加泰罗尼亚工业发展获得国际承认的节点：西班牙虽整体未参与工业革命，但加泰罗尼亚的工业成就在此被广为称道，并在此后持续发展。',
    [
        F('event_type', '世界博览会',
          [('S0298', '在1888年的巴塞罗那世界博览会（Barcelona\'s Universal Exhibition）上')]),
        F('date_range', '1888 年',
          [('S0298', '在1888年的巴塞罗那世界博览会')]),
        F('location', '巴塞罗那（加泰罗尼亚）',
          [('S0298', '在1888年的巴塞罗那世界博览会（Barcelona\'s Universal Exhibition）上，加泰罗尼亚（Catalonia）的工业发展被广为称道')]),
        F('result', '加泰罗尼亚工业发展被广为称道，此后继续发展',
          [('S0298', '加泰罗尼亚（Catalonia）的工业发展被广为称道，并在此之后继续发展')]),
        F('process', '本章未记该博览会的筹备过程与展期安排',
          [('S0298', '在1888年的巴塞罗那世界博览会（Barcelona\'s Universal Exhibition）上')],
          state='not_found', scope='筹备过程本章无据'),
        F('later_impact', '成为后来巴塞罗那国际展览力图重现的盛况参照',
          [('S0303', '被设定为一场全国性的足以重现巴塞罗那1888年国际展览会盛况的大型展览')]),
        F('research_boundary', '本章未记展期、展场与展品；仅作背景提及',
          [('S0298', '在1888年的巴塞罗那世界博览会')],
          state='not_found', scope='展期与展品本章无据'),
    ],
    '本章用一场 1888 年的博览会解释「西班牙有工业，但没有工业化的国家」这一落差。', ''))

# ── 2. 安东尼·高迪 ────────────────
U_.append(U(
    'person', 'designer', 'context',
    'person-antoni-gaudi-ch24',
    '安东尼·高迪',
    '加泰罗尼亚建筑师，19 世纪末当地建筑与装饰艺术「文艺复兴」的代表人物之一。本章将其富有表现力的建筑、家具设计与城市规划并列为这场现代主义运动的组成部分。',
    [
        F('name_original', 'Antoni Gaudí',
          [('S0300', '安东尼·高迪（Antoni Gaudi）')]),
        F('professional_roles', '建筑师；家具设计者；城市规划设计者',
          [('S0300', '富有表现力的建筑、家具设计以及城市规划设计都是这场现代主义运动的一部分')]),
        F('major_works', '建筑、家具与城市规划作品（本章未列具体作品）',
          [('S0300', '安东尼·高迪（Antoni Gaudi）、圣路易斯·多梅内克·多明尼克（Lluís Domènechy Montener）和何塞普·普格·卡特费茨（Josep Puig y Catafalch）富有表现力的建筑')]),
        F('reception', '本章归入加泰罗尼亚现代主义运动的「表现力」一线',
          [('S0300', '19世纪末期，加泰罗尼亚的建筑和装饰艺术领域经历了一次文艺复兴')]),
        F('research_boundary', '本章未记其生卒年、具体作品与结构方法',
          [('S0300', '安东尼·高迪（Antoni Gaudi）')],
          state='not_found', scope='生卒与作品本章无据'),
    ],
    '高迪在本章并非主角，而是「加泰罗尼亚复兴」三人组之一，其意义由运动赋予。', ''))

# ── 3. 圣路易斯·多梅内克·多明尼克 ────────────────
U_.append(U(
    'person', 'designer', 'context',
    'person-domenec-montaner-ch24',
    '圣路易斯·多梅内克·多明尼克',
    '加泰罗尼亚建筑师，与高迪、普格同为 19 世纪末当地建筑与装饰艺术复兴的代表。原文拼作 Lluís Domènechy Montener。',
    [
        F('name_original', 'Lluís Domènech i Montaner（原文拼作 Lluís Domènechy Montener）',
          [('S0300', '圣路易斯·多梅内克·多明尼克（Lluís Domènechy Montener）')]),
        F('professional_roles', '建筑师',
          [('S0300', '圣路易斯·多梅内克·多明尼克（Lluís Domènechy Montener）和何塞普·普格·卡特费茨（Josep Puig y Catafalch）富有表现力的建筑')]),
        F('major_works', '建筑作品（本章未列具体作品）',
          [('S0300', '富有表现力的建筑、家具设计以及城市规划设计都是这场现代主义运动的一部分')]),
        F('attribution_note', '本章原文拼作 Domènechy Montener，与通行拼法 Domènech i Montaner 不同，照录原文',
          [('S0300', '圣路易斯·多梅内克·多明尼克（Lluís Domènechy Montener）')]),
        F('research_boundary', '本章未记其生卒年与具体作品',
          [('S0300', '圣路易斯·多梅内克·多明尼克（Lluís Domènechy Montener）')],
          state='not_found', scope='生卒与作品本章无据'),
    ],
    '三人并列的写法说明本章关注的不是个人风格，而是一场区域性的建筑—装饰联动。', ''))

# ── 4. 何塞普·普格·卡特费茨 ────────────────
U_.append(U(
    'person', 'designer', 'subject',
    'person-puig-i-cadafalch-ch24',
    '何塞普·普格·卡特费茨',
    '1867—1956。加泰罗尼亚建筑师，19 世纪末复兴的代表之一；1929 年巴塞罗那国际展览中设计国家宫，该建筑群占据展场大部分面积。本章记其设计乃至展览整体设计都基于「新百年主义」。',
    [
        F('name_original', 'Josep Puig i Cadafalch（原文拼作 Josep Puig y Catafalch）',
          [('S0300', '何塞普·普格·卡特费茨（Josep Puig y Catafalch）')]),
        F('birth_death', '1867—1956',
          [('S0304', '何塞普·普格·卡特费茨（1867—1956）设计的国家宫（National Palace）')]),
        F('professional_roles', '建筑师',
          [('S0304', '何塞普·普格·卡特费茨（1867—1956）设计的国家宫（National Palace）')]),
        F('major_works', '国家宫（巴塞罗那国际展览）；加泰罗尼亚现代主义建筑',
          [('S0304', '何塞普·普格·卡特费茨（1867—1956）设计的国家宫（National Palace）是巴塞罗那展览中的一个建筑群作品')]),
        F('attribution_note', '本章原文拼作 Puig y Catafalch，通行拼法为 Puig i Cadafalch，照录原文',
          [('S0300', '何塞普·普格·卡特费茨（Josep Puig y Catafalch）')]),
        F('research_boundary', '本章未记其教育背景与作品总数',
          [('S0304', '何塞普·普格·卡特费茨（1867—1956）')],
          state='not_found', scope='教育与作品总数本章无据'),
    ],
    '普格是本章唯一同时属于「19 世纪复兴」与「1929 年国家宣传」两端的建筑师。', ''))

# ── 5. 欧塞比·桂尔 ────────────────
U_.append(U(
    'person', 'patron', 'actor',
    'person-eusebi-guell-ch24',
    '欧塞比·桂尔',
    '加泰罗尼亚工业家、赞助人，与「具有优良品味的新兴中产阶级」共同支持 19 世纪末的建筑与装饰艺术复兴。本章把他列为这场复兴的社会条件。',
    [
        F('name_original', 'Eusebi Güell',
          [('S0300', '欧塞比·桂尔（Eusebi Güell）和其他开明的工业家')]),
        F('professional_roles', '工业家；赞助人',
          [('S0300', '欧塞比·桂尔（Eusebi Güell）和其他开明的工业家以及具有优良品味的新兴中产阶级（见第12章）共同支持、赞助了这次复兴')]),
        F('major_works', '对加泰罗尼亚建筑与装饰艺术复兴的赞助',
          [('S0300', '共同支持、赞助了这次复兴')]),
        F('research_boundary', '本章未记其生卒年、企业与具体委托项目',
          [('S0300', '欧塞比·桂尔（Eusebi Güell）和其他开明的工业家')],
          state='not_found', scope='企业与委托本章无据'),
    ],
    '桂尔的出现使这场复兴有了「谁付钱」的答案：工业资本＋新兴中产的口味。', ''))

# ── 6. FAD 装饰艺术推广协会 ────────────────
U_.append(U(
    'institution', 'association', 'actor',
    'institution-fad-ch24',
    '装饰艺术推广协会（FAD）',
    '1903 年由一群加泰罗尼亚艺术家、工匠、建筑师与实业家成立，受英、德等国装饰艺术改革鼓舞。宗旨是提高装饰艺术的文化潜力并开拓其经济效益；活动包括课程、展览与比赛，以提高制成品质量。实质促成西班牙参加 1925 年巴黎装饰艺术博览会，并获奖颇丰。',
    [
        F('official_name', 'Fomento de las Arts Decorativas（FAD）',
          [('S0300', '成立了“装饰艺术推广协会”（Fomento de las Arts Decorativas）')]),
        F('ownership_form', '行业协会（跨行业同人组织）',
          [('S0300', '一群加泰罗尼亚的艺术家、工匠、建筑师和实业家成立了“装饰艺术推广协会”')]),
        F('founded', '1903 年',
          [('S0300', '1903年，受到英国、德国和其他国家装饰艺术领域改革的鼓舞')]),
        F('locations', '加泰罗尼亚（巴塞罗那）',
          [('S0300', '一群加泰罗尼亚的艺术家、工匠、建筑师和实业家')]),
        F('founders', '加泰罗尼亚的艺术家、工匠、建筑师与实业家（本章未列名单）',
          [('S0300', '一群加泰罗尼亚的艺术家、工匠、建筑师和实业家成立了“装饰艺术推广协会”')]),
        F('production_lines', '课程、展览、比赛；组织出国参展',
          [('S0300', 'FAD的活动包括组织课程、展览和比赛，以提高制成品的质量')]),
        F('research_boundary', '本章未记会员数与存续情况',
          [('S0300', '其宗旨是提高装饰艺术的文化潜力以及开拓其经济效益')],
          state='not_found', scope='会员与存续本章无据'),
    ],
    'FAD 是本章唯一「以协会形式组织出国参展」的机构，说明西班牙的现代设计起点是行业组织而非国家机构。', ''))

# ── 7. 1925 年巴黎装饰艺术博览会（西班牙参展） ────────────────
U_.append(U(
    'event', 'fair', 'subject',
    'event-paris-1925-spanish-participation-ch24',
    '1925 年巴黎装饰艺术博览会（西班牙参展）',
    '由 FAD 实质组织促成的西班牙参展。西班牙展商在展会获奖颇丰，这次成功又为其赢得独裁者普里莫·德·里维拉的支持，从而推动国内举办类似展会。',
    [
        F('event_type', '国际装饰艺术博览会（参展）',
          [('S0300', 'FAD实质上组织促成了西班牙参加1925年的巴黎装饰艺术博览会（Exposition des Arts Décoratifs）')]),
        F('date_range', '1925 年',
          [('S0300', '西班牙参加1925年的巴黎装饰艺术博览会')]),
        F('location', '巴黎',
          [('S0300', '1925年的巴黎装饰艺术博览会（Exposition des Arts Décoratifs）')]),
        F('organizers', 'FAD（组织西班牙参展）',
          [('S0300', 'FAD实质上组织促成了西班牙参加1925年的巴黎装饰艺术博览会')]),
        F('result', '西班牙展商获奖颇丰，并由此获得里维拉支持，推动国内办展',
          [('S0300', '在这个展会上，西班牙展商获奖颇丰')]),
        F('process', 'FAD 组织参展 → 展商获奖 → 获独裁政权支持 → 转办国内展览',
          [('S0300', 'FAD实质上组织促成了西班牙参加1925年的巴黎装饰艺术博览会')]),
        F('later_impact', '促成此后巴塞罗那国际展览的举办',
          [('S0302', '在巴黎国际舞台的成功，使他们获得了西班牙独裁统治者普里莫·德·里维拉的支持，从而在国内举办了类似的展会')]),
        F('research_boundary', '本章未记西班牙展品清单、获奖名目与展馆设计者',
          [('S0300', '西班牙展商获奖颇丰')],
          state='not_found', scope='展品与获奖名目本章无据'),
    ],
    '一次出国参展的奖项，换来了国内的办展许可——本章用这条链条说明设计如何被政治利用。', ''))

# ── 8. 1929 年巴塞罗那国际展览 ────────────────
U_.append(U(
    'event', 'fair', 'subject',
    'event-barcelona-1929-exhibition-ch24',
    '1929 年巴塞罗那国际展览',
    '计划可追溯到 1913 年电气制造商提出的「电器工业国际展览」，后扩大为足以重现 1888 年盛况的全国性大展；因一战推迟，1923 年里维拉独裁后重启，主题扩展到工业、体育与艺术。1929 年举办，声势远超同期塞维利亚的「伊比利亚美洲展」；密斯的德国馆与新百年主义的国家宫同场并存。',
    [
        F('event_type', '国际展览会',
          [('S0302', '1929年的国际展览可以追溯到1913年')]),
        F('date_range', '1929 年',
          [('S0304', '两个展览都在1929年举办')]),
        F('location', '巴塞罗那（蒙特伊克山）',
          [('S0304', '从展览场地的最高点蒙特伊克（Montjuich）山山顶扩展到市中心的南部')]),
        F('organizers', '西班牙政府（普里莫·德·里维拉政权重启）',
          [('S0303', '直到1923年普里莫·德·里维拉开始独裁统治后，这一计划才得以重启')]),
        F('cause', '原为展示尖端电器产品，后扩大为全国性大展；因一战推迟，独裁政权重启并扩展主题',
          [('S0303', '但这一计划很快就被扩大化，被设定为一场全国性的足以重现巴塞罗那1888年国际展览会盛况的大型展览')]),
        F('process', '由电器工业展的提议扩大为全国大展 → 因一战推迟 → 独裁政权重启并扩展至工业、体育与艺术 → 最终举办',
          [('S0303', '统治者决定将展览主题扩展到工业、体育和艺术领域')]),
        F('outputs', '国家宫（普格）；密斯德国馆与家具；新百年主义总体设计',
          [('S0304', '何塞普·普格·卡特费茨（1867—1956）设计的国家宫（National Palace）是巴塞罗那展览中的一个建筑群作品'),
           ('S0307', '图 24.28：密斯·凡·德·罗，巴塞罗那德国馆，内景，1929 年。')]),
        F('result', '巴塞罗那展远比塞维利亚的平行展精彩',
          [('S0304', '巴塞罗那的展览远比塞维利亚相对保守的展览精彩')]),
        F('research_boundary', '本章未记展期、观众人数与展场面积',
          [('S0304', '两个展览都在1929年举办')],
          state='not_found', scope='展期与观众本章无据'),
    ],
    '一个从「电器展」膨胀为国家形象工程的展览：本章以它的主题扩展，示范设计与政治动员的耦合。', ''))

# ── 9. 塞维利亚「伊比利亚美洲展」 ────────────────
U_.append(U(
    'event', 'fair', 'context',
    'event-sevilla-1929-iberoamerican-ch24',
    '塞维利亚「伊比利亚美洲展」（Exposición Ibero-Americana）',
    '1929 年与巴塞罗那国际展览同时举办的平行展，由里维拉提议，意在促进西班牙与西语国家和地区的友好关系。本章评其「相对保守」。',
    [
        F('event_type', '国际展览会（区域友好主题）',
          [('S0303', '他还提议在塞维利亚同时举办平行展——“伊比利亚美洲展”（Exposición Ibero-Americana）')]),
        F('date_range', '1929 年',
          [('S0304', '两个展览都在1929年举办')]),
        F('location', '塞维利亚',
          [('S0303', '他还提议在塞维利亚同时举办平行展')]),
        F('process', '本章未记该展的筹备过程与展期安排',
          [('S0303', '他还提议在塞维利亚同时举办平行展')],
          state='not_found', scope='筹备过程本章无据'),
        F('cause', '促进西班牙与其他西语国家和地区的友好关系',
          [('S0303', '希望促进西班牙和其他西语国家和地区的友好关系')]),
        F('result', '本章评其相对保守，声势不及巴塞罗那',
          [('S0304', '巴塞罗那的展览远比塞维利亚相对保守的展览精彩')]),
        F('research_boundary', '本章未记其展期、展馆与展品',
          [('S0303', '他还提议在塞维利亚同时举办平行展')],
          state='not_found', scope='展期与展品本章无据'),
    ],
    '两个 1929 年的展览形成对照：一个向外（西语世界），一个向内（工业化与民族凝聚力）。', ''))

# ── 10. 国家宫 ────────────────
U_.append(U(
    'building', 'exhibition_hall', 'subject',
    'building-national-palace-barcelona-ch24',
    '国家宫（National Palace）',
    '普格为 1929 年巴塞罗那国际展览设计的建筑群作品，占据展场大部分面积，从蒙特伊克山顶扩展到市中心南部。其设计乃至展览整体设计都基于「新百年主义」。',
    [
        F('original_name', '国家宫（National Palace）',
          [('S0304', '何塞普·普格·卡特费茨（1867—1956）设计的国家宫（National Palace）')]),
        F('building_type', '博览会主馆（建筑群）',
          [('S0304', '是巴塞罗那展览中的一个建筑群作品')]),
        F('location', '巴塞罗那蒙特伊克（Montjuich）山',
          [('S0304', '从展览场地的最高点蒙特伊克（Montjuich）山山顶扩展到市中心的南部')]),
        F('designers', '何塞普·普格·卡特费茨',
          [('S0304', '何塞普·普格·卡特费茨（1867—1956）设计的国家宫（National Palace）')]),
        F('design_period', '1929 年展览期间（本章未记设计起止）',
          [('S0304', '两个展览都在1929年举办')],
          state='inferred', basis='本章只记其为 1929 年展览的建筑，未给设计起止年'),
        F('spatial_program', '占据展场大部分面积，自山顶向市中心南部延展',
          [('S0304', '占据了整个展览场地的大部分面 积')]),
        F('materials', '本章未记材料与结构',
          [('S0304', '是巴塞罗那展览中的一个建筑群作品')],
          state='not_found', scope='材料与结构本章无据'),
        F('research_boundary', '本章未记其面积、层数与现状用途',
          [('S0304', '占据了整个展览场地的大部分面 积')],
          state='not_found', scope='面积与现状本章无据'),
    ],
    '国家宫的「体量即宣传」与德国馆的「精致即立场」在同一展场对峙，是本章最锋利的一处对照。', ''))

# ── 11. 新百年主义（Noucentisme） ────────────────
U_.append(U(
    'culture', 'movement', 'context',
    'culture-noucentisme-ch24',
    '新百年主义（Noucentisme）',
    '1906 年前后由奥尔斯从加泰罗尼亚文化与哲学角度表述的主义，主张回归古典的、完美的秩序与文明，视之为现代主义自发性与折中主义的「解药」。1929 年巴塞罗那国际展览的整体设计基于此，但不具备精确的视觉形象；其主张者拒绝现代建筑与设计在技术上的简约形式。',
    [
        F('culture_type', '文化与建筑取向（区域民族主义性质）',
          [('S0304', '甚至是展览整体的设计都是基于“新百年主义”（Noucentisme）')]),
        F('period_range', '1906 年前后提出（本章未记其终结）',
          [('S0304', '在1906年左右，从加泰罗尼亚文化和哲学的角度表述了对这一主义的理解')]),
        F('geographic_scope', '加泰罗尼亚（巴塞罗那）',
          [('S0304', '从加泰罗尼亚文化和哲学的角度')]),
        F('defining_traits', '主张回归古典的完美秩序与文明；拒绝现代建筑与设计的技术性简约形式',
          [('S0304', '他认为此主义呼吁人们回归到古典的、完美的秩序和文明中')]),
        F('key_participants', '欧金尼·奥尔斯（表述者）；何塞普·普格·卡特费茨（建筑实践）',
          [('S0304', '记者兼评论家欧金尼·奥尔斯（Eugeni d\'Ors, 1881—1954）')]),
        F('key_objects', '国家宫与巴塞罗那国际展览的总体设计',
          [('S0304', '何塞普·普格·卡特费茨（1867—1956）设计的国家宫（National Palace）')]),
        F('relation_to_prior', '针对现代主义的自发性与折中主义而提出',
          [('S0304', '他认为这是现代主义的自发性和折中主义的“解药”')]),
        F('contested_boundaries', '在巴塞罗那国际展览上并无精确视觉形象，仅「散发传统气息」',
          [('S0304', '虽然，在巴塞罗那的国际展览上“新百年主义”并不具备一个精确的视觉形象，但它还是散发着传统气息')]),
        F('research_boundary', '本章未记其组织形态、刊物与成员名单',
          [('S0304', '记者兼评论家欧金尼·奥尔斯（Eugeni d\'Ors, 1881—1954）在1906年左右，从加泰罗尼亚文化和哲学的角度表述了对这一主义的理解')],
          state='not_found', scope='组织与成员本章无据'),
    ],
    '「没有精确视觉形象」却被用来统摄整个展览——本章借此点出：民族主义风格常常是话语先于形式。', ''))

# ── 12. 欧金尼·奥尔斯 ────────────────
U_.append(U(
    'person', 'critic', 'actor',
    'person-eugeni-dors-ch24',
    '欧金尼·奥尔斯',
    '1881—1954。记者兼评论家，1906 年前后从加泰罗尼亚文化与哲学角度表述了对「新百年主义」的理解：呼吁回归古典的、完美的秩序与文明，视之为现代主义自发性与折中主义的解药。',
    [
        F('name_original', 'Eugeni d\'Ors',
          [('S0304', '记者兼评论家欧金尼·奥尔斯（Eugeni d\'Ors, 1881—1954）')]),
        F('birth_death', '1881—1954',
          [('S0304', '欧金尼·奥尔斯（Eugeni d\'Ors, 1881—1954）')]),
        F('professional_roles', '记者；评论家；文化理论表述者',
          [('S0304', '记者兼评论家欧金尼·奥尔斯（Eugeni d\'Ors, 1881—1954）')]),
        F('major_works', '对「新百年主义」的理论表述（1906 年前后）',
          [('S0304', '在1906年左右，从加泰罗尼亚文化和哲学的角度表述了对这一主义的理解')]),
        F('writings', '本章未记具体篇目',
          [('S0304', '从加泰罗尼亚文化和哲学的角度表述了对这一主义的理解')],
          state='not_found', scope='篇目本章无据'),
        F('research_boundary', '本章未记其教育背景与著作清单',
          [('S0304', '记者兼评论家欧金尼·奥尔斯（Eugeni d\'Ors, 1881—1954）')],
          state='not_found', scope='教育与著作本章无据'),
    ],
    '奥尔斯是本章唯一以「评论家—理论表述者」身份定义一场区域运动的人，其位置类似佩夫斯纳之于现代运动。', ''))

# ── 13. 巴塞罗那德国馆 ────────────────
U_.append(U(
    'building', 'exhibition_hall', 'subject',
    'building-barcelona-pavilion-ch24',
    '巴塞罗那德国馆',
    '密斯·凡·德·罗为 1929 年巴塞罗那国际展览设计的德国馆（图 24.28）。其优雅简约与主导展览的新百年主义建筑截然不同；密斯并为场馆设计专属家具。这些现代家具在展览的家具与装饰品中脱颖而出，满足了西班牙喜爱现代主义的建筑师与设计师。',
    [
        F('original_name', '巴塞罗那德国馆（Barcelona Pavilion）',
          [('S0307', '图 24.28：密斯·凡·德·罗，巴塞罗那德国馆，内景，1929 年。')]),
        F('building_type', '博览会国家馆',
          [('S0309', '优雅简约的德国馆是由密斯·凡·德·罗设计的（图24.28）')]),
        F('location', '巴塞罗那',
          [('S0307', '巴塞罗那德国馆')]),
        F('designers', '密斯·凡·德·罗',
          [('S0309', '优雅简约的德国馆是由密斯·凡·德·罗设计的')]),
        F('clients', '德国（国家馆）',
          [('S0307', '密斯·凡·德·罗，巴塞罗那德国馆')]),
        F('design_period', '1929 年（展览年）',
          [('S0307', '内景，1929 年')]),
        F('spatial_program', '展馆兼陈设密斯专属家具（长软椅、玻璃桌）',
          [('S0309', '在场馆方面，密斯也设计了专属的家具')]),
        F('materials', '弯曲铁制品、皮制软垫、铬合金支柱、玻璃',
          [('S0309', '如带着弯曲铁制品和皮制软垫的长软椅，装着铬合金支柱的玻璃桌')]),
        F('current_state', '本章未记其战后重建与现状',
          [('S0307', '内景，1929 年')],
          state='not_found', scope='现状本章无据'),
        F('research_boundary', '本章未记展馆尺寸、结构与材料做法细节；详见第 21 章',
          [('S0309', '优雅简约的德国馆是由密斯·凡·德·罗设计的')],
          state='not_found', scope='尺寸与做法本章无据，另见第 21 章'),
    ],
    '在同一展场里，德国馆用「少」对抗国家宫的「多」，本章以并置完成对两种现代性的判断。', ''))

# ── 14. 巴塞罗那馆家具 ────────────────
U_.append(U(
    'work', 'furniture', 'subject',
    'work-barcelona-pavilion-furniture-ch24',
    '巴塞罗那德国馆家具',
    '密斯为德国馆设计的专属家具：带弯曲铁制品与皮制软垫的长软椅、装铬合金支柱的玻璃桌。本章记其在展览的家具与装饰品中脱颖而出，满足了西班牙喜爱现代主义的建筑师与设计师的口味。',
    [
        F('title_original', '德国馆家具（密斯·凡·德·罗）',
          [('S0309', '在场馆方面，密斯也设计了专属的家具')]),
        F('object_type', '长软椅与玻璃桌（场馆配套家具）',
          [('S0309', '如带着弯曲铁制品和皮制软垫的长软椅，装着铬合金支柱的玻璃桌')]),
        F('designers', '密斯·凡·德·罗',
          [('S0309', '密斯也设计了专属的家具')]),
        F('client', '德国馆',
          [('S0309', '在场馆方面，密斯也设计了专属的家具')]),
        F('materials', '弯曲铁制品；皮革软垫；铬合金支柱；玻璃',
          [('S0309', '如带着弯曲铁制品和皮制软垫的长软椅，装着铬合金支柱的玻璃桌')]),
        F('structure_joint', '软垫以弯曲铁件支撑；桌面由铬合金支柱承托',
          [('S0309', '装着铬合金支柱的玻璃桌')]),
        F('design_rationale', '与展馆的「优雅简约」一致，作为建筑室内的一体化配套',
          [('S0309', '优雅简约的德国馆是由密斯·凡·德·罗设计的')]),
        F('instance_boundary', '本卡描述该馆配套家具，不含密斯其他家具设计',
          [('S0309', '密斯也设计了专属的家具')]),
        F('research_boundary', '本章未记单件名称、尺寸与产量；详见第 21 章',
          [('S0309', '如带着弯曲铁制品和皮制软垫的长软椅')],
          state='not_found', scope='尺寸与产量本章无据'),
    ],
    '这批家具是本章唯一「以建筑配套身份进入设计史」的物件，其影响由少数建筑师的口味而非市场扩散。', ''))

# ── 15. GATCPAC ────────────────
U_.append(U(
    'institution', 'association', 'actor',
    'institution-gatcpac-ch24',
    '加泰罗尼亚当代建筑进步建筑师和技工团（GATCPAC）',
    '1928 年由一批巴塞罗那理性主义建筑师组成，把现代设计引入西班牙。初创会员包括塞尔特、托雷斯·格拉夫、杜兰·雷诺兹、罗德里格斯·阿里亚斯与伊列斯卡斯。',
    [
        F('official_name', 'Grupo de Artistas y Tecnicos Catalanes para el Progreso de la Arquitectura Contemporanea（GATCPAC）',
          [('S0310', '简称GATCPAC')]),
        F('ownership_form', '建筑师与技师的行业团体',
          [('S0310', '他们自称为“加泰罗尼亚当代建筑进步建筑师和技工团”')]),
        F('founded', '1928 年（初创会员聚集）',
          [('S0310', 'GATCPAC的初创会员在1928年聚集在一起')]),
        F('locations', '巴塞罗那（加泰罗尼亚）',
          [('S0310', '一些巴塞罗那的理性主义（rationalist）建筑师将现代设计引入西班牙')]),
        F('key_persons', '约瑟夫·尤伊斯·塞尔特；何塞普·托雷斯·格拉夫；莱蒙·杜兰·雷诺兹；赫尔曼·罗德里格斯·阿里亚斯；西克斯特·伊列斯卡斯',
          [('S0311', '约瑟夫·尤伊斯·塞尔特（Josep Lluís Sert, 1901—1983）')]),
        F('production_lines', '推动理性主义建筑与设计；小批量家具设计',
          [('S0314', 'GATEPAC建筑师塞尔特、罗德里格斯·阿里亚斯和托雷斯·格拉夫设计的家具可以在个别项目上进行小规模个性化生产')]),
        F('succession', '并入 GATEPAC，成为其「巴塞罗那核心」',
          [('S0311', '这个组织吸纳了包括“巴塞罗那核心”（Barcelona nucleus）在内的其他所有组织')]),
        F('research_boundary', '本章未记会员总数与章程',
          [('S0310', 'GATCPAC的初创会员在1928年聚集在一起')],
          state='not_found', scope='会员与章程本章无据'),
    ],
    'GATCPAC 是「地方团体」而非全国组织，这一层级差别解释了西班牙现代主义为何先在加泰罗尼亚成形。', ''))

# ── 16. 约瑟夫·尤伊斯·塞尔特 ────────────────
U_.append(U(
    'person', 'designer', 'subject',
    'person-josep-lluis-sert-ch24',
    '约瑟夫·尤伊斯·塞尔特',
    '1901—1983。巴塞罗那理性主义建筑师，GATCPAC 初创会员，曾短期在巴黎与勒·柯布西耶及皮埃尔·让纳雷共事；另为个别项目设计可小批量生产的家具。',
    [
        F('name_original', 'Josep Lluís Sert',
          [('S0311', '约瑟夫·尤伊斯·塞尔特（Josep Lluís Sert, 1901—1983）')]),
        F('birth_death', '1901—1983',
          [('S0311', '约瑟夫·尤伊斯·塞尔特（Josep Lluís Sert, 1901—1983）')]),
        F('training', '曾在巴黎与勒·柯布西耶、皮埃尔·让纳雷短期共事',
          [('S0310', '其中包括曾在巴黎与勒·柯布西耶（Le Corbusier）和皮埃尔·让纳雷（Pierre')]),
        F('teachers', '勒·柯布西耶（短期共事，非正式师承）',
          [('S0310', '曾在巴黎与勒·柯布西耶（Le Corbusier）和皮埃尔·让纳雷（Pierre')]),
        F('professional_roles', '建筑师；家具设计者；团体组织者',
          [('S0314', 'GATEPAC建筑师塞尔特、罗德里格斯·阿里亚斯和托雷斯·格拉夫设计的家具')]),
        F('major_works', '理性主义建筑；项目配套家具（小批量）',
          [('S0314', 'GATEPAC建筑师塞尔特、罗德里格斯·阿里亚斯和托雷斯·格拉夫设计的家具可以在个别项目上进行小规模个性化生产')]),
        F('partnerships', 'GATCPAC 初创会员',
          [('S0310', 'GATCPAC的初创会员在1928年聚集在一起')]),
        F('research_boundary', '本章未记其具体建筑作品与后期经历',
          [('S0311', '约瑟夫·尤伊斯·塞尔特（Josep Lluís Sert, 1901—1983）')],
          state='not_found', scope='作品本章无据'),
    ],
    '塞尔特把柯布西耶的方法带回巴塞罗那，是本章「巴黎—巴塞罗那」技术转移链条的关键人物。', ''))

# ── 17. 何塞普·托雷斯·格拉夫 ────────────────
U_.append(U(
    'person', 'designer', 'subject',
    'person-josep-torres-clave-ch24',
    '何塞普·托雷斯·格拉夫',
    '1906—1939。GATCPAC 初创会员，巴塞罗那理性主义建筑师，参与项目配套家具设计。原文拼作 Josep Torres Clave。',
    [
        F('name_original', 'Josep Torres Clavé（原文拼作 Josep Torres Clave）',
          [('S0311', '何塞普·托雷斯·格拉夫（Josep Torres Clave, 1906—1939）')]),
        F('birth_death', '1906—1939',
          [('S0311', '何塞普·托雷斯·格拉夫（Josep Torres Clave, 1906—1939）')]),
        F('professional_roles', '建筑师；家具设计者',
          [('S0314', 'GATEPAC建筑师塞尔特、罗德里格斯·阿里亚斯和托雷斯·格拉夫设计的家具')]),
        F('major_works', '项目配套家具（小批量个性化生产）',
          [('S0314', '可以在个别项目上进行小规模个性化生产')]),
        F('partnerships', 'GATCPAC 初创会员',
          [('S0311', '以及何塞普·托雷斯·格拉夫（Josep Torres Clave, 1906—1939）')]),
        F('research_boundary', '本章未记其具体建筑作品；卒年 1939 与内战同年',
          [('S0311', '何塞普·托雷斯·格拉夫（Josep Torres Clave, 1906—1939）')],
          state='not_found', scope='作品本章无据'),
    ],
    '格拉夫的卒年正是内战结束之年，本章未加评论，但时间点本身已说明这一代人的中断。', ''))

# ── 18. 莱蒙·杜兰·雷诺兹 ────────────────
U_.append(U(
    'person', 'designer', 'subject',
    'person-raimon-duran-reynals-ch24',
    '莱蒙·杜兰·雷诺兹',
    '1895—1966。GATCPAC 初创会员，巴塞罗那理性主义建筑师。',
    [
        F('name_original', 'Raimon Duran Reynals',
          [('S0311', '莱蒙·杜兰·雷诺兹（Raimon Duran Reynals, 1895—1966）')]),
        F('birth_death', '1895—1966',
          [('S0311', '莱蒙·杜兰·雷诺兹（Raimon Duran Reynals, 1895—1966）')]),
        F('professional_roles', '建筑师',
          [('S0311', '莱蒙·杜兰·雷诺兹（Raimon Duran Reynals, 1895—1966）')]),
        F('major_works', '本章未记具体作品',
          [('S0311', '莱蒙·杜兰·雷诺兹（Raimon Duran Reynals, 1895—1966）')],
          state='not_found', scope='作品本章无据'),
        F('partnerships', 'GATCPAC 初创会员',
          [('S0310', 'GATCPAC的初创会员在1928年聚集在一起')]),
        F('research_boundary', '本章仅列名与生卒年',
          [('S0311', '莱蒙·杜兰·雷诺兹（Raimon Duran Reynals, 1895—1966）')],
          state='not_found', scope='作品本章无据'),
    ],
    '杜兰·雷诺兹在本章只作为 GATCPAC 名单中的一员出现，属结构性条目。', ''))

# ── 19. 赫尔曼·罗德里格斯·阿里亚斯 ────────────────
U_.append(U(
    'person', 'designer', 'subject',
    'person-rodriguez-arias-ch24',
    '赫尔曼·罗德里格斯·阿里亚斯',
    '1902—1987。GATCPAC 初创会员，巴塞罗那理性主义建筑师，参与项目配套家具设计。',
    [
        F('name_original', 'Germán Rodríguez Arias',
          [('S0311', '赫尔曼·罗德里格斯·阿里亚斯（Germán Rodríguez Arias, 1902—1987）')]),
        F('birth_death', '1902—1987',
          [('S0311', '赫尔曼·罗德里格斯·阿里亚斯（Germán Rodríguez Arias, 1902—1987）')]),
        F('professional_roles', '建筑师；家具设计者',
          [('S0314', 'GATEPAC建筑师塞尔特、罗德里格斯·阿里亚斯和托雷斯·格拉夫设计的家具')]),
        F('major_works', '项目配套家具（小批量个性化生产）',
          [('S0314', '可以在个别项目上进行小规模个性化生产')]),
        F('partnerships', 'GATCPAC 初创会员',
          [('S0311', '赫尔曼·罗德里格斯·阿里亚斯（Germán Rodríguez Arias, 1902—1987）')]),
        F('research_boundary', '本章未记其具体建筑作品',
          [('S0311', '赫尔曼·罗德里格斯·阿里亚斯（Germán Rodríguez Arias, 1902—1987）')],
          state='not_found', scope='作品本章无据'),
    ],
    '罗德里格斯·阿里亚斯与塞尔特、格拉夫三人共同承担了 GATCPAC 的家具小批量生产。', ''))

# ── 20. 西克斯特·伊列斯卡斯 ────────────────
U_.append(U(
    'person', 'designer', 'subject',
    'person-sixt-illescas-ch24',
    '西克斯特·伊列斯卡斯',
    '1903—1986。GATCPAC 初创会员，巴塞罗那理性主义建筑师。',
    [
        F('name_original', 'Sixt Illescas',
          [('S0311', '西克斯特·伊列斯卡斯（Sixt Illescas, 1903—1986）')]),
        F('birth_death', '1903—1986',
          [('S0311', '西克斯特·伊列斯卡斯（Sixt Illescas, 1903—1986）')]),
        F('professional_roles', '建筑师',
          [('S0311', '西克斯特·伊列斯卡斯（Sixt Illescas, 1903—1986）')]),
        F('major_works', '本章未记具体作品',
          [('S0311', '西克斯特·伊列斯卡斯（Sixt Illescas, 1903—1986）')],
          state='not_found', scope='作品本章无据'),
        F('partnerships', 'GATCPAC 初创会员',
          [('S0310', 'GATCPAC的初创会员在1928年聚集在一起')]),
        F('research_boundary', '本章仅列名与生卒年',
          [('S0311', '西克斯特·伊列斯卡斯（Sixt Illescas, 1903—1986）')],
          state='not_found', scope='作品本章无据'),
    ],
    '伊列斯卡斯补完 GATCPAC 五人初创名单，本章对他无更多记录。', ''))

# ── 21. 费尔南达·加西亚·梅卡达 ────────────────
U_.append(U(
    'person', 'designer', 'subject',
    'person-garcia-mercadal-ch24',
    '费尔南达·加西亚·梅卡达',
    '1896—1986。马德里理性主义建筑师的领军人物，汉斯·珀尔茨希的门徒，勒·柯布西耶的仰慕者；后与 Rolaco-MAC 公司及设计师合作。原文名拼作 Fernandal García Mercadal。',
    [
        F('name_original', 'Fernando García Mercadal（原文拼作 Fernandal García Mercadal）',
          [('S0311', '费尔南达·加西亚（Fernandal García Mercadal, 1896—1986）')]),
        F('birth_death', '1896—1986',
          [('S0311', '费尔南达·加西亚（Fernandal García Mercadal, 1896—1986）')]),
        F('teachers', '汉斯·珀尔茨希（德国建筑师）',
          [('S0311', '他是德国建筑师汉斯·珀尔茨希（Hans Poelzig）的门徒')]),
        F('professional_roles', '建筑师',
          [('S0311', '是马德里理性主义建筑师中的领军人物')]),
        F('major_works', '马德里理性主义建筑（本章未列具体作品）',
          [('S0311', '费尔南达·加西亚（Fernandal García Mercadal, 1896—1986）是马德里理性主义建筑师中的领军人物')]),
        F('reception', '本章记其为柯布西耶的仰慕者',
          [('S0311', '同时也是勒·柯布西耶的仰慕者')]),
        F('attribution_note', '原文作「费尔南达·加西亚（Fernandal García Mercadal）」，通行拼法为 Fernando García Mercadal',
          [('S0311', '费尔南达·加西亚（Fernandal García Mercadal, 1896—1986）')]),
        F('research_boundary', '本章未记其具体作品与执业机构',
          [('S0311', '是马德里理性主义建筑师中的领军人物')],
          state='not_found', scope='作品本章无据'),
    ],
    '他让理性主义从巴塞罗那扩到马德里，本章以此说明西班牙现代主义并非单中心城市现象。', ''))

# ── 22. GATEPAC ────────────────
U_.append(U(
    'institution', 'association', 'actor',
    'institution-gatepac-ch24',
    '西班牙当代建筑进步建筑师和技工团（GATEPAC）',
    '1930 年建立，吸纳包括「巴塞罗那核心」在内的其他所有组织并沿用该名称，成为全国性团体。1931—1937 年出版《A.C.》杂志。',
    [
        F('official_name', 'Grupo de Artistas y Tecnicos Españoles para el Progreso de la Arquitectura Contemporanea（GATEPAC）',
          [('S0311', '简称GATEPAC')]),
        F('ownership_form', '全国性建筑师与技师团体',
          [('S0311', '1930年，一个自称“西班牙当代建筑进步建筑师和技工团”')]),
        F('founded', '1930 年',
          [('S0311', '1930年，一个自称“西班牙当代建筑进步建筑师和技工团”')]),
        F('locations', '西班牙（含马德里、巴塞罗那等核心）',
          [('S0311', '这个组织吸纳了包括“巴塞罗那核心”（Barcelona nucleus）在内的其他所有组织')]),
        F('succession', '吸纳 GATCPAC 等地方组织，成为全国统一团体',
          [('S0311', '这个组织吸纳了包括“巴塞罗那核心”（Barcelona nucleus）在内的其他所有组织，并沿用了这一名称')]),
        F('production_lines', '出版《A.C.》杂志；推动理性主义建筑与设计',
          [('S0312', '1931 年至 1937 年，GATEPAC 出版了一本重要杂志')]),
        F('research_boundary', '本章未记会员规模与解散时间',
          [('S0311', '1930年，一个自称“西班牙当代建筑进步建筑师和技工团”')],
          state='not_found', scope='会员与解散本章无据'),
    ],
    '从 GATCPAC 到 GATEPAC，名称的扩大（Catalanes → Españoles）标记了地方现代主义的全国化。', ''))

# ── 23. 《A.C.》杂志 ────────────────
U_.append(U(
    'publication', 'journal', 'subject',
    'publication-ac-documentos-ch24',
    '《A.C.：当代活动文献》',
    'GATEPAC 于 1931—1937 年出版的重要杂志，通过提倡建筑与设计领域最新的理性主义趋势，表现第二共和国焕然一新的开放性。形式当代，以大量精彩照片与照片组合为特色；原型为德国《新法兰克福》（Das Neue Frankfurt）。',
    [
        F('title_original', 'A.C.: Documentos de Actividad Contemporánea',
          [('S0312', '《A.C.: 当代活动文献》（A.C.: Documentos de Actividad Contemporánea）')]),
        F('publication_type', '建筑与设计杂志（团体机关刊）',
          [('S0312', 'GATEPAC 出版了一本重要杂志')]),
        F('year_range', '1931—1937 年',
          [('S0312', '1931 年至 1937 年，GATEPAC 出版了一本重要杂志')]),
        F('publisher', 'GATEPAC',
          [('S0312', '1931 年至 1937 年，GATEPAC 出版了一本重要杂志')]),
        F('contents', '理性主义建筑与设计的最新趋势；大量照片与照片组合',
          [('S0312', '这本杂志具有当代的形式，以大量精彩的照片和照片组合为特色')]),
        F('illustrations', '大量摄影与照片组合，形式当代',
          [('S0312', '以大量精彩的照片和照片组合为特色')]),
        F('editorial_stance', '以提倡最新理性主义趋势体现第二共和国的开放性',
          [('S0312', '这本杂志通过提倡建筑和设计领域最新的理性主义趋势来表现第二共和国焕然一新的开放性')]),
        F('research_boundary', '本章未记期数、印量与编辑名单；其原型为德国《新法兰克福》',
          [('S0312', '其原型是德国的《新法兰克福》（Das Neue Frankfurt）')],
          state='not_found', scope='期数与编辑本章无据'),
    ],
    '《A.C.》是把德国《新法兰克福》移植到西班牙的产物，其「照片组合」手法与瑞士的工业广告同源。', ''))

# ── 24. MIDVA 商店 ────────────────
U_.append(U(
    'institution', 'retailer', 'actor',
    'institution-midva-ch24',
    '「今日住所家具装饰」（MIDVA）商店',
    '巴塞罗那建筑师为给新建筑配上理性主义线条的家具而开设，出售构架简单、标准化的便宜家具。与苏黎世 wohnbedarf 一样也售卖进口产品，如布鲁尔、阿尔托的家具与索耐特椅子。',
    [
        F('official_name', 'Muebles y Decoración para la Vivienda Actual（MIDVA）',
          [('S0313', '他们开了一家名为“今日住所家具装饰”（Muebles y Decoración para la Vivienda Actual，简称MIDVA）的商店')]),
        F('ownership_form', '建筑师开设的零售商店',
          [('S0313', '为此，他们开了一家名为“今日住所家具装饰”')]),
        F('locations', '巴塞罗那',
          [('S0313', '巴塞罗那的建筑师认识到需要为他们正在设计的新建筑增添具有理性主义线条的家具')]),
        F('founders', '巴塞罗那的理性主义建筑师（本章未列名单）',
          [('S0313', '巴塞罗那的建筑师认识到需要为他们正在设计的新建筑增添具有理性主义线条的家具')]),
        F('production_lines', '构架简单、标准化的便宜家具；进口家具',
          [('S0313', '他们在那里出售构架简单、标准化的便宜家具')]),
        F('distribution', '自营商店；同时售卖布鲁尔、阿尔托与索耐特等进口产品',
          [('S0313', '他们也售卖进口产品，如马谢·布鲁尔和阿尔瓦·阿尔托的家具，还有索耐特（Thonet）的椅子')]),
        F('research_boundary', '本章未记其创立年、店址与经营年限',
          [('S0313', '为此，他们开了一家名为“今日住所家具装饰”')],
          state='not_found', scope='创立与经营本章无据'),
    ],
    'MIDVA 与苏黎世 wohnbedarf 被本章明确类比：两地都靠「零售＋进口」把现代家具送进住宅。', ''))

finish(DOC, 'batch-16', U_, B)

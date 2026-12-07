# -*- coding: utf-8 -*-
"""为第 27 章剩余未覆盖块写入逐条判定 coverage_notes。"""
import json

MANIFEST = 'sources/2026-design-history-ch27-dictatorships/manifest.json'

def note(block, reason):
    return {'block': block, 'decision': '不建卡', 'reason': reason}

notes = [
    # 结构与标题
    note('S0002', '章标题块「第 27 章 意大利、德国、苏联和葡萄牙 (1922 1940)」，属结构性标题，非知识元。'),
    note('S0181', '字母索引块「# A B C D E F G H I J K L M N O P Q R S T U V X Y Z」，属版式残片，非知识元。'),
    # 跨块残句（承接块已建卡）
    note('S0021', '段落前段「法西斯最重要的符号就是墨索里尼本人……还常出现穿『黑衣服』」，为跨块残句；其后半接 S0022，已由 publication-fascist-youth-ch27、culture-fascist-youth-balilla-ch27 及 person-benito-mussolini-ch27 承接。'),
    note('S0076', '段落前段「与布鲁诺·保罗组织的『德国应用艺术展』一样，七人组参展标志着双年展主题……为应用艺术的发展」，为跨块残句；其后半接 S0077，已由 publication-la-casa-bella-ch27、person-guido-marangoni-ch27 承接。'),
    note('S0112', '段落前段「意大利最具原创新性的消费产品是咖啡机……最可能是1905年由帕沃尼（La」，为跨块残句；其后半接 S0113，已由 person-alfonso-bialetti-ch27、work-moka-express-ch27 承接。'),
    note('S0253', '跨块残句「大西洋航空旅行的重点转向新型飞机的设计上。」，为 S0247 兴登堡飞艇段与 S0254 国民收音机段之间的过渡句，无独立知识元；飞艇已由 work-hindenburg-airship-ch27 承接。'),
    # 图注块
    note('S0038', '图注块「图 27.03：德佩罗和艾扎瑞，《德佩罗未来主义》，封面，1927 年」，属插图说明；实体已由 person-fortunato-depero-ch27、publication-futurist-ceramics-manifesto-ch27 承接。'),
    note('S0042', '图注块「图27.04：德佩罗，贝斯提尼、图米内利和特里尔出版社展厅，1927年」，属插图说明；展厅实体已由 institution-depero-casa-darte-ch27 等承接。'),
    note('S0047', '图注块「图27.05：图立诺·D.奥比索拉，未来主义陶罐，日期不详」，属插图说明；未来主义陶瓷主题已由 term-aeroceramics-ch27 等承接。'),
    note('S0052', '图注块「图 27.06：布鲁诺·莫那，《牛奶背心的诗》，封面，1937 年」，属插图说明；实体已由 work-milk-vest-poem-cover-ch27 承接。'),
    note('S0070', '图注块「图 27.07：吉奥·庞帝『考古漫步』带盖陶瓮，1925 年」，属插图说明；实体已由 person-gio-ponti-ch27 承接。'),
    note('S0089', '图注块「图27.09：朱赛普·特拉尼，法西斯大厦，马里奥·拉迪斯设计会议室壁画，1936年」，属插图说明；法西斯大厦主题已由 building-casa-fascista-ch27 承接。'),
    note('S0116', '图注块「图27.11：阿方索·比亚乐堤，摩卡壶，1933年」，属插图说明；实体已由 work-moka-express-ch27、person-alfonso-bialetti-ch27 承接。'),
    note('S0120', '图注块「图 27.12：巴利拉 650 收音机，1937 年」，属插图说明；巴利拉收音机已由 work-radio-balilla-ch27 承接。'),
    note('S0124', '图注块「图27.13：『弗诺拉』收音机，1939年」，属插图说明；收音机主题已由 work-phonola-radio-ch27 等承接。'),
    note('S0135', '图注块「图 27.14：马塞洛·杜多维奇，新款『巴利拉』汽车海报，1932 年」，属插图说明；实体已由 person-marcello-dudovich-ch27、work-fiat-508-balilla-ch27 承接。'),
    note('S0140', '图注块「图 27.15：丹特·吉奥科萨，菲亚特 500『米老鼠』汽车手册，1936 年」，属插图说明；实体已由 work-fiat-500-topolino-ch27、person-dante-giacosa-ch27 承接。'),
    note('S0151', '图注块「图 27.16：亚历山大·马尔凯蒂，萨沃亚-马尔凯蒂 S-55 飞船，1925 年」，属插图说明；实体已由 work-savoia-marchetti-s55-ch27、person-alessandro-marchetti-ch27 承接。'),
    note('S0170', '图注块「图 27.19：费德里克·塞涅卡，比托尼（Buitoni）海报，c. 1928」，属插图说明；实体已由 person-federico-seneca-ch27 承接。'),
    note('S0182', '图注块「图 27.20：布蒂和贝蒂瑞，『帕格尼尼』字体，1928年」，属插图说明；实体已由 term-paganini-type-ch27、person-raffaello-bertieri-ch27 承接。'),
    note('S0193', '图注块「图 27.21：德莱迪、罗西、帕拉卫拉，《坎普画报》封面，1933 年」，属插图说明；实体已由 publication-campo-grafico-ch27、person-attilio-rossi-ch27 承接。'),
    note('S0209', '图注块「图 27.23:《人民观察报》封面, 1932 年」，属插图说明；实体已由 publication-voelkischer-beobachter-ch27 承接。'),
    note('S0229', '图注块「图 27.25:『坦嫩博格』体, 广告, 1933 年」，属插图说明；坦嫩博格体已在 culture-nazi-typeface-revival-ch27 中论及。'),
    note('S0272', '图注块「图27.31：El.李茨斯基，印刷展目录，1928年」，属插图说明；实体已由 event-soviet-press-exhibition-cologne-1928-ch27 承接。'),
    note('S0275', '图注块「图 27.32：古斯塔夫·克卡西斯，《我们会为国家偿还煤炭债务》，海报，1930 年」，属插图说明；实体已由 person-gustav-klucis-ch27 承接。'),
    note('S0279', '图注块「图27.33：娜塔莉亚·皮纽斯，《集体农场的妇女有力量》，海报，1933年」，属插图说明；实体已由 person-natalia-pinus-ch27 承接。'),
    note('S0286', '图注块「图 27.34：罗德钦科，《建设中的苏联》『白海运河』封面，1933年」，属插图说明；实体已由 work-rodchenko-white-sea-canal-ch27 承接。'),
    note('S0307', '图注块「图27.37：2-3-2V火车，1938年」，属插图说明；苏联流线型火车已由 institution-kolomna-locomotive-ch27、idea-italian-streamlined-trains-ch27 等承接。'),
    note('S0325', '图注块「图27.40：艾莫瑞科·H.努内斯，ABC杂志封面，1923年」，属插图说明；实体已由 culture-portugal-first-republic-magazines-ch27 承接。'),
    note('S0333', '图注块「图 27.41：弗雷德·克罗多尔夫，在巴黎举办的葡萄牙殖民展海报，1937 年」，属插图说明；实体已由 person-fred-kradolfer-ch27 承接。'),
    note('S0337', '图注块「图 27.42：贝尔纳多·马克斯，《葡萄牙》，封面，1944 年」，属插图说明；该书与封面已在 institution-ferro-team-ch27 中论及。'),
    note('S0342', '图注块「图 27.43：葡萄牙世界博览会入口，1940 年」，属插图说明；实体已由 event-portugal-world-fair-1940-ch27 承接。'),
    # 文献综述与参考文献
    note('S0346', '文献综述块，介绍独裁政权设计研究文献（温迪·卡普兰《设计的现代性》等），属参考书目，非知识元。'),
    note('S0347', '文献综述块，列举意大利法西斯时期文化研究书目，属参考书目，非知识元。'),
    note('S0348', '文献综述块，列举意大利汽车与车身设计书目，属参考书目，非知识元。'),
    note('S0349', '文献综述块，列举奥利维蒂公司与三年展研究书目，属参考书目，非知识元。'),
    note('S0350', '文献综述块，列举意大利平面设计研究书目，属参考书目，非知识元。'),
    note('S0351', '文献综述块，列举第三帝国设计研究书目，属参考书目，非知识元。'),
    note('S0352', '文献综述块，列举苏联五年计划之后设计研究书目，属参考书目，非知识元。'),
    note('S0353', '文献综述块（承接 S0352），列举拉诺娃、李茨斯基等专著，属参考书目，非知识元。'),
    note('S0354', '文献综述块，列举葡萄牙两次世界大战之间设计研究书目，属参考书目，非知识元。'),
    note('S0411', '参考文献残条「1945. New York and London: Basic Books, 1972.」，属书目出版信息，非知识元。'),
    note('S0441', '参考文献残条「1960. London: Academy Editions, 1995.」，属书目出版信息，非知识元。'),
]

m = json.load(open(MANIFEST, encoding='utf-8'))
m['coverage_notes'] = notes
with open(MANIFEST, 'w', encoding='utf-8') as f:
    json.dump(m, f, ensure_ascii=False, indent=2)
print('written coverage_notes:', len(notes))

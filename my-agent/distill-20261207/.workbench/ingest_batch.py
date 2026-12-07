# -*- coding: utf-8 -*-
"""把 2026-12-04 上传的第 4、6–36 章逐章落进 sources/（raw.md + manifest.json），再调 pipeline ingest。

只做落库，不做蒸馏：raw.md 逐字节复制，manifest 只写可核实的书目字段。
第一卷 4–19 章的印刷章页未核，citation 只记到「第 N 章」，状态 partial，不编页码。
"""
import json
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
UP = pathlib.Path(r"C:\Users\PC\Documents\xwechat_files\wxid_vxsj6irhgybz22_7c63\msg\attach"
                  r"\926cd3da320cb6e05a2faed2d614b00e\2026-12\Rec\0408985224c15f76\F")

CN = "〇一二三四五六七八九"


def cn_num(n: int) -> str:
    if n < 10:
        return CN[n]
    if n < 20:
        return "十" + (CN[n % 10] if n % 10 else "")
    return CN[n // 10] + "十" + (CN[n % 10] if n % 10 else "")


# (章号, doc_id 尾段, 章题（不含「第 N 章」）, 上传文件相对路径, 卷)
CH = [
    (4, "medieval-europe-islam", "中世纪欧洲和伊斯兰世界（800—1200）", "0/4.md", 1),
    (6, "renaissance-ottoman", "欧洲文艺复兴与奥斯曼帝国（1200—1750）", "2/6.md", 1),
    (7, "cultural-encounters", "文化的交汇（1200—1750）", "3/7.md", 1),
    (8, "industrial-revolution", "欧洲与美国的工业革命（1750—1830）", "4/8.md", 1),
    (9, "exhibition-britain", "博览会时代：英国（1830—1900）", "5/9.md", 1),
    (10, "arts-and-crafts", "手工艺理想与艺术运动：英国及其他地区（1861—1915）", "6/10.md", 1),
    (11, "exhibition-europe", "博览会时代：英国之外的欧洲（1830—1900）", "7/11.md", 1),
    (12, "art-nouveau", "新艺术和装饰的冲动（1890—1914）", "8/12.md", 1),
    (13, "usa-1840-1900", "美国（1840—1900）",
     "9/MinerU_markdown_202612020057111_5d9c7a1e.md", 1),
    (14, "canada-australia-nz", "加拿大、澳大利亚和新西兰（1300—1900）",
     "10/MinerU_markdown_202612020058496_3255b8ed.md", 1),
    (15, "early-industrialization", "其他各个地区的初步工业化（1750—1900）",
     "11/MinerU_markdown_202612020058181_c2e20972.md", 1),
    (16, "asia-africa-preindustrial", "亚非地区及前工业化国家（1750—1900）", "12/16.md", 1),
    (17, "modern-design-1900-1917", "欧美现代设计（1900—1917）",
     "13/MinerU_markdown_202612020058805_580aaef9.md", 1),
    (18, "avant-garde", "先锋派的艺术与文学（1897—1918）",
     "14/MinerU_markdown_202612020059363_8b844fad.md", 1),
    (19, "wwi", "第一次世界大战（1914—1918）",
     "15/MinerU_markdown_202612020059836_9443e30b.md", 1),
    (20, "soviet-union", "苏联（1905—1928）", "16/20.md", 2),
    (21, "weimar-germany", "魏玛德国（1918—1933）",
     "17/MinerU_markdown_202612020100007_ce02a577.md", 2),
    (22, "france", "法国（1918—1939）",
     "18/MinerU_markdown_202612020100166_cdc28c8f.md", 2),
    (23, "britain", "英国（1918—1939）",
     "19/MinerU_markdown_202612020100854_1324bdf4.md", 2),
    (24, "western-southern-europe", "西欧与南欧（1900—1939）",
     "20/MinerU_markdown_202612020100138_d8fefc9d.md", 2),
    (25, "central-eastern-europe", "中欧和东欧（1900—1939）",
     "21/MinerU_markdown_202612020100016_13a514ec.md", 2),
    (26, "scandinavia", "斯堪的纳维亚（1917—1945）",
     "22/MinerU_markdown_202612020101086_3dd24d41.md", 2),
    (27, "dictatorships", "意大利、德国、苏联和葡萄牙（1922—1940）",
     "23/MinerU_markdown_202612020101708_86d53b71.md", 2),
    (28, "usa", "美国（1917—1941）",
     "24/MinerU_markdown_202612020101995_83a3ca43.md", 2),
    (29, "latin-america-a", "拉丁美洲：古巴、墨西哥和巴西（1900—1939）",
     "25/MinerU_markdown_202612020101461_3c26bc42.md", 2),
    (30, "latin-america-b", "拉丁美洲：智利、阿根廷、哥伦比亚、委内瑞拉和乌拉圭（1900—1939）",
     "26/30.md", 2),
    (31, "commonwealth", "英联邦国家：加拿大、澳大利亚和新西兰（1900—1939）",
     "27/MinerU_markdown_202612020101795_61d41960.md", 2),
    (32, "near-middle-east", "近东及中东地区（1900—1939）",
     "28/MinerU_markdown_202612020102283_31317bcc.md", 2),
    (33, "africa", "非洲（1900—1945）",
     "29/MinerU_markdown_202612020102339_80b5f9db.md", 2),
    (34, "asia-india-burma", "亚洲：印度、缅甸及其他地区（1900—1945）",
     "30/MinerU_markdown_202612020102743_79073a17.md", 2),
    (35, "asia-china-siam", "亚洲：中国和暹罗（1900—1939）",
     "31/MinerU_markdown_202612020102615_e0e99b6d.md", 2),
    (36, "asia-japan", "亚洲：日本（1900—1937）",
     "32/MinerU_markdown_202612020102892_1dfd59de.md", 2),
]

VOL = {
    1: {"vol": 1, "title": "史前时代至一战", "isbn": "9787558045196"},
    2: {"vol": 2, "title": "一战至二战", "isbn": "9787558045202"},
}
AUTHORS, BOOK, TRANS, PLACE, PUB, YEAR = "维克多·马格林", "世界设计史", "王树良等", "南京", "江苏凤凰美术出版社", "2020"

# 第二卷章页：registry/books.yaml 已登记（取自纸质目录页）
PAGES = {
    20: (19, 52), 21: (53, 96), 22: (97, 130), 23: (131, 170), 24: (171, 242),
    25: (243, 312), 26: (313, 344), 27: (345, 414), 28: (415, 512), 29: (513, 576),
    30: (577, 620), 31: (621, 692), 32: (693, 772), 33: (773, 818), 34: (819, 848),
    35: (849, 880), 36: (881, 930),
}


def citation(no: int, vol: int) -> tuple[str, str]:
    head = f"{AUTHORS}. 《{BOOK}》第 {vol} 卷：{VOL[vol]['title']}. {TRANS}译. {PLACE}: {PUB}, {YEAR}: "
    if no in PAGES:
        a, b = PAGES[no]
        return head + f"{a:03d}–{b:03d}.", "complete"
    return head + f"第 {no} 章.", "partial"


def main() -> int:
    src_root = ROOT / "sources"
    done = []
    for no, slug, title, rel, vol in CH:
        doc = f"2026-design-history-ch{no:02d}-{slug}"
        d = src_root / doc
        d.mkdir(parents=True, exist_ok=True)
        raw = d / "raw.md"
        if not raw.exists():
            shutil.copyfile(UP / rel, raw)      # 逐字节，不做换行转换
        cite, status = citation(no, vol)
        man = {
            "doc_id": doc,
            "doc_type": "book-chapter",
            "title": f"第{cn_num(no)}章 {title}",
            "citation": cite,
            "citation_status": status,
            "citation_note": (
                "章页取自 registry/books.yaml（纸质目录页），与 `pipeline.py cite` 同源。"
                if status == "complete" else
                "章页未核：本次上传的是章节文本（MinerU 转出），未含印刷页码；"
                "书目表第一卷只登记到第 2 章（031–040、041–060）。书目串先记到章，页码待补。"
            ),
            "source_file": rel.split("/")[-1],
            "source_batch": "2026-12-04 upload F/" + rel.split("/")[0],
        }
        mp = d / "manifest.json"
        if mp.exists():
            man.update({k: v for k, v in json.loads(mp.read_text(encoding="utf-8")).items()
                        if k in ("raw_sha1", "chars", "blocks", "ingested")})
        mp.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
        r = subprocess.run([sys.executable, "tools/pipeline.py", "ingest", "--doc", doc],
                           cwd=ROOT, capture_output=True, text=True)
        line = (r.stdout or r.stderr).strip().splitlines()[0] if (r.stdout or r.stderr) else ""
        print(f"{no:>2} {doc}: {line}")
        done.append((no, doc, man["title"]))
    print(f"共 {len(done)} 章")
    return 0


if __name__ == "__main__":
    sys.exit(main())

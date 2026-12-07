import json, re, os, sys
from collections import Counter
sys.path.insert(0, 'tools')
import pipeline as P
from pathlib import Path

DOCS = ['2026-design-history-ch03-classical-byzantine', '2026-design-history-ch04-medieval-europe-islam',
        '2026-design-history-ch05-asia-africa-americas', '2026-design-history-ch29-latin-america-a',
        '2026-design-history-ch30-latin-america-b', '2026-design-history-ch31-commonwealth',
        '2026-design-history-ch32-near-middle-east', '2026-design-history-ch33-africa',
        '2026-design-history-ch34-asia-india-burma', '2026-design-history-ch35-asia-china-siam',
        '2026-design-history-ch36-asia-japan', '2026-design-history-ch37-wwii']
SKIP = {'参考文献', '文献综述', '著作', '论文', '网络资料', '索引', '致谢'}
FOREIGN = [(0x0600, 0x06FF), (0x0750, 0x077F), (0x0980, 0x09FF), (0x0400, 0x04FF),
           (0x0900, 0x097F), (0x0590, 0x05FF), (0x0E00, 0x0E7F)]
BIB = re.compile(r'我参考|我查阅|参考书目|参考文献|资料来源|以下资料|文献综述|书籍和文章|文章《|专著|论文|资料十分丰富|材料数量极多')
ALIEN = re.compile(r'^\s*1?\s*[.、]?\s*2017\s*年[，,].{0,20}公司')
g = P.load_grammar()
rx = P.cite_regex(g)


def fr(t):
    return sum(1 for c in t if any(a <= ord(c) <= b for a, b in FOREIGN)) / max(len(t), 1)


def cjk(t):
    return sum(1 for c in t if '\u4e00' <= c <= '\u9fff') / max(len(t), 1)


def clip(t, n=32):
    s = ' '.join(t.split())
    return s[:n] + ('…' if len(s) > n else '')


def classify(b, usage):
    t = b['text'].strip()
    flat = ''.join(t.split())
    sec = (b.get('section') or '').strip()
    if b['kind'] == 'heading':
        return 'heading', '不建卡', f'结构性标题「{clip(t)}」是版式分隔，不是知识元，按全库惯例不建卡。'
    if re.match(r'^第\s*\d+\s*章', t):
        return 'chapter', '不建卡', f'章题行「{clip(t)}」为版式标题（与目录重复），非知识元；本章内容由各节卡片承接，按全库惯例不建卡。'
    if ALIEN.search(t):
        return 'alien', '不建卡', f'该块「{clip(t)}」不是本书正文，属 PDF 转换时混入的其他文档文字（2017 年公司财务/公告口径），与设计史无关，不建卡；已在判定记录中标明，待回溯 PDF 源剔除。'
    if re.match(r'^\*?图\s*\d', flat) or ('版权' in t[:90] and b['chars'] < 220):
        return 'figure', '不建卡', f'图注/版权署名块「{clip(t)}」属插图说明与图片来源，非知识元；图中实物由正文卡片承接，按全库惯例不建卡。'
    if '版权信息' in t[:80]:
        return 'credit', '不建卡', f'版权署名块「{clip(t)}」属图片使用声明，非知识元，按全库惯例不建卡。'
    if re.match(r'^\s*[\u2460-\u2469]', t):
        return 'footnote', '不建卡', f'译者脚注「{clip(t)}」是对正文名词的注释，属译者/编者附加文字，非本书正文知识元，按全库惯例不建卡。'
    if sec in SKIP:
        return 'bib', '不建卡', f'文献综述/书目节记「{clip(t)}」是作者的征引说明，不是本书正文的知识元；本库只从正文取证，按全库惯例不建卡。'
    if fr(t) > 0.15:
        return 'garbage', '暂缓精蒸馏', f'该块 OCR 识别错乱（阿拉伯文/希伯来文混排乱码，仅「{clip(t,20)}」处可辨），无法逐字核读取证；暂不建卡，待重新识别后再判。此为「暂缓」而非「不建卡」，不视为内容无关。'
    if re.search(r'Press|University|Publications|Washington|London:|New York:', t) and b['chars'] < 220:
        return 'bib', '不建卡', f'文献条目残句「{clip(t)}」是参考书目的出版信息（出版社/出版地），非正文知识元，按全库惯例不建卡。'
    latin = [c for c in t if c.isascii() and c.isalpha()]
    if len(latin) >= 8 and cjk(t) < 0.05:
        return 'plate', '不建卡', f'封面/版式残片「{clip(t)}」为刊物封面字样或印刷版式，非知识元，按全库惯例不建卡。'
    if BIB.search(t):
        return 'bib', '不建卡', f'文献注记「{clip(t)}」是作者对参考书目的说明，不是正文知识元；本库只从正文取证，按全库惯例不建卡。'
    if b['chars'] < 120 and t[-1] not in '。！？…”」』）)':
        nbrs = [f'S{int(b["id"][1:]) + k:04d}' for k in (-1, 1)]
        hit = [n for n in nbrs if n in usage]
        if hit:
            return 'fragment', '不建卡', f'跨页断句残段「{clip(t)}」（句首或句尾被截断），不成独立知识元；其内容由相邻已引块 {hit[0]} 承接，按全库惯例不建卡。'
        return 'fragment', '暂缓精蒸馏', f'跨页断句残段「{clip(t)}」（句首或句尾被截断），不成独立知识元，但相邻块未被引用、无法确认已承接；暂缓，待补查上下文。'
    return 'para', '暂缓精蒸馏', f'该块「{clip(t)}」在本章粗卡密度下未单独建卡（只按主题覆盖）；此为「暂缓精蒸馏」而非「不建卡」，不视为无关，留待细卡补做。'


def main(write=False):
    total = Counter()
    plans = {}
    for doc in DOCS:
        blocks = P.read_jsonl(P.block_file(Path('sources'), doc))
        usage = set()
        for p in sorted(Path('cards').rglob('*.md')):
            fmd, _ = P.adapt.parse_card(p)
            if (fmd.get('sources') or [{}])[0].get('doc_id') != doc:
                continue
            for _, bid, _ in rx.findall(p.read_text(encoding='utf-8')):
                usage.add(bid)
        NOISE = ('figure', 'credit', 'bibliography')
        den = [b for b in blocks if b['chars'] >= 20 and b['kind'] not in NOISE]
        un = [b for b in den if b['id'] not in usage]
        notes = []
        for b in un:
            k, dec, why = classify(b, usage)
            notes.append({'block': b['id'], 'decision': dec, 'reason': why})
            total[k] += 1
        plans[doc] = notes
        print(f"{doc.split('history-')[1]:<28} {len(notes):>3} 条  {dict(Counter(n['decision'] for n in notes))}")
    print('TOTAL', sum(total.values()), dict(total))
    print('decisions', Counter(n['decision'] for doc in plans.values() for n in doc))
    if write:
        for doc, notes in plans.items():
            mp = Path('sources') / doc / 'manifest.json'
            m = json.loads(mp.read_text(encoding='utf-8'))
            old = m.get('coverage_notes') or []
            have = {n.get('block') for n in old if isinstance(n, dict)}
            merged = old + [n for n in notes if n['block'] not in have]
            m['coverage_notes'] = merged
            tmp = str(mp) + '.tmp'
            with open(tmp, 'w', encoding='utf-8') as f:
                json.dump(m, f, ensure_ascii=False, indent=2)
                f.write('\n')
            os.replace(tmp, mp)
            print('written', doc, len(merged))


if __name__ == '__main__':
    main(write='--write' in sys.argv)

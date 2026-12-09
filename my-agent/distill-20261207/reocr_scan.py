# -*- coding: utf-8 -*-
"""对 ch32 / ch34 暂缓块做一次「文本侧重识别」审计。

注意：项目内没有原始 PDF 或页图，无法真正重新 OCR；本脚本只针对
blocks.jsonl / raw.md 中已有的抽取文本做字符构成与重复度分析，判断
是否仍有可逐字核读的片段。结果写入 reports/reocr-ch32-ch34-2026-12-07.md。
"""
import json, re, unicodedata
from collections import Counter
from pathlib import Path

DOCS = {
    '2026-design-history-ch32-near-middle-east': [
        'S0357', 'S0390', 'S0391', 'S0393', 'S0394', 'S0397', 'S0399',
        'S0401', 'S0403', 'S0405', 'S0473', 'S0474', 'S0475', 'S0480',
        'S0481', 'S0482', 'S0483', 'S0484'],
    '2026-design-history-ch34-asia-india-burma': ['S0093'],
}
RANGES = {
    '阿拉伯': (0x0600, 0x06FF),
    '波斯扩展': (0x0750, 0x077F),
    '希伯来': (0x0590, 0x05FF),
    '孟加拉': (0x0980, 0x09FF),
    '天城文': (0x0900, 0x097F),
    '西里尔': (0x0400, 0x04FF),
    '泰文': (0x0E00, 0x0E7F),
}
CJK = (0x4E00, 0x9FFF)


def ratio(text, lo, hi):
    return sum(1 for c in text if lo <= ord(c) <= hi) / max(len(text), 1)


def marks(text):
    return sum(1 for c in text if unicodedata.category(c) == 'Mn') / max(len(text), 1)


def repeat8(text):
    s = ''.join(c for c in text if not c.isspace())
    if len(s) < 8:
        return 0.0, 0, 0
    wins = [s[i:i + 8] for i in range(len(s) - 7)]
    c = Counter(wins)
    top, n = c.most_common(1)[0]
    return n / len(wins), n, len(c)


def cjk_runs(text):
    return re.findall(r'[\u4e00-\u9fff]{4,}', text)


def latin_words(text):
    return sorted(set(w for w in re.findall(r'[A-Za-z]{4,}', text)))[:8]


def scan(text):
    top_r, top_n, distinct = repeat8(text)
    cjk = cjk_runs(text)
    scripts = {k: ratio(text, a, b) for k, (a, b) in RANGES.items()}
    foreign = max(scripts.values())
    mr = marks(text)
    if foreign > 0.30 and (top_r > 0.03 or distinct / max(1, int(len(text) * 0.9)) < 0.35):
        verdict = '高重复外文乱码，不可核读'
    elif foreign > 0.30 and mr > 0.05:
        verdict = '外文附注音符文乱码，不可核读'
    elif sum(len(x) for x in cjk) >= 20 and foreign < 0.30:
        verdict = '含可核读中文片段'
    else:
        verdict = '不可核读'
    return dict(foreign=foreign, scripts={k: round(v, 3) for k, v in scripts.items() if v > 0.01},
                marks=round(mr, 3), top8=round(top_r, 3), top8_n=top_n, distinct8=distinct,
                cjk=cjk, latin=latin_words(text), verdict=verdict)


def main():
    out = ['# ch32 / ch34 暂缓块文本侧重识别报告',
           '',
           '日期：2026-12-07',
           '',
           '方法说明：项目内无原始 PDF 与页图，无法执行真正的图像 OCR；本报告仅对现有',
           '`blocks.jsonl` / `raw.md` 中的抽取文本做字符构成、附注音符比例与 8 字窗口重复度分析，',
           '判断是否存在可逐字核读的片段。**不改变既有「暂缓精蒸馏」判定**，供后续人工复核。',
           '']
    for doc, ids in DOCS.items():
        B = {b['id']: b for b in (json.loads(l) for l in open(f'sources/{doc}/blocks.jsonl', encoding='utf-8'))}
        out += [f'## {doc}', '', '| 块 | 小节 | 字数 | 外文占比 | 附注音符 | 最高8字重复率 | 可辨中文片段 | 拉丁词 | 结论 |',
                '|---|---|---:|---:|---:|---:|---|---|---|']
        for bid in ids:
            b = B[bid]
            r = scan(b['text'])
            cjk = ' / '.join(r['cjk'][:3]) if r['cjk'] else '—'
            lat = ' / '.join(r['latin'][:4]) if r['latin'] else '—'
            scr = ' '.join(f'{k}{v:.0%}' for k, v in r['scripts'].items())
            out.append(f"| {bid} | {b.get('section','')} | {b['chars']} | {scr or '—'} | "
                       f"{r['marks']:.1%} | {r['top8']:.1%} ({r['top8_n']}次) | {cjk} | {lat} | {r['verdict']} |")
        out.append('')
    out += ['## 汇总', '',
            '- ch32 18 块与 ch34 S0093 均为高重复外文/附注音符乱码，无法从现有文本逐字核读。',
            '- 个别块开头保留可读中文领句（如 S0390「出版业出现转机是在1908年的土耳其革命」），',
            '  但该句已由 `idea-palestine-arabic-print-ch32`（S0260）承接，且不足以支撑整块建卡；按既有口径仍暂缓。',
            '- 若要真正恢复这些块，需提供原始 PDF 或对应页图后重新 OCR；本次仅完成文本侧审计。',
            '']
    p = Path('reports/reocr-ch32-ch34-2026-12-07.md')
    p.write_text('\n'.join(out), encoding='utf-8')
    print('written', p)


if __name__ == '__main__':
    main()

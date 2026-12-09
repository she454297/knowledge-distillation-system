# -*- coding: utf-8 -*-
"""为 ch10–ch20 旧版 coverage_notes 补 decision / reason 字段。

旧记录的 note 已逐块写明「不另建卡 / 不立知识元 / 图注 / 文献综述 / OCR 噪声」等理由，
本脚本不改判定、不删原文，只把 note 复制为 reason 并统一补 decision=不建卡，
使其与 2026-12-07 补齐的 12 个粗卡章使用同一字段结构（block / decision / reason）。
"""
import json
from collections import Counter
from pathlib import Path

DOCS = [
    '2026-design-history-ch10-arts-and-crafts',
    '2026-design-history-ch11-exhibition-europe',
    '2026-design-history-ch12-art-nouveau',
    '2026-design-history-ch13-usa-1840-1900',
    '2026-design-history-ch14-canada-australia-nz',
    '2026-design-history-ch15-early-industrialization',
    '2026-design-history-ch16-asia-africa-preindustrial',
    '2026-design-history-ch17-modern-design-1900-1917',
    '2026-design-history-ch18-avant-garde',
    '2026-design-history-ch19-wwi',
    '2026-design-history-ch20-soviet-union',
]

total = Counter()
for doc in DOCS:
    p = Path('sources') / doc / 'manifest.json'
    m = json.loads(p.read_text(encoding='utf-8'))
    changed = 0
    for n in m.get('coverage_notes', []):
        if 'decision' in n:
            continue
        note = n.get('note') or ''
        n['decision'] = '不建卡'
        n['reason'] = note
        changed += 1
        total['不建卡'] += 1
    tmp = str(p) + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')
    tmp_path = Path(tmp)
    tmp_path.replace(p)
    print(f'{doc:<45} 补 {changed:>3} 条')
print('TOTAL', dict(total))

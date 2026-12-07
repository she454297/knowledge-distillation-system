# -*- coding: utf-8 -*-
"""按 id 从某批次取单元，走临时来源目录单独 compose，避免与已落卡冲突。

用法：python _fixrun.py <doc> <batch> <id1> [id2 ...]
"""
import json, shutil, sys, subprocess
from pathlib import Path

doc, batch = sys.argv[1], sys.argv[2]
ids = set(sys.argv[3:])
src = Path('sources') / doc
d = Path('_fix') / doc
(d / 'extract').mkdir(parents=True, exist_ok=True)
shutil.copy(src / 'blocks.jsonl', d / 'blocks.jsonl')
if (src / 'manifest.json').exists():
    shutil.copy(src / 'manifest.json', d / 'manifest.json')
data = json.load(open(src / 'extract' / f'{batch}.json', encoding='utf-8'))
us = [u for u in data['units'] if u['id'] in ids]
missing = ids - {u['id'] for u in us}
if missing:
    print('缺单元：', missing)
json.dump({'doc_id': doc, 'batch': batch, 'units': us},
          open(d / 'extract' / f'{batch}.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('取出', len(us), '个单元')
r = subprocess.run([sys.executable, 'tools/pipeline.py', 'compose', '--doc', doc,
                    '--sources', '_fix', '--batch', batch, '--out', 'cards'],
                   capture_output=True, text=True, encoding='utf-8')
print(r.stdout[-1200:])

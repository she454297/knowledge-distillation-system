# -*- coding: utf-8 -*-
"""知识蒸馏目录完整性检查：结构、章节、卡片、单元、块、判定、解析错误。

输出 reports/integrity-2026-12-07.md。只读，不修改任何既有文件。
"""
import json, os, sys, re
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path('.')
sys.path.insert(0, 'tools')
import pipeline as P

TODAY = '2026-12-07'
lines = []
def L(s=''):
    lines.append(str(s))

# ── 1 顶层结构 ──
need_dirs = ['cards', 'sources', 'registry', 'tools', 'reports', 'graph', 'templates', 'fixtures', 'generated', 'sources-dryrun']
need_files = ['README.md']
L('## 1. 顶层结构')
for d in need_dirs:
    ok = (ROOT / d).is_dir()
    L(f'- `{d}/`：{"存在" if ok else "**缺失**"}')
for f in need_files:
    ok = (ROOT / f).is_file()
    L(f'- `{f}`：{"存在" if ok else "**缺失**"}')

# ── 2 章节与源文件 ──
src = ROOT / 'sources'
docs = sorted(p.name for p in src.iterdir() if p.is_dir() and not p.name.startswith('_'))
L('')
L('## 2. 章节源文件')
L(f'- 章节目录数：**{len(docs)}**（ch01–ch37 预期 37）')
missing = []
required = ['blocks.jsonl', 'raw.md', 'manifest.json']
for d in docs:
    for f in required:
        if not (src / d / f).exists():
            missing.append(f'{d}/{f}')
L(f'- 必需文件缺失：**{len(missing)}**' + ('：' + '、'.join(missing[:20]) if missing else ''))
no_gen = [d for d in docs if not (src / d / 'generated.jsonl').exists()]
L(f'- 缺 `generated.jsonl`：**{len(no_gen)}**' + ('：' + '、'.join(no_gen) if no_gen else ''))
no_extract = [d for d in docs if not (src / d / 'extract').is_dir()]
L(f'- 缺 `extract/`：**{len(no_extract)}**' + ('：' + '、'.join(no_extract) if no_extract else ''))

# ── 3 卡片 ──
card_files = sorted((ROOT / 'cards').rglob('*.md'))
card_ids = []
card_doc = Counter()
bad_card = []
for p in card_files:
    try:
        fm, _ = P.adapt.parse_card(p)
    except Exception as e:
        bad_card.append((str(p), str(e)[:80]))
        continue
    cid = (fm.get('id') or '').strip()
    card_ids.append(cid)
    srcs = fm.get('sources') or [{}]
    card_doc[(srcs[0] or {}).get('doc_id')] += 1
dup_card = [k for k, v in Counter(card_ids).items() if v > 1]
L('')
L('## 3. 卡片')
L(f'- 卡片文件：**{len(card_files)}**；id 唯一数：**{len(set(card_ids))}**；重复 id：**{len(dup_card)}**')
L(f'- frontmatter 解析失败：**{len(bad_card)}**' + ('：' + str(bad_card[:5]) if bad_card else ''))
L(f'- 卡片涉及章节：**{len([k for k in card_doc if k])}**；无 doc_id 卡片：**{card_doc.get(None, 0)}**')
orphan_doc = sorted(set(card_doc) - set(docs) - {None})
L(f'- 卡片引用了不存在的章节：**{len(orphan_doc)}**' + ('：' + str(orphan_doc) if orphan_doc else ''))

# ── 4 单元与块 ──
gen_lines = 0
gen_ids = []
for d in docs:
    p = src / d / 'generated.jsonl'
    if not p.exists():
        continue
    for line in p.read_text(encoding='utf-8').splitlines():
        if not line.strip():
            continue
        gen_lines += 1
        try:
            gen_ids.append(json.loads(line).get('id'))
        except Exception:
            pass
extract_units = 0
extract_batches = 0
for p in (src).rglob('extract/*.json'):
    try:
        data = json.loads(p.read_text(encoding='utf-8'))
        extract_batches += 1
        extract_units += len(data.get('units') or [])
    except Exception:
        pass
blocks = 0
for d in docs:
    p = src / d / 'blocks.jsonl'
    if p.exists():
        blocks += sum(1 for line in p.read_text(encoding='utf-8').splitlines() if line.strip())
L('')
L('## 4. 单元 / 块 / 批次')
L(f'- 块总数：**{blocks}**')
L(f'- `generated.jsonl` 单元：**{gen_lines}** 行 / **{len(set(gen_ids))}** 个唯一 id')
L(f'- `extract/batch-*.json`：**{extract_batches}** 批 / **{extract_units}** 单元')
L(f'- 卡片 ↔ 生成单元：卡片 {len(card_files)}，生成单元 {gen_lines}，差 **{len(card_files) - gen_lines}**（账本另计）')
only_card = sorted(set(card_ids) - set(gen_ids))
only_gen = sorted(set(gen_ids) - set(card_ids))
L(f'- 有卡无生成单元：**{len(only_card)}**' + ('：' + str(only_card[:5]) if only_card else ''))
L(f'- 有生成单元无卡：**{len(only_gen)}**' + ('：' + str(only_gen[:5]) if only_gen else ''))

# ── 4b 生成账本 ──
ledger = {}
for p in src.glob('*/generated.jsonl'):
    for r in P.read_jsonl(p):
        if r.get('card'):
            ledger[r['card']] = r
no_ledger = sorted(P.rel_key(p) for p in card_files if P.rel_key(p) not in ledger)
ghost_ledger = sorted(set(ledger) - {P.rel_key(p) for p in card_files})
L('')
L('## 4b. generated.jsonl 账本')
L(f'- 账本记录：**{len(ledger)}**；卡片：**{len(card_files)}**')
L(f'- 有卡无账本：**{len(no_ledger)}**' + ('：' + str(no_ledger[:5]) if no_ledger else ''))
L(f'- 有账本无卡：**{len(ghost_ledger)}**' + ('：' + str(ghost_ledger[:5]) if ghost_ledger else ''))

# ── 5 判定记录 ──
notes = 0
no_block = 0
no_decision = 0
dec = Counter()
for d in docs:
    m = json.loads((src / d / 'manifest.json').read_text(encoding='utf-8'))
    for n in m.get('coverage_notes') or []:
        notes += 1
        if not n.get('block'):
            no_block += 1
        if not n.get('decision'):
            no_decision += 1
        dec[n.get('decision')] += 1
L('')
L('## 5. coverage_notes 判定')
L(f'- 判定总数：**{notes}**；缺 block：**{no_block}**；缺 decision：**{no_decision}**')
L('- 分布：' + '、'.join(f'{k} {v}' for k, v in dec.most_common()))

# ── 6 解析错误 / 空文件 ──
json_err = []
yaml_err = []
zero = []
for p in ROOT.rglob('*'):
    if not p.is_file():
        continue
    s = str(p)
    if '.workbench' in s or '__pycache__' in s:
        continue
    if p.stat().st_size == 0:
        zero.append(s)
    if p.suffix == '.json':
        try:
            json.loads(p.read_text(encoding='utf-8'))
        except Exception as e:
            json_err.append((s, str(e)[:60]))
    elif p.suffix == '.jsonl':
        for i, line in enumerate(p.read_text(encoding='utf-8').splitlines(), 1):
            if not line.strip():
                continue
            try:
                json.loads(line)
            except Exception as e:
                json_err.append((f'{s}:{i}', str(e)[:60]))
    elif p.suffix in ('.yaml', '.yml'):
        try:
            yaml.safe_load(p.read_text(encoding='utf-8'))
        except Exception as e:
            yaml_err.append((s, str(e)[:60]))
L('')
L('## 6. 解析与空文件')
L(f'- JSON / JSONL 解析错误：**{len(json_err)}**' + ('：' + str(json_err[:5]) if json_err else ''))
L(f'- YAML 解析错误：**{len(yaml_err)}**' + ('：' + str(yaml_err[:5]) if yaml_err else ''))
L(f'- 零字节文件：**{len(zero)}**（rejects.jsonl 与 .gitkeep 属正常）')
L('  - ' + '、'.join(Path(z).name for z in zero[:12]))

# ── 7 报告 ──
reports = sorted((ROOT / 'reports').glob('*'))
L('')
L('## 7. 报告')
L(f'- `reports/` 文件：**{len(reports)}**')

L('')
L('## 8. 结论')
problems = len(missing) + len(no_gen) + len(no_extract) + len(bad_card) + len(dup_card) + len(orphan_doc) + no_block + no_decision + len(json_err) + len(yaml_err) + len(no_ledger) + len(ghost_ledger)
L(f'- 结构性问题合计：**{problems}**')
if problems == 0:
    L('- 结论：知识蒸馏文件结构完整，章节、卡片、单元、判定与解析均无缺失。')

out = ROOT / 'reports' / f'integrity-{TODAY}.md'
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
print('written', out)
print('\n'.join(lines[-14:]))

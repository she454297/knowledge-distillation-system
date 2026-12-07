# -*- coding: utf-8 -*-
"""为第 28 章 152 个未覆盖块写入逐条判定 coverage_notes。

口径（2026-12-06，用户指示「剩下的内容暂时不需要精细蒸馏」）：
- 图注 / 结构标题 / 字体样本版式残片 / 文献综述与参考书目：按全库惯例判「不建卡」，
  这些不是知识元，与是否继续精蒸馏无关。
- 其余 106 个有效正文块：判「暂缓精蒸馏」。它们是真实可提取的知识元，
  只是按本次用户指示暂时不精蒸馏，留待后续补做；**绝不写成「不建卡/无关」**，
  否则就是把「没做」伪装成「判定过」，正是本系统反编造机制要拦的假绿。
"""
import json
import re

MANIFEST = 'sources/2026-design-history-ch28-usa/manifest.json'
UNCOVERED = 'ch28_uncited.json'          # 由 audit 口径重算出的 152 块


def note(block, decision, reason):
    return {'block': block, 'decision': decision, 'reason': reason}


def classify(b):
    bid, kind, t = b['id'], b['kind'], b['text'].strip()
    n = int(bid[1:])
    head = t.replace('\n', ' ')[:30]

    # 1) 结构标题与字体样本版式残片（OCR 断页掉队的字号/字符集样例）
    if kind == 'heading' or bid in {'S0454', 'S0455', 'S0456', 'S0459',
                                    'S0460', 'S0461', 'S0462'}:
        return note(bid, '不建卡',
                    f'结构性标题或字体样本册的版式残片（OCR 断页掉队的字号/字符集样例）「{head}」，'
                    f'非知识元，按全库惯例不建卡。')
    # 2) 图注块（含版权署名）
    if re.match(r'^图\s*28', t):
        return note(bid, '不建卡',
                    f'图注块「{head}」，属插图说明与版权署名，非知识元；'
                    f'对应实体已由正文卡片承接，按全库惯例不建卡。')
    # 3) 文献综述 / 参考书目区
    if 497 <= n <= 514:
        return note(bid, '不建卡',
                    f'文献综述与参考书目块「{head}」，属二次文献罗列，'
                    f'非知识元，按全库惯例不建卡（与第 27 章同口径）。')
    # 4) 其余有效正文：真实可提取，但按用户指示暂缓
    return note(bid, '暂缓精蒸馏',
                f'本章余下有效正文「{head}」，含可提取知识元；按用户 2026-12-06 指示'
                f'「剩下的内容暂时不需要精细蒸馏」，本块暂不精蒸馏，留待后续按细卡密度补蒸馏。'
                f'此为「暂缓」而非「不建卡」，不得据此认定该块已判定为无关。')


uncovered = json.load(open(UNCOVERED, encoding='utf-8'))
notes = [classify(b) for b in uncovered]

from collections import Counter
print('判定分布:', dict(Counter(x['decision'] for x in notes)))

m = json.load(open(MANIFEST, encoding='utf-8'))
m['coverage_notes'] = notes
# 记录本次同步的口径，供后续会话回查，避免把「暂缓」误读成「已收尾」
m['distillation_state'] = {
    'status': 'partially_distilled',
    'as_of': '2026-12-06',
    'fine_distilled': 'batch-01..batch-38，353 张卡，全部经 compose 四闸落卡',
    'parked_by_user': 'S0380 起及若干散块的余下有效正文暂不精蒸馏',
    'note': 'coverage_notes 中「暂缓精蒸馏」不是「不建卡」；恢复正常精蒸馏时须从这些块继续补卡。',
}
with open(MANIFEST, 'w', encoding='utf-8') as f:
    json.dump(m, f, ensure_ascii=False, indent=2)
print('written coverage_notes:', len(notes))

# -*- coding: utf-8 -*-
from genlib import G, idea, work, save

DOC = '2026-design-history-ch03-classical-byzantine'
g = G(DOC)

B9 = [
 idea(g, 'batch-09', 'idea-slave-craftsmen-ch03', '奴隶工匠与师徒传承',
      '希腊大多数工匠是奴隶或被解放的奴隶，技艺通过家族长辈或主人传授；对技艺的蔑视掩盖了希腊人对执矛人、帕特农神庙这类作品的骄傲。',
      [('S0005', '大多数工匠都是奴隶或者被解放的奴隶'), ('S0005', '帕特农神庙（Parthenon）')],
      keys=['idea_statement', 'context']),
 idea(g, 'batch-09', 'idea-mold-traces-daily-life-ch03', '日常器物中的早期生产技术痕迹',
      '罗马人日常生活留下早期生产技术的痕迹，例如铸造家用锡器的黏土模具与铸造开放式船只的石头模具。',
      [('S0044', '在罗马人的日常生活中可以发现一系列早期生产技术的痕迹')],
      keys=['idea_statement']),
 idea(g, 'batch-09', 'idea-pleasing-motifs-ch03', '以愉悦图案取代神话叙事',
      '波特兰花瓶画面虽带神话色彩但人物不具特定性，不像希腊陶器表现特定神话；罗马人倾向以令人愉悦的图案或赞美帝王的政治故事取而代之。',
      [('S0055', '虽然这个画面带有神话色彩'), ('S0055', '罗马人倾向于用令人愉悦的图案来代替这些神话故事')],
      keys=['idea_statement', 'context']),
]

save(g, 'batch-09', B9)

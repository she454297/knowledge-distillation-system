# 知识蒸馏系统：当前运行入口

本目录 my-agent 是 15 类设计史工作库；旁边 COPYS 是另一套 8 类空数据模板，不能直接作为本库后端。上层搭建手册是设计参考，不等于当前完成度。

## Windows 快速运行

在本目录打开 PowerShell：

~~~powershell
.\run.ps1 test
.\run.ps1 check
.\run.ps1 release
~~~

check 是维护检查，允许诚实保留语义待办；release 是严格验收，待办未清零会非零退出。这两者不能互相替代。run.ps1 会寻找 PATH、常见安装位置及 Codex 随附的 Python，不修改系统 PATH。也可自行使用 Python 3.10+：

~~~powershell
python -B 05-scripts/test_regressions.py
python -B 05-scripts/check_pipeline.py --allow-pending
python -B 05-scripts/check_pipeline.py
~~~

本目录脚本无需第三方包，测试使用 unittest。safe_data.py 只接受本库明确使用的 YAML 子集：缩进映射/列表、字符串、布尔、整数、null、标量内联列表；拒绝重复键、锚点/别名/标签、多行块和 flow mapping。复杂机器记录优先使用标准 JSON（JSON 也是 YAML 子集），不要依赖未支持的 YAML 语法。COPYS 自身仍需另装 PyYAML/pytest。

## 验证闭环

1. 摄入来源后登记现有 9 列证据；不自动虚构引文或支持结论。
2. 采集审阅材料：
   python -B 05-scripts/verify_collect.py --output 04-processing/review-packet.json
3. Agent/人工实际阅读来源后编辑 packet：approved=true、reviewer 以及 evidence_reviews、claim_reviews、claim_inventory。采集器默认 approved=false。
4. 预检（默认只读）：
   python -B 05-scripts/verify_apply_evidence.py --packet 04-processing/review-packet.json
5. 明确执行同一审阅包：
   python -B 05-scripts/verify_apply_evidence.py --packet 04-processing/review-packet.json --apply

此入口审核已有证据；新增来源和证据先走摄入再重新 collect。不存在决定语义的通用 writer。packet 的 base_fingerprints 必须与当前来源、卡片、规则、审阅和执行器全部一致；输入变化必须复读并重新采集。

证据审阅须有 reviewed=true、review_method、stance、support_review 和 evidence_sha256=SHA256(规范化证据记录)。claim_review 须有 claim_id、ku_id、field、claim、outcome、evidence_ids、evidence_sha256=SHA256(按 evidence_ids 顺序的证据记录列表)。同一陈述必须绑定同一卡/字段/已登记来源。

整卡晋升还要求显式 claim_inventory：ku_id、complete=true、body_sha256、claim_ids、claims_sha256、source_fingerprints。body_sha256 使用 kds_core.body_fingerprint；claims_sha256 对该卡的完整 claim_reviews 列表计算；source_fingerprints 绑定本地来源文件。此完成声明必须来自真实逐陈述核验，脚本不能代填。没有完成声明的卡保持 unverified/low，即使代表性证据支持成立。

独立印证必须逐 claim 有至少两个分组、independence_reviewed=true 和 independence_reason；同组 Wikipedia/Wikidata 不能互证。脚本不自动赋 externally_verified。

## 写入与恢复

所有正式写回使用 write.lock 串行化、临时文件替换、持久化 journal 和失败回滚。多文件系统不保证瞬时原子可见，外部读取者必须尊重锁。进程中断遗留 pending.json 时先运行：
python -B 05-scripts/verify_apply_evidence.py --recover
有活跃写入或恢复冲突时会阻断，不覆盖用户新改动。失败批次不生成 completed 成功日志。

status.py --fix 只同步派生状态和正文验证状态，不创建语义结论；index.py、structure_build.py、graph.py 生成投影，均支持 --check 检测漂移。正式验证 apply 会一起同步卡片、索引、图谱与成功日志。

## 关系与当前待办

正式关系同时检查谓词、端点、已明确的 domain/range、审阅结论和 assertion_sha256（完整关系行的规范 JSON 哈希）。01-rules/predicates.json 是本库机器枚举/已落地类型约束表；null 约束意味着未定义，关系保持 pending，不擅自发明范围。补齐未定义约束属于后续语义治理。

当前历史关系缺少不可漂移的审阅指纹，因此保留原 relations.md、原审阅记录，移入派生待办，不自动给历史记录补“已经核验”的证明。原始来源保持不变。当前状态见 04-processing/repair-2026-12-05/；185 张卡仍需完整陈述级验收，26 条关系仍需绑定来源与审阅指纹。

本库尚未配置并验证客户端 Hook。当前硬检查由上述命令执行；COPYS 的 Linux Hook 不能直接复制到 Windows，也不能宣称已生效。

注意：受保护的 .agents/skills/03-verification/verify/SKILL.md 本次未获写入权限，仍是旧说明。当前实际验证流程以上述 collect/dry-run/apply 命令和工作流契约补充为准；同步补丁随修复报告提供。关系审阅还必须有绑定端点所引本地来源的 source_fingerprints，来源改动会使历史审阅失效。

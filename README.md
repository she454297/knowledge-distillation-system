# 知识蒸馏系统与完整知识库

用户本地 `D:\知识库\my-agent` 的完整系统快照。独立于课程作业专题仓库，保留两套现有系统和所有原始工作目录。

已完成导入：**8,692个文件、121,722,376字节**，保留原有目录结构。云端校验与展开任务已成功，所有文件SHA256与快照清单一致。

[浏览完整系统](my-agent/) ｜ [浏览章节知识库](my-agent/distill-20261207/) ｜ [查看导入验证](https://github.com/she454297/knowledge-distillation-system/actions/runs/47840015024)

## 目录

- `my-agent/01-rules`：证据、知识元、关系与工作流规则。
- `my-agent/02-sources`：旧工作库来源。
- `my-agent/03-knowledge`：旧工作库知识元、索引、关系和图谱。
- `my-agent/04-processing`：审查与修复记录。
- `my-agent/05-scripts`：验证、入库、索引、图谱及回归测试。
- `my-agent/06-ui-preview`：界面预览。
- `my-agent/.agents`：原系统技能文件，作为源材料保留。
- `my-agent/distill-20261207`：章节蒸馏系统，含registry、tools、sources、cards、graph、reports、templates、fixtures与工作记录。

## 运行

Python 3.10+。先在仓库根目录运行 `python -m pip install -r requirements.txt` 安装章节系统使用的PyYAML。旧工作库可在 `my-agent` 下运行 `powershell -ExecutionPolicy Bypass -File run.ps1 test`、`run.ps1 check`。旧库脚本以其原README为准。

章节系统在 `my-agent/distill-20261207` 下运行 `python tools/adapt.py stats`；类型校验为 `python tools/adapt.py check`。该系统使用PyYAML；其他依赖以源码import和实际功能为准。执行写入命令前建议另存分支。

两套系统的数据模型和验收状态不同，不能将测试通过、引文存在或历史日志等同于全部史实已人工验证。保留原README与各批日志，未替用户重写历史验收结论。

## 完整性与导入

`snapshot-manifest.json` 逐文件记录路径、大小和SHA256。`system-snapshot.zip.001` 等8个二进制分卷合并后为 `system-snapshot.zip`，保存完整可恢复文件快照；仅排除Git元数据、Python字节码、依赖缓存与虚拟环境。章节原始文本、知识卡、处理日志、图谱和工作台材料均保留。

仓库导入工作流仅将此快照解压到 `my-agent/`，核验文件SHA256后提交，之后可直接浏览完整系统源文件。不会执行导入知识库中的脚本或技能指令。

仓库初始为私有。第三方书籍、图片与代码保留原有权利，未额外授予再分发许可。

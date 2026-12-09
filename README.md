# 知识蒸馏系统与设计史知识库

## 知识图谱

[在线打开知识图谱](https://she454297.github.io/knowledge-distillation-system/)

[查看图谱HTML源文件](docs/knowledge-panorama-dark.html)。在线入口待GitHub Pages首次启用并部署。


2026-12-09同步本地 `D:\知识库\my-agent`，保留文件内容和来源。

## 两个并列目录

- [my-agent](my-agent/)：知识蒸馏主系统。含规则、旧工作库185张卡、章节系统6,043张卡、来源、脚本、图谱和处理记录。
- [凯尔姆斯科特书籍设计专题](凯尔姆斯科特书籍设计专题/)：独立专题。保留内部目录及相对链接；从 `专题入口.html` 打开。含87张基础卡、34项细分主张和24项案例记录，口径分别统计。

专题在GitHub根目录与my-agent并列；本地源目录不移动。下载或克隆后，需使用浏览器打开本地HTML，GitHub文件预览不执行图谱脚本。

## 运行与验证

使用Python 3.10+，先运行 `python -m pip install -r requirements.txt`。旧库进入my-agent运行 `python 05-scripts/test_regressions.py` 或 `python 05-scripts/check_pipeline.py --allow-pending`。章节系统进入my-agent/distill-20261207，运行 `python tools/adapt.py stats`；详细入口见两套系统各自README。

本次同步保持原文件，未混入复检建议的修复。代码自测、引文匹配与语义人工验收是不同层次，真实数据的警告、待办和未完成人工终校状态继续保留。

## 同步记录

同步完成后，`SYNC-MANIFEST-20261209.json`记录本地路径、仓库路径、文件大小及SHA256。两目录共9,321个文件，本次629新增、73修改、0删除；云端逐文件核验后提交。

根目录原system-snapshot分卷、snapshot-manifest.json及MIGRATION.md是2026-12-07初次迁移的历史记录，不是本次最新备份。本地后续修改不会自动同步。

仓库保持私有；第三方文献、图像和原有代码的权利不变，不作额外再授权。

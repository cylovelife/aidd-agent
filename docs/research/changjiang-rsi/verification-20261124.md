# 11月24日路由、运行与交付验证

任务：公开一手证据检索、CYP/IL7RA历史复盘、RSI物理诊断和下一步输入准备。语言仅为ignored state内的Python诊断/绘图，不修改src、CYP训练或依赖锁。

实际读取：仓库AGENTS.md、用户给定全局规则、~/.codex/skills-index.md；engineering-workflow.md、python/code-style.md、python/data-runtime.md。主流程research-rsi及operating-loop、cycle-contract、methodology、stage-guide；deep-research及applied-research、evidence-grading；ipsae、boltzgen、web-search-fallback、web-access、verification-before-completion。BoltzGen仅应用有界实验和溯源约束，没有运行其CLI。

未加载：agentic-kaggle-skill（没有新监督学习或HF提交）、pdb/uniprot（复用已锁定靶点）、git-workflow（没有远程交付）。不预加载无关工程流程，不更新全局Skill或记忆。

Harness由已有AGENTS、pyproject/uv.lock、冻结输入及研究协议提供；新增输出写在新目录，历史证据只读。先锁协议/输入，再计算；两次实现失败与纠正见physics-results-20261124.md，不将其伪装为生物学失败。

## 已完成的验证

- `uv run --frozen --group protein python state/research/changjiang-rsi-20261124/physics_diagnostic.py`：成功退出0；16个结构、192个固定平移场景、64次SASA计算；身份、原审计复算和几何不变量全部通过。输出没有GPU任务或新增候选。
- 12个暂留结构的66对接触Jaccard已计算；12×2待执行输入的48个FASTA/MSA文件与父代完全相同，24份manifest的seed、样本数、Full20/100及float PAE已核对，24项组合无重复或缺失。`robustness-inputs-freeze.json`保存74项输入/协议/队列hash。
- `uv run --frozen --group protein --with matplotlib python .../plot_diagnostics.py`：生成PNG/SVG；PNG实际查看，图意仅为描述性几何。没有修改项目依赖。
- `uv run --frozen ruff check --no-respect-gitignore state/research/changjiang-rsi-20261124/physics_diagnostic.py state/research/changjiang-rsi-20261124/plot_diagnostics.py`：通过。
- 对应`ruff format --check`：2个文件通过。
- `historical-evidence-lock.json`的7项历史文件hash一致，包括旧结果、run-ledger和12条研究池manifest；没有事后改旧资格或覆盖池。
- 公网只发送通用方法/公开IL7RA查询；GitHub四个上游README及revision留档，Nature两篇原文直连补取，预印本只读摘要，PubMed读摘要/图注。Google入口不可读已明确记录。没有运行未经检查的外部仓库代码。

## 11月24日平台只读核查

已刷新已登录的naturalPower工作区10359，团队钱包显示“我在本团队的额度”300.000星币，界面明确这不是团队总余额。最近资源扣款显示任务153931、153900、153904，最后一条时间11月23日21:11:42。仅回读旧任务153900的成功报告，不能据此声明新模型版本已经核验。

钱包11月汇总扣款显示24.878（界面三位小数），与研究台账46项任务24.679140的统计范围不完全对齐；未将其强行改写为同一口径，也未将300额度减去历史费用二次扣减。后续作业按真实逐任务收费结算，平台额度与研究累计分别保留。

当前没有发起新作业或上传新数据。仅最近任务列表及旧任务报告的回读不等于全工作区在途任务普查；正式启动24项前仍须核对在途任务和当前工具版本。没有新截图或新任务回执；不拿旧报告作新实验完成证明。

## 保密及未完成项

比赛策略、报告、候选掩码、序列和结构全部留在本地；raw在ignored state。没有Git提交、push、公开网页、消息发送、充值、正式比赛提交或协议接受。

24项新seed预测、单体独立预测、第二预测器、序列重设计、来源新颖性检查、完整糖型/实验体系覆盖及最终提交仍未执行。当前没有新的KD、官方入围或排名证据。

最终完整哈希复核、`git diff --check`和`git check-ignore`结果写在`state/research/changjiang-rsi-20261124/final-verification.json`；若与本文有矛盾，以实际结果为准。

# 本轮路由与验证记录

任务：继续既有 IL7RA RSI 研究协议，RFD4 B8/C8、统一 Full 验证、预算和私有资产管理。语言：对历史 Python 分析脚本作路径适配，不修改 CYP 或 src 业务代码。

实际已读：仓库 AGENTS.md、~/.codex/skills-index.md；engineering-workflow.md、python/code-style.md、python/data-runtime.md；research-rsi（operating-loop、stage-guide、cycle-contract、methodology）、executing-plans、boltzgen（有界生成/溯源约束，本轮不用BoltzGen CLI）、ipsae、web-access、verification-before-completion。

项目约束：新鲜输出目录、冻结基线/输入、最多2个GPU作业、失败保留、完整目标与PAE配对、统一评分与家族规则、私有比赛资料、禁止公开同步。原有未提交il7ra-pilot文档保持原样。

当前阶段未加载：agentic-kaggle-skill（此轮不是监督ML训练或Kaggle/HF提交）、pdb/uniprot（不重新准备或改变靶点，复用已审计冻结输入）、git-workflow（本轮暂不做远程交付）、统计推断（只做描述性分母与代理指标比较，不推断成功概率）。

Harness：现有根AGENTS、pyproject/uv.lock、冻结协议和Python分析脚本足以支持这次有界实验；发现select_w3_full.py依赖旧同级目录且full cap12，新增本批适配副本，保持原脚本与阈值不变。路径/分母适配不重写原工程架构。

已通过：
- uv run --frozen --group protein python：3DI3 hash、19次历史Full输入hash、5个分析脚本冻结hash、29项历史任务费用合计20.420600/预留0。
- uv run --frozen ruff check --no-respect-gitignore <本批两个Python脚本>：通过。
- uv run --frozen ruff format --check --no-respect-gitignore <本批两个Python脚本>：通过。
- selector-regression.json：将8条旧B候选伪装成新批输入，全部识别为重复、未产生Full输入。
- freeze.json内10个协议/输入/基线文件hash复核一致；git diff --check通过；git check-ignore确认state被忽略。

已完成：B=153652、C=153655生成各8条；13条新Full、2条桥接均完成并本地复核，逐条结论见results-20261123.md。

保密：GitHub未登录页面返回404，只证明当前匿名入口不可读，不作认证Private核验；未push任何文件，所有新原始产物保持state本地。平台作业使用用户明确指定的naturalPower团队空间10359。

官方期限2026-11-23回读：https://aiprotein.sjtu.edu.cn/rules，报名及序列提交均为2026-11-30 23:59:59北京时间。排名按每队最好一条设计的官方实测KD；本轮结构代理不能证明前三。

2026-11-23追加：平台Full分块实现v1→v2，生成结果返回后发现、第一条Full结果前冻结两个旧参考；见runtime-bridge-freeze.json及docs/research/changjiang-rsi/runtime-bridge-20261123.md。两项bridge本地全部评分字段一致，资格保持；不推断全池等价。W1兼容脚本只处理历史to_boltz字段。使用uv --with matplotlib生成三正交CA图，未改项目依赖。四个报告辅助脚本ruff check与format检查通过。

## 最终验证（2026-11-23）

- `uv run --frozen --group protein python .../recover_archive.py`：2份生成+15份Full归档完整恢复；ZIP CRC/路径/类型校验通过。17份下载清单共499项SHA256复核一致。
- `uv run --frozen --group protein python .../verify_full.py <folder>`：13条新Full及旧最佳bridge全部通过身份/浮点PAE/本地IPSAE所有字段精确对齐；旧边界bridge使用仅适配to_boltz历史字段的verify_full_compat.py通过。15份三正交CA图均实际审阅，门槛不变。
- `audit_runtime_consistency.py`：15次Full全部为Full20/100、seed42、单seed单sample、A链MSA、无模板、浮点PAE、10/10Å、相同IPSAE commit、chunking v2；自动选卡16GB/32GB差异留档，不宣称权重hash或硬件完全相同。
- `audit_next16_developability.py`：13条描述性组成/SASA审计完成，无据此新加资格门槛。
- `build_next16_summary.py`：16条生成记录、13条Full决策闭合；4条新暂留/4新家族，合并12条/12家族，CSV/FASTA标准字符、40–100aa、唯一序列及manifest通过。
- `close_next16.py`：10项原始冻结文件、65项新Full输入、10项桥接输入、499项下载hash一致；46个唯一任务、结算24.679140星币、零预留；58条结构候选摘要与12条暂留一致。历史家族的成员分组未合并，但部分编号随聚类遍历重排；canonical摘要保留family_baseline_20261116并映射当前编号，不能跨快照直接比较编号。
- 报告收口初次发现旧任务folder字段缺失与历史家族编号重排；修正报告适配后重新运行通过，未修改原始证据、参数或资格结论。
- `uv run --frozen ruff check --no-respect-gitignore state/research/changjiang-rsi-20261123/*.py` 与对应 `ruff format --check`：9个本批辅助脚本通过。
- `git diff --check`、历史29条run记录逐字段保持、研究池manifest再读、state忽略检查完成。没有修改CYP/src业务代码，不运行无关CYP全量训练或提交测试。

未执行：下一波24项新seed稳健性任务、完整来源新颖性/已知binder查重、最终提交、协议接受、湿实验、GitHub远程同步。当前结果只支持计算候选选择，不证明KD/官方入围/前三。下一阶段48星币是最大预留规划，不是已花费或已排队。

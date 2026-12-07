# W4-C 家族24有限优化验证

2026-11-24，naturalPower，私有。1个冻结F2Y变体及P0父代，6/6项预测全部回收，最终判定`reject_this_variant`。审计完成不等于变体晋级；唯一失败为Protenix配对pose RMSD 2.582Å超过2.0Å。父代3项有效，其他冻结条件通过，原父代保留。

## 实际路由与规则

- research-rsi（operating-loop、stage-guide）、executing-plans：冻结问题、变体、父代、有限矩阵与判据；不在见结果后补第二条。
- ipsae：原始浮点PAE、精确坐标/原子映射、双方向10/10Å重算。
- web-access：已登录Chrome的CUA完成授权团队10359私有作业、下载与最终费用回读。
- systematic-debugging：定位ESMFold2 mmCIF缺少occupancy的解析兼容问题，隔离解析副本，不重算平台任务；处理NumPy布尔值输出为标准JSON布尔值，不改科学判据。
- verification-before-completion：完整分母、故障注入、费用/来源/原始包与历史保留、图形视觉核验。
- 已读项目AGENTS、`~/.codex/skills-index.md`、`engineering-workflow.md`、Python `code-style.md`/`data-runtime.md`、TypeScript `code-style.md`/`runtime.md`/`delivery-gate.md`。没有修改CYP源码、依赖锁或其他任务文件，没有Git提交/推送。

路由审计`OK routed_skills=87`，规则引用和Skill软链接正常；本轮工程manifest识别Python及TypeScript/JavaScript、delivery=not-requested。规则清单与实际执行记录相互补充，manifest不替代正文读取。

## 冻结和完整性

协议14:55:53北京时间冻结，先于首任务156537；输入锁SHA256 `1145a3c7467dee25a058d42688d67959019b1b4ae278e63232aa748443c4152e`。固定共同seed202611241、1sample、父代+F2Y各3条件；6个唯一任务156537、156553、156565、156865、156920、156928，没有基础设施重跑、额外变体或额外seed。Y63因内部接触在预测前排除，保留完整预检记录。

Protenix Kit1.1.18/Base v1.0.0、10cycles/200steps、chunk32、显式且实际FP32、cache on/TFG off；ESMFold2 Full标识biohub/ESMFold2、20loops/100steps、chunking v2、ESMC fp16/folding fp32。仅复合物target离线MSA；Protenix原始输入逐项确认count=1、链ID、目标A3M路径及binder无额外字段。ESM raw args、MSA hash、单seed单sample、精度、版本、stage成功均核验。

全部ZIP经CRC、相对路径、大小与软链接检查，既存raw文件必须逐字节相同。原始包及每个raw文件hash保存；6项完整有限PAE、精确链/残基序列、原子次序、原子到token映射和pLDDT范围核验。Protenix0–1 atom pLDDT乘100，与CIF B因子误差≤0.501；ESM按残基pLDDT映射到原子，误差≤0.011。

ESM原始mmCIF缺`_atom_site.occupancy`可在原文件稳定复现KeyError；解析副本只加全1.0的occupancy元数据，逐字段证明所有原有值完全相同。坐标、原子顺序、pLDDT和PAE均未修改；原始CIF/PDB完整保留，适配记录含前后SHA。双方向ipSAE独立重算与原生CSV分别相符，误差≤1e-6。

资源策略两臂均auto，但ESM父代V100 16GB、变体V100 32GB；实际精度/chunking一致。部署checkpoint hash未导出，不能宣称权重级或硬件级逐位复现。变体权重加载约200秒，父代约36秒，保留真实运行时间和费用差异。

## 验证命令与证据

工作目录为仓库根，以下脚本均在`state/research/changjiang-rsi-20261124-f24-opt/`。

- `uv run --group protein python .../audit_opt.py --complete`：6/6完整矩阵、输入/协议/预检/复用脚本hash、运行与原始数据、Kabsch/USalign、跨链最短距离、完整靶点配准、接触Jaccard、部分糖链投影、ipSAE双方向、3组配对局部接触及400/1000点碳SASA；最终通过审计并输出拒绝该变体。6项绝对门槛均通过，配对pose一项失败。
- 1/6时`--complete`实际拒绝，`incomplete-matrix-negative-check.log`保留`Incomplete fixed matrix`；未将缺失填零或提前作结论。
- `uv run --group protein python .../check_decision_guards.py`：错误序列/seed被拒、无变化合成对照不能通过改善、运行不一致/无效父代/来源失败均判inconclusive；复现原始occupancy解析失败。合成控制在独立临时目录，未混入真实预测。
- `uv run --group protein python .../audit_opt_sources.py`：2条精确来源及F2Y单点、锁定PDB 1,120,028/Swiss-Prot 576,073/HECTOR 8条，SEG开关6次本地BLAST及全长精确匹配。0预设近重复、0全长精确命中；没有向公网提交候选。不能证明全球新颖性。
- `uv run --group protein python .../diagnose_opt_pose.py`：用既有4区间作结果后定位，完整靶点2.582Å、domain1 1.779Å、domain2 3.271Å、原请求区间3.279Å。不是阈值修订，不选择有利配准来推翻拒绝。
- `uv run --group protein --with matplotlib==3.11.2 python .../render_opt.py`：三正交结构图含N/C及位点2标记，复合物按完整靶点配准；另有两种精度的表面代理图。两图实际视觉检查，无标题/坐标重叠，Protenix pose偏移可见。
- `uv run --group protein python .../sync_opt_ledger.py`、`report_opt.py`：95条旧运行和58条旧生成候选逐对象不变；新增6条任务与人工衍生物记录，不冒充新结构家族。新优化池仅P0，F2Y原始数据保留，旧11/12条池不覆盖。
- `uv run ruff check .../*.py`、`uv run ruff format --check .../*.py`、`node --check .../cua-reference.js`、`git diff --check`及`git check-ignore .../execution.json`通过。本轮无需无关CYP训练/全仓测试。
- `uv run --group protein python .../seal_opt.py`及`--verify`：逐文件封存并读回hash，关联输入锁、原始包、回执、分析、决策、脚本、图形和当前报告；同时核实未被当前文档替换的历史封存文件不变。

分析环境Python3.12.12、Biopython1.86、NumPy2.5.4、SciPy1.18.1、Matplotlib3.11.2。IPSAE commit `6174cf9e71cb1bd660cc805856a18c4871a6dec3`，USalign commit `23f14ffcf8647f2dc1c0e01043db3a7f3a661c28`；本地脚本/二进制hash与既有锁一致，记录于`analysis-runtime-lock.json`。

## 费用、保留与未验证项

本阶段实际0.657350/20星币，研究累计已知31.051430；原故障任务155810终态与精确费用仍未知，保留12星币及一个保守未知名额。已知在途0，累计精确总费仍为空；总规划270扣除已知及预留后剩226.948570。充值0，正式赛事提交0。

最终156928完成页及0.256420费用保存为`platform-final-receipt.jpg`；它不证明155810终态。没有发布比赛资料，全部保留本地和已授权团队10359计算空间。局部暴露改善是几何代理；实际溶解度、亲和力、表达、完整生理糖型与比赛排名均未验证。本轮进展是得到完整的可比较结果并识别pose保持约束，不能称为已提升候选性能。

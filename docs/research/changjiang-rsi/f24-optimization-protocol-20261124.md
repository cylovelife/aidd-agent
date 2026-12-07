# W4-C 家族24受限优化协议

2026-11-24，naturalPower，私有。用户已授权最多2个表面变体及统一验证。本轮在任何新预测前固定为 **1个变体F2Y + 未改父代P0**，共6项预测；不在看到结果后补第二条。

## 具体变化与事前收缩

父代为W3-RFD4-C/candidate_0003，70 aa，SHA256 `dcdd5d79df3b67c8455abc0e0c9cad36b5f50044b1461168f61013a0679c9c78`。V1只将第2位Phe改为Tyr，其余69位、长度、名义电荷及芳环骨架保持。完整序列和精确hash在ignored输入锁中，不能公开同步。

旧位点2/63仅经过暴露审查，不能直接当作可变核心掩码。新预测前的逐原子检查发现：F2与F48/A51/E53/Y56有内部接触；Y63与I13接触、与T14羟基距离约3.16–3.22Å。故不删除芳环，不改Y63，不测试大幅缩小侧链的F2S/Y63S等替换。F2Y保留芳环，在已暴露的para端增加OH；固定环几何投影仅用于排除明显冲突，不当作预测结果或结构验证。

假设：F2Y可在保留折叠、原芳香接触和结合姿态的条件下，降低F2附近侧链碳暴露并增加可及极性表面。局部碳SASA是几何代理，不是溶解度、自由能、KD或排名。公开经验提示部分暴露疏水残基仍可稳定折叠，不能按暴露面积机械极性化；Tyr/Phe的效果依赖具体相互作用，不外推其它微型蛋白的稳定性结果。[表面疏水斑块研究](https://pmc.ncbi.nlm.nih.gov/articles/PMC3277657/)、[芳香侧链原子级研究](https://pmc.ncbi.nlm.nih.gov/articles/PMC5860740/)。

## 冻结矩阵与对照

共同新seed **202611241**、每条件1 sample，不与既有seed101/17择优。

| 顺序 | 序列 | 模型/条件 | 模板任务 |
|---|---|---|---:|
|1|P0父代|Protenix单体|155977|
|2|V1 F2Y|Protenix单体|155977|
|3|P0父代|Protenix复合物|155987|
|4|V1 F2Y|Protenix复合物|155987|
|5|P0父代|ESMFold2 Full复合物|155618|
|6|V1 F2Y|ESMFold2 Full复合物|155618|

Protenix：Kit期望1.1.18，`protenix_base_default_v1.0.0`，10 cycles、200 steps、chunk32、显式请求FP32、cache on、TFG off、无模板/额外接触约束。复合物A=P16871-1 E21–D239共219aa，B=70aa binder；单体A=binder。只有复合物靶点有既有锁定离线A3M，无在线MSA，无binder MSA。

ESMFold2：Full、20 loops、100 steps、1 sample、1 seed、自动资源、mmCIF及原始浮点PAE、ipSAE10/10Å；相同A/B序列和仅target A3M。实际模型、Kit、chunking及精度逐项从运行回执读取；同一预测器两臂若版本/输入/资源策略不一致，标记不可比，不默默合并。两种模型可能训练集重叠，不等于统计独立。

## 统一判据与最终决定

全部6项完成并逐项验证精确序列、参数、链/原子/token映射、配对原始坐标和有限浮点PAE后，才作比较。每个模型使用同一锁定IPSAE10/10Å、双方向min。同位点比较允许预定F2Y单点差异，不使用错位序列比对掩盖变化。

1. **父代有效性**：新父代单体沿用W4-B的CA/atom均值pLDDT≥70、对固定ESM seed17 binder的CA RMSD≤3Å、TMmin≥0.70。两个新父代复合物均须蛋白/部分投影糖链min≥2Å、ipSAEmin≥0.30、相对固定ESM seed17全靶点配准binder RMSD≤5Å、靶点接触Jaccard≥0.50。父代必要条件失败则比较为inconclusive，仍保留完整6项，不换seed补阳性。
2. **变体必要条件**：单体及两个复合物均通过上述绝对门槛；同预测器对父代的binder CA自对齐RMSD≤1Å、TMmin≥0.90、binder CA及atom均值pLDDT分别下降≤3分。两个复合物还须全靶点配准的变体/父代binder RMSD≤2Å、5Å靶点接触Jaccard≥0.80、ipSAEmin下降≤0.05。变体两模型复合物之间再要求全靶点配准binder RMSD≤5Å、靶点接触Jaccard≥0.50。
3. **保留局部堆积**：F2/Y2侧链碳与序号差>3的残基以4.5Å定义接触，变体相对同期父代的接触残基召回率≥0.75；父代为空则明确不可判定，不凭空作满分。变体Y2侧链到非局部其它残基重原子min≥2Å。检查条件为Protenix单体、两个复合物的孤立binder，共3对。
4. **主要改善代理**：在预测前冻结的F2邻域残基集合（既有Protenix父代单体/复合物及ESM seed17中，任意重原子距F2侧链≤6Å的并集）内，侧链碳原子SASA总量相对同期父代下降≥10Å²；同时全binder侧链碳SASA不得增加>20Å²，新增Y2-OH的SASA≥10Å²。3对构象均须满足，且Shrake–Rupley probe1.4Å的400点及1000点两种离散精度均满足。明确计算所有侧链C而不按整残基疏水标签求和，避免把F→Y标签变化自动计作收益。仅作为暴露代理，不能解释为实际溶解度改善。
5. **来源与完整性**：P0/V1恰差一个冻结位点；来源为既有RFD4父代加人工受限修改，不能把V1称为生成器原生输出或新结构家族。沿用W4-B冻结公开参考库，在本地执行SEG开/关BLASTP及全长精确匹配；不向公网发送序列。

仅全部必要条件、父代有效性及主要代理均通过才标记`adopt_computational_priority`，仍保留P0；完整可比但任一必要/改善条件失败为`reject_this_variant`；父代/运行/来源不可比为`inconclusive`；预算/平台停机为`stopped`。完整矩阵不能保证正进展；有意义的负结果应停止该假设，不自动增添变体、双突变、额外seed或局部松弛补救。

## 预算、恢复与私有性

本阶段20星币硬上限，单任务初始预留2星币；依据前22项最大已知单费0.201170设置，并按实际运行/费用回执控制。固定6项，最多2次有明确基础设施原因且配置不变的恢复；科学失败不重跑。最多1个已知任务执行，加原155810一个保守未知名额，总名额≤2。排队超过30分钟或运行超过60分钟即核查并停止依赖该资源的扩量；未知任务不能当作已停止。

之前已知研究费用30.394080；155810精确费用/终态仍未知，另留12星币，不从本阶段可用额度悄悄挪用；总规划270，现金充值0。不自动充值、正式参赛提交或远端同步。所有候选、hash、参数、结果与失败分析留本地及已授权naturalPower团队10359计算空间。

实际路由为research-rsi（operating-loop、stage-guide）、executing-plans、ipsae、web-access、verification-before-completion；读取项目AGENTS、skills-index、engineering-workflow、Python code-style/data-runtime和TypeScript code-style/runtime/delivery-gate。脚本限本阶段ignored目录，保留原CYP代码、既有冻结证据及其他任务改动。最终验证包含冻结hash、6项矩阵、独立评分与几何、父代配对代理、来源、账本回执及必要ruff/node检查。

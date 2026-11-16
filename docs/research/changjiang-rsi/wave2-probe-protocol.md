# W2：不同生成机制的有限探针（2026-11-16）

在W2生成结果之前冻结；W1全量生成24条、5条Full复核，仅B/input_6暂时通过，尚不具备两个家族的扩量条件。W2属于预先计划的挑战者探针，不是W3扩量。

## BindCraft2 probe1

- 四条最大轨迹，目标接受数4（仍以轨迹上限先到为准）；单GPU、单worker、seed42，60–100 aa，从头binder，无已知阳性binder或支架。
- 同源3DI3受体193残基，生成用I66T保留。规范化为PDB链A、canonical37–229，并提供精确对应FASTA；所有坐标在0.001Å内回读一致。热点158/159/211/212，冷点沿用W1-B风险掩码中有坐标的残基。
- 原始公开源码revision `8c1a858fdc1bfc94c60846ff11a0d01c9aa44136`中，PDB残基编号直接用于hotspot/coldspot flags；它不同于RFD4/BoltzGen的label_seq_id。本机仅静态核查，平台运行须再回读。
- `core=benchmark`、autotune=false、desperation=false、resume=false。默认原生过滤不放宽，不使用平台高产出放宽demo。mpnn_variant=negative；sequence_candidates=1、kept_sequences=1、enough_passing_sequences=1。相比官方默认10条MPNN候选，这是有界小预算探针，不宣称测得默认BindCraft2最佳性能。
- 最多4条终态轨迹序列+4条MPNN重设计，计8条离散候选；优化中间迭代全量保留日志，不算独立候选。后续每次变体也计入W2每生成器16条/全波40条上限，不能把轨迹和序列当等价分母。
- 该生成器只解析蛋白聚合物，不能假称它保留了糖链；完整3DI3糖链留作多窗口投影和淘汰。这是同目标/热点的生成路线比较，不是完全匹配糖链输入的因果消融。
- 该作业费用上限20星币、运行墙钟90分钟、排队10分钟；当前Agent监督，到限停止。平台无硬货币cap时使用在途预留，不声称JSON可强制计费封顶。W2总预算仍70。
- 必须核对平台最终resolved settings、4轨迹上限、单卡与checkpoint/source元数据。参数未透传则停止并标记无效比较，不悄悄接受默认100轨迹/4卡。
- 全量回收失败/成功、原始PAE、完整结构，检查实际热点/冷点、序列与PAE身份、原生过滤、糖链/蛋白碰撞及家族。最多4条不同家族合格者用相同Full seed42/1sample/target-only MSA复核，标准不改。
- 原生补充ipSAE15/15仅留档，不与W1的10/10直接排序；如需比较，使用原始PAE统一重算。

## RFD4

- 原生预检使用原始3DI3、label_seq_id contig `60-100, /0, B21-213`，固定目标主链内部坐标/序列，B位点热点；相同输入已冻结在`w2-rfd4-precheck/manifest.json`。
- 调度失败/主动停止与原生解析结果分别记账。通过预检仍不证明模型显存可运行；生成前另锁定4条探针、seed42、batch1、60steps、关闭搜索与编译、费用/时限。
- 不以预检生成的占位结构/序列充当新设计。必须从输出验证热点和目标映射，以及糖链是否被保留；没有完整上下文就用同一外部审计。

决策只允许adopt/reject/inconclusive/stopped；这轮小样本比较以实际计算合格家族/真实费用和失效类型分配下一笔预算，没有湿实验标签不声称提高KD或获奖概率。

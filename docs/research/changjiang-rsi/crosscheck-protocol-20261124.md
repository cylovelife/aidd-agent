# W4-B 单体、第二预测器与来源检查

2026-11-24，naturalPower；在新预测结果产生前冻结。仅限现有 11 条稳健父代，原优先池 FASTA SHA256 `d6b4b89fb0e4579e7c29731522cd6ffb1a2087b5bb3b675fe2ec09efad9ecabb`。不生成、不改写序列；本轮不正式提交、不公开同步。

## 可检验问题和有限预算

同一预测器多种子一致，仍可能共同依赖结合伙伴或模型偏好。本轮增加不同模型对游离单体和复合物的证据，并排查公开来源近重复，决定哪些父代值得后续有限优化。正结果不等同于实验结合、KD 或前三名证据；负结果用于降低分支优先级，不用额外抽样抹掉。

22 项预测：每条 1 个单体、1 个全长构建复合物。模型 `protenix_base_default_v1.0.0`，seed 101，samples 1，cycles 10，steps 200，BF16，chunk 32，cache on，TFG off。无模板、无界面/口袋约束、无在线 MSA 搜索。复合物 A 链使用既有 P16871-1 E21–D239（219 aa）与锁定靶点 A3M；B 链为冻结候选，无 MSA。单体只有同一候选序列，无 MSA。

按冻结名单顺序：首条的单体和复合物构成格式试运行（2 项）；其余 10 单体、10 复合物各一个平台批任务。试运行只核对格式、真实模型、PAE、私有性和成本，不以分数决定是否执行其余名单。最多 2 个任务在途。仅允许最多 2 次有明确基础设施原因的恢复，全部原始失败保留，不改变 seed/模型/序列或择优抽样。单批计算超过 60 分钟或排队超过 30 分钟时检查并停止依赖该资源的扩量；整阶段 36 星币硬上限，单次预留 12，研究此前累计 28.482950、总规划 270，现金充值 0。真实计费入统一账本。

## 统一审计与预定判据

先检查冻结输入、运行记录、链映射和精确序列，原始坐标及完整浮点 PAE 必须来自同一预测。缺失项标记未验证，不填推测数值。保持 11×2 完整矩阵，包括失败。模型版本以实际运行日志为准；跨预测器分数不直接混排。

- 单体：与原设计及 ESMFold2 seed17 复合物中的 B 链分别比较，报告等长同位点 CA Kabsch RMSD、USalign TM-score、平均/低分位 pLDDT。支持单体折叠的探索性门槛：平均 pLDDT ≥70/100，且对 ESMFold2 B 链 TM-score ≥0.70、全长同位点 CA RMSD ≤3.0 Å。完整报告两个参考；不能仅凭 TM 分数省略序列或长度检查。
- 复合物：复用蛋白/靶点构建/已知糖基环境的几何审核，蛋白跨链重原子最小距离 ≥2.0 Å；按同源靶点位点对齐后，B 链 CA RMSD ≤5.0 Å，且 5 Å 重原子接触的靶点残基 Jaccard ≥0.50，作为姿势一致的探索性条件。靶点整体/局部配准差异同时记录，不能让柔性结构域旋转掩盖局部界面。
- 同一锁定 ipSAE 实现、10 Å/10 Å，记录 A→B、B→A 及 min；暂用 min ≥0.30 作保守的本研究支持条件，但明确未在 Protenix/本靶点校准，不能当成实验命中率或跨模型等价分数。坐标/PAE 不兼容时暂停该项、检查格式，不伪造 PAE。
- 来源：验证序列能追溯到既有 RFD4 原始输出，11 条无重复。下载公开 PDB SEQRES、UniProtKB/Swiss-Prot 和可取得的已发表 IL7RA 设计序列，锁定 URL、获取时间、哈希、记录数后，本地 BLASTP（SEG on 与 off，evalue 10，word size 3，max_target_seqs 100）及精确全长匹配。identity ≥70% 且 query coverage ≥80% 标记近重复；其它相似片段保留 alignment/E-value/覆盖度上下文。未命中只限定于已下载数据库，不证明全球首次、专利自由或模型训练无重叠。

只有三类证据完整且支持、来源近重复无未解决问题，才进入后续优化父代候选；仍需检查现有表面/核心/界面风险，最多两个不同家族、各两个受限外表面变体，另行冻结具体掩码。本轮只作决定，不因剩余预算自动启动优化。所有候选、报告、参数和失败分析留本地忽略目录及已授权团队 10359 私有计算空间。

## 路由与验证

已加载 research-rsi（operating-loop、stage-guide）、executing-plans、ipsae、web-access、pdb、uniprot；工程约束为项目 AGENTS、skills-index、engineering-workflow、Python code-style/data-runtime。收尾使用 verification-before-completion。原 CYP 与其它任务文件不变；脚本限本次 ignored state 目录。验证包含源/输入哈希、22 项矩阵、真实运行参数、独立本地几何与评分复算、账本与平台回执对齐。公开方法依据：[Protenix 固定版本模型表](https://github.com/bytedance/Protenix/blob/85767b811c40ed46e73a9b39519cf6bfca8701ba/docs/supported_models.md)及[输入规范](https://github.com/bytedance/Protenix/blob/85767b811c40ed46e73a9b39519cf6bfca8701ba/docs/infer_json_format.md)。

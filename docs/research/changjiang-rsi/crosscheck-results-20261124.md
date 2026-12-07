# W4-B 单体、第二预测器与来源检查结果

2026-11-24，naturalPower 私有材料。11 条候选的 22/22 项固定预测已回收并统一审计；单体支持 10/11，复合物支持 1/11。三类检查均完整且通过的家族：[24]。尚未生成或运行序列变体。

## 完整分母与判据

全部使用 Protenix Kit 1.1.18 / Base default v1.0.0，seed101、1 sample、10 cycles、200 steps。V100 将请求 BF16 转为实际 FP32；仅复合物靶点使用锁定的离线 MSA。本表各项直接来自原始结构与配对浮点 PAE，原子/残基映射及精确序列通过校验。无模板、在线序列搜索、额外种子或松弛补救。

单体门槛为 CA 与原子平均 pLDDT 均≥70，且对 ESM seed17 的同位点 RMSD≤3Å、TM≥0.70。复合物门槛为跨链重原子最短距离≥2Å、靶点全长配准后的 binder RMSD≤5Å、5Å靶点接触 Jaccard≥0.50、ipSAE 双方向 min≥0.30。沿用既有上下文审核，部分晶体糖链多配准投影的最短距离也须≥2Å。ipSAE 门槛未在此模型/靶点校准，不是实验命中率或 KD。

| 家族 | 单体 pLDDT CA/atom | 单体 RMSDÅ / TM | 蛋白 minÅ | 姿势 RMSDÅ | 接触 Jaccard | ipSAE min | 本轮状态 |
|---|---:|---:|---:|---:|---:|---:|---|
| 14 | 96.99/94.48 | 0.667/0.96635 | 1.195 | 7.028 | 0.542 | 0.010495 | 降级：protein_heavy_distance_below_2A, target_aligned_pose_rmsd_above_5A, ipsae_min_below_0.30 |
| 15 | 96.80/93.82 | 0.675/0.96035 | 1.758 | 4.357 | 0.920 | 0.211918 | 降级：protein_heavy_distance_below_2A, ipsae_min_below_0.30 |
| 19 | 97.18/94.74 | 0.292/0.99141 | 1.891 | 2.016 | 0.955 | 0.813637 | 降级：protein_heavy_distance_below_2A |
| 20 | 96.89/94.94 | 1.180/0.95649 | 2.284 | 5.657 | 0.933 | 0.691669 | 降级：target_aligned_pose_rmsd_above_5A |
| 22 | 94.99/92.12 | 1.310/0.92146 | 2.352 | 3.640 | 0.619 | 0.010389 | 降级：ipsae_min_below_0.30 |
| 23 | 94.49/91.74 | 3.559/0.91504 | 1.988 | 2.600 | 0.920 | 0.746992 | 降级：monomer_gate, protein_heavy_distance_below_2A |
| 24 | 93.79/91.58 | 0.642/0.95661 | 2.199 | 2.559 | 0.793 | 0.791466 | 跨模型支持 |
| 26 | 96.94/94.43 | 0.346/0.98998 | 1.072 | 14.156 | 0.394 | 0.431225 | 降级：protein_heavy_distance_below_2A, target_aligned_pose_rmsd_above_5A, contact_jaccard_below_0.5 |
| 28 | 96.60/94.26 | 1.277/0.96265 | 1.647 | 23.047 | 0.650 | 0.012828 | 降级：protein_heavy_distance_below_2A, target_aligned_pose_rmsd_above_5A, ipsae_min_below_0.30 |
| 29 | 97.01/94.02 | 0.440/0.98387 | 1.767 | 3.804 | 0.905 | 0.759714 | 降级：protein_heavy_distance_below_2A |
| 30 | 97.16/94.74 | 0.413/0.98026 | 2.014 | 17.872 | 0.545 | 0.016585 | 降级：target_aligned_pose_rmsd_above_5A, ipsae_min_below_0.30 |

## 来源与新颖性边界

11/11 序列与原 RFD4 生成结构及冻结父代逐字一致，彼此不重复。在下载锁定的 1,120,028 条 PDB 蛋白 SEQRES、576,073 条 Swiss-Prot canonical 序列和 8 条已发表 HECTOR IL7RA 设计序列上进行本地 BLASTP（SEG 开/关）与全长精确子串检查。0 条达到 identity≥70% 且 query coverage≥80% 的近重复条件，0 条全长精确命中。保留所有局部 HSP、覆盖度、E-value 及原始比对，弱片段相似不被删除。

HECTOR 序列由补充材料 Figure S20 的图像逐块转录并视觉核对，原图、PDF和转录记录留档。参考库下载不上传候选；未查询公网 BLAST/MSA。范围不覆盖全部 TrEMBL、专利或未公开设计，因此未命中不证明全球首次、模型训练独立或专利自由。公开来源：[PDB 下载说明](https://www.rcsb.org/docs/programmatic-access/file-download-services)、[UniProt 下载版本](https://www.uniprot.org/release-notes/downloads)、[HECTOR 原论文](https://doi.org/10.1002/advs.202502015)。

## 预算与基础设施偏差

本阶段已核实收费 1.911130 星币，累计已核实 30.394080；在途/未知任务预留 12。阶段硬上限36，总规划270，现金充值0。155810 批量任务详情持续渲染失败，钱包界面约0.004星币只作注释，其终态和精确总费未知；不把未知记作0或宣称无在途。

其余任务使用已验证单任务入口串行执行。f14 的两项单任务恢复固定安排在其余任务之后，占原协议最多两次基础设施恢复，同 seed/模型/序列，旧批量结果隔离且不参与择优。不按科学结果重新抽样。详见[冻结协议](crosscheck-protocol-20261124.md)和[调度修订](crosscheck-dispatch-amendment-20261124.md)。

## 解释与后续边界

单体高置信且保持设计折叠，只支持游离构象自洽；不能代替界面证据。平台 has_clash=False 与本地<2Å近接同时存在，故继续使用原始坐标检查。各候选同时记录全靶点/两结构域/指定区域配准、3DI3部分糖链投影和关键位点距离；截短 I66T 晶体模板的部分糖链不能代表完整生理糖型、标签或膜环境。

另行保存描述性配准诊断：对晶体对应区间37–229复查末端对全长配准的影响，不改变冻结门槛或恢复资格。家族20的binder偏差由全长配准5.657Å变为该区间配准1.111Å，提示靶点末端影响；家族23的单体全长偏差主要集中在N端前4个残基。这些是后续方法改进线索，不是本轮通过结果。

完整矩阵已形成有限优化父代名单；具体决定见[下一阶段安排](next-stage.md)。掩码、具体替换与未改父代对照必须在下一实验开始前冻结。本轮无正式提交、无实验 KD、无官方入围或排名证据。原11条稳健池、旧12条池及全部失败均保留，不覆盖历史资格。

## 可复查证据

本地 `state/research/changjiang-rsi-20261124-crosscheck/` 保存 input-lock.json、execution.json、unified-summary.json、prediction-audit.json、novelty/summary.json、sources/source-lock.json，以及每任务 archive.zip、原始文件 SHA256、完成费用回执、浮点置信度和独立重算结果。脚本与验证记录见[本轮验证](verification-crosscheck-20261124.md)。所有材料保持本地及已授权团队私有空间；未推送远端。

# W6最终窗口结果与名单冻结

已于 **2026-11-26T11:54:50.678543+08:00**（Asia/Shanghai）提前冻结，早于用户要求的2026-11-27 15:00。最终名单仅保留家族24未修改父代 `naturalPower_IL7RA_F24_P0`，70 aa。**新增完整合格候选为0；11:54冻结时未提交，14:09已由用户正式提交并回读确认。**

原始家族24包保持不变。保留依据为用户指定保底及既往证据；W6新seed未通过，已在最终方法摘要披露seed敏感性。此次结果不支持亲和力改善或名次预测。

## 完整实验与判定

4个父代及4条事前封存变体，每条Protenix单体、Base复合物、ESMFold2 Full复合物，共24项有效主预测；另1项旧配置桥接及1项配置偏差，共26次平台尝试，全部原始输出已归档。两个ProteinMPNN局部条件概率调用产生预定4条变体，无补抽。8/8单体和8/8 ESM复合物通过开发性条件；8个新seed Protenix复合物全部未完整通过。

| 候选 | 单体 | Pro双向min ipSAE | ESM双向min ipSAE | Pro原始最短距 Å | W6完整判定 |
|---|---|---:|---:|---:|---|
| f20_P0 | 通过 | 0.000000 | 0.609984 | 1.803517 | 未通过 |
| f24_P0 | 通过 | 0.109502 | 0.744047 | 1.722950 | 未通过；用户保留原保底 |
| f19_P0 | 通过 | 0.673253 | 0.681060 | 1.677378 | 未通过 |
| f19_S77T | 通过 | 0.632714 | 0.685213 | 1.986743 | 未通过 |
| f19_S77N | 通过 | 0.591637 | 0.680320 | 0.433569 | 未通过 |
| f29_P0 | 通过 | 0.014608 | 0.756861 | 1.309102 | 未通过 |
| f29_Q34N | 通过 | 0.013557 | 0.781340 | 1.547204 | 未通过 |
| f29_Q34E | 通过 | 0.013100 | 0.775778 | 1.675131 | 未通过 |

家族20及29两变体仍有跨模型姿态/置信度分歧和原始原子近接；家族19三者保留ESM界面，但Protenix几何未过。S77T的1.986743 Å虽优于新seed父代1.677378 Å，仍低于事先锁定2 Å，不改变阈值，也不以松弛坐标替代原始结构。最近接触已转移至其他残基，局部末端替换未稳定解决复合物冲突。

W6按已暴露旧结果修订配准条件，为开发性协议，保留旧W4-B失败标签。完整219 aa目标继续做空间检查；晶体对应canonical37–229和旧ESM17固定8 Å界面两种配准同时满足要求，不能挑最好区域。具体姿态、Jaccard、部分糖链投影及双方向ipSAE见 `state/research/changjiang-w6-20261126/prediction-audit.json`。

## 家族24桥接与配置偏差

家族24新seed202611261的Protenix最小ipSAE0.109502，原始近接1.722950 Å，未通过。单列旧seed202611241配置桥接task164704，最小ipSAE0.778696，与旧对照task156565的0.778694接近；该桥接通过修订检查，提示seed敏感性，不能替换新seed失败或称为逐位复现。

Q34N首次task164838实际模型为Mini v0.5，偏离锁定Base v1。已保存原始输入/日志/ZIP，排除主矩阵；用同序列、同seed及相同其他配置恢复task164855，服务端输入及原始输出均核验Base/FP32。偏差独立计入26次尝试和费用，未据低分重新抽样。另有一项任务名称带平台前缀的偏差，仅名称变化，实际序列/配置校验正确。

## 最终材料及完整性

- CSV：`state/research/changjiang-w6-20261126/delivery/IL7RA_naturalPower_W6_20261126.csv`，1行、2列 `name,sequence`，UTF-8无BOM、CRLF、113字节，符合每靶点≤20条及10MB限制。
- CSV SHA256：`bad56086e261623e67a195260a0c2d4383a696dd43171981984f1d7942ef31d2`；序列SHA256：`dcdd5d79df3b67c8455abc0e0c9cad36b5f50044b1461168f61013a0679c9c78`。
- 方法摘要：`state/research/changjiang-w6-20261126/delivery/method-summary.txt`，2661字，低于8000字上限，披露历史方法、开发性修订、24+1+1分母、4条变体、seed敏感性与证据边界。
- 封存清单：`state/research/changjiang-w6-20261126/final-package-manifest.json`；SHA256 `500ead242293582c9349c6b40eb5a459bded44f171adf60d23f17cc29c02f9e1`。
- CSV已用artifact-tool工作簿写入并回读原始文本，生成本地PNG逐字视觉检查；独立CSV校验及封存后回读均通过。
- 26个ZIP的CRC与498个原始输出文件哈希通过；输入、模型、seed、精度、PAE映射、ProteinMPNN源码/权重及变体锁均核验。10类CSV负例全部拒绝。原保底包9个指纹及3307个冻结来源、14项负例已通过本聊天的新鲜深校验，原包没有覆盖。

PDB/Swiss-Prot/8条HECTOR的本地限定来源检查均通过；不覆盖全部专利、训练集或组委会冻结参考库。计算阈值未经本靶点湿实验校准；无KD、表达、结合活性或官方成绩证据。

## 费用与后续边界

本轮平台费用 **2.255410星币**，其中24主预测2.113730、桥接0.104130、偏差0.037550。研究累计已知 **34.416850星币**。用户已取消本轮旧星币上限，仍遵守4变体/24主预测的有限数量；未充值或订阅。旧155810终态及精确费用仍未知，未记为0；本轮26次均已归档、已知活动0。

正式提交状态已更新：用户于2026-11-26 14:09完成最终上传，官方持久记录和下载CSV已核验。当前未筛选，无湿实验或排名结果；摘要编辑框刷新后不回显，摘要持久化未独立确认。原“先不要正式提交”的限制已由用户新授权解除。本地冻结文件保留11:54历史快照，实际提交证据另存 `state/research/changjiang-submission-20261126/receipt.json`；未创建定时或自动提交。

## 实际路由与验证

主流程复用research-rsi、agentic-kaggle-skill；执行恢复使用writing-plans，平台操作使用web-access，配对评分使用ipsae，CSV使用spreadsheets，交付核验使用verification-before-completion。前置策略阶段已装载deep-research/brainstorming；boltzgen仅复用有界实验与留档约束，本轮未运行BoltzGen新增设计。规则已读取项目AGENTS、skills-index、engineering-workflow、Python/code-style/data-runtime与TS规则。未委派子Agent。

验证命令（均在项目根目录执行）：

```sh
uv run --no-sync ruff check state/research/changjiang-w6-20261126/*.py
uv run --no-sync ruff format --check state/research/changjiang-w6-20261126/*.py
uv run --no-sync python state/research/changjiang-w6-20261126/audit_stage.py
python3 state/research/changjiang-w6-20261126/verify_final.py --self-test
uv run --no-sync python state/research/changjiang-final-20261126/verify_package.py --deep --self-test
```

10个本地Python脚本ruff与format检查通过，CSV构建JS通过Node语法及实际执行。最终验证摘要位于 `final-verification-result.json` 和 `final-verification-reread.json`。本轮工具均在ignored state内；未改变业务实现或依赖锁，未运行无关整仓pytest/mypy，未Git提交或远端同步。其他工作区改动保留。

# W5 靶点上下文探针验证记录

2026-11-24，naturalPower。私有研究材料；结果以完整六项预测、冻结门槛及有界来源检查的联合判定为准。

## 路由与规则

主流程为 `research-rsi`（stage-guide、operating-loop），执行入口为 `executing-plans`。实际加载 `boltzgen` 的有界设计约束、`ipsae`、`pdb`、`uniprot`、`web-access`、`systematic-debugging`、`verification-before-completion`。W5实际生成器为RFD4，没有运行BoltzGen。AsterFire没有可用专用连接器，已授权团队空间的操作通过Chrome完成；没有调用子Agent。

已读取项目AGENTS、skills-index、engineering-workflow，以及Python code-style/data-runtime和TypeScript code-style/runtime/delivery-gate。本轮用户更新工程规则后重读engineering-workflow。规则清单和路由审计保存在stage目录的 `engineering-rule-manifest.txt`、`skill-route-audit.txt`；清单仅证明文件与哈希，不替代规则正文读取。路由审计结果为87个入口、引用可解析、无损坏链接。

## 事前锁与运行边界

产物目录：`state/research/changjiang-rsi-20261124-context-probe/`。

- 输入锁SHA256：`8faa464c75a823ae7003704ef3dc6281b4689acefe533583685525c6659fcc95`。
- 协议SHA256：`abd367473dca394777dabbbc4b0b70470b46db0279aabc37965a1ed9cc5f1062`。
- 入选名单SHA256：`7ea470c1c2abd874cd7879d009cd79387d9ababcd3df18b8b67ed2030b293ba9`。
- 预测分析锁SHA256：`d46b2b07568d2aac952bf9a807757fabb1f7db499802633f8febf58137b788b0`。

主输入于16:19:20北京时间冻结；选中两条候选的六项验证于16:53:15冻结，早于第一项16:53:49提交。每臂4条生成，全部8条与历史58条共同聚类；没有根据预测结果替换名单、补抽候选或修改门槛。所有本轮平台任务按顺序提交，始终最多一个已知在途任务；未知155810另外占用一个保守名额和12星币预留。

R1原生输出链命名为binder B / target A，R0为binder A / target B。原生输出的小数序列化及ARG等价NH1/NH2命名交换在生成前的预检中识别并记录；修正的是身份映射与坐标审计适配，不是科学门槛。ESM导出CIF缺少occupancy字段时只在独立分析副本补1.0，并核对其余原始字段未变。原生归档保持不变。

## 验证内容与复现

使用Python3.12.12、Biopython1.86、NumPy2.5.4、SciPy1.18.1；可视化另用Matplotlib3.11.2。ipSAE源码commit `6174cf9e71cb1bd660cc805856a18c4871a6dec3`，脚本SHA256 `10cf9b08c68c91e06cb28526cf2026f47a3980c9048fd3226d13e3304eaf1c27`；USalign commit `23f14ffcf8647f2dc1c0e01043db3a7f3a661c28`，二进制SHA256 `f8e1799407f22e7976b44e5bf3104c75e12cd10d49ed1081d740cde2bd7d95f8`。

以下命令从仓库根运行；脚本位于上述stage目录。

```sh
uv run --group protein python <stage>/preflight_predictions.py
uv run --group protein python <stage>/audit_predictions.py
uv run --group protein python <stage>/close_probe.py
uv run --group protein python <stage>/sync_ledger.py
uv run --group protein python <stage>/report_probe.py
uv run ruff check <stage>/*.py
uv run ruff format --check <stage>/*.py
node --check <stage>/cua-reference.js
git diff --check
uv run --group protein python <stage>/seal_probe.py
uv run --group protein python <stage>/seal_probe.py --verify
```

原始结果通过平台“下载此目录”回收，旧有归档恢复器校验CRC、路径、符号链接、体积上限和已存在文件字节一致性。预检查逐项核对实体序列、任务身份、seed、参数、有限坐标、PAE形状和置信度。两次ESM的运行配置相同；Protenix单体和复合物均显式FP32。平台原生记录可验证配置与报告的模型标识，不能证明未导出的部署权重逐字相同。

正式判定前验证分析器拒绝不完整矩阵，错误证据为 `incomplete-matrix-negative-check.log`。仅用合成刚体变换验证全长/截短canonical映射和姿态RMSD不变性，误差约1e-14 Å，结果为 `prediction-geometry-guards.json`；这不是新增候选或新增生物学证据。目标叠合图 `target-only/context-overlay.png` 已视觉核对。

源检查使用冻结本地PDB 1,120,028、Swiss-Prot 576,073、HECTOR 8条。两条候选逐字追溯生成来源，各数据库执行SEG开/关BLAST及全长精确匹配；结果为 `novelty/summary.json`。未见预设近重复或全长精确命中只表示这组来源检查通过，不表示全球新颖性。没有向公网查询候选序列。

没有修改核心CYP代码或数据，也没有运行无关CYP拟合/测试。最终技术检查、统一判定与封存结果在本文件末尾记录；科学门槛失败与技术审计失败分别报告。

## 仍未验证的项目

每条入选候选仅一个seed/预测器；预测器并不等同独立实验。此探针共同替换了长度、I66身份和目标构象，不能进行单因子因果归因。糖链覆盖限于晶体部分糖链投影；表达、完整生理糖型、溶解度、实测KD、正式入围和排名均未验证。家族24父代继续保留，F2Y失败分支没有重开。

2026-11-24重新核对[赛事官方规则](https://aiprotein.sjtu.edu.cn/rules)：注册和序列截止为2026-11-30 23:59:59北京时间，每赛道最多20条不同序列，最终以截止前平台确认的完整版本为准。11月27–29日收敛窗口及11月30日18:00内部回读目标保持；本轮没有正式参赛提交。

全部候选、协议、失败分析、摘要和原始材料保持本地及已授权团队10359私有计算空间；没有Git提交、远端推送或公开上传。

## 本轮实际完成结果

10项平台任务均完成并下载：157046目标单独预测、157056原生预检、157067/157119两臂生成；157152/157170/157179与157221/157234/157263为两条候选的六项完整验证。六项原始身份、参数、PAE/置信度技术检查通过，ESM原生ipSAE与本地重算在1e-6内一致。最终平台回执截图已保存并视觉核验。

科学判定为 `stop_context_probe_no_new_qualified_family`：两臂各0/4新增跨模型合格家族；来源检查两条均通过，仍不弥补结构门槛失败。R0单体比较RMSD0.843 Å/TMmin0.977，但ESM对生成姿态27.159 Å、Pro对ESM9.431 Å；R1单体比较RMSD13.644 Å/TMmin0.470，ESM对生成姿态53.208 Å、Pro对ESM17.832 Å。没有保留新增候选，家族24父代保持。完整逐项门槛见结果文档及 `prediction-audit.json`。

技术质量检查：Ruff check通过；Ruff format --check确认14个Python文件已格式化；node --check通过；git diff --check通过。只运行与本轮脚本和记录有关的检查，没有以这些检查冒充科学门槛通过。

W5已核实1.110010星币，累计已知32.161440；未知155810另预留12。当前台账111条，历史101条运行对象原样保留；结构池66条，历史58条候选对象原样保留。候选预算计数为68，含旧阶段两次额外尝试，不能与结构池66混用。

封存覆盖原始归档、输入/分析锁、完整结果、来源检查、费用回执、当前文档及上一阶段封存索引；通过 `seal_probe.py --verify` 核对全部文件哈希。封存索引保存在stage目录的 `sealed-artifacts.json`；该文件记录实际文件数与历史不变性核验结果。

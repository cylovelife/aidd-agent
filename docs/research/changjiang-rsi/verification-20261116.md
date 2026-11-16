# 本轮路由与验证证据

## 实际装载

任务类型：AIDD竞赛研究、预算内生成/评估与GitHub研究记录同步。主流程为`agentic-kaggle-skill`及competition-intel；配套`research-rsi`（methodology、cycle-contract、stage-guide、operating-loop）、`deep-research`（applied-research、evidence-grading）、`boltzgen`、`ipsae`、`pdb`、`uniprot`、`web-access`。实际异常诊断加载`systematic-debugging`，交付加载`git-workflow`、`verification-before-completion`。

规则：项目`AGENTS.md`、`~/.codex/skills-index.md`、`~/.codex/rules/engineering-workflow.md`、`python/code-style.md`、`python/data-runtime.md`。本轮Python用于公开源码核查和ignored state中的研究审计；未改项目src/tests/依赖。没有索引要求的独立Python delivery-gate；不扩散Java/Rust/Web规则。项目架构边界、95项CYP保护清单与历史先导协议均保留。

未加载：训练/竞赛拟合、统计显著性、数据库、部署、MD训练等入口，当前无对应动作；没有启动子Agent、定时任务或后台未来执行服务。内置网页检索替代本机不存在的googler，不为搜索安装全局依赖。

## 已通过（W1闭环及W2输入准备）

- 官网rules/targets与登录团队提交页面回读；区分公开队伍筛选、官方湿实验KD排名及提交法律确认动作。
- 三批BoltzGen来源和YAML回读匹配、原生precheck、24条序列标准字符/长度/队内唯一、NPZ热点与canonical映射、目标193残基身份。
- 5条Full的FASTA/PDB/mmCIF身份、原子键/坐标配对（<0.001Å）、float32 PAE与JSON逐元素一致；本地锁定IPSAE源码10/10Å双方向重算，全部与平台6位小数一致。
- 四种受体对齐窗口、原始糖链投影、蛋白重原子距离、实际热点/末端接触；不是完整糖型验证。
- 官方USalign本地编译及自比对；24条276配对形成16个连通家族，不能解释为16个有效独立实验。
- `uv run ruff check --no-force-exclude <16个当前分析脚本>`：通过；`uv run ruff format --check --no-force-exclude <同16脚本>`：16 files already formatted。冻结历史原型不改写，格式化surface-v3重新计算除自身hash外与v2完全一致。
- 所有已生成ZIP的CRC、体积上限、解压路径和符号链接检查；原始文件独立SHA256留存；NPZ/npy均`allow_pickle=False`。
- `docs/engineering/cyp-preservation.json`中`sha256`和`relocated_sha256`共95项逐字节hash通过；未重跑CYP训练或提交。
- 文档JSON解析、相对Markdown链接存在性、W1冻结协议hash、`git diff --check`通过；新研究文档无40字符以上连续标准氨基酸序列。
- BC2输入PDB canonical37–229/链A/193残基、目标FASTA与原始坐标回读通过；原生campaign参数已确认4轨迹、1MPNN候选、单卡、非自适应设置。
- RFD4原生预检117495通过；prepared输入热点映射/序列条件/主链坐标组逐项核查，目标CA坐标零差；明确未保留糖链、未加载模型、无新候选。

## 保留的失败和未验证项

- 初版糖链解析未返回非聚合物，KeyError后修复读取路径；原失败脚本留存。
- B/C归档根目录与A本地目录不同，首次路径读取失败后按实际目录恢复。
- RFD4第一次预检被2作业并发限制拒绝；第二次停止请求与资源分配竞争，6秒封装层启动后终止；第三次真实通过。三次分别计账，不合并成一次成功。
- 首版RFD4后处理误把已解析序列条件当布尔值，断言停止；核查CIF发现其保存残基名，修正语义后与label_comp_id逐项一致。
- 公开规则的官方精确预测权重、MSA构建库、ipSAE聚合及新颖性参考库未获得；本地复核不等于官方入围。
- 没有完整糖型/His标签构象集合、湿实验KD、表达/制备验证或前三概率校准。
- W2运行和后续W3/W4的状态以执行台账为准；这里的W1验证不覆盖尚未完成的任务。

## W2 RFD4追加验证

4条生成及4条Full全部完成并配对；4/4本地ipSAE与平台精确一致，3条无蛋白<2Å冲突，candidate_0002含1处冲突且界面无置信。candidate_0001/0003为2个暂留家族；非实验标签。原生CA热点评分按实际源码与配置逐条精确复算，解释其与重原子残基接触的定义差异。新批量审计脚本在既有四条上回放，输出与冻结probe审计完全一致并额外验证运行参数和热点原子标记。原始单次系统Python没有Bio，改用项目`uv run python`后完成输入准备；没有安装全局依赖。

W3首批协议在生成前冻结，B任务117745已启动于12:56:26，26项实际透传参数与manifest一致，真实硬件V10016GB。C表位输入已准备；状态以台账为准。W3输出与BC2最终结果尚未由本节验证。

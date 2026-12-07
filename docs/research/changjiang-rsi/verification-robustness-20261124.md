# W4-A 路由与验证证据

范围：执行已冻结的12条候选×2个新seed，回收原始文件、本地复算、结构姿态复核和费用结算。全部比赛材料保留私有；没有改动src、依赖锁或CYP实验。

## 实际加载的规则与技能

- 仓库AGENTS.md、用户全局规则、`~/.codex/skills-index.md`；`engineering-workflow.md`、`python/code-style.md`、`python/data-runtime.md`。
- `executing-plans`：执行既有有限协议；`research-rsi`及operating-loop、stage-guide，复用同版本cycle-contract/methodology：先锁输入和比较口径，再根据完整分母决策。
- `ipsae`：原始PAE与结构配对，独立重算；`web-access`：在既有授权naturalPower空间执行并读取真实回执；`systematic-debugging`：调查错误seed而不将基础设施错误当生物学失败；`verification-before-completion`：以原始文件、费用及完成回执收口。
- 复用BoltzGen有界实验与溯源约束；本阶段未运行BoltzGen。没有重新调用公开研究流程、Kaggle/HF提交、Git远程交付或全局记忆更新。

Harness来自已有协议、冻结清单和Python环境。所有分析适配器在运行前冻结；两个参数偏移仅追加基础设施修正锁，原门槛与24项输入不变。

## 验证入口

工作目录均为仓库根目录，以下路径前缀为`state/research/changjiang-rsi-20261124/`。

- 每个任务先用`recover_archive.py`保存原始归档、解包并生成文件哈希；只在确认平台17项输出齐全后下载。未执行下载包中的脚本。
- `uv run --frozen --group protein python .../verify_robustness.py <input-folder>`：核对序列、seed、靶点MSA、运行参数、v2分块与精度；重新计算两个asym及max的全部ipSAE字段，再检查完整靶点、投影糖链、边界和热点接触。
- `uv run --frozen --group protein --with matplotlib python .../render_robustness.py <input-folder>`：绘制靶点对齐后的三正交CA叠图；逐张实际查看。可视判定保存在`robustness-execution.json`的`pose_review`，机器审计文件原有pending提示保留，不伪装成自动完成的人审。
- `sync_robustness_ledger_v2.py`与`summarize_robustness_v2.py`：计入全部实际尝试与费用，仅按预定24项生成资格分母。
- `closeout_robustness.py`：核对输入/分析/修正锁、历史证据与旧池、全量下载哈希、时间区间、费用、并发峰值、实际序列及seed；通过回执为`robustness-final-verification.json`。
- `export_robust_pool.py`：仅在全量最终验证通过后，从旧池逐字复制两新seed合格序列；校验长度、标准字符、唯一身份和来源哈希，输出独立私有优先池，不覆盖旧池。

已运行`uv run --frozen ruff check --no-respect-gitignore`及`ruff format --check --no-respect-gitignore`，覆盖48个审计适配器和8个执行/汇总/导出脚本，共56个文件，均通过。未运行无关CYP训练或全仓测试；不以静态检查代替24项真实预测和回收核验。

最终完成数量、哈希计数、费用、并发及时限以[结果报告](robustness-results-20261124.md)和本地最终验证JSON为准。早先`verification-20261124.md`仅记录当天诊断/准备阶段，保留其历史快照，不将其未执行状态覆盖成当时已完成。

## 保留的偏差与限制

任务155569与155582后台保存了seed17，预期为20261124；前者完成、后者发现后停止，均不计入预定24项结果，费用及原始文件完整保留。两次固定seed替换使总尝试上限变为26，阶段48星币上限与并发2不变。修正措施是仅复制已完成源任务、编辑后失焦并立即回读/提交、提交后核对服务器保存输入。具体修正说明及脚本哈希在`infrastructure-amendment-lock.json`。

一次过早打包只有6个输出，等待17项齐全后重新下载，没有重复GPU计算；一次浏览器连接中断从新标签恢复原任务，没有重新提交。失败及恢复材料保留。

自动选卡实际包含16GB/32GB V100；权重哈希未导出。旧v1与新v2之间的分数变化不能纯归因于seed。两次新采样的通过不是独立湿实验成功率、KD或官方排名。单体独立预测、第二预测器、完整糖型、新颖性与最终提交仍需后续阶段完成。

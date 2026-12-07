# W4-B 路由、原始证据与验证

2026-11-24；本文记录实际使用的方法与验证范围。最终已完成并核验22/22项固定预测，11条来源检查完整；单体10/11、复合物1/11通过探索性科学条件。科学矩阵完成与原故障任务155810终态/费用未知分别记录，不把审计通过等同全部候选通过。

## 路由与工程约束

- 主流程：research-rsi（operating-loop、stage-guide）与executing-plans；用于固定问题、有限实验、完整分母和判据。
- 领域：ipsae、pdb、uniprot；用于配对浮点PAE/坐标、公开参考数据来源和序列新颖性边界。
- 平台与故障：web-access、systematic-debugging；实际通过已登录Chrome的CUA完成私有作业与回执读取。
- 补充材料：pdf；HECTOR SI Figure S20先提取文字，再渲染页面/局部图，逐块核对8条公开序列。
- 收尾：verification-before-completion；区分完成、科学门槛失败、尚未执行及155810平台终态未知。
- 已读取项目AGENTS、`~/.codex/skills-index.md`、`~/.codex/rules/engineering-workflow.md`、`python/code-style.md`、`python/data-runtime.md`。Python脚本仅限ignored本轮state目录，署名cylovelife；未修改CYP代码、依赖锁或其它任务文件。

实际路由审计返回 `OK routed_skills=87`、规则引用可解析、Skill软链接无损坏。工程manifest识别Python、delivery=not-requested；对应已读规则hash与当前文件一致。

## 验证命令和覆盖

工作目录为仓库根；脚本目录 `state/research/changjiang-rsi-20261124-crosscheck/`。

- `uv run python .../recover_archives.py`：ZIP CRC、相对路径/大小/软链接检查，已存在原始文件须逐字节相等，保存archive与每个raw文件SHA256。
- `uv run --group protein python .../audit_predictions.py`：真实Kit/model/seed/参数、精确输入与结构序列、链/残基/原子编号、atom→token映射、完整有限PAE及pLDDT比例；同位点Kabsch和USalign、跨链距离/接触、全局与局部姿态、ipSAE双方向、部分糖链多配准投影。
- `uv run --group protein python .../audit_novelty.py`：11条原生成来源与唯一性、冻结3个本地参考库、SEG开/关6份原始BLAST输出、全长精确子串扫描；不发送候选到公网。
- `uv run python .../summarize_crosscheck.py`：输入/协议/来源/原始包hash、MSA字节、完成回执费用、候选配对唯一性和预算；`--complete`额外强制22/22且所有单任务终态完成，缺失时显式失败。
- `uv run python .../sync_crosscheck_ledger.py`：逐对象确认W4-A之前72条记录未改变，追加W4-B；已知费用、未知费用和保守预留分列。
- `uv run --group protein --with matplotlib==3.11.2 python .../render_crosscheck.py`：三正交CA视图，复合物对齐靶点、单体对齐binder，N/C分别标圆点/三角；用于视觉复查，不替代原子几何。
- `uv run --group protein python .../audit_surface_masks.py`：仅复核原有掩码，在100/400点SASA与两种新构象中取交集；描述性风险检查，不新增序列或改变资格门槛。
- `uv run ruff check .../*.py`、`uv run ruff format --check .../*.py`、`git diff --check`用于本轮脚本和文本规范。没有源码/依赖行为变更，因此未运行无关CYP全仓训练或测试。

使用既有锁定IPSAE commit `6174cf9e71cb1bd660cc805856a18c4871a6dec3`、USalign commit `23f14ffcf8647f2dc1c0e01043db3a7f3a661c28`。Protenix token PAE转为ipSAE的AF3兼容字段前，逐项验证atom/token顺序；原始0–1 atom pLDDT乘100，并与CIF取整B因子核对误差≤0.501。原始文件不被适配器覆盖。

## 真实缺口及恢复

155810批量详情持续 `n.map is not a function`，用户亦确认；钱包约0.004星币不能证明终态，始终保留12预留和一个保守在途名额。单任务回收曾因文件页异步加载及隐藏同名元素过早报“无原始结果”，定位为UI等待逻辑后改用可见文件项，原始结构实际存在，没有因该问题重新提交计算。

请求BF16但V100运行日志与manifest为FP32；保留差异，不称BF16复现。平台checkpoint文件hash与部署源码精确revision未导出；只认Kit、模型名、运行日志及实际结构证据。模型训练集可能重叠，两个预测器不等于统计独立验证。ESMFold2既有运行记录的hf_model_id为biohub/ESMFold2，与Protenix真实加载的Base checkpoint名称不同；上游[ESMFold2模型说明](https://huggingface.co/biohub/ESMFold2)用于身份交叉核对，不取代部署证据。

数据库近重复未命中不证明全球新颖；完整生理糖型/标签/膜环境、湿实验结合、KD、官方排名和正式提交均未验证。未进行Git提交或远端同步，比赛相关tracked报告和ignored原始数据均留本地；计算仅在既有授权的团队10359私有空间。

浏览器回收逻辑另存为本地CUA会话参考快照，非独立Node程序；补充读取typescript/code-style.md、runtime.md、delivery-gate.md，node --check通过。真实浏览器成功/未完成/异步文件加载分支均有当前回执；未修改网页源码或增加前端构建工具。

## 最终核验与保留证据

- 22个唯一的家族/条件对，每个对应一个成功单任务、原始下载包、精确输入/输出序列、完整有限PAE、参数及最终费用回执；家族14的156180/156184标记为155810的两次基础设施恢复。末项156184的平台成功页和0.075090费用已保存截图，不能据此推断155810的状态。
- `summarize_crosscheck.py --complete`通过22/22完成门槛。此前17/22时同命令确实拒绝完成，失败输出保留在`completion-gate-incomplete.log`；缺失观测没有填值。最终机器可读汇总与`completion-gate-complete.log`保存完整分母和费用。
- `audit_novelty.py`最终核验11/11来源、限定数据库0近重复/0全长精确命中，6组SEG开/关比对保留。`audit_surface_masks.py`覆盖11个完整配对，家族24的旧位点2/63仍在交集中；本轮不生成变体。`diagnose_target_alignment.py`输出是描述性结果，不进入资格条件。
- 11组结构的三正交图均已视觉复核，家族24保持方向与折叠；N/C标记显示家族28/30虽有接触区域重叠，仍存在序列姿态改变。修正图形布局后重新检查，无标题/坐标标签重叠。
- 运行账本前72条历史记录逐对象不变；候选摘要保留58条历史候选及其原字段，仅新增11条W4-B状态和阶段汇总。新优先池仅1条原始父代，FASTA SHA256为`71c7648293f9f4e3c46c8df79927ecf05f1da4b0a837fc4f021050126943643d`；旧11/12条池没有覆盖。
- 已核实阶段费用1.911130、累计已知30.394080星币；未知费用/状态仅155810，保留12预留。已知活动单任务0；未知不是0，累计精确总费仍为空。已知费用加预留未超过36/270上限，现金充值0。
- 本轮脚本`ruff check`、`ruff format --check`、CUA参考快照`node --check`和`git diff --check`均通过。运行目录受Git忽略；本轮没有Git提交、推送、公开序列检索或赛事正式提交。CYP源码与依赖锁未修改，未运行无关全仓训练/测试。

精确分析环境记录在`analysis-runtime-lock.json`：Python3.12.12、Biopython1.86、NumPy2.5.4、SciPy1.18.1、Matplotlib3.11.2；IPSAE脚本与USalign二进制SHA256和既有锁一致。最终`sealed-artifacts.json`关联冻结输入、公开来源目录、原始包manifest、完成回执、分析输出、脚本、报告、图形与决策指纹。所有相对证据路径均位于`state/research/changjiang-rsi-20261124-crosscheck/`，原始文件不在公开仓库中。

有限优化决定已记录在`optimization-decision.json`与[下一阶段安排](next-stage.md)：家族24、最多2条单点表面变体、保留父代配对对照、额外规划上限20星币；具体替换与量化改善判据在下一实验前冻结。本轮变体生成和运行均为0，未将计算支持宣称为亲和力或排名提升。

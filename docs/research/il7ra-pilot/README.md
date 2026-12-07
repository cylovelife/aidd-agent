# IL-7Rα 可行性验证

2026-11-16 更新。用户已完成报名；团队工作区 10359 已核实分配 300 星币。
**生成、完整靶点独立复折叠、原始 PAE 导出及本地 ipSAE 重算的工程闭环已通过。**
任务 100595 的 8 条中 1 条通过内部过滤；该 input_3 的完整靶点 Fast 验证（116700）ipSAE 为 0 / 0.011031，
Full + 靶点 MSA 验证（116771）为 0.279917 / 0.390913，均已本地重算。
但参考 N151 糖链投影仍出现 0.7–1.0 Å 的严重近接触，暂不作为正式提交候选；这不是湿实验无效的证明。
团队余额 299.803；本阶段 MSA/Full 消耗约 0.131。下一轮先审计无糖链遮挡的表面，再冻结新的有限生成批次。
当前结果与下一阶段锁定见 [完整靶点验证](full-target-validation.md)；历史见 [首轮平台结果](platform-run.md)与[报名记录](registration-prep.md)。
用户已自行完成报名；没有比赛序列提交、代发消息或购买算力。已向 AsterFire 上传本次公开靶点输入并创建计算任务。

## 靶点及结构审计

以[当前赛事靶点页](https://aiprotein.sjtu.edu.cn/targets)为准：P16871-1，Glu21–Asp239，219 aa；
参考结构 3DI3 chain B。早期宣传稿的 Met1–Gly236 已不能作为当前输入。
原件来源及哈希见 [sources-lock.json](sources-lock.json)。

实际解析 UniProt JSON 和 RCSB mmCIF，得到：

- 3DI3 受体聚合物 223 aa，前 4 aa 为表达残留 GSHM；后 219 aa 对应官方区间。
- 当前 canonical 序列与结构聚合物的直接比较发现 **I66T** 差异。结构中的历史 mutation 字段还记载另一位置，
  因而不能用 mutation 元数据替代直接序列核对。
- 仅 193 个受体残基有坐标：UniProt 37–229。21–36、230–239 缺失，不能把缺失坐标当作真实暴露表面。
- 编号映射：UniProt = label_seq_id + 16；作者编号 = label_seq_id − 4。
- N49、N65、N151 有解析的 NAG 糖链片段；UniProt 另标注 N182、N232、N233 等预测位点。
  已解析糖链不代表实验试剂的完整糖型。

生成用参考构象可以保留这一结构，但每个候选必须对 `target.fasta` 的完整 219 aa 官方序列重新预测复合物。
既不静默修改侧链，也不把参考结构截段的得分充当完整靶点结果。

## 本地输入包

原件及输出均位于忽略目录：`state/research/il7ra-pilot-20261113/`。
`bundle-v1/` 包含 canonical FASTA、原始 mmCIF、全环境 context.pdb、网页兼容 receptor.pdb、
BoltzGen 候选配置 pilot.yaml 和 audit.json。

`pilot.yaml` 选择受体 B 和糖链 C/D/E，移除天然 IL7 伙伴；`receptor.pdb` 只有受体的 193 个有坐标残基，
供仅支持 PDB 的平台使用，并明确不含糖链。平台无法保留糖链时，必须用 context.pdb 对输出回查碰撞。
平台任务 100595 已通过 BoltzGen 原生配置检查，且完整生成 pipeline 已成功；候选质量与限制见 platform-run.md。

复现准备，不联网、不启动 GPU、不上传：

```bash
uv sync --frozen --group protein
uv run --group protein python -m aidd_agent.entrypoints.protein_pilot \
  --sources state/research/il7ra-pilot-20261113 \
  --lock docs/research/il7ra-pilot/sources-lock.json \
  --output state/research/il7ra-pilot-20261113/bundle-v2
```

输出目录必须不存在；输入哈希变化即失败。准备程序只使用新分层模块，不调用冻结 CYP 模块。

## 有限基线协议

1. 先确认登录后平台实际模型、版本、免费额度、扣费提示及导出能力，再锁定该平台配置。
   第一选择为可导出结构和 PAE 的 BoltzGen；平台未提供时，先检查其真实可用流程，不编造 API。
2. 一次最多生成 **8 条、60–100 aa** 的 minibinder；不使用任何已知同靶点 binder 作为起点。
   保留所有成功、失败和被过滤结果，不自动追加搜索批次。
3. 一个生成任务加至多 8 个完整靶点复折叠样本；各样本一 seed、一 sample。若平台允许指定 seed，则固定并记录；
   若不允许，明确记录不可重现因素。单个任务最长 60 分钟，超时保留证据并停止追加。
4. 总支付上限 **0 元**；免费额度不足、必须正式参赛才给额度、必须付费或不能导出关键产物时，只暂停依赖步骤。
5. 检查氨基酸合法性、长度、重复、结构与序列一致性、完整靶点身份、PAE 链序和尺寸。
   对 I66T 附近、缺失边界、糖链和 C 端标签风险单独标记。候选序列不得自带标签、信号肽或 Fc。
6. 评分先固定探索性 PAE/距离 cutoff=10 Å/10 Å，并同时保留两个方向和 min/max；它们**不是已确认的官方 cutoff**。
   平台的 Boltz/AF3 复折叠只能算替代验证；即使叫 ESMFold2，也要核对完整配置才能称为官方设置复现。

工程通过条件：至少一条真实生成候选完成合法序列、匹配结构、完整 canonical 靶点复折叠及可信 PAE 导出的闭环；
记录实际成功率、时间、资源和失败类型。没有 PAE 则只能认定生成阶段通过。
科学判断另行给出：8 条小样本只能发现明显不可行与流程瓶颈，不能估计稳定的命中率，更不能确认亲和力或创新突破。
是否正式参赛取决于该闭环、剩余资源和候选结构审查，不以一个未经校准的 ipSAE 阈值自动决定。

## 工具和技能

- 本机为 16 GiB Apple Silicon，无 NVIDIA CUDA；已安装可选 `protein` 依赖组，Biopython 1.86、PyYAML 6.0.3，
  项目原依赖锁版本未改变。初始独立准备环境已由项目可选依赖组替代并清理。
- BoltzGen 源码审查固定于 `6472b44e8072187e6eaa51271ae6838245206013`，版本 0.3.2；
  CUDA 执行环境和模型权重尚未安装。本机不承担设计推理；AsterFire 实际 Kit 1.0.25 使用 BoltzGen1 + Boltz2，不能声称部署了同一版本。
- ipSAE 官方源码位于 `state/tools/IPSAE/`，固定于 `6174cf9e71cb1bd660cc805856a18c4871a6dec3`。
  真实运行其 AURKA/TPX2 AF3 示例，ipSAE 的两个方向 0.448952/0.866498，以及 d0chn/d0dom 与参考输出一致。
  这不是 IL-7Rα 结果。完整行对账失败：示例缺 AF3 summary，ipTM_af 不可用；LIS 与旧参考略有差异。
  保留原始输出和限制于 `ipsae-smoke/verification.json`，不把脚本填的 0 当作有效 ipTM。
- 安装 `uniprot`、`pdb`、`boltzgen`、`ipsae`，来源 Adaptyv commit
  `59dd63374314baa2fb1f9864f190775bd7466647`，保留 MIT 许可并按当前上游校正了旧 CLI、输出格式及运行边界。
  canonical 为 `~/.agents/skills/`，已同步 Codex/Claude/ZCode/WorkBuddy 文件。
  当前聊天手动读取了这些技能；新聊天可重新发现 catalog。WorkBuddy 自动可见性存在 drift，未擅改其设置。

## 免费资源入口及实际申请条件

[支持平台公告](https://sidereus-ai.com/news/29)列出以下资源。它们是各赞助商独立运营的工具福利，
尚未找到可直接领用的通用 GPU 虚拟机申请表；“免费使用”也不等于无限算力。

| 平台 | 公告承诺 | 当前操作路径与缺口 |
|---|---|---|
| [AsterFire](https://sidereus-ai.com/login) | 比赛期间选手登录可免费使用 | 11 月 16 日团队工作区 10359 已分配可用额度 300 星币；Fast、MSA、Full 三项任务结算后余 299.803。原个人钱包争议保留为历史问题 |
| [OriBench](https://oribench.lglab.ac.cn/) | 比赛期间选手登录免费使用 | 网页的 Origene 试用入口需账号登录；尚未登录，尚未证明其可替代蛋白设计任务 |
| [书生端砚](https://discovery.intern-ai.org.cn/chat) | 选手定量免费试用 | 需核查登录后的限额、模型及导出能力 |
| [MatwingsVenus](https://matvenus.com/zh/sign-in) | 选手账户 10 万积分 | 未核实到账条件、比赛身份要求与每任务消耗，不能视为已到账 |
| [SPONGE Mokda](https://sponge-mokda.cn/) | 比赛期间选手登录免费使用 | 备用；尚未登录或验证设计模型 |

公告把权益对象写为“参赛选手”。**用户已完成报名，专项团队额度已实际可用**；此前个人普通试用与团队钱包分开记录。
报名和平台沟通由用户完成；Agent 没有代发消息。

## 验证与路由记录

本任务复用 deep-research、agentic-kaggle-skill、executing-plans、web-access，安装阶段读取 skill-installer、writing-skills，
实现读取 test-driven-development，收尾读取 verification-before-completion；新领域入口为上述 4 个技能。
规则：项目 AGENTS.md、Python code-style/data-runtime、engineering-workflow、agent/skill-subagent-design。
Harness 对本次分层扩展 adequate，无需改写冻结研究指令。未加载 BindCraft/PyRosetta、RFantibody 或大规模训练流程。

本地已经核对：FASTA 长度/端点、PDB 导出回读的 193 残基与 I66T 差异、源文件与输出哈希、YAML 结构。
新测试覆盖 1-based 区间、非法序列、错位长度、突变编号、哈希变化失败和旧输出保护。
最终工程检查结果见本目录 acceptance.md。

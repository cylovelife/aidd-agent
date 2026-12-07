# 2026-11-13 验收证据

> 历史验收快照。2026-11-16 增量验收：团队任务 116700 成功，完整 219+67 aa 结构与 286×286 float32 PAE
> 一致性检查通过，固定 ipSAE 的全部数值字段与平台一致；工程闭环通过，候选科学证据仍弱。
> 后续 MSA 平台任务 116746 在命中提取阶段失败，原件保留；本地 HMMER/MAFFT 恢复并经 113 行 A3M 质检。
> Full 任务 116771 成功，真实 MSA 调用与原始产物核验通过，ipSAE 本地重算 0.279917 / 0.390913。
> 糖链投影存在严重近接触，仍暂不提交候选；余额 299.803。当前结果、命令与证据见 [完整靶点验证](full-target-validation.md)。

## 已通过

- `uv sync --frozen --group protein`：依赖锁安装成功，Biopython 1.86 / PyYAML 6.0.3。
- `uv run pytest`：81 passed，3 skipped，123.57 秒；可选神经依赖未运行，不把 skip 视为验证。
- `uv run mypy src/aidd_agent`：38 个源文件通过。
- `uv run ruff check .`：通过；`uv run ruff format --check .`：115 个文件通过。
- `git diff --check`：通过；冻结 CYP 哈希测试通过。上述代码检查后只新增运行证据及文档，源码/依赖锁 hash 未变化。
- 锁定的 P16871 JSON / 3DI3 mmCIF 生成 bundle-v1；导出 PDB 回读为单受体 B 链、193 残基、作者编号 17–209，
  对应 canonical 37–229，仅 I66T；完整 FASTA 219 aa。输入与输出 hash 已记录。
- 平台任务 100595 原生配置检查、8/8 生成、逆折叠、复合物/单体折叠、分析和筛选成功。
- 任务完成回执：2026-11-13 11:18:27，北京时间；耗时 22分27秒；8 条中 1 条通过默认过滤。
- ZIP CRC 和路径检查通过，135 个归档条目，逐文件 SHA-256 已保存。核心配置、结构、CSV、NPZ、成功日志已回收。
- 8 条设计链与 CSV 完全一致，64–91 aa、标准氨基酸、唯一；8 条受体序列核对通过。
  首名 input_3 的靶点/糖链接触与天然 IL7 空间关系已审计，原始数值见 local-audit.json / context-audit.json。
- ipSAE 上游 AF3 示例真实执行成功，三类 ipSAE 字段与参考一致，两方向 0.448952 / 0.866498。
  该示例不是 IL7RA 数据。完整行比较未通过：缺失 summary 使 ipTM_af 不可用，LIS 存在小差异。
- Skill 分发后文件 `changes=0 conflicts=0`；路由审计 `routed_skills=86`，引用和软链通过。

## 未通过、受阻和未验证

- **完整可行性闭环尚未通过**：canonical 219 aa + input_3 的 ESMFold2 输入和参数已保存、网页已填入，尚未提交。
- 免费额度受阻：实际扣 4.49 星币后余额 −0.49；200 Beta 月度额度未抵扣。钱包约 1.5 GPU 卡时与
  runner 单 GPU /22分27秒不一致，原因待平台解释。没有充值、订阅或现金支付；不追加 GPU 任务。
- 平台内部 Boltz2 实际为 5 diffusion samples、target_templates=true，目标只有 193 aa 参考截段。
  该结果不能作为官方 1 seed /1 sample /no-template /完整目标评分复现。
- 导出 NPZ 无完整原始 PAE 矩阵；native ipSAE 值是平台聚合结果，不能独立重算，也不能当作本地 10/10 Å 分数。
- 首名接触 C 端缺失边界且存在氧—碳 2.50 Å 糖链近接触；独立验证、完整糖型、标签影响与实验活性未验证。
- 8 个小样本的 1 个几何通过者不能支持稳定命中率、亲和力或创新突破；未完成赛事参考库查重。
- Mac 没有 NVIDIA CUDA；本机没有安装 BoltzGen CUDA 运行栈或模型。平台与所审阅最新上游版本不同。
- 用户已确认领取赛事权益需要先报名，并随后明确确认已提交且看到成功提示；报名完成的证据为用户报告。
  飞书记录页需登录，Agent 没有平台回执副本；同日钱包回读仍为 −0.490，未见额度到账。没有重复报名或代发消息。
- WorkBuddy 可见性检查仍有 4 个新增技能和既存 research-rsi 的 override drift；文件已同步，未更改宿主设置。
  未验证跨宿主实际模型触发。

## 实际装载的技能与规则

领域/任务入口：deep-research、agentic-kaggle-skill、research-paper-writing（最初研究阶段）、executing-plans、web-access。
安装与实现：skill-installer、writing-skills、test-driven-development；完成检查：verification-before-completion。
新增并读取：uniprot、pdb、boltzgen、ipsae。
规则：项目 AGENTS.md、skills-index、Python code-style/data-runtime、engineering-workflow、agent/skill-subagent-design。
没有加载或安装 BindCraft/PyRosetta、RFantibody、大规模训练流程。

源数据、实现 hash、运行归档和后续输入均保留；没有 Git 远程提交或比赛序列提交。
本次公开靶点输入已上传 AsterFire，完整平台记录见 [platform-run.md](platform-run.md)。

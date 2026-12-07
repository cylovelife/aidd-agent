# 11月26日最终候选收敛与提交准备

2026-11-26，naturalPower，IL-7Rα minibinder。用户授权按现有证据确定名单并准备CSV及方法摘要，**本轮不得正式提交**。用户要求最晚北京时间 **2026-11-27 19:00** 完成正式提交，覆盖此前11月29–30日的内部安排；官方硬截止仍为11月30日23:59:59。

## 名单决定

仅纳入家族24未修改父代 `W3-RFD4-C/candidate_0003`，70 aa，生成任务117812。提交名称固定为 `naturalPower_IL7RA_F24_P0`。序列保持生成器原始成熟单模块本体，不增加标签、信号肽、接头或突变。

序列SHA256为 `dcdd5d79df3b67c8455abc0e0c9cad36b5f50044b1461168f61013a0679c9c78`。真实序列与提交文件保存在Git忽略的 `state/research/changjiang-final-20261126/`。

本轮选择沿用既有必要条件，不在观察失败后放宽阈值。家族24是W4-B中唯一同时具备单体、跨模型复合物与限定来源检查支持的原父代；W4-C新seed父代对照继续通过。只交1条会缩小候选覆盖，但现有证据不支持把其余研究候选提升为同等级最终名单。这是保守的提交选择，不证明它比扩大名单更可能获得湿实验命中，也不将内部阈值当作官方准入线。

## 恢复与执行清单

1. 核对当前官网规则、赛道、登录队伍和提交表单，仅只读访问。
2. 复核历史封存文件、候选来源、精确序列、预测结构/PAE配对及固定判据；不启动新生成或GPU作业。
3. 生成唯一正式准备版CSV、可直接粘贴的方法摘要及身份/文件指纹清单。
4. 独立回读CSV，检查两列表头、行数、字符、长度、名称/序列唯一性和锁定身份，验证篡改/缺失输入会被拒绝。
5. 保存本轮验证报告并更新恢复入口。本轮完成点是本地材料就绪；上传、同意协议和正式提交不在本轮执行。

后续正式提交时，从本文件及本地包的README恢复，先运行包校验，再核对账号naturalPower、IL-7Rα赛道及平台当前版本。用户解除“先不要正式提交”后才能上传；涉及协议接受时遵循实际平台要求。最终完成须有平台成功确认、回读设计ID/序列数量/方法摘要及可归档回执，不能以本地校验冒充。

## 支持与排除依据

| 检查 | 家族24父代证据 |
|---|---|
| 原始身份 | 生成任务117812；70 aa；原生成CIF、冻结FASTA、ESM结构、Protenix输入/结构及提交CSV的序列一致；无Cys、未人工增加融合片段 |
| ESMFold2 Full | 初始seed42 min ipSAE 0.733594；固定复测seed17/20261124分别0.726236/0.728020，两次保持资格和原结合模式 |
| Protenix单体 | 155977；CA/atom平均pLDDT 93.79/91.58；对ESM同位点CA RMSD 0.642Å、TMmin 0.95661 |
| Protenix复合物 | 155987；10/10Å双方向ipSAE 0.867235/0.791466，取min 0.791466；重原子最短距离2.199Å；全靶点配准pose RMSD 2.559Å；接触Jaccard 0.793 |
| 后续父代对照 | W4-C的156537/156565/156920均通过对应绝对支持条件；父代保持不变，F2Y未替换 |
| 限定来源检查 | 冻结PDB SEQRES、Swiss-Prot及HECTOR 8条公开设计，SEG开/关检查；无内部定义近重复或全长精确匹配；不等同于官方完整参考库准入结论 |

其它10条W4-B父代未纳入，保留其原始证据及失败原因：

| 家族 | 已有未通过项 |
|---|---|
| 14 | 跨链重原子近接、全长配准姿态偏差、ipSAE |
| 15 | 跨链重原子近接、ipSAE |
| 19 | 跨链重原子近接，最短1.891Å |
| 20 | 全长配准姿态偏差5.657Å；结果后的局部配准诊断不恢复资格 |
| 22 | ipSAE |
| 23 | 单体门槛及跨链重原子近接 |
| 26 | 跨链重原子近接、姿态偏差、接触不一致 |
| 28 | 跨链重原子近接、姿态偏差、ipSAE |
| 29 | 跨链重原子近接，最短1.767Å |
| 30 | 全长配准姿态偏差、ipSAE |

F2Y变体因Protenix父代配对pose变化2.582Å未通过事前条件；W5的R0/candidate_0002、R1/candidate_0003均未通过完整验证。它们与早期未晋级候选均不补入最终CSV。当前原生结构池仍为66条、37家族，人工F2Y衍生物单列；研究池大小不等于合格提交数。

## 实际交付与状态

- 唯一待上传CSV：[IL7RA_naturalPower_20261126.csv](../../../state/research/changjiang-final-20261126/delivery/IL7RA_naturalPower_20261126.csv)。
- 可直接粘贴到平台的方法摘要：`state/research/changjiang-final-20261126/delivery/method-summary.txt`，1743字符，包含实际生成/验证方法、最终ID、排重范围及证据边界，无本机路径、账号凭据或日志正文。
- 使用说明：同目录 `README.txt`；9个核心包文件的SHA256固定在上级 `package-manifest.json`。
- 逐条原始依据与本轮复算：上级 `evidence-audit.json`、`rechecked/`；本轮最终校验结果为 `verification-result.json`。
- 真实序列、CSV及审计材料均在Git忽略的state目录。tracked文档只保留必要摘要与身份指纹，本轮未Git提交、推送、上传文件或运行新GPU任务。

2026-11-26通过已登录Chrome只读回读队长概览和[提交表单](https://aiprotein.sjtu.edu.cn/app/submissions)：naturalPower、公开报名、队长、提交开放，已确认列表显示“还没有确认提交的序列”。表单支持CSV/XLSX/XLS、最多20条、≤10MB、至少含name/sequence；本包按用户转达的组委会要求只使用CSV两列。方法文本最多8000字，PDF≤20MB。未选择文件、未填写方法、未勾选协议或点击上传。该观察是当前登录态证据，不是正式提交回执。

重新回读[赛事细则](https://aiprotein.sjtu.edu.cn/rules)与[靶点页](https://aiprotein.sjtu.edu.cn/targets)，确认IL-7Rα为minibinder、40–100 aa，完整靶点为P16871-1 E21–D239，官方靶点C端His标签由赛事处理。完整生理糖型、标签与膜环境未显式建模；湿实验KD、表达/溶解度、官方入围与排名均未验证。组委会完整冻结参考库及全部专利未获得，不将有限本地排重表述为已通过官方新颖性审查。

## 本轮路由与验证证据

类别：现有比赛证据收敛、仅本地提交材料准备。已加载 `agentic-kaggle-skill`（competition-intel；submission-endgame仅参考本地包装适用部分）、`writing-plans`（执行/恢复）、`ipsae`（配对PAE/坐标与方向聚合）、`spreadsheets:Spreadsheets`（按用户CSV格式覆盖XLSX/排版默认）、`web-access`、`verification-before-completion`。未开展新靶点准备、生成、训练、论文撰写、统计推断或远程同步，因此不加载对应科研/生成/Git流程。

规则：项目AGENTS、skills-index、engineering-workflow、python/code-style，以及一次性MJS的typescript/code-style、runtime、delivery-gate。源码、依赖锁与CYP冻结区不变；Python/MJS仅为本地忽略目录中的材料生成与核验脚本。Harness对本任务所需的来源、状态、命令与保密边界已有覆盖，无需补写项目约束。

以下命令在仓库根目录执行，均已通过：

```bash
uv run --group protein python state/research/changjiang-final-20261126/prepare_evidence.py
# 3307个唯一历史state文件hash一致；原始生成身份、PAE与链/原子映射通过；
# 家族24的Protenix单体/复合物2项从原始结构重新计算。

/Users/cylove0330/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node state/research/changjiang-final-20261126/build_csv.mjs
# Artifact Tool写入并回读两列文本，RFC4180转出UTF-8无BOM/CRLF；
# 1行候选、113 bytes；内部PNG已视觉核对列名、完整ID及70 aa序列。

uv run python state/research/changjiang-final-20261126/verify_package.py --seal --deep --self-test
# 9个核心包文件指纹、3307个原始证据文件再次回读；
# 空文件/空候选、错表头/多列、重复/超20条、非法字符/长度、
# 合法氨基酸篡改、错ID、空格/BOM、缺失/超长方法等14类均拒绝。

uv run ruff check state/research/changjiang-final-20261126/prepare_evidence.py state/research/changjiang-final-20261126/verify_package.py
uv run ruff format --check state/research/changjiang-final-20261126/prepare_evidence.py state/research/changjiang-final-20261126/verify_package.py
/Users/cylove0330/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node --check state/research/changjiang-final-20261126/build_csv.mjs
git diff --check
git check-ignore state/research/changjiang-final-20261126/delivery/IL7RA_naturalPower_20261126.csv state/research/changjiang-final-20261126/evidence-audit.json
/Users/cylove0330/.codex/scripts/skill-route-audit.sh
```

路由审计：`OK routed_skills=74`、rule_references resolved、skill_symlinks no-broken-links。未运行与材料准备无关的全仓pytest、CYP训练或工程构建；本轮未新增或修改业务代码。旧未知任务155810的终态/费用仍未知，其保守预留不因本次材料准备清零。

本地材料核验完成。正式上传、协议接受、系统成功确认及提交后回执均未执行，须在用户解除本轮暂不提交限制后完成，并满足11月27日19:00的用户期限。

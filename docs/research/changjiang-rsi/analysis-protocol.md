# W1 分析口径补充（2026-11-16）

在B/C结果回收前明确；A的已完成结果保留原审计并作兼容回放。原wave1-protocol.md保持字节不变。

- 每批原始NPZ只以allow_pickle=False读取。binding_type中BINDING位点须映射到该批指定canonical热点，design_mask数须等于binder长度。软条件不保证最终界面位置；以实际4.5Å接触定义表位。
- 新批次除全受体对齐，还分别检查两个结构域及预定热点附近窗口（最小热点−15至最大热点+15，限制在37–229）。同时报告对齐RMSD；高变形窗口不作单一碰撞证据。A旧审计保留且另存v2，不覆盖。
- 序列相似度：Biopython全局对齐，match1/mismatch−1/open−2/extend−0.5，首个最优对齐的相同残基数/较长序列长度；非官方查重。
- 结构相似度：US-align仅比较binder A链，无fast、无镜像、无柔性对齐。保存两种长度归一化TM-score；取较大值≥0.70即视为相关，保守避免把短骨架嵌入长骨架当独立机会。序列identity≥0.70也连接；连通分量为家族，并报告传递聚类。
- 本地编译[官方USalign](https://github.com/pylelab/USalign)，revision `23f14ffcf8647f2dc1c0e01043db3a7f3a661c28`，版本20261019。命令`c++ -O3 -ffast-math -o USalign USalign.cpp`；编译通过，有4条上游sprintf弃用警告。仅本地计算，不上传候选。自比对TM1/TM2=1、71残基身份一致。
- A批8条被分成6个相关家族，其中仅1条通过内部过滤；家族数不等于有效候选数或独立实验机会。
- 不改变Full min ipSAE≥0.30的资源门槛，不更换种子或放宽组成过滤。

# VW-536｜静态场景派生占用压缩：真实静态场景派生占用的独立A/B/A

状态：REVISE（北京13:40最新根独验；仅离线工具）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Viktor Kämpe, Erik Sintorn, Ulf Assarsson (2013), *High Resolution Sparse Voxel DAGs*, ACM Transactions on Graphics 32(4), Article 101, DOI 10.1145/2461912.2462024，[机构记录](https://research.chalmers.se/publication/182658)。借鉴二值占用树相同子结构共享，用于虚拟建筑静态显示/眼睛只读辅助采样。区别VW364–371三角包围层级、VW372–379显示几何共享、VW276–283连接压缩。本论文是二值采样表示的无损缩减，不是原始向量无损转化，也不含材质压缩。不得以体素取代原始向量几何、实体碰撞、游戏权威或视觉外观。仅静态自制建筑研究，不用于真实世界追踪、武器或目标控制。原创，不复制论文代码、图或原文。

## 独立工作
真实A1与A2分别重新采集向量七缓冲并由独立参考重新采样，B采用不同seed真实建筑或分辨率；逐格绑定各版本占用，检验DAG只压缩这份派生信息，原始向量状态不被修改。 不依赖其他候选回执。

## 验收与反例
A1/A2真实来源及七缓冲精确，B实际不同；压缩前后逐格精确，采样误差分开；伪A2、重签非法index、占用变化、混跨世界/分辨率、缺未知标记均拒，真实眼睛接入与GPU均WAIT_INPUT。 实际源、版本及域须可独立验证。

## 交付
- 只新增 `tools/vw_sparse_voxel_dag_536/`、`tests/test_vw_sparse_voxel_dag_536.*`、`docs/research/VW-536-SPARSE-VOXEL-DAG.md` 等必要独立文件，不改原工具/生产，不推，不自行派代理。
- 真实源码链、源hash、实际输入输出SHA/字节、独立正反例、复跑及实际CPU；GPU/运行时未测标WAIT_INPUT。无生产或原始向量写回。
- 每项独立纯文本patch、报告、SHA和字节；4–10项合并一次由所有者人工确认发送，不打ZIP，不含私人文件。

## 2026-12-27 北京11:40 新回独立复验（REVISE）
REVISE：旧4/4同rev独立重采测试过；把A1整个目录复制到另路径仍run_aba_occupancy_gate SELF_CHECK_PASS；真实新scene_revision=3但七缓冲相同报source diverged。区分源几何相等与观测身份，绑定真实独立采集，不靠同路径/记录SHA。
29项（P3最后22 READY，P1 606–612七项）实际回稿，33/33附件字节、29/29patch SHA及独立树、反向应用全部精确，P1联合tree5d0434f400a0343e785261496931fd23b7cf887f、29联合tree0f48a25b8005ddbdfac55abaa369ef82a8083753。根实际Node24真实Three r180七P1 32/32断言；P3原测试固定其他环境fixture目录，根以仓内R3真实重新采集seed11 nw/ne及seed17 nw、同rev独立A2，测试代码不改仅运行时绑定本次实际目录，60/60通过；另rev3 A2七缓冲相等但3门禁拒及550旧快照拒。GPU/浏览器/实际眼睛/生产均未验；2 PREP、18 PARTIAL、9 REVISE。三族common分别6/8/7份字节一致，归组时去重。
详见[本批复验](../batches/p3-cleanup-and-p1-lifecycle-20261227-1140.md)，原编号处理，缺真实GPU/实战保持WAIT，未改main。


## 2026-12-27 12:26 R2 独立复验
REVISE：三门禁共同根因：同真实A1目录拷贝，测试helper给不同自报capture_id和新inode，B真实seed17，仍SELF_CHECK_PASS/verified。几何等价rev3修复保留，复用425真实独立采集一次共同合同，不再各写门禁。。详[九项复验](../batches/lifecycle-p3-r2-20261227-1226.md)。不修改产品main、未验真实GPU/生产。


## 2026-12-27 13:40 根独验
VW-536/552/560 均 REVISE 同一缺陷：直接读取旧目录现在诚实 UNKNOWN，有实质进步；但三个公开 run_live_* 仍接受任意runner，返回 STATIC_REFERENCE_PASS 的注入runner把同一真实A1目录分别拷入A1/A2、B取真实seed17，三者都SELF_CHECK_PASS / provenance_verified=True / observation_identity_distinct=True。实际根使用默认425真独立采集536已PASS（752→463→752，rev1/2/3，13488.787ms）说明真正可信路径可用。不要再各自重写或重跑三套相同门禁：将实际425进程调用与测试替身分离，只有可信路径可报独立来源，复用一次真实采集产生的只读结果；不要给任意注入回调相同信任等级。GPU/实际眼睛仍WAIT。。详[20项独验](../batches/helium-20-rework-g3-20261227-1340.md)；保持真实GPU/UI/生产WAIT，不推产品main，不重复派现有号。

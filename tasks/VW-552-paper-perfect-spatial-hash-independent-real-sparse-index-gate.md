# VW-552：真实只读稀疏索引独立验收门禁

状态：REVISE（北京13:40最新根独验；仅离线工具）

## 论文与限界
Sylvain Lefebvre, Hugues Hoppe (2006), *Perfect Spatial Hashing*, ACM TOG 25(3):579–588, DOI 10.1145/1141911.1141926，[作者](https://hhoppe.com/proj/perfecthash/)。研究静态稀疏图形记录的紧凑只读直接查询，区别 VW529–536 的占用树共享及其他空间层级。只针对自制游戏静态建筑显示/离线眼睛数据，非物理、碰撞、瞄准或导航。原向量、渲染权威及生产路径不改；不把整数索引格子当建造网格；不得将论文耗时当本引擎实测。

## 独立任务
独立最小实现/参考字典复核静态键全集、所有负载、缺失点、版本和A/B/A；不得依赖其他未交任务或相信候选的自报PASS。

## 验收
从真实main独立三次生成，oracle对照逐键逐值；至少错源、漏记录、错槽、伪A2、恶意非成员、空表、预算非法7类反例；出完整来源与可复跑证据。

先定位真实源和消费者（AGY R3、web/tw-buildings、tools/vw_toolchain），从固定主线真实生成并记录源commit/tree、文件SHA、seed/building/版本、数据数量；如某来源不支持，标明WAIT_INPUT，不用自造数据冒充。每项原型独立，不依赖其他未回补丁。原始记录和几何保持一致，测试须独立oracle，不能仅测试候选自己。仅新增离线tools/tests/docs，交独立纯文本 .patch、SHA256、字节数、精确候选tree、逐条测试与复跑命令、局限，GPU/真实实战未测则WAIT_INPUT；不改生产、不推main、不发ZIP、不复制论文源码/图。不能满足目标标PARTIAL/REVISE，不伪造PASS。

## 2026-12-27 北京11:40 新回独立复验（REVISE）
REVISE：原2/2复跑，A1复制目录仍run_psh_aba_gate SELF_CHECK_PASS；独立A2 rev3七缓冲等值仍报source divergence。必须以真实采集来源/身份和语义对照独立验，而非路径/record SHA。
29项（P3最后22 READY，P1 606–612七项）实际回稿，33/33附件字节、29/29patch SHA及独立树、反向应用全部精确，P1联合tree5d0434f400a0343e785261496931fd23b7cf887f、29联合tree0f48a25b8005ddbdfac55abaa369ef82a8083753。根实际Node24真实Three r180七P1 32/32断言；P3原测试固定其他环境fixture目录，根以仓内R3真实重新采集seed11 nw/ne及seed17 nw、同rev独立A2，测试代码不改仅运行时绑定本次实际目录，60/60通过；另rev3 A2七缓冲相等但3门禁拒及550旧快照拒。GPU/浏览器/实际眼睛/生产均未验；2 PREP、18 PARTIAL、9 REVISE。三族common分别6/8/7份字节一致，归组时去重。
详见[本批复验](../batches/p3-cleanup-and-p1-lifecycle-20261227-1140.md)，原编号处理，缺真实GPU/实战保持WAIT，未改main。


## 2026-12-27 12:26 R2 独立复验
REVISE：同536，共同反例真实源A1复制并自签manifest仍SELF_CHECK_PASS，复用公共真实采集合同，不重写独立索引。。详[九项复验](../batches/lifecycle-p3-r2-20261227-1226.md)。不修改产品main、未验真实GPU/生产。


## 2026-12-27 13:40 根独验
VW-536/552/560 均 REVISE 同一缺陷：直接读取旧目录现在诚实 UNKNOWN，有实质进步；但三个公开 run_live_* 仍接受任意runner，返回 STATIC_REFERENCE_PASS 的注入runner把同一真实A1目录分别拷入A1/A2、B取真实seed17，三者都SELF_CHECK_PASS / provenance_verified=True / observation_identity_distinct=True。实际根使用默认425真独立采集536已PASS（752→463→752，rev1/2/3，13488.787ms）说明真正可信路径可用。不要再各自重写或重跑三套相同门禁：将实际425进程调用与测试替身分离，只有可信路径可报独立来源，复用一次真实采集产生的只读结果；不要给任意注入回调相同信任等级。GPU/实际眼睛仍WAIT。。详[20项独验](../batches/helium-20-rework-g3-20261227-1340.md)；保持真实GPU/UI/生产WAIT，不推产品main，不重复派现有号。

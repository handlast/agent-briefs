# VW-560：新机位静态预览的独立证据门禁

状态：REVISE（北京13:40最新根独验；仅离线工具）

## 论文与适用域
Jonathan Shade, Steven J. Gortler, Li-wei He, Richard Szeliski (1998), *Layered Depth Images*, SIGGRAPH '98, 231–242, DOI 10.1145/280814.280882，[作者机构](https://grail.cs.washington.edu/projects/ldi/)。多视图样本在统一参考图像中分层保存，便于合成受控新机位的显示预览。本批与VW260–267单深度法线和VW529–536静态占用不同，严格限自制虚拟建筑静态美术QA、只使用已实际渲染的可见样本，不探测未观测对象，不用于实体定位、碰撞、导航、实战或瞄准。后层及重投影均不能冒充当前相机实际观察。禁止改权威/生产。

## 独立任务
以原始真实渲染相机A、B、C及独立重跑A作为参考，用已观测源样本生成仅用于显示的派生预览，并对未覆盖区域诚实计数；评估与实际目标图差异。

## 验收
固定真实源和相机独立采集，不允许复制A1造A2；缺层、假相机、错身份、错误次序、漏图、无可观测样本及负预算必须不能PASS。区分可见原始证据与推断预览，不改变主线。

从固定主线真实源开始，定位web/tw-buildings和tools/vw_toolchain及已归档眼睛深度工具；实际运行，绑定精确commit/tree、源文件哈希、seed/building、相机和数据版本。固定快照不兼容则WAIT_INPUT；不可重签假源、不能把合成夹具当真实。任务彼此独立；只新增离线tools/tests/docs，提供原创实现或受限研究、独立正负例和复跑，交原始独立纯文本 .patch、SHA256、字节数、候选tree、实际输出/局限，不改变生产、不推main、不发ZIP、不复制原论文源码或图片。软件渲染与原生GPU/实机分列；未测标WAIT_INPUT，不虚报通过或加速。

## 2026-12-27 北京11:40 新回独立复验（REVISE）
REVISE：原2/2过；A1复制到新目录仍SELF_CHECK_PASS，A2 rev3七缓冲相同报source mismatch；根不承认独立A/B/C/A2。必须绑定真实采集流程与候选新视角，GPU等WAIT。
29项（P3最后22 READY，P1 606–612七项）实际回稿，33/33附件字节、29/29patch SHA及独立树、反向应用全部精确，P1联合tree5d0434f400a0343e785261496931fd23b7cf887f、29联合tree0f48a25b8005ddbdfac55abaa369ef82a8083753。根实际Node24真实Three r180七P1 32/32断言；P3原测试固定其他环境fixture目录，根以仓内R3真实重新采集seed11 nw/ne及seed17 nw、同rev独立A2，测试代码不改仅运行时绑定本次实际目录，60/60通过；另rev3 A2七缓冲相等但3门禁拒及550旧快照拒。GPU/浏览器/实际眼睛/生产均未验；2 PREP、18 PARTIAL、9 REVISE。三族common分别6/8/7份字节一致，归组时去重。
详见[本批复验](../batches/p3-cleanup-and-p1-lifecycle-20261227-1140.md)，原编号处理，缺真实GPU/实战保持WAIT，未改main。


## 2026-12-27 12:26 R2 独立复验
REVISE：同536/552，复制真实A1并变自报capture_id仍SELF_CHECK_PASS；仅公共425实际采集可信，不要重复发三套假门禁。。详[九项复验](../batches/lifecycle-p3-r2-20261227-1226.md)。不修改产品main、未验真实GPU/生产。


## 2026-12-27 13:40 根独验
VW-536/552/560 均 REVISE 同一缺陷：直接读取旧目录现在诚实 UNKNOWN，有实质进步；但三个公开 run_live_* 仍接受任意runner，返回 STATIC_REFERENCE_PASS 的注入runner把同一真实A1目录分别拷入A1/A2、B取真实seed17，三者都SELF_CHECK_PASS / provenance_verified=True / observation_identity_distinct=True。实际根使用默认425真独立采集536已PASS（752→463→752，rev1/2/3，13488.787ms）说明真正可信路径可用。不要再各自重写或重跑三套相同门禁：将实际425进程调用与测试替身分离，只有可信路径可报独立来源，复用一次真实采集产生的只读结果；不要给任意注入回调相同信任等级。GPU/实际眼睛仍WAIT。。详[20项独验](../batches/helium-20-rework-g3-20261227-1340.md)；保持真实GPU/UI/生产WAIT，不推产品main，不重复派现有号。

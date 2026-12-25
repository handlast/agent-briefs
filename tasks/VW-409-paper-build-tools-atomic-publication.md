# VW-409｜通用增量工具链：离线结果事务发布与失败回退

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Andrey Mokhov, Neil Mitchell, Simon Peyton Jones (2020), *Build systems à la carte: Theory and practice*, Journal of Functional Programming 30, e11, DOI [10.1017/S0956796820000088](https://doi.org/10.1017/S0956796820000088)，[作者与全文](https://simon.peytonjones.org/build-systems-a-la-carte-theory-and-practice/)。借鉴将任务顺序和重算决策分开、跟踪已发现的依赖与基于内容验证的增量重建；不引进完整构建框架、不复制原论文源码/图。 延续 [研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md) 的真实现有归档工具（extrusion_prep、chc_offline、vw_depth_light、numeric_truth、facade_member_period_prep）。396–403是接口、来源与真实链路研究，本批只做重建调度、验证、增量及结果生命周期。严格单一事实源：同一版本真实向量成员身份、几何、UV与来源证据；显示与QA衍生数据不能成为物理真值；禁止填默认尺寸/材质、重签旧样本、把不同快照当同一帧。不改变原工具或生产、渲染、碰撞、破坏、眼睛权威。仅离线小型原创原型，不依赖未返回同批或前批候选。

## 独立工作
实现离线多工具结果的临时 staging、完整性核验、原子提交 manifest 与上一可验证版本恢复。完整一批缓存只在所有必要结果与证据合法、同一依赖快照时提交；失败状态保留诊断但不让半成品替换旧输出，不触及Git或运行时。允许不同只读节点失败隔离。

## 验收与反例
独立故障注入：各写入点崩溃、中断、磁盘预算不足、hash错、混合版本、竞争写入、取消、损坏旧manifest、临时文件残留；重启读取必须只见完整版本或明确UNKNOWN，不能静默套旧场景。用真实归档工具的实际结果字节验证，不以同一摘要两次冒充A/B/A。

## 交付
- 只新增 `tools/vw_build_tools_409/`、`tests/test_vw_build_tools_409.*`、`docs/research/VW-409-BUILD-TOOLS.md` 内必要文件；不修改已归档工具、不推送、不自行分派。严格区分实际源与合成夹具；真实工具结果必须通过原有合同。
- 交明确源码/基线/候选tree SHA、实际输入/输出hash和字节、复跑命令、独立反例、真实成本、失败回退与支持域。仅在真实当前输入验证过的范围内声明通过。实际GPU/像素/实战缺输入标WAIT_INPUT。
- 纯文本独立 `VW-409.patch` 附SHA256/字节及报告；每批4–10项合并一次人工确认回执，不打包ZIP、不含个人数据/日志。


## 2026-12-25 独立复核退回修订（REVISE｜Helium）
- **失败原因**：真实进程崩溃在rename后pointer前，旧v1保留但重试v2报VERSION_ALREADY_EXISTS；两个写者共用.current.tmp，v1假PASS实际v2、另一FileNotFound；旧rev1可覆盖rev80，{}伪manifest过，1B预算留下1463B。
- **返工验收**：真实多进程隔离暂存/锁或compare-and-swap，单调版本、完整manifest/hash，原子提交点及重启恢复，幂等清理孤儿、实际目录字节/预算。重放崩溃点、竞争、旧版本、损坏manifest及残留，保证只暴露完整可证当前版本。
- 沿原编号和原范围，旧测试+独立反例均重跑，交精确基线/候选tree、独立文本patch/SHA256/字节及报告。缺真实输入标WAIT_INPUT，不改生产或原工具，不推送。
- [独立复验总账本](../README.md)，最新状态以账本为准。


## 16:15 第二轮独立复验（REVISE）
- **仍未通过原因**：真实并发和两阶段崩溃重试已修，但损坏manifest时publish v1/rev0删除两个已提交目录后倒退PASS；损坏pointer导致清理误删当前及旧提交。未列在manifest的1000B仍通过，非法UTF8抛，217B预算实际218B且9历史版本1954B。
- **再验收**：损坏/未知当前时立即停止写入、绝不删除任何已提交版本，需明确可证恢复路径。严格≤预算计入指针、历史及临时空间；重启/崩溃/并发/旧版本、损坏指针/manifest、额外文件/非法UTF8均独立故障注入；有效旧快照不可被删。
- 沿原编号小范围修订；复跑旧测试与独立反例，交独立文本patch/SHA256/字节、基线及候选tree、实际证据和适用域。不改生产、不推送；缺真实输入WAIT_INPUT。


## 2026-12-25 16:53 独立 R3 复验（最新，仍 REVISE）
原件SHA、字节、固定基线10a9fb36与目标tree验证一致；以下为原生 Sol 复验实际发现，覆盖前轮结论，不需推倒重做。7/7。原10种常规损坏已能fail-closed，16并发正常，597B拒而598B允许的预算边界有效。严重新反例：真实子进程在原子pointer成功替换之后、pending marker清除之前崩溃；丢失pointer后cleanup PASS却删除已提交v1；真实v2 postcommit crash后人工回v1，cleanup又删已提交v2；错hash、错revision marker也能删合法v2。修复要求：禁止自动删除任何有歧义的vN，正确marker本身并非未提交证明；持久化提交日志/严格fsync，或隔离并人工清除，人工恢复或丢失pointer均不丢旧发布；逐字节快照、真实子进程崩溃矩阵与伪marker。
只继续具体失败条件，不要扩大研究范围。未接生产，真实GPU/实战WAIT_INPUT；按原编号交独立纯文本patch、真实独立反例及报告。

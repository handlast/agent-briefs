# VW-396｜通用工具集成：通用补丁工具注册表与兼容性清单

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Chris Lattner 等 (2021), *MLIR: Scaling Compiler Infrastructure for Domain Specific Computation*, IEEE/ACM CGO, pp.2–14. DOI [10.1109/CGO51591.2021.9370308](https://doi.org/10.1109/CGO51591.2021.9370308)，[Google Research](https://research.google/pubs/mlir-scaling-compiler-infrastructure-for-domain-specific-computation/)，[LLVM官方文档](https://mlir.llvm.org/getting_started/Faq/)。 借鉴多级中间表示、类型/操作合同、来源可追踪、渐进转换与可组合pass，不引入整个MLIR框架，不移植论文源码/图。针对多补丁通用串联，先读 [研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。只做离线/观察/独立证据原型；不改生产、真实物理、碰撞、破坏或技能，不将显示/观察变为权威状态。已归档工具仍保原适用域；不要假定 PREP_REVIEWED 的所有任务已经进产品。

## 独立工作
从 docs/RESEARCH_TOOL_INDEX.md 和固定基线的真实文件核对五类已归档工具：extrusion_prep、chc_offline、vw_depth_light、numeric_truth、facade_member_period_prep；另登记 typed_shape_eye 运行时只读接口及 shape compiler。给每个工具生成机器可读清单：入口、固定源blob、原输入/输出schema、支持域、依赖、证据级别、是否改变数据、在线/离线、失败状态和测试入口。任务账本 PREP_REVIEWED 不自动当成已安装；不得下载安装其余未经集成补丁。

## 独立验收与反例
独立读取仓内真实源码/文档校验登记项，不接受缺文件、假SHA、版本不匹配、空工具、伪造命令、重复工具名和未归档补丁冒名；报告可复用与待移植清单及禁止路径，静态证明不能假报动态实测。

## 交付
- 仅新增 `tools/vw_toolchain_396/`、`tests/test_vw_toolchain_396.*`、`docs/research/VW-396-TOOLCHAIN.md` 中必要文件。各任务自行基于真实现有源码独立完成，可定义最小契约，不依赖同批候选、不自行派代理、不推送。
- 原始工具不改；精确基线/候选tree、来源路径及SHA/字节、可复跑命令、独立正反例和实际成本、支持域/失败回退。严格区分工具、引擎及玩家可用，GPU/真实实战缺输入标WAIT_INPUT。
- 独立纯文本 `VW-396.patch` 附SHA256及字节和报告，4–10项合并一次用户人工确认回执，不含ZIP、合并patch、私人配置/日志。


## 2026-12-26 10:25 所有者安排 Helium 前置工作
[本轮批次及领取规则](../batches/helium-prep-20261226-1025.md)。仅按实际缺口做前置证据/小型离线修订，后续高等模型需积累充分材料后另行启用；先查该原编号是否已在执行/有新回执，不重复领取。原优先级与验收状态保持；不得自动推送或改生产。

PR #3 44项 replacement patch 跨版本封装登记：读取实际115个归档文件及44 manifest，与当前研究工具索引/AGY R3逐项比对。输出每项真实路径、base/tree/hash、输入/输出schema、已入库与仅归档、同名路径/符号/API冲突、缺原件或新主线不兼容。44/44全覆盖与真实现有五工具分列；不可把候选自报PASS或文档当安装。



## 2026-12-26 10:53 两套Helium前置回执独立复核：PARTIAL
- 两套候选均固定9b03fe4，14/14原件字节/SHA/tree精确；实际随附单测A 48/48、B 13/13。A=02:48较早大包，B=02:49较晚小包，不因邮寄先后自动覆盖。
- 早批A静态44/44真实归档manifest基线/SHA匹配，5工具登记保留；空候选/工具+count=0仍通过。晚批B仅汇总自报数据，空entries返回0；两者都非真实兼容门禁，优先保A静态清单，PARTIAL。
- 保留原优先级；只积累前置材料，GPU/实战/联机WAIT_INPUT，不自动启动高等模型或合并，不改产品。

# VW-397｜通用工具集成：通用多阶段中间数据合同

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Chris Lattner 等 (2021), *MLIR: Scaling Compiler Infrastructure for Domain Specific Computation*, IEEE/ACM CGO, pp.2–14. DOI [10.1109/CGO51591.2021.9370308](https://doi.org/10.1109/CGO51591.2021.9370308)，[Google Research](https://research.google/pubs/mlir-scaling-compiler-infrastructure-for-domain-specific-computation/)，[LLVM官方文档](https://mlir.llvm.org/getting_started/Faq/)。 借鉴多级中间表示、类型/操作合同、来源可追踪、渐进转换与可组合pass，不引入整个MLIR框架，不移植论文源码/图。针对多补丁通用串联，先读 [研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。只做离线/观察/独立证据原型；不改生产、真实物理、碰撞、破坏或技能，不将显示/观察变为权威状态。已归档工具仍保原适用域；不要假定 PREP_REVIEWED 的所有任务已经进产品。

## 独立工作
设计轻量版本化 IR（中间表达）：SourceAsset、VectorMember、CompiledGeometry、DisplayGeometry、ObservationEvidence；使用明确tag和单位，记录坐标基、原位型、稳定成员/owner、局部/世界变换、geometry revision、source hash、frame/camera（仅观测），材料与形状的原始语义。表示不同输入域与层级，不扁平化为无类型JSON；物理权威只读支路不得由显示或眼睛逆向写回。用真实样本子集检验合同，无需MLIR依赖。

## 独立验收与反例
两个独立实现交叉验证、非法维度/布尔/NaN/丢原位型/重复ID/跨楼/旧版本/未知字段处理、混淆display和authoritative等反例；未知状态非空实体。保持不可逆转换和损失明确；仅合同及离线验证器。

## 交付
- 仅新增 `tools/vw_toolchain_397/`、`tests/test_vw_toolchain_397.*`、`docs/research/VW-397-TOOLCHAIN.md` 中必要文件。各任务自行基于真实现有源码独立完成，可定义最小契约，不依赖同批候选、不自行派代理、不推送。
- 原始工具不改；精确基线/候选tree、来源路径及SHA/字节、可复跑命令、独立正反例和实际成本、支持域/失败回退。严格区分工具、引擎及玩家可用，GPU/真实实战缺输入标WAIT_INPUT。
- 独立纯文本 `VW-397.patch` 附SHA256及字节和报告，4–10项合并一次用户人工确认回执，不含ZIP、合并patch、私人配置/日志。


## 2026-12-25 独立复核退回修订（REVISE｜Helium）
- **失败原因**：真实poly/origin/yaw/z/role/color/UV无法完整表达，删除全部几何、伪hash、非字符串身份、负/小数uint32、px物理、零矩阵、负帧/NaN相机、空batch仍PASS；实际Display父记录伪parent_tag=SourceAsset即可越权写回。
- **返工验收**：严格核心schema、实际原始多边形和方向/材料/身份/阶段/帧及有限数值校验，真实父节点不可由自报tag代替；验证跨版本、闭合来源图与禁止显示/观测→权威的传递写回；上述全部负例拒绝或WAIT_INPUT，真实合法构件可完整表达。
- 原编号独立小范围修订、旧测试+上述独立反例重跑，交精确基线/候选tree及独立文本patch/SHA256/字节、报告。缺真实输入WAIT_INPUT，不改生产、不推送。
- [独立复验总账本](../README.md)，最新状态以账本为准。

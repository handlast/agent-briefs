# VW-398｜通用工具集成：通用逐阶段源身份与误差追溯

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Chris Lattner 等 (2021), *MLIR: Scaling Compiler Infrastructure for Domain Specific Computation*, IEEE/ACM CGO, pp.2–14. DOI [10.1109/CGO51591.2021.9370308](https://doi.org/10.1109/CGO51591.2021.9370308)，[Google Research](https://research.google/pubs/mlir-scaling-compiler-infrastructure-for-domain-specific-computation/)，[LLVM官方文档](https://mlir.llvm.org/getting_started/Faq/)。 借鉴多级中间表示、类型/操作合同、来源可追踪、渐进转换与可组合pass，不引入整个MLIR框架，不移植论文源码/图。针对多补丁通用串联，先读 [研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。只做离线/观察/独立证据原型；不改生产、真实物理、碰撞、破坏或技能，不将显示/观察变为权威状态。已归档工具仍保原适用域；不要假定 PREP_REVIEWED 的所有任务已经进产品。

## 独立工作
独立实现从实际表面三角到原构件的可追溯关系：支持一对多、局部裁剪、仅观察、保守范围；记录坐标变换矩阵方向、索引范围、几何源以及不可逆损失，生成可追溯且确定性的映射账本。用真实 bakeSector 与历史VEC1样本分域测试，同ID不同世界/楼/版本不可合并。

## 独立验收与反例
对照独立原数组，验证索引/范围、成员/局部姿态、重复或冲突、Float32/Float64微差、材料变更而ID不变、删去/分拆/不可观测情况。拒已过期frame及仅由标签/哈希猜测的映射，严禁猜不可见几何或证明物理。

## 交付
- 仅新增 `tools/vw_toolchain_398/`、`tests/test_vw_toolchain_398.*`、`docs/research/VW-398-TOOLCHAIN.md` 中必要文件。各任务自行基于真实现有源码独立完成，可定义最小契约，不依赖同批候选、不自行派代理、不推送。
- 原始工具不改；精确基线/候选tree、来源路径及SHA/字节、可复跑命令、独立正反例和实际成本、支持域/失败回退。严格区分工具、引擎及玩家可用，GPU/真实实战缺输入标WAIT_INPUT。
- 独立纯文本 `VW-398.patch` 附SHA256及字节和报告，4–10项合并一次用户人工确认回执，不含ZIP、合并patch、私人配置/日志。


## 2026-12-25 独立复核退回修订（REVISE｜Helium）
- **失败原因**：CHK真实387件/4644tri/768ray，位置与index真实独立bake吻合，range与AABB正确；把LOD tier误当material，387/387材质hash错误，实际14种role vs候选2；range整体偏1000、交换/伪造ID、伪source hash、空材质hash、未知source、混world负rev仍PASS，缺tri_count默认12。
- **返工验收**：独立真实bake读取实际aSem/role/material/UV/geometry、对应原始member身份和版本，严格索引范围及哈希依据；拒伪造、空/未知身份/不一致世界及缺字段（不得默认）；真实387件逐一与独立源和完整材质字段核对，合法位置计数核心保留。
- 原编号独立小范围修订、旧测试+上述独立反例重跑，交精确基线/候选tree及独立文本patch/SHA256/字节、报告。缺真实输入WAIT_INPUT，不改生产、不推送。
- [独立复验总账本](../README.md)，最新状态以账本为准。

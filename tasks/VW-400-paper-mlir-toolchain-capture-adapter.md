# VW-400｜通用工具集成：统一实际数据捕获适配接口

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Chris Lattner 等 (2021), *MLIR: Scaling Compiler Infrastructure for Domain Specific Computation*, IEEE/ACM CGO, pp.2–14. DOI [10.1109/CGO51591.2021.9370308](https://doi.org/10.1109/CGO51591.2021.9370308)，[Google Research](https://research.google/pubs/mlir-scaling-compiler-infrastructure-for-domain-specific-computation/)，[LLVM官方文档](https://mlir.llvm.org/getting_started/Faq/)。 借鉴多级中间表示、类型/操作合同、来源可追踪、渐进转换与可组合pass，不引入整个MLIR框架，不移植论文源码/图。针对多补丁通用串联，先读 [研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。只做离线/观察/独立证据原型；不改生产、真实物理、碰撞、破坏或技能，不将显示/观察变为权威状态。已归档工具仍保原适用域；不要假定 PREP_REVIEWED 的所有任务已经进产品。

## 独立工作
复用已有 Node capture、bakeSector 和 typed_shape_eye 的限定入口，比较重复抓取成本及相同真实seed/楼/镜头能否共享原始数据；设计一个只读 capture adapter 输出原始位型/哈希与工具专用视图，保持各工具的原生输入合同（尤其固定源/固定快照hash不同，不能伪改hash来让旧工具通过）。固定至少一栋已入库真实建筑、两种负例，支持不兼容时明确降级独立抓取。

## 独立验收与反例
实际重跑原入口核对源blob和精确输入字节；不同seed/相机/场景/坐标、截断、重复ID、篡改证据和不一致帧必须拒或WAIT_INPUT；报告原重复抓取与适配抓取CPU/字节实测，不声称减少GPU耗时。

## 交付
- 仅新增 `tools/vw_toolchain_400/`、`tests/test_vw_toolchain_400.*`、`docs/research/VW-400-TOOLCHAIN.md` 中必要文件。各任务自行基于真实现有源码独立完成，可定义最小契约，不依赖同批候选、不自行派代理、不推送。
- 原始工具不改；精确基线/候选tree、来源路径及SHA/字节、可复跑命令、独立正反例和实际成本、支持域/失败回退。严格区分工具、引擎及玩家可用，GPU/真实实战缺输入标WAIT_INPUT。
- 独立纯文本 `VW-400.patch` 附SHA256及字节和报告，4–10项合并一次用户人工确认回执，不含ZIP、合并patch、私人配置/日志。

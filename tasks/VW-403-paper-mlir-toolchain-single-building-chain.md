# VW-403｜通用工具集成：真实单栋通用工具链独立端到端验收

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Chris Lattner 等 (2021), *MLIR: Scaling Compiler Infrastructure for Domain Specific Computation*, IEEE/ACM CGO, pp.2–14. DOI [10.1109/CGO51591.2021.9370308](https://doi.org/10.1109/CGO51591.2021.9370308)，[Google Research](https://research.google/pubs/mlir-scaling-compiler-infrastructure-for-domain-specific-computation/)，[LLVM官方文档](https://mlir.llvm.org/getting_started/Faq/)。 借鉴多级中间表示、类型/操作合同、来源可追踪、渐进转换与可组合pass，不引入整个MLIR框架，不移植论文源码/图。针对多补丁通用串联，先读 [研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。只做离线/观察/独立证据原型；不改生产、真实物理、碰撞、破坏或技能，不将显示/观察变为权威状态。已归档工具仍保原适用域；不要假定 PREP_REVIEWED 的所有任务已经进产品。

## 独立工作
以固定真实城市楼（例如 planDistrict(11,1) nw_01 387构件，但实际以重跑为准）运行至少三类当前已归档工具，从原生成数据到真实烘焙、数值几何真值、材质周期/观察；可构建最小独立协调器，不依赖尚未返回396–402。两路独立重跑原工具，证据绑定同一源/构件；如样本不匹配必须诚实保留独立捕获和WAIT_INPUT，禁止假造通用。

## 独立验收与反例
统一流程与原工具独立逐步输出A/B/A核验、完整CPU时间、内存/磁盘实际字节及新增重复数据，正负例检测误接/跨帧/待复核错误，核真实ID、UV与底边映射；报告达到哪一道门槛，DISPLAY_ONLY不等于实战，未实际浏览器/物理/GPU不称可玩；禁止因减少检查省时间。

## 交付
- 仅新增 `tools/vw_toolchain_403/`、`tests/test_vw_toolchain_403.*`、`docs/research/VW-403-TOOLCHAIN.md` 中必要文件。各任务自行基于真实现有源码独立完成，可定义最小契约，不依赖同批候选、不自行派代理、不推送。
- 原始工具不改；精确基线/候选tree、来源路径及SHA/字节、可复跑命令、独立正反例和实际成本、支持域/失败回退。严格区分工具、引擎及玩家可用，GPU/真实实战缺输入标WAIT_INPUT。
- 独立纯文本 `VW-403.patch` 附SHA256及字节和报告，4–10项合并一次用户人工确认回执，不含ZIP、合并patch、私人配置/日志。

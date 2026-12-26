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


## 2026-12-25 独立复核退回修订（REVISE｜Helium）
- **失败原因**：真实A1/A2 CHC capture原始hash一致但未执行B（无CHC compose），extrusion仅capture；独立3栋30构件与nw_01身份交集仅10/387，numeric固定样本交集0，不能算同栋链路。实际Node24.24可运行facade/depth，候选固定WAIT_INPUT错误；真实facade交集133，depth同387 UID/pos hash但相机/快照不同。空extrusion/seed999反例仍OFFLINE_PREP TRUE。真正运行时GPU/实战仍WAIT_INPUT。
- **返工验收**：执行每一个原工具真实入口及独立冷版本，至少三类输出对齐同一源版本与真实member交集，明确不兼容阶段为独立诊断/WAIT_INPUT，不能从交集外推全部。真实B执行并重新生成A2，对照源与完整结果；空/未知seed、伪hash、截断/错源必须拒或WAIT_INPUT；保留既有固定源校验，环境能力以实际探测，不能写死Node18结论。
- 原编号独立小范围修订、旧测试+上述独立反例复跑，交精确候选tree及独立文本patch SHA256/实际字节与报告，不改生产、不推送。
- [独立复验总账本](../README.md)，最新状态以账本为准。


## 2026-12-26 10:25 所有者安排 Helium 前置工作
[本轮批次及领取规则](../batches/helium-prep-20261226-1025.md)。仅按实际缺口做前置证据/小型离线修订，后续高等模型需积累充分材料后另行启用；先查该原编号是否已在执行/有新回执，不重复领取。原优先级与验收状态保持；不得自动推送或改生产。

现有R3同一栋真实城市楼的五工具适配复用检查：用现有主线合法采集两seed，仅按已支持的原有入口实际跑、独立对齐源hash/成员/三角/LOD范围。检查原工具固定快照与全楼交集（10/387、133/387和0/387旧反例），区分EXACT/PARTIAL/INCOMPATIBLE/WAIT，禁止将历史样本重签为同楼。交封装接口差异表与最小复跑合同；不要重造总协调器。



## 2026-12-26 10:53 两套Helium前置回执独立复核：PARTIAL
- 两套候选均固定9b03fe4，14/14原件字节/SHA/tree精确；实际随附单测A 48/48、B 13/13。A=02:48较早大包，B=02:49较晚小包，不因邮寄先后自动覆盖。
- A保留五工具兼容边界，但fake source SHA+1成员/999交集仍PASS；B虽实探Node24，seed17仍固定387交集，未重新跑适配。保留A真实历史交集和B能力探针，不称同源完整链。
- 保留原优先级；只积累前置材料，GPU/实战/联机WAIT_INPUT，不自动启动高等模型或合并，不改产品。

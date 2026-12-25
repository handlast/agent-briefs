# VW-401｜通用工具集成：统一已归档工具的只读分析适配器

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Chris Lattner 等 (2021), *MLIR: Scaling Compiler Infrastructure for Domain Specific Computation*, IEEE/ACM CGO, pp.2–14. DOI [10.1109/CGO51591.2021.9370308](https://doi.org/10.1109/CGO51591.2021.9370308)，[Google Research](https://research.google/pubs/mlir-scaling-compiler-infrastructure-for-domain-specific-computation/)，[LLVM官方文档](https://mlir.llvm.org/getting_started/Faq/)。 借鉴多级中间表示、类型/操作合同、来源可追踪、渐进转换与可组合pass，不引入整个MLIR框架，不移植论文源码/图。针对多补丁通用串联，先读 [研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。只做离线/观察/独立证据原型；不改生产、真实物理、碰撞、破坏或技能，不将显示/观察变为权威状态。已归档工具仍保原适用域；不要假定 PREP_REVIEWED 的所有任务已经进产品。

## 独立工作
从真实归档API构造通用接口，至少接3个不同工具（如 numeric_truth、facade_member_period_prep、vw_depth_light 或 chc_offline）；复用原函数/原命令，不重写公式，不修改固定数据。适配器输出统一typed PASS/PARTIAL/UNKNOWN/WAIT_INPUT、输入证据hash、工具版本、适用范围、完整原报告引用；对诊断工具不输出修改后的几何，不把候选省略清单当draw清单。

## 独立验收与反例
对每个工具独立复跑原始CLI/API并对照报告非计时字段，与适配后的结果一致。拒篡改输出、同源自证、错误数据和不相容hash、遗漏原反例；允许原工具无法支持新样本明确WAIT_INPUT。量度封装开销及数据重复。

## 交付
- 仅新增 `tools/vw_toolchain_401/`、`tests/test_vw_toolchain_401.*`、`docs/research/VW-401-TOOLCHAIN.md` 中必要文件。各任务自行基于真实现有源码独立完成，可定义最小契约，不依赖同批候选、不自行派代理、不推送。
- 原始工具不改；精确基线/候选tree、来源路径及SHA/字节、可复跑命令、独立正反例和实际成本、支持域/失败回退。严格区分工具、引擎及玩家可用，GPU/真实实战缺输入标WAIT_INPUT。
- 独立纯文本 `VW-401.patch` 附SHA256及字节和报告，4–10项合并一次用户人工确认回执，不含ZIP、合并patch、私人配置/日志。

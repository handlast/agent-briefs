# VW-399｜通用工具集成：通用处理步骤声明与验证器

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Chris Lattner 等 (2021), *MLIR: Scaling Compiler Infrastructure for Domain Specific Computation*, IEEE/ACM CGO, pp.2–14. DOI [10.1109/CGO51591.2021.9370308](https://doi.org/10.1109/CGO51591.2021.9370308)，[Google Research](https://research.google/pubs/mlir-scaling-compiler-infrastructure-for-domain-specific-computation/)，[LLVM官方文档](https://mlir.llvm.org/getting_started/Faq/)。 借鉴多级中间表示、类型/操作合同、来源可追踪、渐进转换与可组合pass，不引入整个MLIR框架，不移植论文源码/图。针对多补丁通用串联，先读 [研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。只做离线/观察/独立证据原型；不改生产、真实物理、碰撞、破坏或技能，不将显示/观察变为权威状态。已归档工具仍保原适用域；不要假定 PREP_REVIEWED 的所有任务已经进产品。

## 独立工作
制作轻量pass描述与验证器：显式输入输出阶段/类型/版本、前置条件、失效字段、读写范围、预算、确定性、失败状态、可否安全回退；依赖图检查循环、缺依赖和非法跨阶段写入，允许独立只读QA分支。以至少五个现有工具真实接口为测试标的，模块可登记未来补丁，无需每个编号写特殊调度；不新增功能或变动生产。

## 独立验收与反例
生成合法/非法图独立拓扑排序真值；拒重复生产者、读取未产生结果、类型错、隐式跨版本或物理写回、任意脚本执行字段、同名工具多个配置冲突。图合法≠数据合格，逐步骤运行前后还需合同验证。

## 交付
- 仅新增 `tools/vw_toolchain_399/`、`tests/test_vw_toolchain_399.*`、`docs/research/VW-399-TOOLCHAIN.md` 中必要文件。各任务自行基于真实现有源码独立完成，可定义最小契约，不依赖同批候选、不自行派代理、不推送。
- 原始工具不改；精确基线/候选tree、来源路径及SHA/字节、可复跑命令、独立正反例和实际成本、支持域/失败回退。严格区分工具、引擎及玩家可用，GPU/真实实战缺输入标WAIT_INPUT。
- 独立纯文本 `VW-399.patch` 附SHA256及字节和报告，4–10项合并一次用户人工确认回执，不含ZIP、合并patch、私人配置/日志。

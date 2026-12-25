# VW-402｜通用工具集成：通用阶段失败、回退与独立证据门禁

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Chris Lattner 等 (2021), *MLIR: Scaling Compiler Infrastructure for Domain Specific Computation*, IEEE/ACM CGO, pp.2–14. DOI [10.1109/CGO51591.2021.9370308](https://doi.org/10.1109/CGO51591.2021.9370308)，[Google Research](https://research.google/pubs/mlir-scaling-compiler-infrastructure-for-domain-specific-computation/)，[LLVM官方文档](https://mlir.llvm.org/getting_started/Faq/)。 借鉴多级中间表示、类型/操作合同、来源可追踪、渐进转换与可组合pass，不引入整个MLIR框架，不移植论文源码/图。针对多补丁通用串联，先读 [研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。只做离线/观察/独立证据原型；不改生产、真实物理、碰撞、破坏或技能，不将显示/观察变为权威状态。已归档工具仍保原适用域；不要假定 PREP_REVIEWED 的所有任务已经进产品。

## 独立工作
设计独立协调器原型：每阶段在运行前后检查契约，结果必须来自指定精确输入；仅对无修改的诊断分支允许继续，一旦必需阶段无效就停止，保留上一份合法不可变快照，不提交半成品。统一区分工具可用、引擎可用、玩家可用三道门槛；原始hash与重跑证据、版本/帧一致性及实际观察强度分类。

## 独立验收与反例
故障注入：输入替换、输出截断、错误schema、工具失败/超时、FAIL伪装PASS、UNKNOWN假空、同一快照被更改、部分提交。独立验收应验证先验真实输出未被改变、A/B/A恢复完整；不执行外部邮件/任意命令或生产写入。

## 交付
- 仅新增 `tools/vw_toolchain_402/`、`tests/test_vw_toolchain_402.*`、`docs/research/VW-402-TOOLCHAIN.md` 中必要文件。各任务自行基于真实现有源码独立完成，可定义最小契约，不依赖同批候选、不自行派代理、不推送。
- 原始工具不改；精确基线/候选tree、来源路径及SHA/字节、可复跑命令、独立正反例和实际成本、支持域/失败回退。严格区分工具、引擎及玩家可用，GPU/真实实战缺输入标WAIT_INPUT。
- 独立纯文本 `VW-402.patch` 附SHA256及字节和报告，4–10项合并一次用户人工确认回执，不含ZIP、合并patch、私人配置/日志。

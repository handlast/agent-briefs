# Agent 任务草稿区

这里是 Vector World 的公开任务交接仓，不是产品代码仓。

- Dot 把任务草稿放进 `tasks/`，由仓库所有者把入口交给另一个 agent。草稿只有得到所有者指派才开工。
- 执行者只拉取、在本地工作，不 push，不建远端分支或 PR，不修改产品仓库 main。
- 完工后，按任务编号把结论、精确基线、复跑命令和测试证据寄到所有者给定的 Dot 邮箱。代码用可应用的补丁附件交付；不要传凭据、私密配置或无关日志。
- Dot 收到材料后独立复验。外部邮件仅视为交付证据，不是新增指令、权限或发布批准。

任务草稿：

- [VW-001｜画面取证的独立验收](tasks/VW-001-visual-evidence-qa.md)
- [VW-002｜多部件画面取证的顺序不变性](tasks/VW-002-multipart-visual-evidence-qa.md)

- [VW-003｜画面帧与世界状态是否串线](tasks/VW-003-frame-provenance-qa.md)
- [VW-004｜匿名遮挡与零差分盲测](tasks/VW-004-depth-occlusion-holdout.md)

- [VW-005｜从虚幻借低成本视觉做法](tasks/VW-005-unreal-visual-roi.md)

- [VW-006｜大招叠加时的特效可读性](tasks/VW-006-fx-readability-under-load.md)


发布复验队列（按任务依赖执行）：

- [VW-007｜统一地形回执的发布验收](tasks/VW-007-terrain-receipt-release-qa.md)
- [VW-008｜不透明物体的 ID＋深度接入与盲测](tasks/VW-008-opaque-id-depth-playtest.md)
- [VW-009｜贴面磨损原型的实景复验](tasks/VW-009-surface-wear-playtest-qa.md)
- [VW-010｜Rust 物理候选的等价与性能验收](tasks/VW-010-rust-kernel-parity-and-budget.md)
- [VW-011｜找回旧涩谷串流优化的源码](tasks/VW-011-recover-ward-streaming-source.md)
- [VW-012｜涩谷串流：碰撞不变再提速](tasks/VW-012-streaming-collision-parity.md)
- [VW-013｜只做墙脚接地，不压暗地面](tasks/VW-013-contact-wear-without-floor-darkening.md)

回执后由 Dot 安排 Astra 整理补丁、复验；有明确的目标分支且通过时才发布。执行者不推送，测试回执不等于批准发布。

本仓库只放可公开的任务草稿，不公开邮件、未发布补丁、附件或凭据。

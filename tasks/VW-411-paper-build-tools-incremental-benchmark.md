# VW-411｜通用增量工具链：真实工具冷启动与增量重跑独立对照

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Andrey Mokhov, Neil Mitchell, Simon Peyton Jones (2020), *Build systems à la carte: Theory and practice*, Journal of Functional Programming 30, e11, DOI [10.1017/S0956796820000088](https://doi.org/10.1017/S0956796820000088)，[作者与全文](https://simon.peytonjones.org/build-systems-a-la-carte-theory-and-practice/)。借鉴将任务顺序和重算决策分开、跟踪已发现的依赖与基于内容验证的增量重建；不引进完整构建框架、不复制原论文源码/图。 延续 [研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md) 的真实现有归档工具（extrusion_prep、chc_offline、vw_depth_light、numeric_truth、facade_member_period_prep）。396–403是接口、来源与真实链路研究，本批只做重建调度、验证、增量及结果生命周期。严格单一事实源：同一版本真实向量成员身份、几何、UV与来源证据；显示与QA衍生数据不能成为物理真值；禁止填默认尺寸/材质、重签旧样本、把不同快照当同一帧。不改变原工具或生产、渲染、碰撞、破坏、眼睛权威。仅离线小型原创原型，不依赖未返回同批或前批候选。

## 独立工作
只依赖本基线已有工具，制作有限独立执行器比较全量冷重跑、完全同输入热重跑、真实输入变化后的增量重跑、失败及恢复。与403区别：本任务验证时间复用/失效而非单次端到端接通；至少两类互补真实已归档入口，以真实兼容完整输入为准，不假定可共享同一旧快照；不复刻404–410全部算法。

## 验收与反例
固定实际种子/楼/视图，执行原始入口冷/热与单项受控修改（例如局部有效几何/配置），独立全量当前源作为真值。核实原始实际输入/输出哈希与构件身份（非默认盒、非58B汇总），源不匹配拒绝而非重签，逐项报告执行次数、CPU p50/p95、磁盘/内存实测及缓存开销，失败回退后再次全量重跑。缺真实适用输入即WAIT_INPUT；未测GPU/实战不得称提速。

## 交付
- 只新增 `tools/vw_build_tools_411/`、`tests/test_vw_build_tools_411.*`、`docs/research/VW-411-BUILD-TOOLS.md` 内必要文件；不修改已归档工具、不推送、不自行分派。严格区分实际源与合成夹具；真实工具结果必须通过原有合同。
- 交明确源码/基线/候选tree SHA、实际输入/输出hash和字节、复跑命令、独立反例、真实成本、失败回退与支持域。仅在真实当前输入验证过的范围内声明通过。实际GPU/像素/实战缺输入标WAIT_INPUT。
- 纯文本独立 `VW-411.patch` 附SHA256/字节及报告；每批4–10项合并一次人工确认回执，不打包ZIP、不含个人数据/日志。


## 2026-12-25 独立复核退回修订（REVISE｜Helium）
- **失败原因**：真实独立capture/numeric执行成功，但源grammar/layout字节变更时原归档工具分别拒绝pin或WAIT_INPUT，候选仍warm HIT且0执行；仅缓存{bytes,sha}统计，无实际输出，所谓A/B/A无变更B和独立fresh numeric。
- **返工验收**：绑定读取内容、版本、工具与实际结果，真实源变更后正确失效并传播原工具拒绝/WAIT_INPUT；保存完整合法结果或安全重算，独立全量当前源为真值。真实至少两工具冷/热/变更/失败恢复，逐字段输出及真实资源成本，不伪从热缓存读取旧摘要。
- 沿原编号和原范围，旧测试+独立反例均重跑，交精确基线/候选tree、独立文本patch/SHA256/字节及报告。缺真实输入标WAIT_INPUT，不改生产或原工具，不推送。
- [独立复验总账本](../README.md)，最新状态以账本为准。

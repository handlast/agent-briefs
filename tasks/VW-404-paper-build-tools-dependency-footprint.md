# VW-404｜通用增量工具链：现有工具真实读取依赖与版本足迹

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Andrey Mokhov, Neil Mitchell, Simon Peyton Jones (2020), *Build systems à la carte: Theory and practice*, Journal of Functional Programming 30, e11, DOI [10.1017/S0956796820000088](https://doi.org/10.1017/S0956796820000088)，[作者与全文](https://simon.peytonjones.org/build-systems-a-la-carte-theory-and-practice/)。借鉴将任务顺序和重算决策分开、跟踪已发现的依赖与基于内容验证的增量重建；不引进完整构建框架、不复制原论文源码/图。 延续 [研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md) 的真实现有归档工具（extrusion_prep、chc_offline、vw_depth_light、numeric_truth、facade_member_period_prep）。396–403是接口、来源与真实链路研究，本批只做重建调度、验证、增量及结果生命周期。严格单一事实源：同一版本真实向量成员身份、几何、UV与来源证据；显示与QA衍生数据不能成为物理真值；禁止填默认尺寸/材质、重签旧样本、把不同快照当同一帧。不改变原工具或生产、渲染、碰撞、破坏、眼睛权威。仅离线小型原创原型，不依赖未返回同批或前批候选。

## 独立工作
针对已归档五类工具逐一追踪源码、导入、CLI、配置、真实源blob/快照、Node/Python依赖及输入文件读取。制作可复现的只读依赖清单生成器：以实际入口而非手写目录猜测为准，区分内容、工具版本、环境和瞬时非语义字段；不替换396注册表/399类型图。

## 验收与反例
至少实际执行三类现有工具（如 extrusion capture+compose、facade capture+audit、numeric_truth），独立核对每一实际读取源；改变导入模块/配置/输入/依赖版本应被检测，mtime变而字节不变可判仍等价；缺读取记录、不同源blob、默认字段、未声明的外部输入或运行中源变化必须WAIT_INPUT，不能宣称完整。

## 交付
- 只新增 `tools/vw_build_tools_404/`、`tests/test_vw_build_tools_404.*`、`docs/research/VW-404-BUILD-TOOLS.md` 内必要文件；不修改已归档工具、不推送、不自行分派。严格区分实际源与合成夹具；真实工具结果必须通过原有合同。
- 交明确源码/基线/候选tree SHA、实际输入/输出hash和字节、复跑命令、独立反例、真实成本、失败回退与支持域。仅在真实当前输入验证过的范围内声明通过。实际GPU/像素/实战缺输入标WAIT_INPUT。
- 纯文本独立 `VW-404.patch` 附SHA256/字节及报告；每批4–10项合并一次人工确认回执，不打包ZIP、不含个人数据/日志。


## 2026-12-25 独立复核退回修订（REVISE｜Helium）
- **失败原因**：实际 numeric_truth 运行读10个仓内依赖，伪造1/10仍PASS，source_paths非空后无覆盖检查；不同tool_name可判EQUIVALENT。
- **返工验收**：记录并核对完整实际读取路径与具体内容，拒部分缺项、未声明读取、不同工具身份、数据变更/版本缺失。标明Python audit/Node hook覆盖边界，不声称系统级追踪；真实实际入口独立复跑，不能用自报清单替代。
- 沿原编号和原范围，旧测试+独立反例均重跑，交精确基线/候选tree、独立文本patch/SHA256/字节及报告。缺真实输入标WAIT_INPUT，不改生产或原工具，不推送。
- [独立复验总账本](../README.md)，最新状态以账本为准。


## 2026-12-26 10:25 所有者安排 Helium 前置工作
[本轮批次及领取规则](../batches/helium-prep-20261226-1025.md)。仅按实际缺口做前置证据/小型离线修订，后续高等模型需积累充分材料后另行启用；先查该原编号是否已在执行/有新回执，不重复领取。原优先级与验收状态保持；不得自动推送或改生产。

面向已有归档工具和PR #3候选的真实依赖足迹：先静态列入口、imports、源文件、环境版本、配置、固定快照/外部路径，明确哪些是候选声明，哪些是实际读取证据。优先核三类原有R3适配器真实执行；旧工具数字真值10个依赖漏9个的反例必须拒。候选代码未经核实不可执行，缺实际输入WAIT。给出可供集中封装的依赖矩阵与重基建议，不实施生产重基。



## 2026-12-26 10:53 两套Helium前置回执独立复核：PARTIAL
- 两套候选均固定9b03fe4，14/14原件字节/SHA/tree精确；实际随附单测A 48/48、B 13/13。A=02:48较早大包，B=02:49较晚小包，不因邮寄先后自动覆盖。
- A记录numeric_truth 10/10、chc_offline 21/21路径的真实磁盘内容SHA独立匹配；但伪runtime_version仍EQUIVALENT，无采集过程真值。B两个相同自造fake map仍equivalent，不作独立证据。优先保A依赖矩阵。
- 保留原优先级；只积累前置材料，GPU/实战/联机WAIT_INPUT，不自动启动高等模型或合并，不改产品。

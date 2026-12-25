# VW-410｜通用增量工具链：增量工具缓存容量与保留预算

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Andrey Mokhov, Neil Mitchell, Simon Peyton Jones (2020), *Build systems à la carte: Theory and practice*, Journal of Functional Programming 30, e11, DOI [10.1017/S0956796820000088](https://doi.org/10.1017/S0956796820000088)，[作者与全文](https://simon.peytonjones.org/build-systems-a-la-carte-theory-and-practice/)。借鉴将任务顺序和重算决策分开、跟踪已发现的依赖与基于内容验证的增量重建；不引进完整构建框架、不复制原论文源码/图。 延续 [研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md) 的真实现有归档工具（extrusion_prep、chc_offline、vw_depth_light、numeric_truth、facade_member_period_prep）。396–403是接口、来源与真实链路研究，本批只做重建调度、验证、增量及结果生命周期。严格单一事实源：同一版本真实向量成员身份、几何、UV与来源证据；显示与QA衍生数据不能成为物理真值；禁止填默认尺寸/材质、重签旧样本、把不同快照当同一帧。不改变原工具或生产、渲染、碰撞、破坏、眼睛权威。仅离线小型原创原型，不依赖未返回同批或前批候选。

## 独立工作
针对实际捕获及分析产物设计有界保留策略，统计所有数据/索引/依赖历史/临时空间和持有引用，按字节及实际计算成本选择回收。明确当前活动构建、上一完整检查点、必须保持的来源与证据不可被逐出；无空间时安全降级重算/WAIT_INPUT。非运行时显存或GPU预算。

## 验收与反例
至少两种真实归档工具捕获输出，报告冷/热文件及元数据实际字节，测试0/微小预算、数千源版本、活引用、重复内容、损坏记录、失败写入和并发读；每步独立核对真实目录/manifest与峰值，回收后重跑与冷算逐字段一致，不能用理论对象大小称零泄漏。

## 交付
- 只新增 `tools/vw_build_tools_410/`、`tests/test_vw_build_tools_410.*`、`docs/research/VW-410-BUILD-TOOLS.md` 内必要文件；不修改已归档工具、不推送、不自行分派。严格区分实际源与合成夹具；真实工具结果必须通过原有合同。
- 交明确源码/基线/候选tree SHA、实际输入/输出hash和字节、复跑命令、独立反例、真实成本、失败回退与支持域。仅在真实当前输入验证过的范围内声明通过。实际GPU/像素/实战缺输入标WAIT_INPUT。
- 纯文本独立 `VW-410.patch` 附SHA256/字节及报告；每批4–10项合并一次人工确认回执，不打包ZIP、不含个人数据/日志。

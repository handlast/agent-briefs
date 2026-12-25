# VW-407｜通用增量工具链：内容寻址缓存键与依赖版本失效

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Andrey Mokhov, Neil Mitchell, Simon Peyton Jones (2020), *Build systems à la carte: Theory and practice*, Journal of Functional Programming 30, e11, DOI [10.1017/S0956796820000088](https://doi.org/10.1017/S0956796820000088)，[作者与全文](https://simon.peytonjones.org/build-systems-a-la-carte-theory-and-practice/)。借鉴将任务顺序和重算决策分开、跟踪已发现的依赖与基于内容验证的增量重建；不引进完整构建框架、不复制原论文源码/图。 延续 [研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md) 的真实现有归档工具（extrusion_prep、chc_offline、vw_depth_light、numeric_truth、facade_member_period_prep）。396–403是接口、来源与真实链路研究，本批只做重建调度、验证、增量及结果生命周期。严格单一事实源：同一版本真实向量成员身份、几何、UV与来源证据；显示与QA衍生数据不能成为物理真值；禁止填默认尺寸/材质、重签旧样本、把不同快照当同一帧。不改变原工具或生产、渲染、碰撞、破坏、眼睛权威。仅离线小型原创原型，不依赖未返回同批或前批候选。

## 独立工作
设计通用离线任务结果缓存键，绑定准确工具实现blob/运行环境版本/输入数据/选项/角色/源帧或静态场景版本/直接依赖结果摘要/适用域。严格编码形状、字节、单位和顺序语义；原始权威几何不可被缓存内容写回。只按可验证键命中，不以seed、mtime、文件名或同款尺寸替代真实数据。

## 验收与反例
用独立摘要基准和突变测试：同源重跑稳定，修改真实几何/UV/材质/工具/相机/依赖均按语义失效；缺字段、NaN、重复ID、伪摘要、不同单位和旧版本不能命中。至少真实重抓一个固定城市楼及一类精确工具输出，直接计量缓存记录真实字节，不声称GPU收益。

## 交付
- 只新增 `tools/vw_build_tools_407/`、`tests/test_vw_build_tools_407.*`、`docs/research/VW-407-BUILD-TOOLS.md` 内必要文件；不修改已归档工具、不推送、不自行分派。严格区分实际源与合成夹具；真实工具结果必须通过原有合同。
- 交明确源码/基线/候选tree SHA、实际输入/输出hash和字节、复跑命令、独立反例、真实成本、失败回退与支持域。仅在真实当前输入验证过的范围内声明通过。实际GPU/像素/实战缺输入标WAIT_INPUT。
- 纯文本独立 `VW-407.patch` 附SHA256/字节及报告；每批4–10项合并一次人工确认回执，不打包ZIP、不含个人数据/日志。


## 2026-12-25 独立复核退回修订（REVISE｜Helium）
- **失败原因**：伪hash、非法domain/revision/unit/role，tuple重复ID仍PASS；int与str键、tuple与list撞键，实际源变更仅caller提供新hash才失效。
- **返工验收**：严格合法摘要和源实际内容比对，明确类型、合法域、单位/版本/身份，拒重复ID/混键与非法输入；实际源变更不接受旧caller摘要，独立真实文件变更及恢复对照。
- 沿原编号和原范围，旧测试+独立反例均重跑，交精确基线/候选tree、独立文本patch/SHA256/字节及报告。缺真实输入标WAIT_INPUT，不改生产或原工具，不推送。
- [独立复验总账本](../README.md)，最新状态以账本为准。

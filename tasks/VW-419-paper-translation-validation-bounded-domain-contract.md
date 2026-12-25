# VW-419｜向量编译器与眼睛的有限转换校验：向量编译转换的有限适用域与证据合同

状态：READY（所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Nuno P. Lopes, Juneyoung Lee, Chung-Kil Hur, Zhengyang Liu, John Regehr (2021), *Alive2: Bounded Translation Validation for LLVM*, PLDI 2021, DOI [10.1145/3453483.3454030](https://doi.org/10.1145/3453483.3454030)，[作者论文页](https://web.tecnico.ulisboa.pt/nuno.lopes/pubs.php?id=alive2-pldi21)。借鉴在有限资源内独立验证具体转换是否保持原语义、输出可复跑反例的思想，不引入LLVM/Alive2框架、不复制论文代码或图。有限覆盖不是全域证明。 先读[研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。396–411工具串联验收反复暴露伪来源/假通过，本批聚焦现有运行函数的输入→输出独立语义对照及有限可证范围，而不是再造工具注册表、缓存或简单自比hash。严格单一事实源：同一真实成员、版本、几何、属性；渲染与眼睛衍生记录不得篡改权威状态。禁止默认盒、假来源、固定hash自验；无接口或真实证据标WAIT_INPUT。不改生产或权威/碰撞/破坏/技能。各任务独立于未回候选。

## 独立工作
根据engine/vector_structure_shapes.py的shape_cells/compile_shape及vec1_environment_delta.py、web/arena/typed_shape_eye.js，提炼实际合法输入域、原语义、不可观察或不支持状态与候选变换可接受条件。设计只读有限枚举/反例记录契约：固定源码blob、输入位型、范围、预算、输出及失败状态。不同于397类型表示，本任务定义如何确认转换前后语义一致。

## 验收与反例
至少真实lattice形状和实际VEC1/观察函数的最小合法域。独立构造边界/非法域、缺字段、伪来源、溢出、重复ID；明确通过限所枚举域，不把有限抽样、超时或空输入当全域证明。预算耗尽明确UNKNOWN。

## 交付
- 只新增 `tools/vw_translation_validation_419/`、`tests/test_vw_translation_validation_419.*`、`docs/research/VW-419-TRANSLATION-VALIDATION.md` 中必要文件，实际原始入口只读，不推送、不自行派代理。
- 精确基线/候选tree，真实源码、输入输出SHA/字节、定义枚举域/边界/超时/状态、独立oracle及可复跑正负例、实际CPU成本。真实GPU/像素/实战未验标WAIT_INPUT；不把有界核验当形式化全域证明。
- 独立纯文本 `VW-419.patch` 附SHA256/字节及报告，4–10项一次人工确认回执，不打ZIP/合并patch，不含私人日志配置。


## 2026-12-25 17:05 独立复验：REVISE
固定10a9fb36的补丁SHA/bytes/tree匹配。原1/1。只检四条文件名存在和SHA长度，64位非十六进制/空格、未知pass、bool域界、未知上限、VERIFIED附反例均过，四份零字节假源码也标ok。需真实基线hash、精确生产四条调用及证据文件内容、已知pass/有限域契约，对伪来源和矛盾状态拒绝。 未接生产、GPU与实战WAIT_INPUT。只按该编号返工；不得把合成测试替代真实入口验证。交完整独立文本patch及复验报告。

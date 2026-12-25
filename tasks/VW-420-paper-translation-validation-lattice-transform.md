# VW-420｜向量编译器与眼睛的有限转换校验：编译器格点形状旋转镜像的有界等价

状态：READY（所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Nuno P. Lopes, Juneyoung Lee, Chung-Kil Hur, Zhengyang Liu, John Regehr (2021), *Alive2: Bounded Translation Validation for LLVM*, PLDI 2021, DOI [10.1145/3453483.3454030](https://doi.org/10.1145/3453483.3454030)，[作者论文页](https://web.tecnico.ulisboa.pt/nuno.lopes/pubs.php?id=alive2-pldi21)。借鉴在有限资源内独立验证具体转换是否保持原语义、输出可复跑反例的思想，不引入LLVM/Alive2框架、不复制论文代码或图。有限覆盖不是全域证明。 先读[研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。396–411工具串联验收反复暴露伪来源/假通过，本批聚焦现有运行函数的输入→输出独立语义对照及有限可证范围，而不是再造工具注册表、缓存或简单自比hash。严格单一事实源：同一真实成员、版本、几何、属性；渲染与眼睛衍生记录不得篡改权威状态。禁止默认盒、假来源、固定hash自验；无接口或真实证据标WAIT_INPUT。不改生产或权威/碰撞/破坏/技能。各任务独立于未回候选。

## 独立工作
直接调用实际engine/vector_structure_shapes.py::shape_cells/compile_shape，仅格点域。独立构造有限1–4格尺寸、6种实际支持shape、合法原点/旋转/镜像组合，验证实际占用格集合、稳定顺序、空腔/洞口、变换逆向和重复构件；不修改编译器或创建渲染替代品。

## 验收与反例
遍历明确有限域与独立整数集合真值（不能以同函数重算自己），包含负坐标、奇偶尺寸、不同旋转顺序、窄frame、非法size/turns/mirrors、边界MAX_BOX_CELLS、小型空集合/重复；任何不支持组合标UNKNOWN或拒绝。报告覆盖总数、counterexample、实际耗时，不宣称任意多边形支持。

## 交付
- 只新增 `tools/vw_translation_validation_420/`、`tests/test_vw_translation_validation_420.*`、`docs/research/VW-420-TRANSLATION-VALIDATION.md` 中必要文件，实际原始入口只读，不推送、不自行派代理。
- 精确基线/候选tree，真实源码、输入输出SHA/字节、定义枚举域/边界/超时/状态、独立oracle及可复跑正负例、实际CPU成本。真实GPU/像素/实战未验标WAIT_INPUT；不把有界核验当形式化全域证明。
- 独立纯文本 `VW-420.patch` 附SHA256/字节及报告，4–10项一次人工确认回执，不打ZIP/合并patch，不含私人日志配置。


## 2026-12-25 17:05 独立复验：REVISE
固定10a9fb36的补丁SHA/bytes/tree匹配。原1/1。独立5200组真实编译器形状整数映射数学0差，但与生产shape_cells锚定4550/5200不同，先正确锚点归一才0错。171真实建筑件×8=1368自比过，删除占用格1232组仍VERIFIED、换材质/锚定/身份1368组恒等。bool/float/NaN/Inf、字符串mirror、32769格超限仍过。需独立候选目标、真实格锚点与完整属性/拓扑/有限合法域对照。 未接生产、GPU与实战WAIT_INPUT。只按该编号返工；不得把合成测试替代真实入口验证。交完整独立文本patch及复验报告。

# VW-421｜向量编译器与眼睛的有限转换校验：占用格到物理尺寸和真实表面的边界验证

状态：READY（所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Nuno P. Lopes, Juneyoung Lee, Chung-Kil Hur, Zhengyang Liu, John Regehr (2021), *Alive2: Bounded Translation Validation for LLVM*, PLDI 2021, DOI [10.1145/3453483.3454030](https://doi.org/10.1145/3453483.3454030)，[作者论文页](https://web.tecnico.ulisboa.pt/nuno.lopes/pubs.php?id=alive2-pldi21)。借鉴在有限资源内独立验证具体转换是否保持原语义、输出可复跑反例的思想，不引入LLVM/Alive2框架、不复制论文代码或图。有限覆盖不是全域证明。 先读[研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。396–411工具串联验收反复暴露伪来源/假通过，本批聚焦现有运行函数的输入→输出独立语义对照及有限可证范围，而不是再造工具注册表、缓存或简单自比hash。严格单一事实源：同一真实成员、版本、几何、属性；渲染与眼睛衍生记录不得篡改权威状态。禁止默认盒、假来源、固定hash自验；无接口或真实证据标WAIT_INPUT。不改生产或权威/碰撞/破坏/技能。各任务独立于未回候选。

## 独立工作
针对compile_shape返回LatticeShape及 physical_bounds 的实际语义，定义从整数格中心/物理单元到真实世界边界的有限转换验证。区分格点占用、包围盒、显示三角面、碰撞必要信息；包围盒不能冒充内部实体，精确身份和空洞保留。使用现有精确几何工具辅助，但独立小型整数/有理数真值。

## 验收与反例
实际6种合法形状含frame/wedge、非原点/镜像/旋转、网格比例与正负半格边界，独立穷举占用格的实际边角；拒非有限/零尺寸、过大输入、把空区当实；若无真实碰撞路径，只能确定几何合同，实战通行WAIT_INPUT。报告首个可重跑反例和最大误差。

## 交付
- 只新增 `tools/vw_translation_validation_421/`、`tests/test_vw_translation_validation_421.*`、`docs/research/VW-421-TRANSLATION-VALIDATION.md` 中必要文件，实际原始入口只读，不推送、不自行派代理。
- 精确基线/候选tree，真实源码、输入输出SHA/字节、定义枚举域/边界/超时/状态、独立oracle及可复跑正负例、实际CPU成本。真实GPU/像素/实战未验标WAIT_INPUT；不把有界核验当形式化全域证明。
- 独立纯文本 `VW-421.patch` 附SHA256/字节及报告，4–10项一次人工确认回执，不打ZIP/合并patch，不含私人日志配置。

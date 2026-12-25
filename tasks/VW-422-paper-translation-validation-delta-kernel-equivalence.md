# VW-422｜向量编译器与眼睛的有限转换校验：后端向量增量转换的有限逐槽等价门禁

状态：READY（所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Nuno P. Lopes, Juneyoung Lee, Chung-Kil Hur, Zhengyang Liu, John Regehr (2021), *Alive2: Bounded Translation Validation for LLVM*, PLDI 2021, DOI [10.1145/3453483.3454030](https://doi.org/10.1145/3453483.3454030)，[作者论文页](https://web.tecnico.ulisboa.pt/nuno.lopes/pubs.php?id=alive2-pldi21)。借鉴在有限资源内独立验证具体转换是否保持原语义、输出可复跑反例的思想，不引入LLVM/Alive2框架、不复制论文代码或图。有限覆盖不是全域证明。 先读[研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。396–411工具串联验收反复暴露伪来源/假通过，本批聚焦现有运行函数的输入→输出独立语义对照及有限可证范围，而不是再造工具注册表、缓存或简单自比hash。严格单一事实源：同一真实成员、版本、几何、属性；渲染与眼睛衍生记录不得篡改权威状态。禁止默认盒、假来源、固定hash自验；无接口或真实证据标WAIT_INPUT。不改生产或权威/碰撞/破坏/技能。各任务独立于未回候选。

## 独立工作
针对engine/vec1_environment_delta.py现行Python/NumPy/可用Numba路径，构造尺寸1–4及有界状态变化的独立逐槽参考，包括位置、活跃、色值、材质、裂纹状态与未变化槽。比较每路实际输出的位置/索引/属性、顺序及后继状态；跟既有HTTP差分/压缩研究区别，验证现行内核/候选优化语义。

## 验收与反例
有限组合独立枚举、负零/float32边界、颜色与材质最大位值、active切换/恢复、稀疏极端、容量变化、重复索引及不可用编译路径。Numba缺环境诚实标WAIT_INPUT不替换，实际CPU成本。不得将纯内核测试当WS或GPU。

## 交付
- 只新增 `tools/vw_translation_validation_422/`、`tests/test_vw_translation_validation_422.*`、`docs/research/VW-422-TRANSLATION-VALIDATION.md` 中必要文件，实际原始入口只读，不推送、不自行派代理。
- 精确基线/候选tree，真实源码、输入输出SHA/字节、定义枚举域/边界/超时/状态、独立oracle及可复跑正负例、实际CPU成本。真实GPU/像素/实战未验标WAIT_INPUT；不把有界核验当形式化全域证明。
- 独立纯文本 `VW-422.patch` 附SHA256/字节及报告，4–10项一次人工确认回执，不打ZIP/合并patch，不含私人日志配置。

# 00:50 研究与封装工作包：自由建造联合可行性

状态：封装准备（非新编号、非重复派单、非已验收）。在已有前置回执集中后供标准 Astra 封装，Helium 负责必要小范围返工及成熟工具批量消费。现有领取状态不变。

## 三份新一手资料

- #129 LLVM 官方 [Using the New Pass Manager](https://llvm.org/docs/NewPassManager.html)，尤其 Using Analyses / Implementing Analysis Invalidation。借鉴变换后对依赖分析结果的失效、保留和重算；不要照搬 LLVM 依赖或将自己的工具都重写为编译器。对照 VW396–404、VW504/512、VW181/460–463。
- #130 Google Benchmark [User Guide](https://github.com/google/benchmark/blob/main/docs/user_guide.md)，Runtime and Reporting Considerations 及 Random Interleaving。借鉴预热、重复、交错执行减轻系统状态漂移；同输入、同输出正确性先于性能差异，各自分列 CPU/总耗时/内存。适用于 VW170/503/512；不需要新增 C++ 依赖，也不将统计显著直接等同于实用收益。
- #131 Robin Hunicke, Marc LeBlanc, Robert Zubek (2004), [MDA: A Formal Approach to Game Design and Game Research](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/), AAAI workshop, June 20. 将底层可执行规则、规则组合产生的玩家操作结果与最终体验分开验证。概念框架不提供建筑求解器，也不能证明我们的交互好玩。映射 VW174/177/181/460–463/576–577；后续用户体验另验。

## 优先封装假设（现有编号，不新增实现任务）

**FREEDRAW-1，建造玩法可行性。** 目标不是生成一栋好看的房子，而是一个可调用的通用建造编辑函数：玩家选择材质及一个墙体，拖动长、宽、高，在工具支持域内生成合理的虚拟空间和建筑雏形；屋顶、门窗/附件按已有真实规则与明确软硬约束更新，用户可取消或撤销。城市和乡间用相同规则，不能按场景名特判。先验证有限的真实可表达参数域；任意非轴对齐/任意建筑形状不支持则明确 WAIT_INPUT，不以固定预制楼体冒充玩家编辑。

- VW174/576：合法参数、必需边界及软偏好；174的非法/重复约束问题仍需解决，576有限线性核心只 PARTIAL。
- VW181/577：预览、提交、取消、撤销、锁定；无效stage继续提交旧值、锁定历史覆盖等反例尚待回执，不能直接采纳。
- VW177/460–462：真实开口及宿主、局部改动/语义锚点持久；177负深度/假宿主等边界仍 REVISE；460已有真实+2 m等距错选，+6 m唯一中心，新旧候选需核对。462保持明确冲突/未解析而非自动选一个。537/538真实端口提取有限核仅作为可选来源，缺证据不阻塞最小可用域。已在进行的本轮六任务继续原领取，不再发相同任务。
- 基线目前产品 main c24d267347167d932f0bc8b84139ff7ddfd53852，启动前复核。现有 `web/tw-buildings/city/grammar.mjs` 实际导出 `deriveBuildingSpec(lot, seed)`、`generateBuilding(lot, seed)`、`localToWorld`。现有公共静态源命令 `python -B -m tools.vw_toolchain.acceptance --out-dir <新目录>`（[合同](https://github.com/handlast/vector-world/blob/main/docs/research/VW-425-STATIC-REFERENCE.md)），仅限静态 seed/真实来源；不能当作已完成编辑/动态测试。封装优先薄适配，不做新引擎或假验收器。

**可行性证据：** 用至少两种实际楼体输入和同一可调用入口跑多个连续编辑序列：独立记录基线 → 拖动尺寸 → 提交 → 重新生成 → 撤销并独立复跑；开口/局部覆盖保留、合法和非法操作路径、等距锚点显式冲突、有效/无效输入交替。使用不同形状和材质，记录实际生成成员、输入输出/源头绑定、差异与缺失能力；图像是可选验证夹具，不是任务主要交付。不允许仅修改 JSON 摘要声称几何已变。如果原始生成器不支持实际高度自由变化，先用其合法范围验证宽/深，准确定位缺失的高度/屋顶接口作为对应旧编号返工，而非制造特例或伪造结果。

**FREEDRAW-2，优化收益。** 如FREEDRAW-1 有正确的可组合内核，以 VW504/512/503/170 现有目录为参考，对比全量重算与增量路径在相同输入序列、同样正确输出的真实计算时间、峰值内存/数据字节、失效与重算数。交错重复、报告分布与实际测量条件；无法证明等价时不宣称提速。

**退出决策：** 交一套可直接引用的模块或现有CLI子命令、精确候选和反向补丁、真实测试及使用例。对每个原补丁列采用/保留有限内核/返工/不采用和理由；若联合通过，工具交由 Helium 大规模用于不同建筑，再做真实玩家体验评估。若失败，只发有明确复现的原编号返工，不扩大工具数量或让模型造漂亮样板。真实GPU、完整生产、联机未实测则 WAIT_INPUT。仅虚构游戏建造交互及通用数据，不涉及现实攻击、武器、毁伤或承重结构。不修改生产 main。

## 01:20 补充：真实源接口缺口与三份一手研究（不新派）

- #132 [Rust Compiler Development Guide — Incremental compilation](https://rustc-dev-guide.rust-lang.org/queries/incremental-compilation.html)。借鉴依赖访问顺序与重算结果相等时停止向下传播，不是看到输入改变就整树失效。对照 VW504/512/503/170；实际分支切换时须替换旧依赖，不能仅用合成节点测试或基于名称缓存。
- #133 [Godot 4.5 UndoRedo](https://docs.godotengine.org/en/4.5/classes/class_undoredo.html)。连续单值编辑可以把第一次的撤销和末次的操作合成一个历史条；多个相依操作的反向执行次序须显式设计。适用 VW180/181/561/562/577：一次拖拽作为一个动作，取消无历史变化；跨构件或跨属性不能仅按同名操作合并。Godot API 不保证本项目的数据权限、锁或网络一致性，不引入引擎依赖。
- #134 OpenSCAD [2016 Customizer 项目介绍与2019.05发布公告](https://openscad.org/news.html)（2016-07-14、2019-05-16）。参数元数据可让同一模型暴露可编辑项并生成简单界面；借鉴明确类型、单位、允许范围、默认值和可见编辑能力，适用 VW174/181/538/576。自由拖拽工具不是一个参数滑块演示；不引入OpenSCAD或3D打印，原始工具不改。

**当前 main 源码实查（静态证据，不是运行验收）：** [grammar.mjs](https://github.com/handlast/vector-world/blob/c24d267347167d932f0bc8b84139ff7ddfd53852/web/tw-buildings/city/grammar.mjs#L65-L265) blob `a8f231227b1c4b67efc72ab22436382ed85f3807`。第65–70行 `deriveBuildingSpec(lot,seed)` 读取 `frontageW` 和 `lotDepth`；楼层数、首层高度、普通层高由现有 archetype/zone/seed 规则产生，总高是派生值（180行）。第225–226行 `generateBuilding` 内部重新调用它；目前这个入口未直接读取玩家指定 height/floors。第249–260行明确生成实心后退内核，现有窗的真实凹陷不等于可穿透墙洞或室内。不能把改一个未被消费的 height 字段、换 seed、整体纵向缩放或把预制楼体重新渲染当成自由建造。

**给下一批封装的具体决策**：先用原件验证宽/深真实可编辑的最小范围及原输入输出；同一模块输出可操作参数能力和不支持原因。若 `deriveBuildingSpec`/实际其它合法源还没有玩家高度、开口/屋顶编译接口，明确哪一接口缺失并按既有174/177/181/460–462返工，而非扩大建造样板。重复拖拽同一操作历史合并、分别编辑保持隔离，结合现有504/512量化真实重算；尚未回执的原任务不重复发。此处不宣称整个Vector World只能做固定高度、不推正式主线。日后成熟工具交Helium批量消费。

## 01:50 首批封装反馈：待补高度、真实虚拟开口与稳定引用

Astra 第一轮已完成 FREEDRAW-1（**PARTIAL**，不是生产合入或全功能验收）。候选索引树 `4209da9da50404c100861f935742416ba09652c1`，原基线 c24d267。已对用户交付累计/反向补丁、使用及实测报告，四份文件的原件长度与 SHA256 均由上游核对。仅采用 VW-181/459 有限内核，真实生成器 + bakeSector + Three r180；`createDimensionEditor()` 支持连续宽深、单处墙带材质/中心窗着色、预览/提交/取消/撤销。两测试楼体 387→501→387、201→285→201，回撤哈希复原，提交方 16/16 测试。真实子集测试、完整仓执行/原生 GPU/实战仍 WAIT_INPUT。+2m 中心歧义明确拒绝、+6m 唯一中心迁移；原七任务 174/177/460–462/576–577 原件缺失，不能视为通过。高度、真洞口、锁和跨地块未接通；无性能收益主张。继续用现有任务号，不造独立样板。

### 三份新增一手参考（供已有任务缺口及以后封装，不算新接单）

- #135 FreeCAD 项目原官方归档文档 [PartDesign Pad](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/PartDesign_Pad.md) 和同组 [Pocket](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/PartDesign_Pocket.md)（该原仓于 2026-04-01 转只读）。独立保留闭合二维轮廓和沿指定方向的长度；改变长度重新产生结果，参考缺失即报错。迁移到虚构建造的显式高度/厚度字段（VW174/181/183–185/576），真实消费并测 2 个不同输入；必须与生成的地面、壁顶、屋顶更新一致，拒绝 NaN、负高、不支持形状及以整体比例变换假装生产几何。两份手册为一组来源，不引入 FreeCAD，也不把它的 Through All 常量照搬。
- #136 Efi Fogel、Ophir Setter、Ron Wein、Guy Zucker、Baruch Zukerman、Dan Halperin，CGAL 6.2.1 官方 [2D Regularized Boolean Set-Operations](https://doc.cgal.org/latest/Boolean_set_operations_2/index.html)。集合差正则化为 closure(interior(P\\Q))，区分仅边界接触和内部相交，输出允许多片/带孔、无零面积孤立部分。映射 VW177/183/225/313/149：虚构墙体局部平面上验证门窗真实开口，重叠、边界接触、重复、无宿主、超域、空结果明确区分；再证明实际生成数据与几何一致，不靠纹理遮罩，也不将该平面算法外推为三维物理或现实结构。按现有内核适用范围实施，不引入 CGAL 依赖。
- #137 Open CASCADE Technology 官方 [OCAF Shape Attributes / Registering shapes and their evolution](https://github.com/Open-Cascade-SAS/OCCT/wiki/ocaf#registering-shapes-and-their-evolution)。记录修改前后实体及新增/修改/删除关系，以重新计算依赖；对照 VW460–462/108/155/504/512，从稳定语义来源维护有效引用，不以三角索引或数组位置当永久身份。无唯一匹配或被删除需明确冲突、取消原覆盖；两相等候选、重建顺序变化、跨地块、撤销的独立反例。本文是 CAD 框架机制而非本项目身份正确性的证明，不引入 OCCT。

**决策**：前置继续等待既有原任务回件；目前不重复派发、不为已有可用部分造新工具。下一批可优先选择真实已返回且能联合使用的其它眼睛/编译器/数据模块，或补齐已明确的新缺口后再扩展自由建造；不在关键接口缺失时让 Helium 批量生产。当前产品 main 未变，累计137来源、578登记任务、分级不变。

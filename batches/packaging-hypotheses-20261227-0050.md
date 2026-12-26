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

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

## 02:20 第二批封装实测及索引优化参考

**OCC-DAG-1 PARTIAL（不合入产品 main）**，固定基线 c24d267，候选索引 tree `be0d015648565c4357e6c39186dc54c2a0178335`。真实原件 VW531–535 的稀疏树、共享、紧凑编码、独立读回、来源路径及分区预算联合为 `tools/vw_occ_dag` Python 模块/CLI；四份交付原件的 SHA 与长度由上游核对，提交方 22/22 原单测和 8/8 联合，4 组各 4,096 路径与实际集合一致。完整仓执行、原生 GPU、实战、物理和真实可见性未验；VW529/530 保留 REVISE。

| 真实静态 VEC1 位置 | 点数 | XYZ 编码 | 掩码八叉树 | 整表 DAG | 分区 DAG |
| --- | ---: | ---: | ---: | ---: | ---: |
| lakeside_cottage | 360 | 1154 B | 191 B | 353 B | 674 B |
| gable_inn_2f | 471 | 1487 B | 236 B | 430 B | 865 B |

同一输入输出、包括外部头及校验，不包含另存的可信凭据（305–310 B）。DAG 对平表节省 69.41%/71.08%，却比掩码树增加 84.82%/82.20%。分区 Python 构建阶段可跟踪新增分配峰值 124792→85945B、160784→117963B，非全进程内存；实际文件更大。无稳定查询收益。因此小静态数据优先紧凑掩码树，只有实际重复更大且测得益处，或需要来源绑定共享查询时选择 DAG。清单 bounds 外壳与原生 VEC1 位置分别为两种模式，不能互换，不将原生展示位点宣称为完整几何、眼睛可见性或碰撞。现有文件可用于有限离线调用，不再泛化重复封装。

### 新一手资料与既有任务对应（本轮不重复派发）

- #138 Ken Museth (2013), *VDB: High-resolution sparse volumes with dynamic topology*, ACM TOG 32(3), Art.27, DOI 10.1145/2487228.2487235，[作者全文](https://ken.museth.org/Publications_files/Museth_TOG13.pdf#page=1)。借鉴稀疏空间拓扑与数据分开编码、层次索引的空间局部性，适用于 VW531/534/535/170：不同点分布和真实跨块查询分别测资源、完整回读与查询命中。本文动态稀疏体积场，不证明静态传输 DAG 更快，不引入 VDB 或实施物理。
- #139 Samy Chambi、Daniel Lemire、Owen Kaser、Robert Godin (2016), *Better bitmap performance with Roaring bitmaps*, Software: Practice and Experience 46(5):709–719, DOI 10.1002/spe.2325，[作者预印本及正文](https://arxiv.org/abs/1402.6407)。用集合分布选择稀疏整数数组或位集表示，不能仅比较普通坐标平表。映射 VW531/535/536：后续大样本才需要对照紧凑掩码树、简单位集及稀疏整数集合，单独统计文件和查询；相同合法域/同点集，空、密集、重复块和不重复分布。不要把论文加速倍数当本项目结论或依其增加独立平台。
- #140 Yann Collet、Murray Kucherawy (2021), [RFC 8878: Zstandard Compression and the 'application/zstd' Media Type](https://www.rfc-editor.org/rfc/rfc8878.html)，§3.1、3.1.1.1.2：分帧可单独解码，预声明窗口内存并可拒超限，内容校验不等于来源认证。映射 VW533/535/282/293/170：在实际解码前验证边界、另核总实际字节与展开限制；坏表、超预算、版本不符必须拒绝。可将普通压缩作为测量基线，不引入 Zstd 或照搬其阈值；当前 OCC-DAG-1 的编码预算不是全进程硬内存上限。

**选择规则**：保留本轮有限模块，后续不优先消耗额度调这个已证小样本不划算的方向。转至其它已准备可直接合用的眼睛、向量编译、资源和自由建造功能，按实际输入/旧原件/收益选择。既有529/530返工未回，不重复派。累计140份来源、578个登记任务；未改变优先级。


## 2026-12-27 02:50 | FURNITURE-1: 10 个家具生成器统一实调

本次 Astra High 标准独立阶段从 c24d267 / tree 031f1e56c44b5c59385326641c1f3e8a7841e388 构建；候选索引 tree f5c21c630302c014b95818f9893cfcd9eb4d05c3。10 个 Helium 原模块分别应用、原树匹配 10/10，原模块源字节保持。统一入口 `web/tw-buildings/city/furniture/index.mjs` 导出 `furnitureCatalog`、`createFurnitureHost`；`host.bake(items)` 真实生成楼体的 palette、合批真实 geometry 与 role/member/LOD 读取。调用方可通过目录生成控件，而不是为每类写新入口。
- 提交方实测原件30、联合7、city回归10，共47/47；两宿主各28件、三角12804/12768，逐件对照与合批 2131 构件、25572 三角、五状态累计76716个活动三角一致；91个变体/参数组合改动输出（不均为形状变化）。独立 A1/B/A2、Three r180 射线拾取、重复ID/跨宿主/非法值/旧释放反例。
- 采用域：10类、27有效变体，OFFLINE_PREP。拒绝重复 `bunk_low`（与 double 原构件完全同一）；single 宽度截断、矮柜高度截断等收窄接口，未真实消费的参数不开放。已有 VW071/072/074/075/076/077/091 等来源及 Lane 新件均保留，不新增 VW。下一次只反馈确有不足的变体及参数，不重复返工其余模块。逐件复用和联合几何不等于室内可放置/避让/实际生产碰撞。
- 提交方基线完整933项索引、实际24个源码文件；正反补丁应用及索引树回退，通过。上游对4件实际文件进行独立SHA/字节核对（累计补丁153927 B，SHA256 30ec5d081c61c563f546856c087b0a843b98b15900605f3f0e1753a4196dc4bb）；尚未独立执行，完整仓/浏览器/GPU/实战/物理 WAIT，未推 main，未证性能收益。

### 研究 #141–143：家具、窗框及其它重复资源共用与独立编辑

1. **#141 Three.js [InstancedMesh API](https://threejs.org/docs/pages/InstancedMesh.html)**：可共享几何材质但每件保有变换；移动后应更新实例数据及必要的包围体，GPU资源释放不能误伤仍在使用的伙伴。适用于 VW565/582/170、家具和街景同类重复构件。合同：两个同源家具独立移动，验证位置/拾取映射及更新后边界，释放一批另一批仍正确；对当前仓 Three r180 逐项复核接口。没有实际GPU前不宣称合批加速。
2. **#142 OpenUSD [UsdGeomPointInstancer](https://openusd.org/dev/api/class_usd_geom_point_instancer.html)**，Varying Instance Identity、Masking Instances：把原型选择、每件变换、稳定身份与显示遮罩分离。数组槽位可能重用，不能作为永久身份；没有真实ID时以槽位遮罩的默认行为不适用于我们的持久编辑。映射 VW108/155/460–462/566/577；插删/重排/隐藏恢复后，按稳定ID定位同一家具，拒重复、过期映射、跨宿主与回退旧数据。不引入 OpenUSD，采用其身份原则。
3. **#143 Khronos [EXT_mesh_gpu_instancing](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Vendor/EXT_mesh_gpu_instancing/README.md)**，Transformation Order、Motivation：原型与实例变换数据分离，属性行数一致，矩阵有明确组合顺序；大场景巨型合批可能降低裁剪效率，适合比较空间小组与单一大组。映射 VW170/154/565/582、已有家具批次；原逐件基线与合批在真实几何/身份/材质完全等价时比较传输字节、创建成本、同机位有效绘制/上传，未知或跨组错误拒绝。当前批次只证明 CPU 几何等价，尚无真实 GPU、实例化收益；不改格式、不直接采用扩展。

研究总计143份，登记578项，无新编号、分级或重复派单。先保留当前可调用家具模块，再视真实资源瓶颈安排复验；不为理论优化新开一次高模。


## 2026-12-27 03:20 | ROOF-EDIT-1：已可调屋顶与真正斜面入口缺口

Astra 独立基线 c24d267/tree031f1e56c44b5c59385326641c1f3e8a7841e388，候选索引树 04667cfadaa68c4d94c3cf5316e5ed7712f6bd6b。通用调用 `tools/vw_roof_edit/index.mjs` 的 `buildRoof(config, edit)`；真实 planDistrict→generateBuilding 读取实际顶层边界及标高，deck 真实 aCol/aSem，Three r180 消费。可调整楼体宽、深、位置、方向、坡度、出挑；矩形四坡、方形单顶，近方形宽深差 (0, 0.02m) 暂拒。真实 nw_01/nw_03 零出挑四角、配色和语义与原缓冲匹配，16×10→10×16→16×10 屋脊 X→Z→X，独立 A/B/A 哈希恢复；30/30 真地块默认构造。两阶段原测 10/10，最终交付 11 Python +13 Node =24/24（不重复累计），四原件原树4/4，正向重放/反向回退。上游逐字节核对四件 SHA；累计 patch 43979 B / aa8a349b21353d92cda83cc43ef62d0784ef91b87b7a8925144525f0ca24cbd7，未独立执行。

### 精确采用与拒绝（原476不作为运行依赖）
- VW473 部分采用。原件重叠边/非相邻触边仍返回正面积；封装四角核对及拒非矩形，不伪称任意轮廓。
- VW474 仅矩形骨架。原凸内缩会接收凹五边形，禁止在当前入口使用。VW476 给定事件的同刻分组不构成屋脊拓扑，两个远离位置同刻归组不能作为几何连接依据。
- VW477 矩形原坡面保留，方形原路径退化修成单顶四面；开口檐缘四边，不是封闭体。与源半边及几何重新比对。原模块函数兼容，限定采用。
- 真斜面目前不能直接由 city/bake.mjs、form/mesh.mjs 固定截面沿 Z 挤出接口消费。需要正式几何入口而非仅加 Three 显示片；现有屋顶设备未替换、实际游戏UI、完整仓、GPU、逐帧性能均 WAIT_INPUT。同步 Python 子进程不是拖动实时快路径。
- 真实准备方向：现有 VW475/478/479/480 状态 REVISE；不是新增编号。475 凹轮廓分裂真实输入后再处理，不能把事件聚合当骨架；478 合法编译入口/真实三角来源与材料身份优先，禁止将可见坡面宣传成正式向量编译完成；479 已有真实矩形可回调，先确定支持输入与更新/取消/独立回退的边界，待旧原件；480 区分闭网与开口坡面、独立真值与受支持域，别复制 A2。不重复派之前已发的 22:09 批次；将本真实缺口作为后续验收/有原件再派的条件。

### #144–146 三份来源（仅用于虚构游戏造型与编辑）
- #144 Fernando Cacciola、Sébastien Loriot、Mael Rouxel-Labbé，CGAL 6.2.1 [2D Straight Skeleton and Polygon Offsetting](https://doc.cgal.org/latest/Straight_skeleton_2/index.html)，Straight Skeleton / Weighted / Advanced。原轮廓边内缩时的事件与几何分区相关，并非只按时刻排序；支持域有限，接近重合时构造精度会影响拓扑。对应 473/474/475/476/477/480：方形与狭长轮廓等真实装饰几何的输入、输出覆盖与明确拒绝断言；已具备矩形阶段，不因研究而冒称任意屋顶可用。该文档是既有#38论文的实现补充，不当作第二篇原论文，不强加依赖。
- #145 Jonathan Richard Shewchuk (1996), *Triangle: Engineering a 2D Quality Mesh Generator and Delaunay Triangulator*, LNCS 1148:203–222，DOI 10.1007/BFb0014497（[作者全文](https://www.cs.cmu.edu/~quake/tripaper/triangle0.html)，[Springer 目录](https://link.springer.com/book/10.1007/BFb0014474?page=2) 的对应章链接已核，章节页面未独立打开）。借鉴受约束边界与内部孔洞的显示网格表达，区分外形输入、三角剖分结果与真实开口；现有 VW177/183/313/475/477/480。对比原多边形面积、真实边界覆盖和内部空洞，不接受缺面、重复索引、非有限值或假闭合；只使用论文思想，Triangle 许可不等于可嵌商业游戏，不复制或引入第三方库。
- #146 OpenUSD 24.08 [UsdGeomMesh](https://openusd.org/24.08/api/class_usd_geom_mesh.html)，Detailed Description / ValidateTopology / HoleIndices。共享顶点与每面属性不同层级，基础索引长度/范围检查仅必要条件；孔标记可以只是不可见，不等于真实几何空域。映射 VW149/108/155/403/478/480：真实坡面位置、索引、face/member 来源、每面法线/材质以及共享边；拒错误索引、重复退化面和假显示洞口，输入可表达性不够先 WAIT_INPUT。不得将简单索引校验当作完整拓扑正确证明，暂不引入 USD 或新格式。

累计 146 份来源、578 个登记任务；无新号、无重复派单、无分级变化。先利用成熟可调用矩形屋顶，补足正式入口时再讨论更复杂屋顶与联动规划。


## 2026-12-27 03:50 | FACADE-OPENINGS-1：立面装饰的可用边界与真正开洞缺口

基线 c24d267/tree031f1e56c44b5c59385326641c1f3e8a7841e388，候选索引树 c3e8c8147e9f25e4b2fd12bd54b810d69e2cbba3；提交方十原件独立匹配 10/10、原测20/20、最终29/29（14保留原测、5联合、10 city），三个真实宿主新增473个构件，五种LOD合计70884活动三角核对，20参数端点改变实际缓冲，真独立ABA和正反重放。上游四文件SHA和字节独立核对，累计补丁103650B / SHA256 5b1b99acd6e743c60dd11cb13c721c10321086671b4cbcedce450242b403acbe；未独立运行、未合main。通用入口 `web/tw-buildings/city/openings/index.mjs` 导出 `createFacadeHost` 与 `facadeCatalog`，按真实地块、面/层/参数创建合批；并非全楼自由建造工具。
- P2-01窗框、02百叶、03拱饰（排除重复玻璃）、04门套、06阳台、07雨棚、10腰线壁柱七件受限采用。百叶原0°与180°同输出，统一入口修为真实固定铰链旋转0–90°。06/07/10真宿主冲突时拒绝，保守包围盒不保证全面净空且可能误拒。
- P2-05门廊：入口中心错位，和原棚重叠；P2-08橱窗：重复玻璃、分格不一致；P2-09招牌：与原入口棚及原招牌重叠。建议明确宿主真实门/窗/招牌构件引用，做可逆替换而非叠加。原件无独立VW编号，不假造新编号。
- 已证：Three r180 射线添加拱饰后仍命中原 win1 与 core/main。原全楼几何仍在，不能宣传真洞口。缺实际可编辑宿主墙面轮廓、局部洞口形状/位置记录、原墙与实心内核合法再编译、替换映射以及独立游戏通行验证。限制为 DISPLAY_ONLY，完整仓/GPU/UI/实战 WAIT_INPUT；不宣称自由宽高、随意位置、碰撞完成。

### #147–149 三份一手资料：区分墙、孔、填充和几何

1. #147 buildingSMART IFC 4.3.2.0 Working Draft（build 20261210），[IfcOpeningElement §5.4.3.40.1](https://standards.buildingsmart.org/IFC/DEV/IFC4_3/HTML/lexical/IfcOpeningElement.html)。该文档区分贯通孔和凹陷；开口归属于明确的宿主，门窗填充另作独立关系，引用形状不等同于裁切实体。只借鉴虚拟游戏数据关系，不引入IFC，不作现实建筑工程。映射VW177/174/149/108/155：分别记录宿主、孔和填充及其版本；饰件、凹陷、通过整厚的孔和未定义状态明确区分。更改窗格与楼体后检查旧引用，引用缺失或模糊拒绝；只有可读合法几何和通行结果才可标贯通。
2. #148 David Coeurjolly 等，CGAL 6.1.1 [Polygon Mesh Processing，Corefinement and Boolean Operations](https://doc.cgal.org/6.1.1/Polygon_mesh_processing/index.html)。网格体布尔差要求合法输入和可表达的输出；相交或退化输入及仅靠浮点构造可能产生问题，且原地操作失败仍可能修改输入。映射VW177/183/185/307–314/149：验证虚构构件编辑所需的可表达范围，提交前后采用独立真值，失败保持原快照，重放/回退验证。与#136平面布尔资料互补，不自动引入CGAL或将三角网格展示作为引擎正式数据。
3. #149 Three.js [Shape API](https://threejs.org/docs/pages/Shape.html)、[r180对应源码](https://github.com/mrdoob/three.js/blob/r180/src/extras/core/Shape.js)：外轮廓和内孔独立路径，绕序相反，可交给挤出或平面显示；仅显示数据不能自动更新权威构件、碰撞或眼睛。映射VW177/183/149/403/460–462：比较真实宿主源和输出轮廓，而不是造一张独立墙的截图；区分封闭内孔与越出边界的门，无法合法编译时明示WAIT_INPUT；实际最小消费场景同机位、真实几何/身份与回退一致。在现用Three r180核对源，拒把外观三角化直接当正式VEC1。

累计149份来源、578个登记任务。VW177/174等修订已在途，VW149仍BLOCKED，定向补充验收条件而不重复发。三个未采用的原件后续收敛到真实宿主引用与替换机制后再返工。本轮不新增编号、不改变优先级，不推产品main。


## 2026-12-27 04:20 | TREE-EDIT-1：程序化植物和实际成本

独立基线 c24d267/tree031f1e56c44b5c59385326641c1f3e8a7841e388，候选索引树 10fa2c6f85a7b20f4f8cd22b372f1f3ef389ec9b。4 个原模块 324/326/328/329 合入独立候选；323 仅用于核实原街景读取，327 暂不采用。6/6 原件树确认，原测23/23，最终34/34（17原Python、4联合Python、3真实Three、10city），真独立ABA、正反重放，4个实际交付文件字节及SHA上游复核，累计补丁78703B、SHA256 3637252e3ddacf2e14a5b1c9d83a9e1636f2cc64e1166f8698effc6884cc83bd。尚未独立执行、未合main。
- `tools/vw_tree_edit/model.py` 的 Tree/validate_tree 与 `tools/vw_tree_edit/index.mjs` 的 buildTrees 已接通生成、稳定枝条身份、编辑/撤销与实际 Three r180 三档材质几何。直立、宽冠、灌木同seed各32节点31枝16簇，实际修改seed/参数有输出变化；读取16个真实街景树位、并支持自定义位置。弯曲修端点长度/方向、剪枝修末端叶簇、失败不推进revision；真实三档索引/射线拾取。原327极端权重NaN或未分配预算且未接入实际生长，不采用。
- 1/20/30棵独立生成三档的重放后五轮交错中位数 87.786/351.430/508.969ms，含同步Python子进程及数据传输；三档TypedArray合计 48420/968400/1452600B，未含对象、显存。不要把切到远景当释放近景，也不能把旧固定图JSON缓存查询当真实几何优化。合适编辑结束重建、非逐帧操作。原街景树未替换；枝干仅侧面、叶卡双面，DISPLAY_ONLY，完整仓/GPU/实时UI/实战WAIT，未证明避位或生理真实性。

### #150–152 三份一手研究：植物形态和交互成本

- #150 Adam Runions、Brendan Lane、Przemyslaw Prusinkiewicz (2007), *Modeling Trees with a Space Colonization Algorithm*, Eurographics Workshop on Natural Phenomena, 63–70，DOI 10.2312/NPH/NPH07/063-070（[作者全文及出版链接](https://www.algorithmicbotany.org/papers/colonization.egwnp2007.html)，[PDF](https://www.algorithmicbotany.org/papers/colonization.egwnp2007.pdf#page=1)，出版社页面本次无法打开；题名作者页、全文、DOI指向核对）。通过冠部空间包络与吸引点影响枝条形态，明确迭代停止条件，控制轮廓和稀疏度，而非单纯随机改色或递归分枝。映射323/324/325/326/328/329；未来若用户需要更可控的虚拟植被，先比较同种子/节点限额下真实几何的冠部范围、分枝密度与耗时，拒无穷/空输入/身份漂移；当前已可生成艺术树形，不为更复杂算法追加昂贵工程，不将原论文数秒至数分钟的历史成本外推当前项目。
- #151 Node.js v24.22.3 [Child process](https://nodejs.org/download/release/v24.22.3/docs/api/child_process.html)，Asynchronous/Synchronous process creation：同步启动会阻塞事件循环，异步形式允许继续响应但不保证总时间缩短；进程输出容量有限，需真实消费且处理退出/错误。映射 VW329/170/503/512/409：如果正式编辑器要实时消费，先复用实际相同输出，分列端到端耗时、阻塞时间、传输字节、失败/旧修订丢弃；异步处理不可让A旧结果覆盖B、撤销或切换场景，预算/错误必须明确，勿启动空泛后台框架。
- #152 Three.js [r180 LOD.js 实际源码](https://github.com/mrdoob/three.js/blob/r180/src/objects/LOD.js)（该版本与实际候选一致）。距离分级及迟滞主要切换已有对象显隐，移出树节点不执行几何释放；拾取按距离选择、显示更新另考虑相机zoom，不能直接将不同档位索引当身份。映射 VW328/329/154/170/565/582/108/155：真实近中远同源稳定ID，距离边界来回、镜头zoom与拾取一致；单档按需构建/保持全部档位的实际字节和CPU对比，仅在用户需要批量生产/性能不足时实施；测试共享对象释放及旧引用拒绝。不采用最新版未经r180核实的新属性，不把可见三角数当显存。

累计152份来源、578个登记任务。当前已有可直接使用的显示植物内核；先保存并供后续调用，不因论文重复优化。既有相关返工按原队列，未新增任务编号或更改分级，未推产品main。


## 2026-12-27 04:50 | FENCE-WALL-1：可拖动单段栏杆/矮墙的有限工具

独立基线 c24d267/tree031f1e56c44b5c59385326641c1f3e8a7841e388，候选索引树 a31fe5de854461b5649e5df47bb4cfb2a4295257。仅 SS-02 真原件（6216B，SHA256 ff83a5c80f277a743267f1228ceac8a447ce9a0918fb63fccd3e03cfb506b17e），原树匹配，原测3/3、联合3/3，实际为两独立段10件240顶点120三角，五档活动120/96/24/0/120，共360面身份核对，真实Three射线、独立ABA和正反应用；19组非法拒绝。上游核对四件实际文件SHA与字节，累计补丁20916B / 495c084ed8ff030943710a08e2e53cbe592adc3ae593cc1d8b820618f2923ef4，未独立执行、未合main。
- `tools/fence_wall/index.mjs` 的 buildRuns(rows) 及 Python build_parts：给定真实世界座标两端点、高度、柱间距、墙身厚度，按原始合法 worldBox 规则经 bakeSector 形成几何、身份、LOD，原yaw方向验证正确；修改端点、厚度、高度真实改变输出；柱间距是上限，跨数改变不等同柱身份永久不变。原NaN高、Infinity厚非法顶点在调用前拒绝，原件直接调用不在采用域。
- 严格仅独立水平直线段，固定0.16m底高、有限数量与长度，不自动连接折角、不贴合地形、不提供通行语义；同步子进程适合编辑结束时重建，非实时拖动UI。DISPLAY_ONLY，完整仓/GPU/生产以及实机WAIT。下一步先利用工具，不为追求任意形状重写或机械增任务；只在实际需要折线/曲线时明确接角、端点/身份、去重和合法编译接口。

### #153–155 三份一手研究：路径、转角、连续局部坐标

- #153 Angus Johnson，Clipper2 2.0.0（文档构建2025-12-17），[ClipperOffset](https://angusj.com/clipper2/Docs/Units/Clipper.Offset/Classes/ClipperOffset/_Body.htm) / [JoinType](https://angusj.com/clipper2/Docs/Units/Clipper/Types/JoinType.htm)。开路径和闭轮廓的端部/接角输入不同；尖角斜接必须有界，自交闭轮廓不能直接偏移，开路径自交偏移输出可合并重叠且顺序不保证。映射VW174/177/183/313/460–462及SS-02下一步：先定义交互中允许的简单折线，检验接角和身份/输出排列，非法交叉或零长拒绝；不将轮廓合并冒充原件持续身份，不依赖新库，非现实工程。
- #154 Wenping Wang、Bert Jüttler、Dayue Zheng、Yang Liu (2008), *Computation of Rotation Minimizing Frames*, ACM TOG 27(1), Art.2, 18页，DOI 10.1145/1330511.1330513，[原论文](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/12/Computation-of-rotation-minimizing-frames.pdf#page=1)。为规则平滑空间曲线配置尽量不自转的局部正交坐标，可减少扫掠虚构管线或枝干出现的扭转。原论文双反射法在条件满足时有四阶全局误差，不能外推到尖角、重复点、多分叉或项目速度。对应VW328/183/313/460–462；只待真实曲线消费接口出现，再用解析直线/平滑曲线、反向重放和退化反例验证方向连续及显示网格，不引入新的特例或宣称任意折线自然可用。
- #155 Godot 4.5 [Curve3D](https://docs.godotengine.org/en/4.5/classes/class_curve3d.html) 官方资源接口，控制点与缓存采样分离，按曲线距离而非点索引参数取姿态，烘焙间距影响缓存精度/成本。映射VW174/460–462/504/512/503/170及后续栅栏/街景构件：真实控制点、缓存与展示快照相互区分，按真实弧长均分位置，曲线编辑时失效旧采样/旧ID；仅有实际可测收益再缓存。同一路径独立正反例，拒空路径、零长、非法参数，未验证游戏端兼容直接WAIT_INPUT，不采用 Godot 作为依赖。

累计155份来源、578个登记任务。已有返工继续等待原件；本轮只补充已证明的缺口与可调用结果，无新增编号/分级/重复发任务。正常5h余额0%，不再启动高模，等待自然刷新。

## 2026-12-27 05:20：研究 #156–158，拖动时不冻结、旧结果不覆盖新编辑

- #156 Node.js v24.22.3 官方 [Worker threads](https://nodejs.org/download/release/v24.22.3/docs/api/worker_threads.html)：CPU密集JS任务可以并行，但频繁创建线程的开销可能超过收益；应比较固定工作池与原同步实现。TypedArray共享底层缓冲，转移后原视图不可继续使用。映射VW170/503/504/512/565/582；不把Node worker直接当成浏览器线程，也不预设加速。
- #157 WHATWG [HTML Living Standard §2.7 Safe passing of structured data](https://html.spec.whatwg.org/multipage/structured-data.html)（2026-12-21版）：复制与所有权转移不同，转移是不可重复的，且对象部分属性/行为不能仅凭克隆保留。映射VW181/201/293/337/460–462/561/577/582；七缓冲、构件ID、版本与当前预览必须成套提交，不能将已发布或撤销仍引用的缓冲直接转移；先验证数据合同，再比较复制与转移成本。
- #158 Python Software Foundation [Python 3.12 asyncio subprocesses](https://docs.python.org/3.12/library/asyncio-subprocess.html)（页面2026-12-09更新）：异步等待并不减少子任务CPU时间，管道输出须及时消耗且需明确限制，避免只等退出造成阻塞；超时需单独处理并核实清理。映射VW188/201/337/503/504/512/561/564；TREE-EDIT-1与FENCE-WALL-1真实CPU流程目前同步调用Python，先保留编辑结束时重建的可用范围。

**联合验收假设，而非新增任务或自动重写工具**：同一真实输入基于已有候选，独立同步基线A1、异步候选B、重新执行A2，分别记录端到端p50/p95、主事件循环可交互间隔、进程/线程数、队列峰值与CPU/内存；真实1/20/30树及围栏两段复跑，比较完整几何/LOD/member映射及七缓冲哈希。连续编辑A→B→C故意让旧B迟到、取消、worker崩溃、超预算、共享视图转移、撤销仍引用旧缓冲时，必须保持当前有效版本且不丢历史、不泄漏资源；独立重复至少30轮，记录例外/缺证据。只有实际可重现卡顿减少且结果一致才考虑迁移；若不改善或现有工具尚无法联合消费，不追加无关优化，把能力标为离线/编辑结束用。真实浏览器体验、原生GPU及生产仍WAIT_INPUT。现有任务与返工不重复发，暂无新编号/改分级。

累计158份来源、578个登记任务。05:20核实18页无新增回执，产品main仍c24d267；5h 0%、周62%，等约06:41正常刷新。

## 2026-12-27 05:50：眼睛实际帧、像素与测时 #159–161

实际源码已只读核实：产品c24d267 的 [web/arena/typed_shape_eye.js](https://github.com/handlast/vector-world/blob/c24d267347167d932f0bc8b84139ff7ddfd53852/web/arena/typed_shape_eye.js)（blob7f91a2e89487514b737835b402871db4d24e740c）第73–82行分页；83–124行捕获及过期ID；97–110行明确 `batch-only; not individual visibility`，像素/遮挡等unknown。当前从原绘制回调读取属性不是读屏，也不等同个体可见。VW424目前P0/REVISE，PR#3整体替换真实360条的id/draw/scene仍假验证；VW155 BLOCKED；355 PARTIAL。不新增编号、不改变旧状态。

- #159 Three.js r180 [WebGLRenderer.js](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/renderers/WebGLRenderer.js)：`readRenderTargetPixelsAsync`（源码约2755–2825）利用像素包缓冲、GPU fence、完成后复制和释放；真实渲染目标与读区/格式必须合法。旧目标未初始化可能没有返回数据；成功Promise不能代替有效字节和独立帧绑定。映射VW355/424/425/155/412/418/565；先仅验证实际有授权的显示诊断目标，不修改眼睛现有批提交语义，也不把异步读回完成时间当GPU渲染时间。
- #160 Khronos WebGL Working Group、Mark Callow等 [EXT_color_buffer_float](https://registry.khronos.org/webgl/extensions/EXT_color_buffer_float/)（2017-04-19 rev8）：指定浮点颜色附件格式可渲染，RGBA/FLOAT读回合法；RGB16F不在该扩展可渲染范围，浮点MSAA为可选，RGBA/UNSIGNED_BYTE不合法。映射VW346/354/355/412/414/424；不能只声明扩展存在，实际目标完整性、类型、字节长度、错误、真实像素独立核验；缺能力WAIT_INPUT而不是伪造深度或法线。
- #161 W3C Web Performance WG，Yoav Weiss主编 [High Resolution Time](https://www.w3.org/TR/2026/WD-hr-time-3-20261106/)（2026-11-06工作草案）：同一timeOrigin的单调时间适合测CPU/读取等待；跨上下文应区分原点，跨浏览器执行不能直接比较单调值；分辨率可能受限。映射VW170/355/412/418/503/504；不把performance.now包住draw调用叫GPU计时，原生GPU若无#106 timer query证据标WAIT_INPUT。

**具体联合合同**：优先把已有424真实capture→read分页→独立内容对照做正确（原始真实id/draw/scene/源rev/camera与全部记录绑定），在现有授权渲染平台能抓真实显示目标时才为355/155扩充独立采样。三机位同源实测，缩小ROI、真实遮挡与无可见像素区别、同帧附件和真实来源；跨帧/全量伪签、空返回、截断、错误类型、越界ROI、已释放目标、读区只覆盖部分、旧数据不改变的情况应明确UNKNOWN/FAIL，不能从颜色推物理通行。读回成本、CPU提交、原生GPU、字节/实际token量和任务准确率分列，固定同输入A1/B/独立A2。无真正浏览器/GPU继续保留原有离线工具，不凭文档宣称屏幕眼睛完成，不为此重复发送未返回的返工。

累计161份一手来源、578个登记任务。05:50核18页无新增邮件，产品main未变，当前等待正常额度刷新。

## 2026-12-27 06:20：向量编译的量化、精度和真实数据身份 #162–164

已只读核实当前c24d267 [engine/vector_structure_shapes.py](https://github.com/handlast/vector-world/blob/c24d267347167d932f0bc8b84139ff7ddfd53852/engine/vector_structure_shapes.py)（blob0a1e7a2b42f87942ac248136c40c9f2c5d7819f3）：整数占用格、六类形状、输入格数上限32768，尺寸与位置整数、旋转为四分之一转，149–152行compile_shape真实入口；134–146行physical_bounds使用调用者单位/格距、零点偏移算外边界，不改变占用，也不填充边界盒。现有[研发工具索引](https://github.com/handlast/vector-world/blob/c24d267347167d932f0bc8b84139ff7ddfd53852/docs/RESEARCH_TOOL_INDEX.md)已归档VW307–314精确真值（OFFLINE_PREP，禁未验证FAST），不另建同类工具。VW149仍BLOCKED，不通过新浮点形状绕过生产编译合同。

- #162 David Goldberg (1991), *What Every Computer Scientist Should Know About Floating-Point Arithmetic*, ACM Computing Surveys 23(1):5–48, DOI10.1145/103162.103163，[经许可的Oracle原文重印](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html)，DOI书目交叉核对，ACM/DOI直开本轮失败。相近量相减可能丢失原本精度，误差评价需考虑绝对/相对及ULP。映射VW307–314、149/421/460–464；明确哪些是整数格事实、哪些是浮点显示与米制派生。先转局部坐标并验证数值结果，而非固定容差吞掉实际微洞/微重叠；不声称任意形状可表达。
- #163 GNU MPFR 项目 [4.2.0 官方手册 §4.4/§5.9](https://www.mpfr.org/mpfr-4.2.0/mpfr.html)（重点是舍入模式、异常/精度说明）：向上/向下舍入与最近偶数不同，足以设计有界、独立的区间边界参考；运算的输入精度、指数范围与最终舍入都需标注。对应VW308/309/310–314/421；优先已归档Fraction/整数精确内核，比较实际binary64/Float32/半格和大坐标，MPFR只是参考方法，不新增依赖或实时高精度负担。微小不确定边界只能UNKNOWN或走既有可信精确参考。
- #164 Anders Rundgren、B. Jordan、S. Erdtman (2020) [RFC8785 JSON Canonicalization Scheme](https://www.rfc-editor.org/rfc/rfc8785.html)，Informational：统一对象属性排序和数值序列化；数组顺序不得重排，NaN/Infinity必须拒绝，JSON表达不保留所有底层位区别（例如-0归零）。对应VW397–404/423/424/452/456/464/488/533；只为未来必要的跨语言元数据身份稳定提供参考，不修改已发布协议，不把重签后的SHA当源真值。7缓冲保留实际原字节、精度、索引；元数据及真实生成器输入另外独立绑定。

**联合合同（优先复用）**：一个墙/门框/边界夹具从合法`compile_shape`占用集合到物理边界、前端烘焙及眼睛观察，分别独立检查整数格、带单位输出、真实顶点/成员身份及原始字节；把 0.4m 格距下整数/非整数尺寸（如0.3m）、近半格、重复/缺失、负坐标、巨大有限数/计算溢出和非法NaN/Inf作为反例。源对象重签、调整字段顺序与数组索引错位分开；完整ABA必须重新消费源，不能以复用候选数据代替。仅在现有输入合同合法且真实输出一致后讨论性能，缺接口WAIT_INPUT。当前自由高度/真洞口/生产统一依旧不足；本轮没有运行新编译候选、不派重复任务，不预设产品限制以外的能力。

累计164份来源、578个登记任务，18页无新增原件，main不变，等待自然刷新。

## 2026-12-27 06:50：第八批 STREET-PROPS-1 与研究 #165–167

已返回实际候选27d4af4f75a8f4b885a1cad12570a9eed30e1476（非main）：SS01/03/04 3原件精确SHA/树，7/7原测、5/5联合、10/10城市回归，通过26组非法输入、独立A/B/A和反向应用。Node/Python `buildStreetProps(rows)` 与 `buildPropInstances(rows)`（后者限SS03全细节与重复模板）；12对象10类84唯一成员、2016顶点1008三角；LOD1008/600/408/0/1008、Three r180实际拾取和SS03实例变换对照。6同输入对象普通64944B/55.89ms，实例39888B/60.02ms（各12次交错），数组减38.6%但构建未加速。四份私有交付字节SHA上游独立核验匹配，累计patch48246B SHA194a81e558a4c9537da822cd0c736a05c1c6e36e9d5b76b9f62aba1cd21e0f50；测试为提交方执行。当前花坛顶板遮土、井盖/喷泉/井原半径参数实为方形半宽，灯仅显示锚点；采纳有限，原件单用仍有NaN/Inf及舍入后零宽问题，普通目录仅编辑结束同步调用。真实UI/浏览器/GPU/生产仍WAIT_INPUT，没有改权威或自动通行。现已完整处理该Lane4十件；不重复派发或重写。

### 三份一手参考：统一轮廓，而非为每个构件写特例

- #165 Three.js r180 [ExtrudeGeometry 源码](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/geometries/ExtrudeGeometry.js)：从共同二维轮廓、内洞、深度生成几何；可做带受限倒角的直向拉伸，路径拉伸在此实现会关闭倒角；参数对象改变不会自动改已生成几何，代码还有基于坐标尺度的近点合并，须对真实近间距验证。映射VW174/177/183–185/313/473–480及SS01真开口花坛、檐口等。只在合法现有显示接口验证；不要虚构量化编译能力或用贴图冒充洞口。
- #166 Three.js r180 [LatheGeometry 源码](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/geometries/LatheGeometry.js)（Y轴旋转）：同一半径/高度截面可以产生多种装饰性旋转网格。源代码环数、轮廓点数决定原始顶点及索引：S个周向分段、N轮廓点时生成(S+1)N顶点、2S(N−1)三角；接缝重复点、零半径处退化及端口封闭需另外核验，不能直接当作闭合实体。映射SS04圆形景观、SS01花盆、VW183/185/313/403/478/480。使用项目真实显示参数/分档，非未来通行与物理。
- #167 Godot 4.5 [CSGPolygon3D](https://docs.godotengine.org/en/4.5/classes/class_csgpolygon3d.html) 官方文档：同一个多边形输入可拉伸、围轴旋转或沿路径；非法自交轮廓不会正确生成，路径间隔/贴图单位须明确。文档提醒CSG主要用于原型，持续重建可能昂贵。对应已有174/177/183/313/460–462/473–480/504/512/170，不引入Godot依赖，不将原型当游戏实时能力。

**候选下一步**：统一轮廓表达（闭环、洞口、配材角色、真实位置与尺寸），对已有散装构件按真实API做有限消费。参考验收使用同一轮廓派生两种用途、真开口不被顶板盖住、旋转接缝/分段/退化、倒角过大和自交拒绝、跨实例身份与恢复；三角、字节、真实视觉对照分列。只有Helium必要原件或既有调用者具备真实输入时才按当前任务返工，生产精确几何尚无法表达旋转、自由形状则WAIT，不新造一套孤立工具、不生成建筑样板。累计167份来源、578个登记任务，18页无新回，5h91%周61%。

## 2026-12-27 07:20：第九批 BUILDING-DETAILS-1，材质接缝研究 #168–170

实际返回第九批候选3ac6494bfa33f544936fc508b9e53e19b6e7e3c2，六原件SHA/树皆匹配。原12/12、联合4/4、城市10/10、33组非法拒绝，独立ABA与反向恢复。buildDetails(rows,seed)：真nw_01/nw_03 588原成员+22装饰箱体真实合批7320三角；箱体LOD264/168/96/0/264及射线，山墙/檐口/脊饰另外2/16/6开放三角无城市LOD拾取；檐绕序显示层修、脊只严格等高、柱廊限制奇数开间与步宽；平屋面箱锚，未证斜屋面、真实入口、地形或生产。9配置60.62ms/37440B含同步Python，不声称性能加速。四件SHA上游逐字节核匹配（来源测试非二次执行），累计patch50753B SHA6f38984282aaa0c6dc0faa37686ecb4d4282bd09237e693e6944ddfa06ca72fb，未合main。Lane1至此十件全分析；其余真实待封装优先未消费的Lane5材质及现有新回执。

- #168 Lance Williams (1983), *Pyramidal Parametrics*, ACM SIGGRAPH Computer Graphics 17(3):1–11，DOI10.1145/964967.801126（会议记录10.1145/800059.801126为同文），[原论文机构存档](https://users.cs.northwestern.edu/~ago820/cs395/Papers/Williams_1983.pdf#page=1)。预滤波的分辨率层级及层间插值减少纹理缩小时的混叠；不是提高纹理分辨率就一定好看。对应VW218/219/334/335/336/432；候选需算实际层级字节、同等误差对照与预算，不能直接引用论文速度当项目成绩。
- #169 Pharr、Jakob、Humphreys，*Physically Based Rendering* 4e [§10.1 Texture Sampling and Antialiasing](https://www.pbr-book.org/4ed/Textures_and_Materials/Texture_Sampling_and_Antialiasing)。屏幕一像素对应纹理空间面积和方向随视角变化，需足迹与预滤波共同控制；斜视时只按距离取级别可能糊或闪。对应VW321/334/335/336/432/59/113。实际产品c24d267 [city/shaders.mjs](https://github.com/handlast/vector-world/blob/c24d267347167d932f0bc8b84139ff7ddfd53852/web/tw-buildings/city/shaders.mjs) blob b68317701aedfbd6e87749d090e3ba51a9d30751:338 与 [finish/shaders.mjs](https://github.com/handlast/vector-world/blob/c24d267347167d932f0bc8b84139ff7ddfd53852/web/tw-buildings/finish/shaders.mjs) blob8384e106df49d7ff317ad1e490f31db7a7aad383:347 都已用uv导数长度最大值作为标量fp；不能把已有导数方案当新发明，真GPU/图像不足仍WAIT。
- #170 Walt Disney Animation Studios Ptex官方实现 [PtexSeparableFilter.cpp](https://raw.githubusercontent.com/wdas/ptex/main/src/ptex/PtexSeparableFilter.cpp)（2014版权，main源码，作为#20原论文的实现补充而非重复论文）：跨面核按实际邻边关系旋转、分解，角点有单独路径，不跨边时采用显式边界策略。对应原332/334/335：真实面邻接、方向、分辨率、本来存在的材质语义边界必须同时成立，不能直接用简单左右边采样冒充完整跨角Ptex，不引入其代码依赖。

**未来可封装的有限假设**：只以已回的332/334/335实际原函数与真实最终建筑面记录为输入，优先可证的同材质、同平面/明确连续边（限制域须实测判断），真实墙面边界/开口不跨混，构件身份保持。独立解析斜坡/常量、非线性边、镜向/四方位、同/异分辨率、角点/无邻边/真实材质边界、预算未满足或空样本反例；正确性与字节/误差/CPU分列。如原335只能右边，其他方位/角点不足明确返工，不能标全套Ptex可用。候选可作为现有材料/眼睛的只读离线诊断入口，而非新渲染器，缺真WebGL像素则不承诺去条纹。用户强调同一模型不同材质真实缝应保留，目的只去假网格/假缝。现有任务不重复派发。

累计170份来源578个登记任务，18页无新回，产品main不变，5h82%、周59%。

## 2026-12-27 07:50：第十批 FACE-SEAM-1，材质叠层与灯光合同 #171–173

实际候选 c48615dc3b882c388c99c838a5c7a2ab6e455f06，332/334/335原件SHA/树匹配，8/8原测+7/7联合+10/10城市、独立ABA回退。真两楼1468件、8808矩形面17616tri、498对严格合法共享边、144材质断点（拒混）。prepare()真实面来源/基础层分配，sample()限真实有向边和调用者明示连续的单通道标量，原335最近行问题在适配层限域修；角点退出、单跳、不称全Ptex。基础层自适应9017856B/密度MAE32.22；统一16² 9019392B/69.11；统一8² 2254848B/33.76；原贪心CPU约4856ms，8²成本优势明显。真实几何上的合成U/V线性场每场9960次，夹紧.021422/.014472→跨边2.462e-7/3.687e-7、CPU更高。原始真实材质图、GPU、屏幕去条纹/生产WAIT。四交付根逐字节SHA匹配（运行由云提交者），累计patch56377B SHA7e27af3e5120786e9dc94e0ce142fdd0082defe16de0e901f4842eb3a49e9c21，未合main，不再优先投入贪心优化，保留限域工具。

- #171 Thomas Porter、Tom Duff (1984), *Compositing Digital Images*, ACM SIGGRAPH Computer Graphics 18(3):253–259 DOI10.1145/964965.808606，[原文院系存档](https://cseweb.ucsd.edu/~viscomp/classes/cse163/sp17/readings/p253-porter.pdf#page=1)。颜色与覆盖率分开，有序的over叠层不能随便交换；底层不透明时普通线性混合可作为有限参考。对应VW321/340–347：只对真实面角色和选中材质提供可调显示遮罩，不等同透明物理、真实几何或任意BRDF叠层。原321对roughness做线性插值属于艺术近似，不把mask覆盖当物理材质混合。
- #172 W3C [CSS Color Module Level 4, §10.2/10.3](https://www.w3.org/TR/2026/CRD-css-color-4-20261207/)（2026-12-07候选推荐草案）：sRGB的非线性编码与线性光不同，在[0,1]域分段转换，线性数据量化低精度可能产生色带。对应321/289/150/160/113，真实palette_hex→线性 aCol 只转一次，显示色调映射另外标记；用阈值附近、黑白50%混合、极端非法和重复gamma作为独立反例。
- #173 Khronos [glTF 2.0 Materials](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html#materials)：明确base color、normal/roughness/occlusion的不同语义与颜色空间；其AO只代表间接光减弱，不是直接光或发光乘暗。映射289/321/150/160/284–291。实际产品c24d267 [surface-roles.json](https://github.com/handlast/vector-world/blob/c24d267347167d932f0bc8b84139ff7ddfd53852/web/tw-buildings/surface-roles.json) blob8b3339744e5e2c40dff4d9b793b11eb03362b622，真city shader 90–119行将diff组合sun/ambient/light-field后乘s.ao，finish 107–130行亦有组合；原289只在ambient上乘AO的公式是有限目标参考，不等同当前艺术shader，不可直接替换或宣称当前行为错误。发光仍由现有末项处理，需要真实源分量/画面对照才改。

**下一阶段实际假设**：原321（line/rect/circle、允许角色、线性base/遮罩/粗糙度和仅显示relief）与原289（输入已提供的ambient/direct/spec/emis、single albedo、艺术interior=.35）能否作为同源可调用离线材料探针，明确真实aCol/角色/UV与合成光照输入区别；正常色、灰阶、遮罩顺序、0 opacity、未知角色、非有限/零厚、超范围、gamma重复、ambient/direct/emis隔离、overflow边界等独立反例。可测真实面材质身份与候选色样，不能把合成irradiance当真实灯光，也不能说原289已执行真实SH系数或GPU。在可用输入范围内实做组合即可，缺接口或已有工具等价则停止/精准返工，未验证实际艺术表现不推主线，不重复生成工具。

累计173份来源、578个登记任务，18页无新回，产品main未变，5h64%、周56%。

## 2026-12-27 08:20：十批候选共存检查准备与研究 #174–176

**实际静态发现**：根已读取交付的十个精确SHA累计patch文本，以真实diff路径作交集（未执行合并）。FREEDRAW-1 9、OCC-DAG-1 9、FURNITURE-1 25、ROOF-EDIT-1 16、FACADE-OPENINGS-1 19、TREE-EDIT-1 16、FENCE-WALL-1 8、STREET-PROPS-1 12、BUILDING-DETAILS-1 24、FACE-SEAM-1 18个变更文件。合计156次路径记录，147个唯一文件路径，仅 `docs/RESEARCH_TOOL_INDEX.md` 被十个候选共同修改。十个补丁都以该文件 blob53d28637204c316156d50a5dfdbe0ff00d84c27a 为基线；9个在同一末部hunk（原100行附近）插入各自入口，OCC在原28行附近插入，需保留10条索引而非覆盖。其余146条路径静态无交集，但仍可能出现运行依赖/同一Three状态/ID/资源冲突。尚未证明联合通过、不改main；这比继续增孤立工具更值得安排下一次聚合。第十一批321/289云任务08:10连接异常、未确认启动，优先核清入场状态后再运行。本轮没有派发新编号或重复启动。

- #174 Git 官方 [git merge-tree](https://git-scm.com/docs/git-merge-tree)（文档版本标注2.98.0，2026-12-21更新）：可用合并树模式检测真实合并冲突而不修改工作树或索引，结果与普通合并语义需配合退出状态。映射既有VW156/403/404/425/464/488/504/512及本十批候选；先在精确基线的独立工作区使用本地版本支持的方式检查，索引十条逐项保留；不得将无文本冲突等同功能兼容。
- #175 Node.js v24.22.3 [Test runner](https://nodejs.org/download/release/v24.22.3/docs/api/test.html)（Test runner execution model）：默认不同测试文件可在独立子进程执行，共享上下文运行会揭示原子测试无法暴露的共享状态；显式确认loader、执行数量/跳过、顺序及进程隔离。对应VW425/464/488/504/512/561/565/577/582；同一真实Three loader实际import多个封装入口并交错/重放，检查资源释放后另一模块仍可正常使用，不能把重复运行的城市基础测试累加为联合覆盖。测试随机顺序仅在当前Node支持并能固定seed时设；不改变生产。
- #176 Python Software Foundation [Python 3.12 unittest：Test Discovery](https://docs.python.org/3.12/library/unittest.html#test-discovery)（3.12.16文档）：发现测试通过真实模块导入，需避免导入系统目录的同名包或漏掉有效测试。对应VW403/404/425/464/488/504/512；同精确checkout的独立运行与联合导入、校验真实源路径/测试文件集合/原输出与累计数，空集合、跳过、错包、共享状态必须拒或显式报告。先复用现有测试入口，不另造测试框架。

**联合封装任务的验收建议**：把十个原候选固定在同一精确基线的临时工作区，先应用所有非共用路径、保留索引10条，真实读回全量候选树与各模块相对原patch字节；不得将150行文本无冲突当作全功能。优先真实建造/房屋编辑、家具、屋顶、装饰、树、街具的最小联合消费及各自现有入口，不强行把开放mesh/静态VEC1/材料独立工具变成同一几何权威。用同 seed/真实来源构建一次，交错编辑/创建/LOD/释放，确认唯一成员和返回值不相互污染；分别执行原有限域基线与联合A1/B/A2、正反补丁、失败归属到包。每批交共同入口/索引说明或累计独立候选，未证性能/真实UI/GPU/生产保持WAIT，用户明确批准才推主线。勿再生成独立建筑或无意义平台。后续有实际可行云额度再交Astra或在必要时请用户指定接手环境。

累计176份资料、578个登记任务。18页无新邮件，mainc24d267不变，08:10第二轮活动重置未确认；5h64%、周56%。

## 2026-12-27 08:50：联合封装的语义冲突与组合覆盖（研究 #177–179）

- #177 Yuriy Brun, Reid Holmes, Michael D. Ernst, David Notkin (2013), [Early Detection of Collaboration Conflicts and Risks](https://homes.cs.washington.edu/~mernst/pubs/vc-conflicts-tse2013-abstract.html), IEEE TSE 39(10):1358–1375, DOI [10.1109/TSE.2013.28](https://doi.org/10.1109/TSE.2013.28)。[作者全文](https://homes.cs.washington.edu/~mernst/pubs/vc-conflicts-tse2013.pdf)；2011 Crystal会议版为同一研究脉络，不重复计数。九个开源系统（总计约340万行），区分文本、构建与行为冲突，提前在候选树上试合并并执行真实构建/测试。对我们的十批候选而言，146条不重合路径也不能排除共享宿主/材质、LOD、拾取、生命周期冲突。对应VW156/403/404/425/464/488；按现有工具，不引入Crystal或新服务。
- #178 Léuson Da Silva 等 (2024), [Detecting semantic conflicts with unit tests](https://doi.org/10.1016/j.jss.2024.112070), Journal of Systems and Software 214:112070，出版全文已核；85对改动、51个Java合并场景，最佳配置仅检出29个已知冲突中的9个（早期预印本分母不同，以正式版为准）。借鉴 Base/Left/Right/Merge 四版本实际对照：同一已有不变量在基线和两独立候选都满足而联合失败，构成明确返工线索；新增行为用各自公开合同，不把原本不存在的API在基线报错算作冲突。真实调用、独立真值及负例不可被自动生成的单测替代，不移植Java工具。
- #179 Richard Kuhn, Raghu Kacker, Yu Lei (2010), [Practical Combinatorial Testing](https://csrc.nist.gov/pubs/sp/800/142/final), NIST SP 800-142, DOI [10.6028/NIST.SP.800-142](https://doi.org/10.6028/NIST.SP.800-142)。t-way覆盖在组合众多时能降低测试量，但不能保证高阶故障全检出，仍需要实际输出预期和合法的参数组合。对应VW403/404/425/464/488/504/512/561/565/577/582，优先实际同进程执行，而不是形式上“开启”插件。

**可直接复用的测试计划（未执行产品测试）**。前十批安装在同一联合候选中的调用开关顺序为：FREEDRAW、OCC-DAG、FURNITURE、ROOF-EDIT、FACADE-OPENINGS、TREE-EDIT、FENCE-WALL、STREET-PROPS、BUILDING-DETAILS、FACE-SEAM。01开关表示本轮是否实际调用这个已安装入口，而不是有/无源文件的不同二进制；每列必须有真实调用记录，非法组合或缺输入另标WAIT_INPUT，不能用空调用凑覆盖。根用4位自变量的非零线性列构造16行二值组，再增全开启行；枚举核得45对列×4种值 = 180/180覆盖配置，理论全枚举1024种组合：

```text
0000000000
1010101010
0110011001
1100110011
0001111000
1011010010
0111100001
1101001011
0000000111
1010101101
0110011110
1100110100
0001111111
1011010101
0111100110
1101001100
1111111111
```

这是调用计划的二阶覆盖，不是17个已经通过的测试，也不覆盖调用顺序、几何近退化、多状态或生产行为。联合候选还必须：①原10份单包合同逐项复跑（不可省，初始baseline也核）；②挑真实共享宿主的 FREEDRAW→FACADE/FURNITURE/BUILDING-DETAILS、编辑→烘焙→拾取/LOD、树/街具共享材质→释放→另一模块再次拾取等带状态和正反例的交错序列；③仅有实际兼容接口才串数据，例如开放屋顶网/静态VEC1不假称可被城市棱柱或生产消费；④按共同原始不变量及各模块限定合同判定，真实模块输出与基线/独立版本比对，单包通过+联合失败时提升既有P0/P1验收合同，保留最小复现、确切包和原因，不默认全部返工。组合方案包含全调用以及无调用对照，不额外制造测试框架、不生成样板，尚待真正执行。

08:40查证云线程未恢复，实际5h64%周56%，未启动第十一批，原准备材料已保存。产品main仍c24d267、优先级/578任务不变。本轮累计179份来源，不重复派任务。

## 2026-12-27 09:20：自由高度、可控选区与通用构件控制（研究 #180–182）

- #180 Trimble SketchUp, [Pushing and Pulling Shapes into 3D](https://help.sketchup.com/en/sketchup/pushing-and-pulling-shapes-3d)，2026-09-29更新。真实建模交互把命中的面、拖动距离、预览、数字精确输入和确认/取消分开，允许靠合法几何进行体积增减。映射VW174/177/180–182/460–462/576–577。借鉴交互，不复制产品实现；我们的虚构建造引擎只能对真实可表达的语义构件操作，不以整体缩放/显示假洞替代真更改。
- #181 Lars Krecklau, Leif Kobbelt (2012), [Interactive modeling by procedural high-level primitives](https://doi.org/10.1016/j.cag.2012.03.028), Computers & Graphics 36(5):376–386，[RWTH作者全文](https://www.graphics.rwth-aachen.de/media/papers/krecklau_2012_smi_011.pdf#page=1)。以参数化模块、少数几何控制柄、上下文相机和组合模块，让非专业用户可编辑复杂规则；明确易用模式只能修改暴露的参数。映射174/181/459/473–480/538/576–577；现有屋顶、家具、围栏、门窗和墙体各暴露实际合法参数，不要为每一种房子写一个特殊操作，也不用另造一套脚本语言。论文大规模实时限制不等于我们的测量。
- #182 Diego Jesus, Gustavo Patow, António Coelho, António Augusto Sousa (2018), [Generalized selections for direct control in procedural buildings](https://doi.org/10.1016/j.cag.2018.02.003), Computers & Graphics 72:106–121；[出版摘要](https://www.sciencedirect.com/science/article/abs/pii/S0097849318300232)，全文本轮未独立取得。提供由若干点选推断同语义/层级/几何候选集的思路，保留“选区+操作”以继续编辑；推断有歧义。本项目先用可验证、可预览的显式role/material/LOD过滤，不引入遗传算法，不因相似颜色自动选中其他楼层或宿主。对应459/460/462/538/561/577及108/155真来源合同。

**真实源码增量发现（静态）**：精确基线 [grammar.mjs](https://github.com/handlast/vector-world/blob/c24d267347167d932f0bc8b84139ff7ddfd53852/web/tw-buildings/city/grammar.mjs) blob a8f231227b1c4b67efc72ab22436382ed85f3807：65–70行读取真实地块宽深，77–177层数、首层高、标准层高按类型/种子派生；180行体量高 `groundH + (floors - 1) * floorH`，不含女儿墙、屋顶设备等顶部附加构件；225–247行重新推导spec、以floorY0确定主顶/屋顶。249–259实心内核依赖主顶，不能据窗格外观宣称真实通行。更重要的是297–300行按floors循环消费同一个生成器随机流，层数改变可能连带后续装饰变化，须用真实源输出验证是否影响未选构件，不能凭同seed宣称局部编辑稳定。候选FREEDRAW-1的`editor.mjs` stage只接收frontageW/lotDepth/finish；现成`drag.test.mjs`明确拒height/floors/lock并测试给原lot额外height/floors仍同源输出；VW459 selector仅role/material/LOD，floor/facade没有可靠原标签，不准由ID字符串猜。此前已有限采用，不等于高度编辑完成。

**下一轮精准验收**：①先在合法生成器预览端真实开放高度或层数的规范输入，分清固定楼层数调整层高与改变整数层数两种操作；明确输入冲突/不合法时拒绝，保留原spec权威，未开放则WAIT_INPUT。②同一seed、宿主、材质，用真实楼体基座、层高/总高、屋面、门窗锚点与未选构件源身份检验，建筑增删层时明确哪些构件消失/新增，并核随机流造成的非预期变化；不以缩放整个网格或更换seed冒充自由高度。③若层/立面来源还不存在，保持459拒绝，不虚构标签；新增真实标签后方可提供单件/同类/同宿主选择。④用现有181阶段/撤销、459选择、屋顶/门窗/其他候选实际接口，分别测试单工具和合法联合；不承诺真实洞口/碰撞/GPU/游戏UI直到执行独立验证。

这些反馈已映射现有返工编号，不重复派发，不新增样板。09:10已查18页无新回，云连接尚未恢复，5h64%周56%，产品main/578登记任务不变；累计182份来源。

## 2026-12-27 09:50：编辑时随机变化隔离（研究 #183–185）

- #183 John K. Salmon, Mark A. Moraes, Ron O. Dror, David E. Shaw (2011), [Parallel Random Numbers: As Easy as 1, 2, 3](https://doi.org/10.1145/2063384.2063405), SC'11，[作者全文](https://thesalmons.org/john/random123/papers/random123sc11.pdf#page=1)。通过key/counter可按对象稳定身份与局部索引取值，不需要先生成之前所有值；执行顺序不改变相同key/counter的输出。对应174/181/459/460–462/504/512/561/577及树木、街具、屋顶局部编辑；借鉴隔离思想，不引入Random123或声称我们的hash通过统计测试/加速。
- #184 Guy L. Steele Jr., Doug Lea, Christine H. Flood (2014), [Fast Splittable Pseudorandom Number Generators](https://doi.org/10.1145/2660193.2660195), OOPSLA 2014:453–472（期刊版DOI10.1145/2714064.2660195同研究），[作者全文](https://gee.cs.oswego.edu/dl/papers/oopsla14.pdf#page=1)。将随机流拆分到局部任务，避免共用整个顺序状态；此法按实际拆分拓扑生成，若遍历/拆分顺序改变仍须专门保证稳定位置身份。适用于构件之间隔离、异步生成或撤销，不照搬Java实现。
- #185 NumPy 2.0, [Parallel random number generation](https://numpy.org/doc/2.0/reference/random/parallel.html)，Sequence of integer seeds：使用结构化根seed与唯一且确定的子任务ID，避免简单加法导致不同运行子流重叠；随机值碰撞与对象身份必须区分。对应108/155/424/464/488/533/561/577，借鉴明确分域、无歧义编码、不能用32位随机值当权威ID；不引入新依赖。

**真实源与小探针**：精确main c24d267 的 [rng.mjs](https://github.com/handlast/vector-world/blob/c24d267347167d932f0bc8b84139ff7ddfd53852/web/tw-buildings/finish/rng.mjs) blob 77ffef2c75f202b3064db7d530de55dc28292cd2。该文件既有顺序 mulberry32，也有 `unit(...k) = hash32(k.join('|')) / 4294967296`。根实际读取并在独立JS上下文执行此文件原始hash32、unit、mulberry32函数（仅去掉export声明，不改函数体），得到：

- `unit('a|b','c') === unit('a','b|c')`，都是 0.15000715386122465；`unit(1,'z') === unit('1','z')`，都是 0.35013178922235966。这是输入编码本身有歧义；尚未证实当前固定城市ID实际包含这些冲突输入，因此当前真实用户影响仍待验证，通用任意标签入口不得直接复用为身份键。
- 用明确的合成key `bld:11:probe-lot:office`（hash32=3623833429，非真实lot），仿照每层两次随机抽取：8层后下一值 0.02880098600871861，9层后下一值 0.08379784901626408；同输入独立复跑相等。确证顺序流增加抽取会改变后续值，但这不是实际建筑外观的比较。
- 真 [grammar.mjs](https://github.com/handlast/vector-world/blob/c24d267347167d932f0bc8b84139ff7ddfd53852/web/tw-buildings/city/grammar.mjs) 227创建建筑级顺序流，297–300每层抽两次，323空调seed、391首层litVal、598突出、687–691屋面附属尺寸、746–764设备等随后共享该流；523/524与580则已有按seed/lot/face/f/b取hash的局部方式。由此可以先复用现有局部确定性思想而非替换整个PRNG。对增加楼层/删除构件/异步重排引起的未选构件变化尚待实楼验证。

**下一联合验收**：首先核真生成器的两栋实际host一组固定seed/A1→编辑B→撤销A2，对成员身份按权威来源关联，不用标签字符串猜父子或以32位随机值相等证明同一构件。对纯局部装饰参数隔离与真实尺寸必须改变的几何分开量度；用真实稳定ID与独立用途键（材质、占用亮度、屋顶装饰等）明确类型域，不让拼接分隔符混淆。遍历变序、增层顺序、取消编辑、并发完成顺序、重复合法键/非法键、旧版本保持输出等均有明确反例；旧存档/旧seed行为若要变更需版本化、可回退，不做无证据的全城重新随机。无真实自由高度端口时仍WAIT_INPUT，不制造新工具或样板。

累计185份来源、578登记任务。09:40实际5h和周均重置100%，材料321/289第十一批新云Astra High Standard已启动；09:50实查仍运行，未把启动当完成。09:40邮件18页无新回，产品main不变。本轮不新增任务。


## 2026-12-27 10:24：真实编辑器输入通道与新任务 #186–188
- #186 [Three.js r180 Raycaster源码](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/core/Raycaster.js)：透视/正交相机射线、layers、结果顺序与真实交点；实际city/app.mjs 239–243仅dblclick计算NDC、render.mjs 296–303的pickMember过滤可见mesh并只返回ID。屏幕坐标、真实LOD拾取、相机投影候选需要不同事实/验证，不能把交点冒充实际像素。本轮实际新593/594/600/601/603/604及458/459/538/563。
- #187 [Three.js r180 TransformControls源码](https://raw.githubusercontent.com/mrdoob/three.js/r180/examples/jsm/controls/TransformControls.js)：控制器区分对象和相机，使用局部/世界轴与控制平面、激活/终止事件。实际仓当前仅有OrbitControls（city/app.mjs 75）；不能直接假定TransformControls已vendor。借鉴控制参数而非直接缩放整栋几何，不移植新库。对应595/596/598/601/602。
- #188 [W3C Pointer Events Level 3](https://www.w3.org/TR/2026/REC-pointerevents3-20260630/)（2026-06-30推荐版，Patrick H. Lauke/Robert Flack编辑）：指针捕获、取消、lostpointercapture、coalesced真实样本与predicted区分；实际city/app.mjs 212既有dirty rAF循环，可在真实输入上限次调用而非重复计算。对应597/598/599；无真实浏览器环境如实WAIT，不把合成序列称UI实拍。

已实际发布 [VW593–604十二项独立P1/P2](preview-edit-input-20261227-1024.md)，其中593–599七P1、600–604五P2。总597项16/78/282/221。旧任务失败按 [精准返工](helium-rework-20261227-1024.md) 单列；不为新编号丢弃可信内核。处理两波10份实际回执：12/12附件、独立10树及正反应用匹配、联合tree526314085fc1c25d2f03ae2a75bb1fc1bf769b72、10组原测过；新增反例及原编号结论见README。合格原件进入私有封装池，不向用户逐批发送，不公开附件。第十一批材料工具之前发现真实颜色域差异，本轮591未传metal色槽，1451/1468与真实aCol差>1e-6，最大0.0009799216；基线实四槽复算max2.15e-8。588高度候选首层/occluder/instanced props不随改高、590标签仍由字符串猜测、460实际候选硬编、462自报宿主、569负旧revision；按原编号回修。

VW586 TOOLCHAIN-JOINT-1已实做十一批候选joint tree d5fdbc1880f872af3ae1a4c2f68cf9896b3a0fc4；157原路径字节一致、11索引、178测（88Py+90Node）及11列二阶组合实跑，根四实际Library摘要吻合、未独立执行。提交方观察到台座原尺寸失配、立面host缺变更版本、实例批重复释放事件三个现实缺口，需要587独立判断影响及是否值得局部优化；未证实生产、GPU、UI。用户10:25明确不再逐批发补丁给他，内部保存再封装，未合格旧号打回；仅有真实必要性才优化。累计188份研究，主线未改。

## 2026-12-27 10:50 新增实际编辑状态/显示稳定性与保存
[605–614批次](batches/editor-lifecycle-source-20261227-1050.md)，10个新增：P0 605待真实两修订，P1 606–612七项READY、613待联合输入，P2 614人工指派，总607（17/86/283/221）；原9项R2独立复验4 REVISE、5 PARTIAL，实际588/590冲突同一grammar端口，按[精准返工](batches/helium-rework-r2-20261227-1050.md)复用原号。真实city createCity试验：setFlags({geo:true})使uFa全非有限；double dispose产生2事件、释放后setFlags仍接受。不重复造旧工具。先实际显示配置/生命周期及建造配方，后完整交互；不自动领待依赖项。
本轮来源#189 [SCXML 1.0](https://www.w3.org/TR/2015/REC-scxml-20150901/)；#190 [RFC6902](https://www.rfc-editor.org/rfc/rfc6902)；#191 [r180 WebGLGeometries](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/renderers/webgl/WebGLGeometries.js)，完整事件/前置匹配与释放边界，非新增性能优化平台。

## 2026-12-27 11:20 新增真实轮廓与墙体开口九项
[615–623真实任务](batches/city-wall-profile-opening-20261227-1120.md)，P1 615/616/617/619/620/621六个READY、618 WAIT；P2 622/623均待真实候选、人工。共616个编号（17/93/285/221）；没有新增P3。根实测当前扇形bake人工U形解析面积10而前盖19、空隙射线误中2次；实际仓内ShapeUtils面积10。真实城市core仍填室内；新任务限真实可调用显示墙片及宿主，不做建筑样板或通行/生产。EDIT-INPUT-1已交有限宽深消费：候选tree 400ad98081aafa410427925793c37716356cdade；四私有文件字节SHA经根实物一致，根完整干净C24d267应用及逆向恢复、实际Node24/Three r180 30/30，真实seed11 nw_01宽16.125m与seed17 ne_01深14.5m屏幕/数字结果分别393/923构件、4716/11076三角一致。提交方另测无头Chromium真实canvas程序投影坐标，不等于原生鼠标、触屏或GPU。用户已知；原件私有保存，非main。613仍WAIT。

#192 Susan Hert，[CGAL 6.2.1 2D Polygon Partitioning](https://doc.cgal.org/latest/Partition_2/index.html)，简单CCW多边形的内部不交、并集等于原域，凸分片；有洞须另外处理，非新依赖。#193 Three r180 [ShapeUtils.js](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/extras/ShapeUtils.js)，实际Earcut索引与孔序列、闭环去重复点会原地修改输入；只在真实仓库已有接口限定使用，三角化不自动保证源/合法性。#194 Angus Johnson [Clipper2 2.0.0 Overview](https://angusj.com/clipper2/Docs/Overview.htm)，2025-12-17，真实集合并/差、孔和外轮廓方向、整数范围与接触边界歧义，区别#153偏移文档；Vatti 1992 DOI10.1145/129902.129906为作者所引，原论文出版页未取得全文，不视为第4个研究。
实际产品main c24d267347167d932f0bc8b84139ff7ddfd53852 / tree031f1e56c44b5c59385326641c1f3e8a7841e388。根真实Node24/Three r180运行当前bakeSector（bake.mjs:face内从首顶点扇形）：人工受控U形poly面积10，stock单盖三角面积19，穿空处射线2命中；仓内ShapeUtils同控制面积10、6三角。该U是控制夹具，不伪称城市现有实际凹形。真实seed11/17 nw_01部门楼387/578构件，core/main局部宽13.8296/14.4392m、深15.2888/15.2366m、顶标高20.3817/29.1434m，门框/横档及plinth/lintel是独立真实几何且位置不同。现存core故意填满室内，单独删除玻璃/修改框不等于真实开口。

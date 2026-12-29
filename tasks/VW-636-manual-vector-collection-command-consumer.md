# VW-636｜空白画布放置、编辑、删除的真实向量集合

状态：PARTIAL，P1；21:40 静态共享事务联合独验通过，已归档，UI/生产仍待，勿重复领取。

等633/634/635实际可用。在独立可调用向量集合上支持add/move/resize/remove原子提交、预览与撤销，以实际源成员及版本为真值、逐件调用现有bakeSector；重复ID/非法厚度/未知LOD/seedVal NaN及跨宿主命令拒绝。空集合为空合法状态，不生成整栋样板，错误不污染历史。复用561/562历史合同和597/599已有输入，不重写事务框架；实际真实两模板形成微小可验证组合，独立前后7缓冲及全部三角归属，旧入口不变。

## 真实基线
根实测产品 c24d267347167d932f0bc8b84139ff7ddfd53852/tree 031f1e56c44b5c59385326641c1f3e8a7841e388、Node24、Three r180真实城市generateBuilding(planDistrict(11,2).lots[0],11)的nw_01/gf/front/lintel（真实12三角、position/normal/aCol/aUv/aSem有限）。将该真实构件平移5m并重复相同ID，stock bakeSector输出24三角，两个面段memberAt都指向同一ID；改为独立ID后24三角两段各返回对应ID。非法lod=nonsense被默认为macro仍12三角；z前后相同仍返回4三角；seedVal=NaN产生非有限aSem，未拒。grammar.mjs的makeLocalBox是私有且以origin二维、yaw、poly局部XY/z深度表达真实棱柱；bakeSector并不等于通用玩家放置入口。615/616/617/621已有有限工具，优先消费，不另造宽泛验证器；580/581等原缺口仍原号。

## 研究来源
#201 Ilke Demir, Daniel G. Aliaga, Bedrich Benes (2016), *Proceduralization for Editing 3D Architectural Models*, 3DV 194–202, DOI [10.1109/3DV.2016.28](https://doi.org/10.1109/3DV.2016.28)，[作者全文](https://www.cs.purdue.edu/cgvlab/www/resources/papers/Demir-2016-Proceduralization_for_editing_3d_architectural_models.pdf)。层级规则、局部与整体改形、部件替换和相邻关系；本项目已有向量构件身份，不再反向推断网格语法，不把论文性能外推。
#202 Martin Bokeloh, Michael Wand, Hans-Peter Seidel, Vladlen Koltun (2012), *An Algebraic Model for Parameterized Shape Editing*, ACM TOG31(4), DOI [10.1145/2185520.2185574](https://doi.org/10.1145/2185520.2185574)，[作者全文](https://www.staff.uni-mainz.de/wandm/papers/algebraic-model-siggraph2012.pdf)。参数化重复平移和相邻约束的线性域与有界编辑；只借局部可调自由度和关系式，不宣称任意曲面或物理可用。
#203 Michael Gleicher (1992), *Integrating Constraints and Direct Manipulation*, Symposium on Interactive 3D Graphics 171–174，DOI [10.1145/147156.147194](https://doi.org/10.1145/147156.147194)，[作者机构全文](https://graphics.cs.wisc.edu/Papers/1992/Gle92/integrat.pdf)。先直接操作/吸附形成几何关系，玩家可选择将其持久化，其后维持关系；原研究为绘图编辑，不自动推出现有3D建造实现。

## 共同约束与交付
固定产品main `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`。仅虚构游戏的独立建造/显示工具；复用现有真实Three r180、city/bake.mjs、R3/VW425及已证原件。不可修改生产入口、实战/权威物理、真实世界工程或武器；不推产品main、不建远端分支/PR、不自派代理、不外联。至少真实正例、3个独立适用反例、历史负例复跑、尽可能实际联合；[自测合同](../HELIUM-SELF-CHECK.md)。可逆独立patch、精确tree/SHA/bytes，实际输入输出/命令；原生GPU/UI/实战缺证据标WAIT。不要造新样板或验证平台。P1仅已授权执行者无重复领取；P2人工，缺原件/依赖仍WAIT。


## 2026-12-27 18:50 研究与实际取证补充
MANUAL-PART-1已独立验收私有候选，空集合0tri/0verts、双件24tri、源/代际/取消真实，未提供同ID move。待用户授权私有原件再完成已有编号的move与真实联合，不要重复创建/复制/拉伸/撤销。 [三源实证](../batches/research-20261227-1850-snap-dragging-real-consumer.md)。原P级/状态不变。


## 2026-12-27 19:20 真联合取证
MANUAL-PART-1候选仍私有，真实创建/取消/撤销已有；657墙生成作为后续应用，不重造集合，仍等待有权依赖。 [详细报告](../batches/research-20261227-1920-tiny-glade-building-chemistry.md)。原状态不变。


## 2026-12-27 19:32 主人明确材质与厚度分离
自由选材与厚度分别作为同一实例参数；659补独立材质替换消费者，不重造集合。 [用户要求与4组真实复验](../batches/user-thickness-independent-material-20261227-1932.md)。原状态不变。


## 2026-12-27 19:51 明确两种建造模式
自动种子模式执行审美语法；玩家模式允许任意合法材质/厚度/位置和不规则混搭，审美约束只是可见建议或玩家明确选择，禁止静默修正。只对真实几何/身份/有限值/资源预算作硬门禁。参考[三个真实构件及三源复验](../batches/research-20261227-1950-material-layers-identity-and-mode-policy.md)；原状态和范围不变。

## 20:42 可执行（复用，不重造）
MANUAL-PART-1现已公开归档；原create/copy/resize/remove/undo不改，新增同ID move及受控共享原子事务端口实现。对659明确可消费的事务签名；本项不做材质或墙洞，避免与657重叠。真正浏览器/权威接入仍WAIT。执行范围、精确补丁、验收见[分工](../batches/free-build-closure-dispatch-20261227-2042.md)。

## 21:26 已收原件、真实返工
独立正反tree与联合18/18均通过。受控回调内嵌写后因错误ID拒绝，实际未选件移动、rev2→3；撤销恢复旧version=1，旧expectedVersion仍可启动新操作，必须以当期revision/令牌区别。统一受控事务与657交错撤销，失败不污染状态、历史；拟单一Astra集中，不另领初版。 [独验](../batches/research-20261227-2120-edit-transaction-undo.md).


## 21:40 联合封装通过
FREE-BUILD-CLOSURE-1已验28/28原/新增与6/6独立交错；实际重入拒绝、旧版本保护和撤销归属通过。共享事务供659真实消费，不重复领。 [归档](https://github.com/handlast/vector-world/tree/660be414e52e067118c1e5d4a2a4b236d60b7ce1/archives/verified-tools/FREE-BUILD-CLOSURE-1)。


## 18:10｜所有者定向发布第一人称可玩建造Demo
按[六包具体分工](../batches/helium-first-person-creative-demo-20261228-1810.md)复用原有接口，严格真实消费/8正12反及联合6正8反；原状态、已验范围及认领不变，缺依赖或实际浏览器标WAIT，不重复领，不改main。


## 18:35｜根与原生Sol首次真实Demo复核
[具体反例和正常浏览器阻塞](../batches/helium-fp-demo-independent-sol-review-20261228-1835.md)。新回件7份145/145通过但整体REVISE，已有真实有限函数/原验收范围及原依赖保持，不将临时诊断冒充正式可玩。按本编号相关缺口最小返工；Astra联合入口在途、不重做同路径，不推main。


## 18:40｜第一版真实试玩及用户反馈
[街角工坊真入口和用户反馈](../batches/creative-browser-1-real-playable-20261228-1839.md)。已通过的有限展示/编辑链保留，用户明确要求 Tiny Glade 式直接操作而非工程数字表单，原生Sol独立UI增量在途。原编号未完范围仍REVISE/WAIT；第一人称、花枝鼠与存档待独立合格修订。不重复领取及改产品main。


## 18:48｜第二版实际用户反馈改动
[CREATIVE-DIRECT-1真实入口](../batches/creative-direct-1-ui-feedback-20261228-1848.md)。仅已实际支持的场景拖拽、选中、颜色/三轴尺寸与撤销有效；未完范围仍REVISE/WAIT，保原有验收/优先级、不重领及改main。


## 19:00｜用户试玩实际反馈任务
[Helium 无网格与真实材质七包](../batches/helium-gridless-and-material-quality-20261228-1900.md)。按本编号对应原范围，真实消费者、8正12反/联合6正8反；原优先级、已验范围、依赖保留，重复已领跳过。Sol当前虚影/无网格与另一显示绑定在途，不写现有品级app，不推main。


## 19:04｜虚影与真实渲染消费，继续玩家反馈
[精确联合与反例](../batches/creative-ghost-material-1-actual-review-20261228-1904.md)，限定真实材质/虚影试跑范围；用户需要更醒目、触屏、放置反馈。原已过范围及WAIT保留，Sol UI在途不重复，按19:00自身原号独立修质感，不推main。


## 19:08｜三源：预览反馈、实际声音和真操作
[开发者一手源码及开发日志](../batches/research-20261228-1908-creative-preview-feedback.md)。沿本编号和19:00方案，真实提交、可见预览、动画及声音验证区分；Sol在途不重复，保持原状态/范围，不改main。


## 19:13｜第四版真操作验收和本轮玩家反馈
[反馈候选及下一步](../batches/creative-feedback-1-real-touch-animation-audio-20261228-1913.md)。原有精确有限范围保留；用户要求自由旋转/可浏览的构件类型，现有独立原事务与工具接入，两个增量在途不重领，未完仍WAIT。产品main不动。


## 19:27｜五类可读构件与自由旋转真实合装
[真实结果和三源补证](../batches/research-20261228-1920-readable-building-tool-feedback.md)。已实现有限矩形地面放置、连续整数角度真实几何、独立转视角和五工具目录；软件浏览器合装20+10已过。真人理解、原生设备、组选择、高处连接与门窗等原缺口保留 WAIT/REVISE；只补对应未完边界，不领已交范围，不推产品 main。


## 2026-12-28 19:37｜新回执独验及精准调度
**最新增量 REVISE**：有限数输入rayOrigin.y=1e308/host.y=-1e308产生hit:true及NaN横纵坐标/Infinity距离；实际水平面适配只接外传AABB常量，没有真宿主身份/版本/旋转后有限边界验证。Sol正在基于真实可玩入口修地板顶面，Helium仅修独立通用适配边界并等待合装，不碰app。 [验收记录](../batches/helium-gridless-material-independent-review-20261228-1937.md)。 [19:37 定向工作包](../batches/helium-player-building-priority-20261228-1937.md)。不改变旧有限验收范围和产品main，不修改现有UI，与Sol地板修复不重复。

## 2026-12-28 20:35｜Sol 独验返修调度
**最新增量 REVISE**：E：极端有限溢出拒绝修复保留；真实45°板4×2的AABB空角(2,2)误hit=true、Three Raycaster实际0；不存在hostId/version亦误接受，必须从真实board验证源身份/版本/代际与真实多边形. [复验与返工合同](../batches/helium-material-gridless-rev3-real-consumer-20261228-2035.md)。原有限可用范围保留，不推main；未真消费的范围仍WAIT。

## 2026-12-29 08:20｜最新移动有限通过与单件移除的实际观察
[单件水平移动独验](../batches/creative-selected-move-1-independent-20261229-0820.md)已在真实创作UI消费，限定离线；不重做。 [单件移除真实入口与6条验收](../batches/research-20261229-0820-creative-remove-access.md)：4个实际软件WebGL2页面没有道具移除控件，Delete/Backspace不写，撤销仅恢复上一步材质；独立真实636.remove/undo与真实6缓冲4/4一致、8次过期版本拒，已有核心可复用。Helium若未领本未完子域，优先做手建单件可撤销移除的有限真实界面/门禁前置，保移动版和旧记录；已领者只追加验收，不重复。原状态PARTIAL/P1、其他依赖及产品main不变。


## 2026-12-29 10:05｜所有者纠正实时建造语义
[真实轨迹驱动建造、不同构法与动态墙路关系](../batches/creative-gesture-grammar-20261229-1005.md)。普通单件虚影不满足此需求，确认起点后根据玩家连续输入及真实交互关系生成实际候选，确认后一次事务；取消不写。按本编号边界补验收，保留旧已验、原P级/状态与认领，未满足依赖仍WAIT；材质专项优先且不重复联合。


## 2026-12-29 11:07｜玩家反馈必须过关
[两项真实复现和优先工作包](../batches/creative-player-feedback-20261229-1107-grain-and-draw.md)。实际8m墙拖绘虚影消失/0写；真实轨迹→候选几何、真实墙路联动、一次确认和撤销。沿本号边界补正反例，原认领/状态保留，不新造工具、不推main。


## 2026-12-29 11:20｜回执真实消费返工与材料采样实证
[两批真实复验](../batches/helium-material-craft-opening-independent-20261229-1120.md)：真实board仍rev1但独立store rev2，undo复用rev2；绑定实际材质源、修订和加工锚，真实过滤实际缩放后的坐标。沿原号现有负责范围及依赖，保持旧优先级/状态/认领；无重复领取，不把原型当已接入，不推产品main。

## 2026-12-29 12:20｜G包真实多段预算
[真实端口矩阵与联合反例](../batches/research-20261229-1220-gesture-budget-real.md)。实际单段合法而六段8m砖1050子、五段1225子、已有90加980均超1024；须整组真实预算、单次原子确认/撤销，不能部分提交、删真件或放宽限额。沿原编号边界与已领G包，保留旧P级、状态和认领，不新增工具，不推产品main。

## 2026-12-29 14:50｜10:05 G前置真实独验 REVISE
[新回件独验及三个一手研究补充](../batches/helium-gesture-prerequisite-independent-20261229-1450.md)：同8m直线取样造成175/240/800真实子件、161点拒；真35合法构法仅3被支持且草稿不是真源；两旋转墙洞失败、错层地面路径误挖；原gate仍valid。沿本号原范围修R1–R4，不新编号/新工具、不重领或更改状态优先级，不推产品main。


## 2026-12-29 15:55｜构件联动与天然材质专项
按[用户方向、12项切片及真实补丁筛选](../batches/helium-contextual-composition-natural-material-20261229-1555.md)在本原号对应范围推进；[长期待办](../TODO.md)持续追踪。既有M/G/ABC/F负责人继续，不重复领取；已有有限验收保留、失败精准返工、优先级不变。不改产品main。

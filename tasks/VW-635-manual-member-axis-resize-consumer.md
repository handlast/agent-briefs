# VW-635｜玩家按指定局部轴拉伸真实单件的尺寸端口

状态：REVISE（17:50）

595是米制拖动增量、FREEDRAW是整楼宽深，此项直接消费实际选定棱柱，以固定端/中心为可选锚点，真实修改poly的局部宽/高或z厚度；不把换种子/缩放已烘染网格当编辑。先限定矩形/合法yaw，真实两个材质角色构件A/B/A，世界锚点保持、来源/ID/有限缓冲、正负拉伸/极小、零深、NaN拒、反向操作恢复；不能任意倾斜或伪造复杂门洞，既有617真正洞口另用。

## 真实基线
根实测产品 c24d267347167d932f0bc8b84139ff7ddfd53852/tree 031f1e56c44b5c59385326641c1f3e8a7841e388、Node24、Three r180真实城市generateBuilding(planDistrict(11,2).lots[0],11)的nw_01/gf/front/lintel（真实12三角、position/normal/aCol/aUv/aSem有限）。将该真实构件平移5m并重复相同ID，stock bakeSector输出24三角，两个面段memberAt都指向同一ID；改为独立ID后24三角两段各返回对应ID。非法lod=nonsense被默认为macro仍12三角；z前后相同仍返回4三角；seedVal=NaN产生非有限aSem，未拒。grammar.mjs的makeLocalBox是私有且以origin二维、yaw、poly局部XY/z深度表达真实棱柱；bakeSector并不等于通用玩家放置入口。615/616/617/621已有有限工具，优先消费，不另造宽泛验证器；580/581等原缺口仍原号。

## 研究来源
#201 Ilke Demir, Daniel G. Aliaga, Bedrich Benes (2016), *Proceduralization for Editing 3D Architectural Models*, 3DV 194–202, DOI [10.1109/3DV.2016.28](https://doi.org/10.1109/3DV.2016.28)，[作者全文](https://www.cs.purdue.edu/cgvlab/www/resources/papers/Demir-2016-Proceduralization_for_editing_3d_architectural_models.pdf)。层级规则、局部与整体改形、部件替换和相邻关系；本项目已有向量构件身份，不再反向推断网格语法，不把论文性能外推。
#202 Martin Bokeloh, Michael Wand, Hans-Peter Seidel, Vladlen Koltun (2012), *An Algebraic Model for Parameterized Shape Editing*, ACM TOG31(4), DOI [10.1145/2185520.2185574](https://doi.org/10.1145/2185520.2185574)，[作者全文](https://www.staff.uni-mainz.de/wandm/papers/algebraic-model-siggraph2012.pdf)。参数化重复平移和相邻约束的线性域与有界编辑；只借局部可调自由度和关系式，不宣称任意曲面或物理可用。
#203 Michael Gleicher (1992), *Integrating Constraints and Direct Manipulation*, Symposium on Interactive 3D Graphics 171–174，DOI [10.1145/147156.147194](https://doi.org/10.1145/147156.147194)，[作者机构全文](https://graphics.cs.wisc.edu/Papers/1992/Gle92/integrat.pdf)。先直接操作/吸附形成几何关系，玩家可选择将其持久化，其后维持关系；原研究为绘图编辑，不自动推出现有3D建造实现。

## 共同约束与交付
固定产品main `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`。仅虚构游戏的独立建造/显示工具；复用现有真实Three r180、city/bake.mjs、R3/VW425及已证原件。不可修改生产入口、实战/权威物理、真实世界工程或武器；不推产品main、不建远端分支/PR、不自派代理、不外联。至少真实正例、3个独立适用反例、历史负例复跑、尽可能实际联合；[自测合同](../HELIUM-SELF-CHECK.md)。可逆独立patch、精确tree/SHA/bytes，实际输入输出/命令；原生GPU/UI/实战缺证据标WAIT。不要造新样板或验证平台。P1仅已授权执行者无重复领取；P2人工，缺原件/依赖仍WAIT。


## 2026-12-27 13:50 根独验
VW-635 REVISE：正常锚定y拉高真实正例通过；把4点中的末点复制为第三点（缺一角）仍被“修复”为合法矩形，未拒；非法origin=[NaN,0]仍返回。先核实际输入轮廓4个不同角、有序简单非零域，合法位置/材质、每轴尺寸及输出，不用编辑悄悄修复坏源。。实际633/634/635联合有界正例24三角、3→5m、A/B/A相同；详[五项复验](../batches/manual-style-five-review-20261227-1350.md)。不冒充生产/实际UI，待真实依赖后联合，不新编号。


## 2026-12-27 14:20 根独验
VW-635：重复角/NaN pose拒有改进，但旧seedVal=NaN检查被删，真实烘焙aSem非有限。统一源和编辑合法范围，保证旧反例仍拒，不能靠重写丢回归。。详[九项复验](../batches/art-prep-nine-review-20261227-1420.md)。 不重复新编号，不推main，不声称GPU/生产/真玩家交互通过。

## 2026-12-27 16:00 R3/R4 根独验
旧NaN seed已拒、正常3→5→3恢复；将实际 origin=[10000,0]、宽2的成员按中心缩成0.0002，返回后真实bake全部x=10000，仍接受；lod=bogus也通过。复用633真实世界非退化校验与有限域，不能仅检查有限，保持原构件不变。 见[五项返修独验](../batches/manual-style-r3-r4-review-20261227-1600.md)。原始补丁与真实回执已私存，不推产品main。

## 2026-12-27 16:40 联合返修根独验
REVISE：旧极小世界Float32坍塌、bogus LOD、NaN均拒，633/634/635真实联合24三角3→5→3m且位置哈希复原。当前任务限定真实矩形，但poly=[[0,0],[2,0],[1.5,3],[0,3]]斜边四边形仍进入并返回，不是真四直角；明确矩形接口拒非矩形或另行约定通用四边形域，禁止静默改变旧合同。 详[六项真复验](../batches/manual-style-eye-six-rework-20261227-1640.md)。不推产品main，不新编号。

## 2026-12-27 17:50 根独验
REVISE：旧梯形、LOD/Float32反例拒，轴对齐实际联合正例可用；30°旋转矩形x拉伸.5，输出相邻边归一化点积=-.1240347而非0，反向拉伸被 NON_RECTANGULAR_POLY拒。用自身轴或限定接受轴，保持输出域和可逆。 详[八项实际联合复验](../batches/house-art-and-manual-eye-rework-20261227-1750.md)。不推产品main、不新编号。

## 2026-12-27 18:21 更新
30°局部轴宽2→2.5→2，高3不变，六缓冲真实回退；5角度×3轴×2锚点，2160三角，实际轮廓矩形受限。 已私有封装为有限 PREP_REVIEWED，勿重复领取独立旧范围。[实际验收](../batches/manual-part-1-packaging-20261227-1821.md)。


## 2026-12-27 19:32 主人明确材质与厚度分离
真实z改尺.02→.05、.6→.63四组保持材质与其余尺寸、undo精确；不重领。 [用户要求与4组真实复验](../batches/user-thickness-independent-material-20261227-1932.md)。原状态不变。


## 18:48｜第二版实际用户反馈改动
[CREATIVE-DIRECT-1真实入口](../batches/creative-direct-1-ui-feedback-20261228-1848.md)。仅已实际支持的场景拖拽、选中、颜色/三轴尺寸与撤销有效；未完范围仍REVISE/WAIT，保原有验收/优先级、不重领及改main。


## 19:13｜第四版真操作验收和本轮玩家反馈
[反馈候选及下一步](../batches/creative-feedback-1-real-touch-animation-audio-20261228-1913.md)。原有精确有限范围保留；用户要求自由旋转/可浏览的构件类型，现有独立原事务与工具接入，两个增量在途不重领，未完仍WAIT。产品main不动。


## 19:27｜五类可读构件与自由旋转真实合装
[真实结果和三源补证](../batches/research-20261228-1920-readable-building-tool-feedback.md)。已实现有限矩形地面放置、连续整数角度真实几何、独立转视角和五工具目录；软件浏览器合装20+10已过。真人理解、原生设备、组选择、高处连接与门窗等原缺口保留 WAIT/REVISE；只补对应未完边界，不领已交范围，不推产品 main。


## 2026-12-29 10:50｜真实端部与接边候选增量
[独立真实几何与局部射线返修](../batches/helium-end-envelope-real-20261229-1050.md)。沿本号实际范围，砖与水泥缝隙不可因逻辑端点相同就称接触；裁切、有限数值与稳定子ID按现有真实构法校验。保留旧验收级别/认领，不重领，材质联合Neon不重复、缺依赖WAIT，不推产品main。


## 22:51｜从“封装数量”改为肉眼可验证的玩家成果
用户明确反馈持续补丁、封装却看不见明显效果。**不再按补丁、测试数量或工具数量报告产品进度。** 三个短期验收目标：(1) 不进数字菜单，选材和构件后直接用鼠标拉出真实基本形状、厚度/尺寸、再组合；(2) 第一人称小爪与完整花枝鼠第三人称实拍和走动；(3) 同一街景、同一机位光线下能一眼辨出治愈手绘材质/体积、真实色影。一个实际可玩切片或同机位显著视觉差异才上交；如果未显著改善，只记前置/返工，旧测试用于防退化而不是玩家完成度。当前同一Sol Standard只接第1项，实际启动，原Helium B角色/A美术及接合前置独立不抢共享app。无新任务号/分支、产品main不动；用户真人验收独立于脚本。

### 直接塑形：两份新增一手参考与一个复用来源（非Tiny Glade内情）
- [SketchUp 官方 Drawing Basic Shapes](https://help.sketchup.com/en/sketchup/drawing-basic-shapes)：矩形通过鼠标空间位置直接确定长宽，精确输入仅在需要数值时使用，轴/相邻几何关系有可见提示。借操作约定，不照搬界面或网格。测试玩家选楼板后按鼠标起点拖对角，实际尺寸随世界投影连续变化，不需额外选择连绘或精确尺寸面板；可选相邻边提示，取消0写，真实合法薄木板/厚水泥台的同材质几何应真实不同。
- [Epic Unreal Engine 官方 EDrawPolygonExtrudeMode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/MeshModelingTools/EDrawPolygonExtrudeMode)：区分平面、定高与画轮廓后由鼠标决定立体高度三种交互。借这种平面范围与高度/厚度分阶段但同一草稿的设计，并非移植UE或通用布尔。我们的墙、板、柱和梁选用合适现成真实类型；鼠标拖范围，厚度可在有效草稿中直接调，尺寸拖柄跟几何而非表单；同一真实候选验证松手或显式确认才写一笔，退出或非法0写，旧相机操作与拾取保留。
- 复用历史已收录的 [SketchUp 官方 Push/Pull](https://help.sketchup.com/en/sketchup/pushing-and-pulling-shapes-3d)：鼠标针对已选择真实面增减实际深度，数值输入并非必需。与原VW635/659接口结合，记录0.04m薄木 vs 0.3m厚水泥实际顶/底/侧面、选中源与局部轴、存档回退一一对应。这里只学交互，不借其法线外推或宣称支持一般实体差集。真实旧版与候选比较从选材到首次实心墙的鼠标动作/菜单次数、预览每步画面、最终实物尺寸/六缓冲；同轨迹独立A1/B/A2，真机再验，保持已有602/109。两个新增链接当前主要清单未匹配，历史全库未核不增加累计统计，旧Push/Pull不重复计数。


### 23:18｜用户实际操作方向的新有限试玩结果（非全部H13）
已将真实第12步 dbf3d3521d802af47274b6c674efe3551aa4482f 的普通墙板/地板选择改为桌面鼠标直接塑形：选类型材质后左键拖直墙/一折墙/轴对齐矩形楼板，按住滚轮调真实厚度，松手一次提交；可选微调后移动世界手柄改高度/长度与两角，数字表单不再必需。真实旧A相同墙工具拖动0写，而新默认入口1次真实写；新版本真实几何/最后虚影/一次撤销吻合，第一人称WASD与右键观察恢复交互保留。根独立最终树613 Node、157软件浏览器全过（旧109、新48），已将实际HTML交用户。**直墙和矩形地板子项有限可玩；等待用户真实鼠标认可，不勾整个操作或15核心**。仅水平平台/明确支持的局部平面、桌面直接建造；手机直接拖绘、圆弧/闭环/多折、全墙组永久控制点、鼠角色、明显手绘美术以及屋顶/门洞组合仍按原任务。新实际玩家源精确增量目前保留私有，等待明确公共归档授权后再更新可远端重建的第13步；所有已领取Helium前置保持原精确输入与兼容合同，不从未归档中间或产品main猜基线。只交可见玩家进步，不新增正式任务、分支或重领，不动产品main。

# VW-633｜真实向量部件的独立放置端口

状态：PREP_REVIEWED（受限真实矩形棱柱放置，16:00）

先对实际城市真实矩形棱柱窗楣/墙片类，使用选定材料role/有限颜色、长高厚、世界位置和yaw，生成可被真实bakeSector消费的新实例；空地自由放置，不依赖整栋lot生成。现有grammar makeLocalBox私有，避免复制整座生成器；优先复用615/616实际适用域，明确yaw-only/其他旋转WAIT。实际nw_01真实样件对照，同一模板不同位置、不同尺寸和角色对实际几何有可测效果；未选源保持。拒零/反厚度、NaN、未知材料或LOD，无实战/独立样板。

## 真实基线
根实测产品 c24d267347167d932f0bc8b84139ff7ddfd53852/tree 031f1e56c44b5c59385326641c1f3e8a7841e388、Node24、Three r180真实城市generateBuilding(planDistrict(11,2).lots[0],11)的nw_01/gf/front/lintel（真实12三角、position/normal/aCol/aUv/aSem有限）。将该真实构件平移5m并重复相同ID，stock bakeSector输出24三角，两个面段memberAt都指向同一ID；改为独立ID后24三角两段各返回对应ID。非法lod=nonsense被默认为macro仍12三角；z前后相同仍返回4三角；seedVal=NaN产生非有限aSem，未拒。grammar.mjs的makeLocalBox是私有且以origin二维、yaw、poly局部XY/z深度表达真实棱柱；bakeSector并不等于通用玩家放置入口。615/616/617/621已有有限工具，优先消费，不另造宽泛验证器；580/581等原缺口仍原号。

## 研究来源
#201 Ilke Demir, Daniel G. Aliaga, Bedrich Benes (2016), *Proceduralization for Editing 3D Architectural Models*, 3DV 194–202, DOI [10.1109/3DV.2016.28](https://doi.org/10.1109/3DV.2016.28)，[作者全文](https://www.cs.purdue.edu/cgvlab/www/resources/papers/Demir-2016-Proceduralization_for_editing_3d_architectural_models.pdf)。层级规则、局部与整体改形、部件替换和相邻关系；本项目已有向量构件身份，不再反向推断网格语法，不把论文性能外推。
#202 Martin Bokeloh, Michael Wand, Hans-Peter Seidel, Vladlen Koltun (2012), *An Algebraic Model for Parameterized Shape Editing*, ACM TOG31(4), DOI [10.1145/2185520.2185574](https://doi.org/10.1145/2185520.2185574)，[作者全文](https://www.staff.uni-mainz.de/wandm/papers/algebraic-model-siggraph2012.pdf)。参数化重复平移和相邻约束的线性域与有界编辑；只借局部可调自由度和关系式，不宣称任意曲面或物理可用。
#203 Michael Gleicher (1992), *Integrating Constraints and Direct Manipulation*, Symposium on Interactive 3D Graphics 171–174，DOI [10.1145/147156.147194](https://doi.org/10.1145/147156.147194)，[作者机构全文](https://graphics.cs.wisc.edu/Papers/1992/Gle92/integrat.pdf)。先直接操作/吸附形成几何关系，玩家可选择将其持久化，其后维持关系；原研究为绘图编辑，不自动推出现有3D建造实现。

## 共同约束与交付
固定产品main `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`。仅虚构游戏的独立建造/显示工具；复用现有真实Three r180、city/bake.mjs、R3/VW425及已证原件。不可修改生产入口、实战/权威物理、真实世界工程或武器；不推产品main、不建远端分支/PR、不自派代理、不外联。至少真实正例、3个独立适用反例、历史负例复跑、尽可能实际联合；[自测合同](../HELIUM-SELF-CHECK.md)。可逆独立patch、精确tree/SHA/bytes，实际输入输出/命令；原生GPU/UI/实战缺证据标WAIT。不要造新样板或验证平台。P1仅已授权执行者无重复领取；P2人工，缺原件/依赖仍WAIT。


## 2026-12-27 13:50 根独验
VW-633 REVISE：老LOD/负值/NaN等拒；有限height=1e100传入后真实Float32位置非有限；baseY=1e20和height=3生成四点同Y，仍允许构件。源米制业务范围和实际Float32生成后非退化同时检查，拒精度消失/非有限，不重写正常棱柱。yaw限定明确，pitch/roll WAIT。。实际633/634/635联合有界正例24三角、3→5m、A/B/A相同；详[五项复验](../batches/manual-style-five-review-20261227-1350.md)。不冒充生产/实际UI，待真实依赖后联合，不新编号。


## 2026-12-27 14:20 根独验
VW-633：过去height1e100拒、局部baseY精度检查有用，新增正常范围约束。但宽0.0002m、origin=[10000,0]真实烘焙后的全部x只有10000，世界平移后Float32宽度消失；必须用真实世界转换/烘焙后的非退化与有限域，不只局部Math.fround。。详[九项复验](../batches/art-prep-nine-review-20261227-1420.md)。 不重复新编号，不推main，不声称GPU/生产/真玩家交互通过。

## 2026-12-27 16:00 R3/R4 根独验
历史巨大高度、baseY、世界坐标10000+宽0.0002实际折叠、未知LOD均拒；合法矩形棱柱实际bake有限、12三角、世界AABB有界，限定内可用。非通用自由编辑/生产实例。 见[五项返修独验](../batches/manual-style-r3-r4-review-20261227-1600.md)。原始补丁与真实回执已私存，不推产品main。

## 2026-12-27 18:21 更新
共享实际构件创建入口、有限合法矩形；旧真实精度门禁保留。 已私有封装为有限 PREP_REVIEWED，勿重复领取独立旧范围。[实际验收](../batches/manual-part-1-packaging-20261227-1821.md)。


## 2026-12-27 19:32 主人明确材质与厚度分离
实际同一厚度wood/concrete position相等，真实独立0.02/0.6；不新增几何内核。 [用户要求与4组真实复验](../batches/user-thickness-independent-material-20261227-1932.md)。原状态不变。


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
**最新增量 REVISE**：E：极端有限溢出拒绝修复保留；真实45°板4×2的AABB空角(2,2)误hit=true、Three Raycaster实际0；不存在hostId/version亦误接受，必须从真实board验证源身份/版本/代际与真实多边形。 [复验与返工合同](../batches/helium-material-gridless-rev3-real-consumer-20261228-2035.md)。原有限可用范围保留，不推main；未真消费的范围仍WAIT。


### 23:44｜所有者新增明确体验：局部辅助网格 + 邻接自动对齐（原VW600/633/637/638、I03/I04/I11/HOUSEP13/H13）
主人希望放置构件时出现网格，方便对齐，并希望相邻构件自动对齐。**这是辅助网格和默认近邻吸附，不是恢复旧强制粗网格。** 原VW600有限屏幕阈值/迟滞、538实际端点提取、637持久连接分离等已有工具优先复用，不新造第二吸附求解器。当前Sol只改极简线条UI，Helium原I03/I04/连接建议负责独立预览/真实几何接口，后续同一个玩家入口owner接。原任务号与领取状态保留，依赖不齐如实WAIT，不推产品main，不新分支。
- 局部辅助网格只在选中建造工具/拖绘或移动草稿时于实际命中支承面显示：地面、真实楼板、合法墙面，倾斜面采用已验证局部轴或明确不支持，不能固定悬空假地面。细网格、浅线、主辅刻度控制可读性，表现尺度随相机自适应（例如近处5/10cm、远处适度稀疏，参数从实拍择优），显示网格不默认把自由坐标全量离散；允许临时关闭网格/吸附，手机明确轻量开关、桌面不抢现有WASD/旋转。退出、取消、确认后无残留，不能遮住原有极简拖柄。
- 真实近邻默认吸附：根据当前有效世界宿主、构件真实端点、边线和共面关系，候选靠近时预览自动对齐，给一条清楚的对齐线；墙续墙端、转角、相邻板共享边、柱/梁连端、同层楼板，比视觉上对齐颜色块更重要。必须用实际变换与相同版本ID、确认后真实落点和预览一致；屏幕像素阈值合理有enter/exit迟滞避免闪跳，过滤背面、跨楼层、已删除、不可见、非法碰撞/超预算；歧义明确提示，摆开即释放，玩家临时关吸附仍可任意自由偏移。默认临时吸附只动当前草稿，不自动锁死已有部件或偷偷建立持久关系；玩家明确选持久锁定才用VW637/638真实关系与一笔事务。
- 真实验收：当前第13步 b80d57a7c1c5455fb2b68a9362f6bf1199918f97 保真实鼠标绘制、自由厚度。桌面/竖屏模拟实际地面和楼板，长短墙、两板并边、墙端与柱、相邻45°/90°、俯视/第一人称、缩放后enter/exit，比较画面辅助线、真实端点残余误差、实际构件源/ID、抬手一次提交及撤销六缓冲；取消、无宿主、跨层、重叠灰区、陈旧版本、超预算、临时关闭均测试，合法自由偏移不得被强扭。至少8有意义正例/12代表反例、联合6/8，真实可见预览与实际提交同源；已有613/157旧回归保留（如新候选UI完成后二次核当轮实际回归），真手机和真人体验另列WAIT。显示线条和鼠标吸附都不算屋顶/门洞/联动全部完成。

# VW-638｜已确认连接关系下的共用尺寸联动

状态：WAIT_INPUT，优先级 P1。等待真实可调用依赖，不可自动领取。

等637/635和577合法会话，复用576/577的小域约束思路，不造新求解器。仅两真实矩形显示构件在明确局部平行/正交关系、一个固定端点和一个用户拖动度量下，计算合法尺寸候选、冲突返回原值。真实bake验证相对端点关系，未选择/未锁构件保持，松开关系后可自由编辑；对互相矛盾、超界/退化、过期版本、非法误差明确拒。仅显示几何，非真实结构力学。

## 真实基线
根实测产品 c24d267347167d932f0bc8b84139ff7ddfd53852/tree 031f1e56c44b5c59385326641c1f3e8a7841e388、Node24、Three r180真实城市generateBuilding(planDistrict(11,2).lots[0],11)的nw_01/gf/front/lintel（真实12三角、position/normal/aCol/aUv/aSem有限）。将该真实构件平移5m并重复相同ID，stock bakeSector输出24三角，两个面段memberAt都指向同一ID；改为独立ID后24三角两段各返回对应ID。非法lod=nonsense被默认为macro仍12三角；z前后相同仍返回4三角；seedVal=NaN产生非有限aSem，未拒。grammar.mjs的makeLocalBox是私有且以origin二维、yaw、poly局部XY/z深度表达真实棱柱；bakeSector并不等于通用玩家放置入口。615/616/617/621已有有限工具，优先消费，不另造宽泛验证器；580/581等原缺口仍原号。

## 研究来源
#201 Ilke Demir, Daniel G. Aliaga, Bedrich Benes (2016), *Proceduralization for Editing 3D Architectural Models*, 3DV 194–202, DOI [10.1109/3DV.2016.28](https://doi.org/10.1109/3DV.2016.28)，[作者全文](https://www.cs.purdue.edu/cgvlab/www/resources/papers/Demir-2016-Proceduralization_for_editing_3d_architectural_models.pdf)。层级规则、局部与整体改形、部件替换和相邻关系；本项目已有向量构件身份，不再反向推断网格语法，不把论文性能外推。
#202 Martin Bokeloh, Michael Wand, Hans-Peter Seidel, Vladlen Koltun (2012), *An Algebraic Model for Parameterized Shape Editing*, ACM TOG31(4), DOI [10.1145/2185520.2185574](https://doi.org/10.1145/2185520.2185574)，[作者全文](https://www.staff.uni-mainz.de/wandm/papers/algebraic-model-siggraph2012.pdf)。参数化重复平移和相邻约束的线性域与有界编辑；只借局部可调自由度和关系式，不宣称任意曲面或物理可用。
#203 Michael Gleicher (1992), *Integrating Constraints and Direct Manipulation*, Symposium on Interactive 3D Graphics 171–174，DOI [10.1145/147156.147194](https://doi.org/10.1145/147156.147194)，[作者机构全文](https://graphics.cs.wisc.edu/Papers/1992/Gle92/integrat.pdf)。先直接操作/吸附形成几何关系，玩家可选择将其持久化，其后维持关系；原研究为绘图编辑，不自动推出现有3D建造实现。

## 共同约束与交付
固定产品main `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`。仅虚构游戏的独立建造/显示工具；复用现有真实Three r180、city/bake.mjs、R3/VW425及已证原件。不可修改生产入口、实战/权威物理、真实世界工程或武器；不推产品main、不建远端分支/PR、不自派代理、不外联。至少真实正例、3个独立适用反例、历史负例复跑、尽可能实际联合；[自测合同](../HELIUM-SELF-CHECK.md)。可逆独立patch、精确tree/SHA/bytes，实际输入输出/命令；原生GPU/UI/实战缺证据标WAIT。不要造新样板或验证平台。P1仅已授权执行者无重复领取；P2人工，缺原件/依赖仍WAIT。


## 2026-12-27 19:20 真联合取证
真实拖墙4→6，若不补偿局部坐标左移1m，固定与随宽需明确。墙洞适配657单独，不代替637持久关系或638通用两件联动。 [详细报告](../batches/research-20261227-1920-tiny-glade-building-chemistry.md)。原状态不变。


## 2026-12-28 20:00｜用户授权的构件关系准备
[C｜建议、显式连接、后续联动严格分离](../batches/helium-contextual-building-chemistry-20261228-2000.md)：按对应本编号负责边界，复用真实已有工具，不重复领已验范围，不改app等在途UI，缺真实依赖标WAIT，原历史状态不变。当前实际创作基线2e765715a8374dad915da1013450cc52818ac246，玩家确认优先，不强制网格/美学。


## 2026-12-29 09:50｜真实叠放后移动与持久关系增量验收
[三源、桌面与模拟触屏实证](../batches/research-20261229-0950-creative-linked-move.md)：真实板顶放柱后单独移动板，投影间隔1.160/1.125m，柱源不变，两次撤销原记录精确。普通贴面接触不强制永久跟随；明确连接/组才进入联动范围。依本编号原责任补验收、依赖未满足仍WAIT，原认领及状态不动。


## 2026-12-29 15:55｜构件联动与天然材质专项
按[用户方向、12项切片及真实补丁筛选](../batches/helium-contextual-composition-natural-material-20261229-1555.md)在本原号对应范围推进；[长期待办](../TODO.md)持续追踪。既有M/G/ABC/F负责人继续，不重复领取；已有有限验收保留、失败精准返工、优先级不变。不改产品main。

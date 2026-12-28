# VW-634｜相同模板多次放置的唯一实例与原型身份

状态：PREP_REVIEWED（有限离线，17:50）

真实重现stock bake两不同位置同ID、memberAt无法区分；在独立用户放置调用层给稳定新实例ID与可追溯原型ID，保持源语义，不由32bit hash代替权威身份、不覆盖已有成员。对真实窗楣至少两复制件真实bake、全三角memberAt分别匹配，删/撤销候选后未选件ID不变；拒重复已存在ID、跨宿主误用、空ID、未知LOD、伪来源、缺真实成员绑定。区别458的生成实例查找，不重写所有权工具，输出给633/636。

## 真实基线
根实测产品 c24d267347167d932f0bc8b84139ff7ddfd53852/tree 031f1e56c44b5c59385326641c1f3e8a7841e388、Node24、Three r180真实城市generateBuilding(planDistrict(11,2).lots[0],11)的nw_01/gf/front/lintel（真实12三角、position/normal/aCol/aUv/aSem有限）。将该真实构件平移5m并重复相同ID，stock bakeSector输出24三角，两个面段memberAt都指向同一ID；改为独立ID后24三角两段各返回对应ID。非法lod=nonsense被默认为macro仍12三角；z前后相同仍返回4三角；seedVal=NaN产生非有限aSem，未拒。grammar.mjs的makeLocalBox是私有且以origin二维、yaw、poly局部XY/z深度表达真实棱柱；bakeSector并不等于通用玩家放置入口。615/616/617/621已有有限工具，优先消费，不另造宽泛验证器；580/581等原缺口仍原号。

## 研究来源
#201 Ilke Demir, Daniel G. Aliaga, Bedrich Benes (2016), *Proceduralization for Editing 3D Architectural Models*, 3DV 194–202, DOI [10.1109/3DV.2016.28](https://doi.org/10.1109/3DV.2016.28)，[作者全文](https://www.cs.purdue.edu/cgvlab/www/resources/papers/Demir-2016-Proceduralization_for_editing_3d_architectural_models.pdf)。层级规则、局部与整体改形、部件替换和相邻关系；本项目已有向量构件身份，不再反向推断网格语法，不把论文性能外推。
#202 Martin Bokeloh, Michael Wand, Hans-Peter Seidel, Vladlen Koltun (2012), *An Algebraic Model for Parameterized Shape Editing*, ACM TOG31(4), DOI [10.1145/2185520.2185574](https://doi.org/10.1145/2185520.2185574)，[作者全文](https://www.staff.uni-mainz.de/wandm/papers/algebraic-model-siggraph2012.pdf)。参数化重复平移和相邻约束的线性域与有界编辑；只借局部可调自由度和关系式，不宣称任意曲面或物理可用。
#203 Michael Gleicher (1992), *Integrating Constraints and Direct Manipulation*, Symposium on Interactive 3D Graphics 171–174，DOI [10.1145/147156.147194](https://doi.org/10.1145/147156.147194)，[作者机构全文](https://graphics.cs.wisc.edu/Papers/1992/Gle92/integrat.pdf)。先直接操作/吸附形成几何关系，玩家可选择将其持久化，其后维持关系；原研究为绘图编辑，不自动推出现有3D建造实现。

## 共同约束与交付
固定产品main `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`。仅虚构游戏的独立建造/显示工具；复用现有真实Three r180、city/bake.mjs、R3/VW425及已证原件。不可修改生产入口、实战/权威物理、真实世界工程或武器；不推产品main、不建远端分支/PR、不自派代理、不外联。至少真实正例、3个独立适用反例、历史负例复跑、尽可能实际联合；[自测合同](../HELIUM-SELF-CHECK.md)。可逆独立patch、精确tree/SHA/bytes，实际输入输出/命令；原生GPU/UI/实战缺证据标WAIT。不要造新样板或验证平台。P1仅已授权执行者无重复领取；P2人工，缺原件/依赖仍WAIT。


## 2026-12-27 13:50 根独验
VW-634 REVISE：真实两个instance ID、正常偏移及undo核心通过；caller默认sourceBound=true使伪prototype id 'nonexistent_prototype' 仍登记，显式instanceId='canvas_b/fake'也进入canvas_a，返回浅冻结内部origin可被调用者直接修改（+5m改变ledger.parts）。绑定实际模板/手动创建源，instance scope、唯一性和嵌套不可变；合法新创建模板不是“必须来自旧楼”。保留实际复制/历史，不重写。。实际633/634/635联合有界正例24三角、3→5m、A/B/A相同；详[五项复验](../batches/manual-style-five-review-20261227-1350.md)。不冒充生产/实际UI，待真实依赖后联合，不新编号。


## 2026-12-27 14:20 根独验
VW-634：深冻结及scope前缀有改进，但同prototype ID再注册不同origin=[99,0]可直接覆盖，copy旧对象仍使用新原型；copy.id==prototype.id(canvas_a/a)仍接受，undoLast和deleteInstance接口从旧版删除。恢复已通过的原接口和既有语义，禁止同一已有版本覆盖及原型/实例身份冲突，勿从头写。。详[九项复验](../batches/art-prep-nine-review-20261227-1420.md)。 不重复新编号，不推main，不声称GPU/生产/真玩家交互通过。

## 2026-12-27 16:00 R3/R4 根独验
历史原型同名覆盖、实例等于原型的直接路径已拒并恢复删除/撤销；但 delete实例→register同ID原型→undoLast实际产生同名原型与实例；非法 widthM=-2,height=1e100仍返回sourceBound:true。复用633真实域验证；墓碑/历史命令防身份冲突，原件深冻结核心保留。 见[五项返修独验](../batches/manual-style-r3-r4-review-20261227-1600.md)。原始补丁与真实回执已私存，不推产品main。

## 2026-12-27 16:40 联合返修根独验
REVISE：复用633真实尺寸合法域，旧原型/实例墓碑冲突已拒、冻结及删除撤销通过；但delete实例→copyPrototype同一旧实例ID、offset[5,0]实际重新成功。需要明确代际身份或禁止旧ID重用（保留合法撤销恢复同一身份），不能把跨代别名交给其他模块。当前LIFO有限应用可保留。 详[六项真复验](../batches/manual-style-eye-six-rework-20261227-1640.md)。不推产品main，不新编号。

## 2026-12-27 17:50 根独验
PREP_REVIEWED（有限离线）；delete→copy同ID真实拒RETIRED_INSTANCE_ID_REUSE，合法undo恢复generation1和原位置；两个棱柱实际24三角联合3→5→3m哈希7a728ffe4171→dc733314a3ed→7a728ffe4171。限单ledger内存语义，不等于跨会话持久/生产。 详[八项实际联合复验](../batches/house-art-and-manual-eye-rework-20261227-1750.md)。不推产品main、不新编号。

## 2026-12-27 18:21 更新
共享创建复制、代际ID、取消/撤销；单会话历史，无跨会话持久。 已私有封装为有限 PREP_REVIEWED，勿重复领取独立旧范围。[实际验收](../batches/manual-part-1-packaging-20261227-1821.md)。


## 2026-12-28 19:37｜有依赖的玩家体验准备包
仅在原真实接口依赖及无重复认领明确时执行；保留现有成果和WAIT范围。 [19:37 定向工作包](../batches/helium-player-building-priority-20261228-1937.md)。不改变旧有限验收范围和产品main，不修改现有UI，与Sol地板修复不重复。

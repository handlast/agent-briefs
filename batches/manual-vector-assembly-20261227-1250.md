# 北京12:50｜自由搭建模式真实单件与关系

#201 Ilke Demir, Daniel G. Aliaga, Bedrich Benes (2016), *Proceduralization for Editing 3D Architectural Models*, 3DV 194–202, DOI [10.1109/3DV.2016.28](https://doi.org/10.1109/3DV.2016.28)，[作者全文](https://www.cs.purdue.edu/cgvlab/www/resources/papers/Demir-2016-Proceduralization_for_editing_3d_architectural_models.pdf)。层级规则、局部与整体改形、部件替换和相邻关系；本项目已有向量构件身份，不再反向推断网格语法，不把论文性能外推。
#202 Martin Bokeloh, Michael Wand, Hans-Peter Seidel, Vladlen Koltun (2012), *An Algebraic Model for Parameterized Shape Editing*, ACM TOG31(4), DOI [10.1145/2185520.2185574](https://doi.org/10.1145/2185520.2185574)，[作者全文](https://www.staff.uni-mainz.de/wandm/papers/algebraic-model-siggraph2012.pdf)。参数化重复平移和相邻约束的线性域与有界编辑；只借局部可调自由度和关系式，不宣称任意曲面或物理可用。
#203 Michael Gleicher (1992), *Integrating Constraints and Direct Manipulation*, Symposium on Interactive 3D Graphics 171–174，DOI [10.1145/147156.147194](https://doi.org/10.1145/147156.147194)，[作者机构全文](https://graphics.cs.wisc.edu/Papers/1992/Gle92/integrat.pdf)。先直接操作/吸附形成几何关系，玩家可选择将其持久化，其后维持关系；原研究为绘图编辑，不自动推出现有3D建造实现。

根实测产品 c24d267347167d932f0bc8b84139ff7ddfd53852/tree 031f1e56c44b5c59385326641c1f3e8a7841e388、Node24、Three r180真实城市generateBuilding(planDistrict(11,2).lots[0],11)的nw_01/gf/front/lintel（真实12三角、position/normal/aCol/aUv/aSem有限）。将该真实构件平移5m并重复相同ID，stock bakeSector输出24三角，两个面段memberAt都指向同一ID；改为独立ID后24三角两段各返回对应ID。非法lod=nonsense被默认为macro仍12三角；z前后相同仍返回4三角；seedVal=NaN产生非有限aSem，未拒。grammar.mjs的makeLocalBox是私有且以origin二维、yaw、poly局部XY/z深度表达真实棱柱；bakeSector并不等于通用玩家放置入口。615/616/617/621已有有限工具，优先消费，不另造宽泛验证器；580/581等原缺口仍原号。

对应主人双模式：种子模式继续624–632；这批专门从选材单件开始，玩家任意放置、尺寸/旋转和可选持久关系，再组合/重复复制。已有174/176/177/537/538/576/577/595/600作为前置，不重复做。实际失败来自现有真实烘焙器，并非论文虚构。

|编号|等级|状态|任务|
|---|---|---|---|
|VW-633|P1|READY|[真实向量部件的独立放置端口](../tasks/VW-633-manual-vector-part-placement-port.md)|
|VW-634|P1|READY|[相同模板多次放置的唯一实例与原型身份](../tasks/VW-634-manual-copy-instance-identity.md)|
|VW-635|P1|READY|[玩家按指定局部轴拉伸真实单件的尺寸端口](../tasks/VW-635-manual-member-axis-resize-consumer.md)|
|VW-636|P1|WAIT_INPUT|[空白画布放置、编辑、删除的真实向量集合](../tasks/VW-636-manual-vector-collection-command-consumer.md)|
|VW-637|P1|WAIT_INPUT|[临时吸附与玩家确认的持久连接分离](../tasks/VW-637-manual-snap-opt-in-persistent-link.md)|
|VW-638|P1|WAIT_INPUT|[已确认连接关系下的共用尺寸联动](../tasks/VW-638-manual-locked-relation-resize-consumer.md)|
|VW-639|P2|WAIT_INPUT|[玩家将多个合法构件组合保存为可重用模板](../tasks/VW-639-manual-group-template-relative-transform.md)|
|VW-640|P2|WAIT_INPUT|[玩家明确重复摆放构件的有界间距与数量端口](../tasks/VW-640-manual-repeated-component-array-port.md)|

8项新任务（3 P1 READY、3 P1 WAIT、2 P2 WAIT）；633个唯一编号，P0=17/P1=104/P2=291/P3=221；203来源。先让三个可执行端口真的工作，后续依赖才解锁。不以自由搭建混淆为成品房模板，不触碰主线。

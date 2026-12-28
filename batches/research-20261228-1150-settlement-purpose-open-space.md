# 11:50 三份研究：聚落用途、公共空间与玩家局部改造

## #336 Abdullah Bulbul (2023)
*Procedural generation of semantically plausible small-scale towns*. Graphical Models 126, 101170. [DOI 10.1016/j.gmod.2023.101170](https://doi.org/10.1016/j.gmod.2023.101170)，[期刊开放页面](https://www.sciencedirect.com/science/article/pii/S1524070323000012)。已核题名作者年卷文章号、摘要及检索到的方法段；全文页面再次访问受限，不称已全文读完。
- 作者以地形、若干语义目标及个别建筑逐次选址组织小型虚拟聚落，而非由中心统一固定排格。可借鉴：每次选地时综合生活便利、公共空间和相邻对象，在显式种子流下形成可复现选择。路网/地块的真实几何约束先由既有模块处理；不迁移论文中全部模拟、成本或现实工程规则，也不把报告中的效果当本引擎实测。
- VW-676：把住宅、商铺、公共空间与生产/家庭庭院的选择作为一层独立配置，几何角色与用途明确分离。在合法候选集合内按可解释权重抽选，零合法候选返回缺口，不能为了达到目标数量强填不合法场地。玩家显式选择的用途不被生成评分覆盖；地块修改仅重算受影响邻域。

## #337 Carlos A. Vanegas, Daniel G. Aliaga, Bedrich Benes, Paul A. Waddell (2009)
*Interactive Design of Urban Spaces Using Geometrical and Behavioral Modeling*. ACM SIGGRAPH Asia，article 111，10页。[作者机构元数据及 DOI 10.1145/1661412.1618457](https://cs.purdue.edu/cgvlab/www/publications/Vanegas09ToG/)，[作者全文](https://www.cs.purdue.edu/cgvlab/papers/aliaga/urban-sigasia-2009.pdf#page=1)。已核摘要、引言、约束与局部编辑的章节内容。
- 行为与几何彼此关联，编辑时可约束已有区域，自动补齐其余。项目不需要现在引入人口/就业/equilibrium求解器，只先实现玩家明确锁定地块的保留、局部变化的可解释影响；重用470/612/625/636/679，不把美术规则强加给玩家。
- 可复用合同：旧世界+显式局部命令→先确定受影响的地块/路和选中构件→仅在依赖范围生成→真实提交/撤销并核对未选对象，不拿全量重建后视觉相同冒充保留；依赖未连接则WAIT。实际生活玩法和联机另验。

## #338 Michael Vasiljevs (2018)
*Procedural Modelling of Park Layouts*. TU Wien 硕士论文，2018年5月，答辩7月16日，[学校原始记录与全文入口](https://www.cg.tuwien.ac.at/research/publications/2018/VASILJEVS-2018-PMPL/)。机构摘要和档案已核，全文下载本次未成功；不是同行评议论文，不伪称有DOI。作者将公园布局生成与物件布置分步，基于观察萃取形态模式，并提出区域/边界处理的规则。借鉴实际庭院/公共空地轮廓先分出小路与活动区，再在合法剩余空间定位树、围栏、坐具、菜地；曲线/凹片只消费既有合法通用构件，有缺口就标WAIT，不用贴图隐藏边界。对应677/676及原167、132，不另建景物引擎。

## 当前源码真实缺口（只读，非新实机验收）
基线 c24d267347167d932f0bc8b84139ff7ddfd53852。逐行读取 district.mjs blob ddd7ed231efb6a1d12bfd3e8899e80552be68612、grammar.mjs blob a8f231227b1c4b67efc72ab22436382ed85f3807、render.mjs blob 04bd27fcf67390f7ea8057d537d6833a27cd984c、streetscape.mjs blob d45c6615390a07bffcd01ed2f79fed45273c8385。
- district:51–94 共30条硬编码地块，zone计数 corner=4、avenue=8、commercial=4、residential=4、inner=4、outer=6；rolePool 中 office=20、mansion=15、curtain_wall=10、shopfront=9、department=7（可选池次数，不是生成后栋数）。没有公园/菜园/集市用途字段，zone 本身并非独立生活用途。planDistrict:101–165先用种子从池选楼，再对首10栋补齐五类；备用逻辑允许在缺合法候选时替换任意重复类。以原表与源算法独立转写的0–9999种子探针：10000个结果均五类齐、0次触发备用、0个违反原pool；不把风险说成已发生的线上bug。新风格/公共空间应测试允许缺类、无合法候选、不强制五类全齐，原legacy入口保持原行为。
- render:55/60 当前把所有 activeLots 传入 generateBuilding，独立buildStreetscape；新公共空地不能仅修改 zone/role 文字，须在共享规划记录里实际区分建造地块与非建造空间，并被两个消费者看到。grammar:225–254 依 lot.baseY 建筑实心core，不自动形成开放庭院或真可进入室内；旧示例仅显示。
- streetscape:48 全域 asphalt/base、59–78四个固定抬高 sidewalk/curb，191–208街树采用既定路径的实例/树冠；街树可复用，现有平地地面不是公共绿地的真实区域分区。不得把树摆在全域沥青上就声称已生成公园/耕地，实际地表归属和边界需要同源重用673/226。保留旧平地，非平地依赖仍WAIT。

## 本轮增量交接
676/677前置原号，679 WAIT不变。建议先出小范围实际平地公共空间证明：选中一个真实地块，明确设为不建楼、保留可见通路，在实际共享地表派生区域上摆真实树/公共构件，再对相邻建筑及路网做独立对照；尚未消费则不要写假接口。三类风格同一机制，seed、风格、用途显式独立。测试：旧原表保持、有效公共空地非零、无园地仍合法、未选楼逐构件不动、无法获得公共真实源时明确WAIT；已有正反例门禁及生活需求随用户调度。不新增任务编号，不重领11:42新任务，不启高级模型、不推产品main。11:49收见7项地形路网R2邮件，单列待独验，不提前更改状态。

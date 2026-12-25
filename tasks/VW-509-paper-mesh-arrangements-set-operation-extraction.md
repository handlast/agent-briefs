# VW-509｜实体网格排列与自由造型：多构件组合的并集交集与镂空显示边界

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Qingnan Zhou, Eitan Grinspun, Denis Zorin, Alec Jacobson (2016), *Mesh Arrangements for Solid Geometry*, ACM TOG 35(4), Article 39，[DOI 10.1145/2897824.2925901](https://doi.org/10.1145/2897824.2925901)，[Columbia/NYU研究页](https://www.cs.columbia.edu/cg/mesh-arrangements/)。 借鉴分离几何交界处理与集合分类/边界抽取的思路，面向虚拟游戏建筑自由建造（门窗、窗框、墙角、檐口等一般3D造型），仅离线受限几何与眼睛/编译器数据合同。区别VW307–314精确谓词、489–496二维数值舍入、450单构件棱柱。不是物理结构分析、现实工程破坏、武器或实际伤害模拟；不复制论文代码，不声称支持论文全部PWN输入，也无生产修改。

## 独立工作
基于受限的虚拟造型集合，分别定义并集、交集和开洞的候选选取规则，绘制外边界只在集合状态确有变化的接口保留。以简单闭合凸棱柱和虚拟门窗形状进行原创离线小原型；保留原构件及各派生面来源，不修改真实游戏状态。 不依赖其他候选回执。

## 验收与反例
同一个真实游戏建筑模型中可解释的两个或三个构件，比较各集合规则的独立参考和完整闭合边界，检测重复内面、误填洞、消失边界、共面冲突及错误朝向。非支持形状明确WAIT。

## 交付
- 仅新增 `tools/vw_mesh_arrangements_509/`、`tests/test_vw_mesh_arrangements_509.*`、`docs/research/VW-509-MESH-ARRANGEMENTS.md` 独立必要文件，不推远端，不改生产/原工具，不自行派代理。
- 提供真实调用链、实际源文件hash、完整输入输出SHA/字节、独立正反例、复跑命令与CPU/适用域；未经实测的GPU、浏览器、实战及联机均注明WAIT_INPUT。观察/衍生显示不能反写权威源。
- 每项独立纯文本patch、报告、SHA与字节；4–10项合并，由所有者人工确认发送，不打ZIP、不含私人文件。

# VW-512｜实体网格排列与自由造型：组合模型规模、局部更新与独立A/B/A

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Qingnan Zhou, Eitan Grinspun, Denis Zorin, Alec Jacobson (2016), *Mesh Arrangements for Solid Geometry*, ACM TOG 35(4), Article 39，[DOI 10.1145/2897824.2925901](https://doi.org/10.1145/2897824.2925901)，[Columbia/NYU研究页](https://www.cs.columbia.edu/cg/mesh-arrangements/)。 借鉴分离几何交界处理与集合分类/边界抽取的思路，面向虚拟游戏建筑自由建造（门窗、窗框、墙角、檐口等一般3D造型），仅离线受限几何与眼睛/编译器数据合同。区别VW307–314精确谓词、489–496二维数值舍入、450单构件棱柱。不是物理结构分析、现实工程破坏、武器或实际伤害模拟；不复制论文代码，不声称支持论文全部PWN输入，也无生产修改。

## 独立工作
以两seed和1/30栋实际源数据研究选定有限构件子集的组合候选数量、拓扑检查和表面输出开销；记录全量和局部更新的真实CPU/内存、面/边数量，A1→改变虚拟造型组合B→独立重新计算A2，核对全部来源与属性。 不依赖其他候选回执。

## 验收与反例
真实记录来自独立运行，B必须有实际显示几何变化，A1/A2真实全量匹配；每轮验证正确性后才衡量收益；拒假源/空/伪A2/预算截断，原生GPU、真实游戏碰撞未运行不得PASS。

## 交付
- 仅新增 `tools/vw_mesh_arrangements_512/`、`tests/test_vw_mesh_arrangements_512.*`、`docs/research/VW-512-MESH-ARRANGEMENTS.md` 独立必要文件，不推远端，不改生产/原工具，不自行派代理。
- 提供真实调用链、实际源文件hash、完整输入输出SHA/字节、独立正反例、复跑命令与CPU/适用域；未经实测的GPU、浏览器、实战及联机均注明WAIT_INPUT。观察/衍生显示不能反写权威源。
- 每项独立纯文本patch、报告、SHA与字节；4–10项合并，由所有者人工确认发送，不打ZIP、不含私人文件。

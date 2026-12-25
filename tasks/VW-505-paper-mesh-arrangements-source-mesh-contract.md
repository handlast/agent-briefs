# VW-505｜实体网格排列与自由造型：真实向量构件转三角网格的组合输入合同

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Qingnan Zhou, Eitan Grinspun, Denis Zorin, Alec Jacobson (2016), *Mesh Arrangements for Solid Geometry*, ACM TOG 35(4), Article 39，[DOI 10.1145/2897824.2925901](https://doi.org/10.1145/2897824.2925901)，[Columbia/NYU研究页](https://www.cs.columbia.edu/cg/mesh-arrangements/)。 借鉴分离几何交界处理与集合分类/边界抽取的思路，面向虚拟游戏建筑自由建造（门窗、窗框、墙角、檐口等一般3D造型），仅离线受限几何与眼睛/编译器数据合同。区别VW307–314精确谓词、489–496二维数值舍入、450单构件棱柱。不是物理结构分析、现实工程破坏、武器或实际伤害模拟；不复制论文代码，不声称支持论文全部PWN输入，也无生产修改。

## 独立工作
基于真实R3 planDistrict→generateBuilding→bakeSector 已验证捕获，提取多个构件各自的局部多边形、厚度、origin/yaw及完整七缓冲和三角归属。明确由实际重复顶点组成的面片、坐标焊接与属性复制不能混同；只接收来源完整的有界闭合候选，不能把AABB当实体。 不依赖其他候选回执。

## 验收与反例
至少两个seed、若干窗框/幕墙/柱/檐等真实构件，逐点和面溯源；错LOD索引、丢面、重复ID、非有限、跨楼/世代和伪源均拒。

## 交付
- 仅新增 `tools/vw_mesh_arrangements_505/`、`tests/test_vw_mesh_arrangements_505.*`、`docs/research/VW-505-MESH-ARRANGEMENTS.md` 独立必要文件，不推远端，不改生产/原工具，不自行派代理。
- 提供真实调用链、实际源文件hash、完整输入输出SHA/字节、独立正反例、复跑命令与CPU/适用域；未经实测的GPU、浏览器、实战及联机均注明WAIT_INPUT。观察/衍生显示不能反写权威源。
- 每项独立纯文本patch、报告、SHA与字节；4–10项合并，由所有者人工确认发送，不打ZIP、不含私人文件。

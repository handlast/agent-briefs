# VW-387｜论文拆解：真实建筑方向对齐和表面质量对照

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与边界
Wenzel Jakob、Marco Tarini、Daniele Panozzo、Olga Sorkine-Hornung (2015), *Instant Field-Aligned Meshes*, ACM Transactions on Graphics 34(6), Article 189. DOI [10.1145/2816795.2818078](https://doi.org/10.1145/2816795.2818078)，[作者机构ETH](https://igl.ethz.ch/projects/instant-meshes/)，[EPFL](https://rgl.epfl.ch/publications/Jakob2015Instant)。借鉴以局部方向场和位置场组织表面网格、对齐实际特征边的思想。面向向量编译器和眼睛的表面结构及质量诊断；区别于QEM减面，不宣称能自动美化、补完整体几何或改变实战。只原创有限离线原型，禁止移植论文代码/图片、未经批准改UV/生产/碰撞/破坏/技能/物理权威。

## 独立工作
固定至少三个真实建筑显示部件/机位，独立构建原始几何基线和可支持的受限方向/位置/提取原型（不要依赖本批未回执候选），评估角度对齐、三角形/四边形形状质量、原始特征与身份是否保真。保留真实材质风格不改变生产。

## 独立验收与反例
同时测原始与候选完整CPU计算时间/节点、索引、身份总字节、实际回退比例、独立原顶点/边/材料比对；A/B/A真实源hash与固定camera，仅实际浏览器像素才称画面对照，GPU/实战缺乏如实WAIT_INPUT；拒空样本、伪hash和相同候选自证。

## 交付
- 仅新增 `tools/vw_field_mesh_387/`、`tests/test_vw_field_mesh_387.*`、`docs/research/VW-387-FIELD-ALIGNED.md` 中必要文件；不依赖同批候选，不自行派代理、不推送。
- 精确基线和候选tree、真实数据来源及SHA/字节、独立参考/实际反例、受限输入合同、复跑命令与成本。真实源、浏览器、GPU缺输入标WAIT_INPUT；测试夹具不是实际场景。
- 独立纯文本 `VW-387.patch` 同时附SHA256/字节及报告，4–10项合并一次用户人工确认回执，不含ZIP、合并补丁、私人配置或日志。

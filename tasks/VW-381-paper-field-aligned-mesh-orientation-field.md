# VW-381｜论文拆解：表面方向场与旋转等价数学

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与边界
Wenzel Jakob、Marco Tarini、Daniele Panozzo、Olga Sorkine-Hornung (2015), *Instant Field-Aligned Meshes*, ACM Transactions on Graphics 34(6), Article 189. DOI [10.1145/2816795.2818078](https://doi.org/10.1145/2816795.2818078)，[作者机构ETH](https://igl.ethz.ch/projects/instant-meshes/)，[EPFL](https://rgl.epfl.ch/publications/Jakob2015Instant)。借鉴以局部方向场和位置场组织表面网格、对齐实际特征边的思想。面向向量编译器和眼睛的表面结构及质量诊断；区别于QEM减面，不宣称能自动美化、补完整体几何或改变实战。只原创有限离线原型，禁止移植论文代码/图片、未经批准改UV/生产/碰撞/破坏/技能/物理权威。

## 独立工作
原创独立有限平面/局部切平面方向场核心，研究四向或六向对称方向约定、角度对齐和相邻面传递，用明确正交基表达局部方向，不复制论文已有实现。特征边和实际法线约束必须保留；无可靠法线时拒或UNKNOWN。

## 独立验收与反例
至少3000独立解析旋转/周期等价对照，含±π边界、90°折角、镜像、近零向量、非正交基、不同面绕序、极端有限值和NaN。记录角误差、分支歧义、正确/拒绝数，不能用方向标签相等当几何相等。

## 交付
- 仅新增 `tools/vw_field_mesh_381/`、`tests/test_vw_field_mesh_381.*`、`docs/research/VW-381-FIELD-ALIGNED.md` 中必要文件；不依赖同批候选，不自行派代理、不推送。
- 精确基线和候选tree、真实数据来源及SHA/字节、独立参考/实际反例、受限输入合同、复跑命令与成本。真实源、浏览器、GPU缺输入标WAIT_INPUT；测试夹具不是实际场景。
- 独立纯文本 `VW-381.patch` 同时附SHA256/字节及报告，4–10项合并一次用户人工确认回执，不含ZIP、合并补丁、私人配置或日志。

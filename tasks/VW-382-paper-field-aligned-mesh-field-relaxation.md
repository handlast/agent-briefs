# VW-382｜论文拆解：局部方向场平滑与硬约束

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与边界
Wenzel Jakob、Marco Tarini、Daniele Panozzo、Olga Sorkine-Hornung (2015), *Instant Field-Aligned Meshes*, ACM Transactions on Graphics 34(6), Article 189. DOI [10.1145/2816795.2818078](https://doi.org/10.1145/2816795.2818078)，[作者机构ETH](https://igl.ethz.ch/projects/instant-meshes/)，[EPFL](https://rgl.epfl.ch/publications/Jakob2015Instant)。借鉴以局部方向场和位置场组织表面网格、对齐实际特征边的思想。面向向量编译器和眼睛的表面结构及质量诊断；区别于QEM减面，不宣称能自动美化、补完整体几何或改变实战。只原创有限离线原型，禁止移植论文代码/图片、未经批准改UV/生产/碰撞/破坏/技能/物理权威。

## 独立工作
在小型独立邻接网格上研究局部有限平滑方向场，硬特征锁定、材料或成员边界不得混合，显式迭代次数/收敛残差/不可解反馈。输出仅离线方向数据，不移动现有顶点、不改变显示。

## 独立验收与反例
独立小图能量与固定边界参考、至少1000合法及反例；曲面/非流形边、零权/孤立点、冲突锁方向、两边同点不同身份、重排/镜像、非有限、无穷迭代、空输入。验证硬约束保持，记录CPU及实际数组总字节，非GPU性能。

## 交付
- 仅新增 `tools/vw_field_mesh_382/`、`tests/test_vw_field_mesh_382.*`、`docs/research/VW-382-FIELD-ALIGNED.md` 中必要文件；不依赖同批候选，不自行派代理、不推送。
- 精确基线和候选tree、真实数据来源及SHA/字节、独立参考/实际反例、受限输入合同、复跑命令与成本。真实源、浏览器、GPU缺输入标WAIT_INPUT；测试夹具不是实际场景。
- 独立纯文本 `VW-382.patch` 同时附SHA256/字节及报告，4–10项合并一次用户人工确认回执，不含ZIP、合并补丁、私人配置或日志。

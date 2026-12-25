# VW-384｜论文拆解：尖角洞口与原始身份约束契约

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与边界
Wenzel Jakob、Marco Tarini、Daniele Panozzo、Olga Sorkine-Hornung (2015), *Instant Field-Aligned Meshes*, ACM Transactions on Graphics 34(6), Article 189. DOI [10.1145/2816795.2818078](https://doi.org/10.1145/2816795.2818078)，[作者机构ETH](https://igl.ethz.ch/projects/instant-meshes/)，[EPFL](https://rgl.epfl.ch/publications/Jakob2015Instant)。借鉴以局部方向场和位置场组织表面网格、对齐实际特征边的思想。面向向量编译器和眼睛的表面结构及质量诊断；区别于QEM减面，不宣称能自动美化、补完整体几何或改变实战。只原创有限离线原型，禁止移植论文代码/图片、未经批准改UV/生产/碰撞/破坏/技能/物理权威。

## 独立工作
以真实窗、楼梯、斜屋顶、栏杆及都市立面为数据，设计只读可检查的硬边/软边分类与候选网格提取限制。保留锐角端点、门窗轮廓、接缝、材料与每一成员身份；拒未知原始锚点。专注方向/位置约束而非重复QEM边收缩算法。

## 独立验收与反例
至少500独立构造和真实静态部件反例，包括原quad内对角线、90°折角、薄栏杆、洞口、单端锁、重合异身份顶点、折线反向、错误材料、跨楼层和无效输入；逐原始关键边核对，不把关键边数量相同当保全。

## 交付
- 仅新增 `tools/vw_field_mesh_384/`、`tests/test_vw_field_mesh_384.*`、`docs/research/VW-384-FIELD-ALIGNED.md` 中必要文件；不依赖同批候选，不自行派代理、不推送。
- 精确基线和候选tree、真实数据来源及SHA/字节、独立参考/实际反例、受限输入合同、复跑命令与成本。真实源、浏览器、GPU缺输入标WAIT_INPUT；测试夹具不是实际场景。
- 独立纯文本 `VW-384.patch` 同时附SHA256/字节及报告，4–10项合并一次用户人工确认回执，不含ZIP、合并补丁、私人配置或日志。

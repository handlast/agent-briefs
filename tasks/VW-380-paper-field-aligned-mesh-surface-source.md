# VW-380｜论文拆解：真实显示表面与特征边来源

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与边界
Wenzel Jakob、Marco Tarini、Daniele Panozzo、Olga Sorkine-Hornung (2015), *Instant Field-Aligned Meshes*, ACM Transactions on Graphics 34(6), Article 189. DOI [10.1145/2816795.2818078](https://doi.org/10.1145/2816795.2818078)，[作者机构ETH](https://igl.ethz.ch/projects/instant-meshes/)，[EPFL](https://rgl.epfl.ch/publications/Jakob2015Instant)。借鉴以局部方向场和位置场组织表面网格、对齐实际特征边的思想。面向向量编译器和眼睛的表面结构及质量诊断；区别于QEM减面，不宣称能自动美化、补完整体几何或改变实战。只原创有限离线原型，禁止移植论文代码/图片、未经批准改UV/生产/碰撞/破坏/技能/物理权威。

## 独立工作
调查真实TW city/finish和向量编译器显示网格、建筑表面、切边、法线、UV及owner/member/instance来源，用真实烘焙数据而不是自造沙盘。分类平面、斜面、曲面、明确开口、材质缝、折角和非流形/开放面；明确只读哪些可以作为离线表面重布网格的研究输入。

## 独立验收与反例
至少三类实际部件、两种种子；独立从原始顶点和索引计算邻接、法线、边界、绕序，保留真实身份和原位型。共享坐标异身份、退化、薄板、隐藏面、窗口/门洞、未取得动态输入均有反例。

## 交付
- 仅新增 `tools/vw_field_mesh_380/`、`tests/test_vw_field_mesh_380.*`、`docs/research/VW-380-FIELD-ALIGNED.md` 中必要文件；不依赖同批候选，不自行派代理、不推送。
- 精确基线和候选tree、真实数据来源及SHA/字节、独立参考/实际反例、受限输入合同、复跑命令与成本。真实源、浏览器、GPU缺输入标WAIT_INPUT；测试夹具不是实际场景。
- 独立纯文本 `VW-380.patch` 同时附SHA256/字节及报告，4–10项合并一次用户人工确认回执，不含ZIP、合并补丁、私人配置或日志。

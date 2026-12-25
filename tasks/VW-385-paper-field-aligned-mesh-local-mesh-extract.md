# VW-385｜论文拆解：受限平面方向对齐图元提取

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与边界
Wenzel Jakob、Marco Tarini、Daniele Panozzo、Olga Sorkine-Hornung (2015), *Instant Field-Aligned Meshes*, ACM Transactions on Graphics 34(6), Article 189. DOI [10.1145/2816795.2818078](https://doi.org/10.1145/2816795.2818078)，[作者机构ETH](https://igl.ethz.ch/projects/instant-meshes/)，[EPFL](https://rgl.epfl.ch/publications/Jakob2015Instant)。借鉴以局部方向场和位置场组织表面网格、对齐实际特征边的思想。面向向量编译器和眼睛的表面结构及质量诊断；区别于QEM减面，不宣称能自动美化、补完整体几何或改变实战。只原创有限离线原型，禁止移植论文代码/图片、未经批准改UV/生产/碰撞/破坏/技能/物理权威。

## 独立工作
独立实现有限已知简单平面域的原创网格提取草稿，目标是让可生成平面三角/四边形边沿真实轮廓和已知方向布置，避免仅删除或覆盖原三角。研究显示副本，不碰生产；超适用域的曲面/有洞/复杂拓扑明确WAIT或安全原样返回。

## 独立验收与反例
至少500独立合法和负例，直接用原始平面域覆盖真值比对面积、边界、自交、重叠、漏面、方向、每个原锚点对应；旋转斜面、洞、三角域、凹多边形、非平面、非流形、非法NaN、大尺度。无源/未知不能用合成假作实际。

## 交付
- 仅新增 `tools/vw_field_mesh_385/`、`tests/test_vw_field_mesh_385.*`、`docs/research/VW-385-FIELD-ALIGNED.md` 中必要文件；不依赖同批候选，不自行派代理、不推送。
- 精确基线和候选tree、真实数据来源及SHA/字节、独立参考/实际反例、受限输入合同、复跑命令与成本。真实源、浏览器、GPU缺输入标WAIT_INPUT；测试夹具不是实际场景。
- 独立纯文本 `VW-385.patch` 同时附SHA256/字节及报告，4–10项合并一次用户人工确认回执，不含ZIP、合并补丁、私人配置或日志。

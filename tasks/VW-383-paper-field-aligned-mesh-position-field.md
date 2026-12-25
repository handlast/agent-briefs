# VW-383｜论文拆解：可控平面位置场与尺寸约束

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与边界
Wenzel Jakob、Marco Tarini、Daniele Panozzo、Olga Sorkine-Hornung (2015), *Instant Field-Aligned Meshes*, ACM Transactions on Graphics 34(6), Article 189. DOI [10.1145/2816795.2818078](https://doi.org/10.1145/2816795.2818078)，[作者机构ETH](https://igl.ethz.ch/projects/instant-meshes/)，[EPFL](https://rgl.epfl.ch/publications/Jakob2015Instant)。借鉴以局部方向场和位置场组织表面网格、对齐实际特征边的思想。面向向量编译器和眼睛的表面结构及质量诊断；区别于QEM减面，不宣称能自动美化、补完整体几何或改变实战。只原创有限离线原型，禁止移植论文代码/图片、未经批准改UV/生产/碰撞/破坏/技能/物理权威。

## 独立工作
原创限定平面、已知局部方向与固定目标边长的网格位置场/量化原型。区分原始坐标、提议坐标、局部网格相位和边缘约束；禁止跨真实构件、开口、楼层或材料拓扑修改。未知不推断闭合。

## 独立验收与反例
至少1500独立平面解析参考，旋转斜面/相邻共享真实边、不同相位、边界锁定、目标间距小于最小精度、极端尺度、非矩形/洞/退化、跨成员负例。报告局部长度/角度误差及位移，未授权的提议不应用。

## 交付
- 仅新增 `tools/vw_field_mesh_383/`、`tests/test_vw_field_mesh_383.*`、`docs/research/VW-383-FIELD-ALIGNED.md` 中必要文件；不依赖同批候选，不自行派代理、不推送。
- 精确基线和候选tree、真实数据来源及SHA/字节、独立参考/实际反例、受限输入合同、复跑命令与成本。真实源、浏览器、GPU缺输入标WAIT_INPUT；测试夹具不是实际场景。
- 独立纯文本 `VW-383.patch` 同时附SHA256/字节及报告，4–10项合并一次用户人工确认回执，不含ZIP、合并补丁、私人配置或日志。

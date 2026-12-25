# VW-386｜论文拆解：网格质量和原成员追溯

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与边界
Wenzel Jakob、Marco Tarini、Daniele Panozzo、Olga Sorkine-Hornung (2015), *Instant Field-Aligned Meshes*, ACM Transactions on Graphics 34(6), Article 189. DOI [10.1145/2816795.2818078](https://doi.org/10.1145/2816795.2818078)，[作者机构ETH](https://igl.ethz.ch/projects/instant-meshes/)，[EPFL](https://rgl.epfl.ch/publications/Jakob2015Instant)。借鉴以局部方向场和位置场组织表面网格、对齐实际特征边的思想。面向向量编译器和眼睛的表面结构及质量诊断；区别于QEM减面，不宣称能自动美化、补完整体几何或改变实战。只原创有限离线原型，禁止移植论文代码/图片、未经批准改UV/生产/碰撞/破坏/技能/物理权威。

## 独立工作
建立独立只读验收器，对合法原/候选表面比较双向距离、法线角差、面形质量、洞口、共享边、材料、UV及完整owner/member/triangle映射；保留独立拒绝理由，候选不能用自身结果生成期望。

## 独立验收与反例
至少1000独立正反例，删除整块面、表面反绕、缺少栏杆、局部小洞、跨材质合并、原相同坐标异身份、非有限度量、空候选、重复无实际改变；明确每项测量分母、采样误差不是真全域证明。

## 交付
- 仅新增 `tools/vw_field_mesh_386/`、`tests/test_vw_field_mesh_386.*`、`docs/research/VW-386-FIELD-ALIGNED.md` 中必要文件；不依赖同批候选，不自行派代理、不推送。
- 精确基线和候选tree、真实数据来源及SHA/字节、独立参考/实际反例、受限输入合同、复跑命令与成本。真实源、浏览器、GPU缺输入标WAIT_INPUT；测试夹具不是实际场景。
- 独立纯文本 `VW-386.patch` 同时附SHA256/字节及报告，4–10项合并一次用户人工确认回执，不含ZIP、合并补丁、私人配置或日志。

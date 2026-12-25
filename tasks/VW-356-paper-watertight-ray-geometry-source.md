# VW-356｜论文拆解：真实显示三角形与射线查询入口

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与适用边界
Sven Woop、Carsten Benthin、Ingo Wald (2013), *Watertight Ray/Triangle Intersection*, JCGT 2(1):65–82，[出版方](https://jcgt.org/published/0002/01/05/)，[原文](https://jcgt.org/published/0002/01/05/paper.pdf)。借鉴对齐射线坐标、共享边一致性和保守候选搜索的原理。针对眼睛/编译器离线几何诊断，互补已归档精确谓词与深度法线工具及此前348–355可见身份研究；**不是生产碰撞/技能、物理或引擎权威重写，不复制论文源码/图，不承诺性能收益，不视觉修改场景。**

## 独立工作
审核当前真实 /tw-buildings/city/、/tw-buildings/finish/、/playtest 的渲染几何和可用眼睛射线来源，区分三角形几何、位置/变换、索引和绘制裁剪状态。用已归档 docs/RESEARCH_TOOL_INDEX.md 中真实深度法线及精确几何离线工具作可复用输入。只读提取实际CPU烘焙三角形和其身份/版本，记录采样覆盖分母及未观测类型。

## 独立验收与反例
至少两种实际构件、相同共享边原顶点位型、不同局部变换/实例、无索引/缺身份、LOD、跨区和多边形碎片输入；未取得真实动态则 WAIT_INPUT。独立从原始数组、变换及身份对照；仅源码列表不算运行证据。

## 交付
- 只新增独立 `tools/vw_watertight_356/`、`tests/test_vw_watertight_356.*`、`docs/research/VW-356-WATERTIGHT.md` 中必要文件；不依赖同批候选，不修改生产、不自行派代理、不推送。
- 提供精确基线及候选tree、真实输入来源及SHA/字节、验证合同、复跑命令、独立实际证据/失败分类、环境及实际成本。不可用的源或浏览器如实记 WAIT_INPUT，不能拿合成输入冒充真实场景或GPU。
- 独立纯文本 `VW-356.patch`，SHA256/实际字节及测试报告，4–10项合并一次所有者人工确认回执，不用 ZIP、不传私人配置和原始敏感日志。

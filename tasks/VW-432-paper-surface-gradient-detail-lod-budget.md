# VW-432｜都市材质表面细节：法线细节远近衰减及真实着色成本

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Morten S. Mikkelsen (2020), *Surface Gradient–Based Bump Mapping Framework*, Journal of Computer Graphics Techniques 9(3):60–90，[出版全文及资料](https://jcgt.org/published/0009/03/04/)。参考表面梯度统一不同局部高度/法线细节、组合多个坐标系及体积式投影的思想，只做独立原创研究，不复制原文、图像、示例源码或资源。 用户要求前端建筑表现优化；Opus负责独立美术创作，AGY负责上下游工具封装，本批只做可选数学/原型/真实诊断。先查现有[研发索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)及当前shader。区别LSCM UV重排、旧独立深度法线与材质噪声，不修改真实几何/UV/碰撞/破坏/眼睛权威、不重新造现有bumpN。保持单一事实源，真实构件与全局LOD range/role/属性/源版本一致；着色衍生法线不等于真实几何法线，缺证据标WAIT_INPUT。

## 独立工作
研究现有dFdx/dFdy UV footprint 与 distance fade 如何控制微细节与高频层，防止走路/远景闪烁。提出受限CPU footprint参考以及隔离真实GL能力/计时测试计划，不编造硬件或实际GPU。不同于时间抗锯齿，聚焦材质微法线。本批不改生产。

## 验收与反例
近/中/远真实构件与同机位、旋转、镜像、分辨率变化和小幅移动；独立数学参考核梯度/强度连续、退化和越界安全，远距可退回既有法线且不影响几何/LOD身份。报告实际CPU/GL查询条件及资源开销，GPU/像素未知WAIT_INPUT。

## 交付
- 只新增 `tools/vw_surface_gradient_432/`、`tests/test_vw_surface_gradient_432.*`、`docs/research/VW-432-SURFACE-GRADIENT.md` 必要独立文件；不改原工具/生产、不推产品、不自行派代理，不依赖未回候选。
- 精确基线及候选tree、实际源路径/输入输出SHA及字节、独立可复现正反例、适用域/失败回退与实际CPU成本；硬件GPU/屏幕像素/真实实战无输入必须WAIT_INPUT，不把理论或合成示例称实测。
- 独立纯文本 `VW-432.patch` 附SHA256及字节、报告，4–10项合并一次人工确认回执，不打ZIP、不合并、不包含个人日志/配置。

# VW-579｜虚拟装饰的规则圆形与矩形候选

状态：READY（所有者指派）；P2。
## 来源
Sofien Bouaziz, Mario Deuss, Yuliy Schwartzburg, Thibaut Weise, Mark Pauly (2012), Shape-Up: Shaping Discrete Geometry with Projections, Computer Graphics Forum 31(5):1657–1667, DOI 10.1111/j.1467-8659.2012.03171.x. EPFL 原文：https://infoscience.epfl.ch/record/183433/files/shapeup.pdf#page=1 。§2、3与局限：局部形状投影和最小二乘折中适合装饰几何的可见编辑；不保证全局最优、自相交检测或拓扑变更，不能冒充工程/碰撞合法性。
## 实际任务
在现有游戏装饰/窗花候选真实局部轮廓中，用户选择规则圆形或矩形风格时生成可见候选。只借鉴形状投影，不改支撑、实际墙洞或玩法；不支持的输入明确拒绝。
## 验收
实际输入角色、相同源不同装饰外观；边界固定，过少/重复点拒绝；实际前后显示对照，原始权威几何不变。
## 交付边界
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。优先仓内真实 city/district、grammar、bake、render、app 与真实 Three r180 加载器 `tools/vw138_three_loader.mjs`，非测试模拟。当前任务只作虚拟装饰与展示、后续自由建造前置，原始权威只读，不改实战、碰撞、结构、角色能力，不做现实工程/武器或物理损伤。使用实际可获得的源；三层独立候选不在main不能冒充。独立纯文本patch、新增预览/模块/文档、基线/候选tree、SHA256与字节、实际输入输出及复跑命令，真截图才叫像素证据，软件CPU/GPU/实机分列，无环境标WAIT_INPUT。禁止推产品main、远端分支/PR、自行派代理或外联，由所有者确认发送回执。

## 2026-12-28 01:20 E组新增实际复验（REVISE）
三实际轮廓编辑为三点共线，rect 3/3接受height=0。拒零面积候选。 保留6/6原测；见[三源与五项新反例](../batches/research-20261228-0120-required-layout-and-projection.md)。积累共同封装，不重复派、不增加编号、不推main。


## 2026-12-28 03:50 共同封装前置补证（未新派发）
使用同一实际局部轮廓和平面中的有序拓扑，校验去重、正面积及正宽高/半径；不能只比较点数。保留三seed零高矩形反例。现有几何编译或预览无法消费时只保留数学候选/WAIT，不替换权威。 详[三源与具体联合验证计划](../batches/research-20261228-0350-layout-feasibility-rank-and-topology.md)。仅历史反例与归档接口核对，无新实测、不更改原优先级与既有返工状态。


## 07:20 研究补证，保留原状态/优先级
正例为真实当前饰件轮廓，独立测径向误差与闭合/拓扑、保留原源；反例三共线(0,0),(1,0),(2,0) 旧矩形返回ok但高度0，零面积与重复/顺序/内点退化必须拒。圆心/半径求解非奇异及误差单列，极小近共线、中心点、非均匀采样、不可拟合保留原轮廓。不宣称贴合硬约束。
[三源及真实旧反例](../batches/research-20261228-0720-projection-fit-and-residuals.md)。仅为下一次封装备料，不重复派发。

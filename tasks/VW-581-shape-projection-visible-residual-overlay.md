# VW-581｜候选装饰形状误差可视化

状态：READY（所有者指派）；P2。
## 来源
Sofien Bouaziz, Mario Deuss, Yuliy Schwartzburg, Thibaut Weise, Mark Pauly (2012), Shape-Up: Shaping Discrete Geometry with Projections, Computer Graphics Forum 31(5):1657–1667, DOI 10.1111/j.1467-8659.2012.03171.x. EPFL 原文：https://infoscience.epfl.ch/record/183433/files/shapeup.pdf#page=1 。§2、3与局限：局部形状投影和最小二乘折中适合装饰几何的可见编辑；不保证全局最优、自相交检测或拓扑变更，不能冒充工程/碰撞合法性。
## 实际任务
将独立预览候选是否满足美术形状约束按真实局部点集显示为可切换原样/候选/偏差视图；原文局部折中不保证合法，显示未满足/迭代预算和回退，不增加新的自报验收器。
## 验收
至少两种现实项目内虚拟装饰角色真实输入；无变化、冲突、预算不足；实际生成图形叠层和数值从原数组计算，缺浏览器WAIT。
## 交付边界
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。优先仓内真实 city/district、grammar、bake、render、app 与真实 Three r180 加载器 `tools/vw138_three_loader.mjs`，非测试模拟。当前任务只作虚拟装饰与展示、后续自由建造前置，原始权威只读，不改实战、碰撞、结构、角色能力，不做现实工程/武器或物理损伤。使用实际可获得的源；三层独立候选不在main不能冒充。独立纯文本patch、新增预览/模块/文档、基线/候选tree、SHA256与字节、实际输入输出及复跑命令，真截图才叫像素证据，软件CPU/GPU/实机分列，无环境标WAIT_INPUT。禁止推产品main、远端分支/PR、自行派代理或外联，由所有者确认发送回执。

## 2026-12-26 23:46 独立复验失败专项返工（REVISE，已指派Helium）
实际失败：computeResidualOverlay([[0,0]],[[NaN,0]]) 返回 WITHIN_TOLERANCE、violations=0、maxResidual=NaN。
验收边界：非有限残差/阈值/迭代数据拒绝，不得出现NaN也满足；合法数据超预算与无改变两类状态准确；从真实原始/候选点算而非自报。
本轮必须先复现上面旧失败，再改最小有效范围，按 [HELIUM-SELF-CHECK.md](../HELIUM-SELF-CHECK.md) 完成真实正例、原反例和至少3个独立适用新旧反例、联合入口或诚实WAIT_INPUT，保留预先期望与实际结果。交回精确原件 SHA/字节、基线/候选tree、补丁、真实测试命令。不得更换原反例使其假绿，不改生产或擅自推main；默认优先复用原已回JS候选，不重造独立假校验器。

## 2026-12-28 01:20 E组新增实际复验（REVISE）
真实四点平移4e-7m、tol=1e-7，报告4违反但maxResidual=0。原始数值和显示精度分离，位移与约束残差分开。 保留6/6原测；见[三源与五项新反例](../batches/research-20261228-0120-required-layout-and-projection.md)。积累共同封装，不重复派、不增加编号、不推main。


## 2026-12-28 03:50 共同封装前置补证（未新派发）
独立保存真实位移 d_i 与形状条件残差 e_i；在未舍入数值上判定各自容差、计数和最大值，比对实际候选而不是自报。三seed 4e-7/tol1e-7旧反例保留，纯平移几何残差可为0，不能混报位移误差。仅格式化展示数值。 详[三源与具体联合验证计划](../batches/research-20261228-0350-layout-feasibility-rank-and-topology.md)。仅历史反例与归档接口核对，无新实测、不更改原优先级与既有返工状态。


## 07:20 研究补证，保留原状态/优先级
实际旧输入四点位移1e-8、tol1e-9，返回4个超限却maxResidual=0与全零residuals（四舍五入掩盖）。原始双精度比较、报告有效数字足够；分别记录约束几何残差和移动量，同步source/plan版本/真实成员，未取屏幕像素只作数据层；非法/超限/预算拒绝不能当可显示通过。
[三源及真实旧反例](../batches/research-20261228-0720-projection-fit-and-residuals.md)。仅为下一次封装备料，不重复派发。


## 08:17 ORNAMENT-PLAN-1已领取
实际5h和周均100%（连续两次核实），唯一云Astra High Standard领取578/579/581。真实旧反例与研究07:20明细已核，基于最新LAYOUT树e0772e7d，真实当前构件的平面/规则轮廓及残差候选同源，固定锁点、退化、精度，七缓冲不动，生成器写回/屏幕/GPU/生产WAIT。580单独真实相邻边后续，不重领，不改原优先级与产品main。


## 08:30 ORNAMENT-PLAN-1结案
第25套 ORNAMENT-PLAN-1 独验。578/579/581限定PLAN_ONLY，根107项（9+19、9+14、9+18、11+18），额外seed73宏真实signFace、79 detail真实frameT0，三锁、圆64边界、7实际CPU线层及14释放事件/二次不重，取消及布局变更旧源拒，两楼七缓冲不动。真实饰件候选可调用，几何写回/像素/GPU/生产/旧425/580接缝WAIT；不重领、不变优先级和主线。
[报告](../batches/ornament-plan-1-packaging-20261228-0830.md)

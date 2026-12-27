# VW-578｜虚拟装饰面的平面拟合与可编辑预览

状态：READY（所有者指派）；P2。
## 来源
Sofien Bouaziz, Mario Deuss, Yuliy Schwartzburg, Thibaut Weise, Mark Pauly (2012), Shape-Up: Shaping Discrete Geometry with Projections, Computer Graphics Forum 31(5):1657–1667, DOI 10.1111/j.1467-8659.2012.03171.x. EPFL 原文：https://infoscience.epfl.ch/record/183433/files/shapeup.pdf#page=1 。§2、3与局限：局部形状投影和最小二乘折中适合装饰几何的可见编辑；不保证全局最优、自相交检测或拓扑变更，不能冒充工程/碰撞合法性。
## 实际任务
对真实游戏装饰件可证的平面轮廓取样，制作原创非物理外观编辑的平面拟合投影；仅在独立显示副本操作，保留已选固定点和几何来源。不能改变原有墙门、碰撞、结构。
## 验收
至少两个真实装饰角色，原样无需变化、编辑后显示结果在容差内；共线/退化/不可满足拒绝，前后原源不变，交真实几何和截图/WAIT。
## 交付边界
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。优先仓内真实 city/district、grammar、bake、render、app 与真实 Three r180 加载器 `tools/vw138_three_loader.mjs`，非测试模拟。当前任务只作虚拟装饰与展示、后续自由建造前置，原始权威只读，不改实战、碰撞、结构、角色能力，不做现实工程/武器或物理损伤。使用实际可获得的源；三层独立候选不在main不能冒充。独立纯文本patch、新增预览/模块/文档、基线/候选tree、SHA256与字节、实际输入输出及复跑命令，真截图才叫像素证据，软件CPU/GPU/实机分列，无环境标WAIT_INPUT。禁止推产品main、远端分支/PR、自行派代理或外联，由所有者确认发送回执。

## 2026-12-26 23:46 独立复验失败专项返工（REVISE，已指派Helium）
实际失败：projectPointsToBestPlane([[0,0,0],[1,0,0],[1,1,1],[0,1,0]],{fixedIndices:[0,1,2,3]}) 输出不共面原值但maxResidual=0。
验收边界：不能以忽略固定点方式报零误差；不共面全锁冲突明确拒绝或标不满足、量化真实残差；合法平面/自由点/边界输入性能和原始虚拟装饰数据保留。
本轮必须先复现上面旧失败，再改最小有效范围，按 [HELIUM-SELF-CHECK.md](../HELIUM-SELF-CHECK.md) 完成真实正例、原反例和至少3个独立适用新旧反例、联合入口或诚实WAIT_INPUT，保留预先期望与实际结果。交回精确原件 SHA/字节、基线/候选tree、补丁、真实测试命令。不得更换原反例使其假绿，不改生产或擅自推main；默认优先复用原已回JS候选，不重造独立假校验器。

## 2026-12-28 01:20 E组新增实际复验（REVISE）
真实立面锁前三非共线点，第四自由点z+.2m，明明存在平面却拒绝。优先判断固定点可行性，再投影自由点。 保留6/6原测；见[三源与五项新反例](../batches/research-20261228-0120-required-layout-and-projection.md)。积累共同封装，不重复派、不增加编号、不推main。

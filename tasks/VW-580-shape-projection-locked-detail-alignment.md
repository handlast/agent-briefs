# VW-580｜自由装饰编辑中的接缝对齐与固定端点

状态：READY（所有者指派）；P2。
## 来源
Sofien Bouaziz, Mario Deuss, Yuliy Schwartzburg, Thibaut Weise, Mark Pauly (2012), Shape-Up: Shaping Discrete Geometry with Projections, Computer Graphics Forum 31(5):1657–1667, DOI 10.1111/j.1467-8659.2012.03171.x. EPFL 原文：https://infoscience.epfl.ch/record/183433/files/shapeup.pdf#page=1 。§2、3与局限：局部形状投影和最小二乘折中适合装饰几何的可见编辑；不保证全局最优、自相交检测或拓扑变更，不能冒充工程/碰撞合法性。
## 实际任务
对真实独立虚拟装饰端点/轮廓，在玩家移动显示设计控制点时仅调整允许变化的装饰副本，固定端点保持。只处理美术拼接，不做结构支撑或实战，避免单个楼型特例。
## 验收
不同建筑真实装饰成员、镜像实例、固定点冲突、原样恢复；可见拼接前后，禁偷偷移动非选对象或声称实际门洞变化。
## 交付边界
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。优先仓内真实 city/district、grammar、bake、render、app 与真实 Three r180 加载器 `tools/vw138_three_loader.mjs`，非测试模拟。当前任务只作虚拟装饰与展示、后续自由建造前置，原始权威只读，不改实战、碰撞、结构、角色能力，不做现实工程/武器或物理损伤。使用实际可获得的源；三层独立候选不在main不能冒充。独立纯文本patch、新增预览/模块/文档、基线/候选tree、SHA256与字节、实际输入输出及复跑命令，真截图才叫像素证据，软件CPU/GPU/实机分列，无环境标WAIT_INPUT。禁止推产品main、远端分支/PR、自行派代理或外联，由所有者确认发送回执。

## 2026-12-26 23:46 独立复验失败专项返工（REVISE，已指派Helium）
实际失败：alignDecorationSeam([[0,0],[1,1]],[0,[NaN,0]]) 返回aligned=[[NaN,0],[NaN,1]]（JSON null）。
验收边界：非有限输入、非整数/重复或无效索引拒绝且原候选不变；检查固定端点不变、合法独立虚拟装饰编辑、跨对象不串联。
本轮必须先复现上面旧失败，再改最小有效范围，按 [HELIUM-SELF-CHECK.md](../HELIUM-SELF-CHECK.md) 完成真实正例、原反例和至少3个独立适用新旧反例、联合入口或诚实WAIT_INPUT，保留预先期望与实际结果。交回精确原件 SHA/字节、基线/候选tree、补丁、真实测试命令。不得更换原反例使其假绿，不改生产或擅自推main；默认优先复用原已回JS候选，不重造独立假校验器。


## 2026-12-28 03:50 共同封装前置补证（未新派发）
显式连接关系绑定真实当前成员引用、实际局部点索引与锁状态；仅调整选中的自由端点，拒跨源同名键、固定端点冲突、NaN、缺索引及无定义连接，原样保留。当前旧修复仍待同源联合验收，不改状态。 详[三源与具体联合验证计划](../batches/research-20261228-0350-layout-feasibility-rank-and-topology.md)。仅历史反例与归档接口核对，无新实测、不更改原优先级与既有返工状态。

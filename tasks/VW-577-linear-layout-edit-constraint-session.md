# VW-577｜连续编辑的约束会话与锁定边界

状态：READY（所有者指派）；P2。
## 来源
Greg J. Badros, Alan Borning, Peter J. Stuckey (2001), The Cassowary Linear Arithmetic Constraint Solving Algorithm, ACM TOCHI 8(4):267–306, DOI 10.1145/504704.504705. 作者稿：https://people.eng.unimelb.edu.au/pstuckey/papers/cassowary-tochi.pdf#page=1 。借鉴增量线性等式/不等式与必需/软偏好层次；仅限虚拟建造布局，非物理结构求解。
## 实际任务
在真实生成器能表达的有限线性外观布局参数上复用可选约束会话：拖动建议值、更改软偏好及取消，保留玩家锁定项和最后一次合法输入，更新实际可见布局数据。不是重写通用solver或游戏实战。
## 验收
实际两楼，连续有效/无解/恢复，比较每次独立重生成结果；无效输入不遗留pending，不允许隐式改动用户锁定值；展示前后几何或明确兼容域WAIT。
## 交付边界
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。优先仓内真实 city/district、grammar、bake、render、app 与真实 Three r180 加载器 `tools/vw138_three_loader.mjs`，非测试模拟。当前任务只作虚拟装饰与展示、后续自由建造前置，原始权威只读，不改实战、碰撞、结构、角色能力，不做现实工程/武器或物理损伤。使用实际可获得的源；三层独立候选不在main不能冒充。独立纯文本patch、新增预览/模块/文档、基线/候选tree、SHA256与字节、实际输入输出及复跑命令，真截图才叫像素证据，软件CPU/GPU/实机分列，无环境标WAIT_INPUT。禁止推产品main、远端分支/PR、自行派代理或外联，由所有者确认发送回执。

## 2026-12-26 23:46 独立复验失败专项返工（REVISE，已指派Helium）
实际失败：createConstraintSession初始totalWidth10,leftMargin1,rightMargin1，先propose({leftMargin:2})，再lock('leftMargin')，undo后锁定leftMargin被改回1。
验收边界：锁定后旧历史冲突必须可识别，不得无提示改锁定值；按明确约定拒绝或先合法解除锁定，再处理redo；拒未知字段、无效提案不保留pending。
本轮必须先复现上面旧失败，再改最小有效范围，按 [HELIUM-SELF-CHECK.md](../HELIUM-SELF-CHECK.md) 完成真实正例、原反例和至少3个独立适用新旧反例、联合入口或诚实WAIT_INPUT，保留预先期望与实际结果。交回精确原件 SHA/字节、基线/候选tree、补丁、真实测试命令。不得更换原反例使其假绿，不改生产或擅自推main；默认优先复用原已回JS候选，不重造独立假校验器。

## 2026-12-28 01:20 E组新增实际复验（REVISE）
缺右边距仍创建会话，propose后cancelPending仍修改。复用已有事务接口，锁定旧例保留。 保留6/6原测；见[三源与五项新反例](../batches/research-20261228-0120-required-layout-and-projection.md)。积累共同封装，不重复派、不增加编号、不推main。


## 2026-12-28 03:20 共同封装准备（未新派发）
REVISE不变：保持旧锁定冲突与最新缺边距/cancel真实反例。复用可验证编辑会话，合法提交与锁状态独立，取消恢复上次合法proposal，失败不移历史。不增加非真实约束支持。 [三源与候选复验矩阵](../batches/research-20261228-0320-appearance-history-reversible-state.md)。


## 07:11 LAYOUT-EDIT-1 已领取
真18%周31%，唯一Astra High Standard最后一小片，576/577原各8正12反过；三真实seed上 .6W+.6W仍误通过、缺rightMargin仍建会话、取消不恢复。只做绑定当前真实建筑/立面规划包络的可行开间与锁定/预览/取消事务，软偏好不限制自由玩家，真实生成器写回未支持则WAIT。不重复领，不扩大578–581，不变优先级/主线，终态独验。


## 07:20 LAYOUT-EDIT-1结案
第24套 LAYOUT-EDIT-1 根独验。576/577仅PLAN_ONLY；78项、真实seed67 macro nw_01宽15.4245五间2.7349、71 detail ne_01宽14.6616七间1.8088；左右硬边界、实际世界导引点、取消/旧版本/锁后undo拒、解锁撤销重做，同楼和另一楼七缓冲不动。生成器写回/完整玩家实际建造/屏幕/GPU/旧425/生产WAIT。原件各8正12反过但硬可行/缺字段/cancel反例真实。原优先级及整体状态保持；不重复领。实际5h8%周30%，停止新高模等待正常刷新。
[报告](../batches/layout-edit-1-packaging-20261228-0720.md)

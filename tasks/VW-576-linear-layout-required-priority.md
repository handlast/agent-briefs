# VW-576｜真实建筑参数的必需约束与可选软偏好

状态：READY（所有者指派）；P2。
## 来源
Greg J. Badros, Alan Borning, Peter J. Stuckey (2001), The Cassowary Linear Arithmetic Constraint Solving Algorithm, ACM TOCHI 8(4):267–306, DOI 10.1145/504704.504705. 作者稿：https://people.eng.unimelb.edu.au/pstuckey/papers/cassowary-tochi.pdf#page=1 。借鉴增量线性等式/不等式与必需/软偏好层次；仅限虚拟建造布局，非物理结构求解。
## 实际任务
从实际城市生成器的一个合法外观布局参数集提取有限线性关系（例如虚拟立面开间、留边、左右对齐），分别列真实必需边界与用户装饰偏好；做独立可执行预览，冲突时只放弃软偏好。区别181的输入范围表，不自称实现全部Cassowary。
## 验收
实际两楼配置、某个软偏好与必需边界冲突、两条必需互斥显式拒绝、相同优先级稳定；交真实输入、合法输出及可运行页面/诚实WAIT。
## 交付边界
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。优先仓内真实 city/district、grammar、bake、render、app 与真实 Three r180 加载器 `tools/vw138_three_loader.mjs`，非测试模拟。当前任务只作虚拟装饰与展示、后续自由建造前置，原始权威只读，不改实战、碰撞、结构、角色能力，不做现实工程/武器或物理损伤。使用实际可获得的源；三层独立候选不在main不能冒充。独立纯文本patch、新增预览/模块/文档、基线/候选tree、SHA256与字节、实际输入输出及复跑命令，真截图才叫像素证据，软件CPU/GPU/实机分列，无环境标WAIT_INPUT。禁止推产品main、远端分支/PR、自行派代理或外联，由所有者确认发送回执。

## 2026-12-27 17:20 实际扩大样本与研究补充
#228给真实区域尺寸上下界、对齐、整体尺寸约束的研究线索。新651仅有限实际立面消费；这里保留硬约束冲突明确不可行，软偏好才可松动。 详[1200栋实际生成与三源](../batches/research-20261227-1720-constrained-facade-variation.md)。原验收/优先级不变。

## 2026-12-28 01:20 E组新增实际复验（REVISE）
实际三seed要求两边距各0.6W却ok、剩余宽负。校验联合硬条件及正整数开间、正开间宽。 保留6/6原测；见[三源与五项新反例](../batches/research-20261228-0120-required-layout-and-projection.md)。积累共同封装，不重复派、不增加编号、不推main。


## 2026-12-28 03:50 共同封装前置补证（未新派发）
在有限线性合法域先枚举真实支持的正整数开间 n，并对 L+R+n*b=W、正宽和原上下界逐项联合验证。求解成功和软偏好得分均不能代替可行性；明确区分边界合法/无解，锁定与取消不改当前记录。Phase I 只作思想参考，不引入新求解依赖。 详[三源与具体联合验证计划](../batches/research-20261228-0350-layout-feasibility-rank-and-topology.md)。仅历史反例与归档接口核对，无新实测、不更改原优先级与既有返工状态。

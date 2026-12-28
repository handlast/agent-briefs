# VW-676｜聚落地块用途组合与公共空间分配

状态：PARTIAL，优先级 P1。本批明确授权 Helium 范围内准备，非产品实现。

## 实际工作
Helium可立即准备。读真实planDistrict(11/23/47)地块、真实archetype和664当前用途目录；整理共享用途数据（住宅、沿街店、集市/小广场、公共绿地、家庭庭院、菜园/果园），与风格/地形/seed分离；按地块面积/相邻关系/临街位置配置权重及最低可用空间，不能用标签宣称已经出现建筑或农田。区分街区混合用途配置与单体明确用途，复用663/664，不重复道路生成、楼体或经济系统。优先可消费源记录+实际平地最小探针；无法通过真实公共规划接口时停在有证据的方案，非平地与实际用途几何等待631。
验收：3个真实seed下统计分配与实际地块匹配；同一seed改变用途配置只改明确对象、不偷偷变种子；从可步行连接推出候选公共空间。负例重复地块、无路边缘、不可用用途、错误面积/用途枚举、源ID、同一地块矛盾归属、无地块、未接真实配置。

## 已有研究与事实
复用 [11:05地形路网](../batches/research-20261228-1105-terrain-organic-street-source.md)、[11:20共享表面](../batches/research-20261228-1120-road-terrain-shared-source.md)、[11:25独验](../batches/helium-terrain-r2-twelve-intake-20261228-1125.md) 及631/Lipp2011、Emilien2012的既有证据；不是新增论文或已实现功能。

## 共同边界与交付
精确产品基线 handlast/vector-world c24d267347167d932f0bc8b84139ff7ddfd53852 / tree 031f1e56c44b5c59385326641c1f3e8a7841e388，或明确声明实际已获授权的可逆候选累积树。仅虚构游戏普通场景与建造/生活玩法准备；以实际现有向量几何、公共地形/路网、稳定构件/地块ID及现有命令为事实，不能另建生成器、重复工具、编造输入来源或用合成数据充当真实体验。种子、风格、地形、路网、用途独立，自动生成遵循美术规则，玩家编辑不受审美约束。现有默认场景保持等价。只读或独立纯文本patch与报告、精确树/SHA256/bytes、复跑命令、真实原始数据、至少5正8反（缺真实输入时明确减为研究证据/WAIT，不冒充）及适用历史失败回归，联合真实入口尽可能；使用[自测合同](../HELIUM-SELF-CHECK.md)与现有测试框架。原生GPU、实际游戏、联机/玩家访问未验均 WAIT_INPUT。不得写生产main、推远端分支/PR、擅自外联/自派代理；只交所有者授权回执。严禁同时重领在途任务。

## 11:50 研究增量（原号，不重复领取）
原始固定30lot只覆盖五类且render给每块都建楼；优先真实规划中显式公共空地/建造地块、合法候选不足即报告而非强填。原池0–9999 seed转写未见违规，不能把备用风险当当前bug。 [三源与真实源码取证](../batches/research-20261228-1150-settlement-purpose-open-space.md)。

## 2026-12-28 12:18 独验：PARTIAL
真实11/23/47×30用途数据可保，分别公共绿地2/4/2、市场3/1/2；但11与4294967307用途逐项相同，假地块/任意sourceRef可过；seed11标public_green的sw_01实际generateBuilding仍334件含core。仅离线用途数据PARTIAL；实地表/非建造地块和同源规划消费者待631。 [两批11项对照](../batches/helium-settlement-eleven-independent-review-20261228-1218.md)。

## 12:20 所有者明确继续派发（原号接入前置）
最优先：sw_01绿地须真实不生成334楼件且有地表，邻楼道路不变；真实消费者最小切片。 [本批六包](../batches/helium-real-settlement-consumer-prep-20261228-1220.md)；[三源研究](../batches/research-20261228-1220-semantic-ground-geometry-consumption.md)。状态保持，不重复领在途任务。

## 13:20–26 三封回执根独验
实际跳过一栋获0件，但只有地表描述、非真实bake；两方案没带root seed，28/29原邻楼件数变；原PARTIAL，须用真正seed及共享地表。 [18份独立复验](../batches/helium-terrain-twin-and-visual-eighteen-review-20261228-1320.md)，原编号/旧有效结果/优先级保留。新候选未通过的不可视为已封装；无真实浏览器/GPU/生产证据保持WAIT，不重复首版。

## 13:50 三源与实源补证（原号）
优先强化真seed、实际地表消费者与29邻楼完整不变，避免真绿地仅描述；沿原12:20返工，不做新校验器。 [三源与真实取数](../batches/research-20261228-1350-vegetation-actual-placement.md)。原优先级/状态保留，不重复领取在途，缺真实区域仍WAIT。

## 2026-12-28 15:06 根独验新回执
真实seed11 sw_01 334→0，29/29邻楼完整构件记录一致，根seed错误修复；实际ground仍descriptor无真实渲染/烘焙消费，PARTIAL，下一步复用GROUND-STREET-1真实地表。 [独验报告](../batches/helium-rev2-eight-and-mirror-selection-review-20261228-1506.md)。保持可证范围，原工具/主线不改，不重复任务。

## 16:20 三源与真实地表/邻楼显示增量
[真实三seed同高重叠100%、实际邻楼aCol与色键证据](../batches/research-20261228-1620-ground-ownership-and-adjacent-color.md)。复用GROUND-STREET-1与现有渲染域，真实地表分配/共用身份，不用叠面或假区域；保留真实邻楼记录和色键。若实际地表角色/接口未支持，诚实WAIT。原编号、状态、优先级及已指派范围不变。


## 17:27｜实际增量补证
四矩形面积证据复现，但仍描述且NaN高程通过，沿 GROUND-STREET-1 实际地表消费；不新增校验工具。 [复核](../batches/helium-four-sun-ground-revision-independent-review-20261228-1727.md)。 原优先级、旧通过范围与既有在途保持，不重复认领，不改main。


## 19:00｜用户试玩实际反馈任务
[Helium 无网格与真实材质七包](../batches/helium-gridless-and-material-quality-20261228-1900.md)。按本编号对应原范围，真实消费者、8正12反/联合6正8反；原优先级、已验范围、依赖保留，重复已领跳过。Sol当前虚影/无网格与另一显示绑定在途，不写现有品级app，不推main。


## 19:43｜旧四件返修独验
[原测试34/34与真实反例 ](../batches/helium-sun-and-shared-surface-rev2-review-20261228-1943.md)。独立精确树/回退，原已验范围不擦除，尚未实证范围保持；不重新派现有整合任务。

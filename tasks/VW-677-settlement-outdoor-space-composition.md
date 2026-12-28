# VW-677｜庭院、菜园与街景的共享构件组合规则

状态：REVISE，优先级 P1。本批明确授权 Helium 范围内准备，非产品实现。

## 实际工作
Helium可立即准备。复用VW-167植被/街景、132、已有真实树木/围栏/地面/路径构件以及633–635/636手动放置；在实际地块边缘及现有平地源采集可表达对象，提出庭院/菜地/树荫/围墙/露台等通用组合，使用同一放置、尺寸和厚度接口，不为每个风格写独立路径。不能为补齐图片伪造植被或把场景装饰当实际地块/实体编辑。分清候选配方和真正实际bake构件，缺材料/部件按671标缺口。非平地落地等待674。
验收：从3个真实地块实际采集及可用构件组合，材质/尺寸通用、独立随机流，旧路和原楼成员不变，单件编辑可回退。负例跨地块/与墙重叠、阻门、摆在水面、错误宿主、非法尺寸、重复ID、假材质、偏移错源等。

## 已有研究与事实
复用 [11:05地形路网](../batches/research-20261228-1105-terrain-organic-street-source.md)、[11:20共享表面](../batches/research-20261228-1120-road-terrain-shared-source.md)、[11:25独验](../batches/helium-terrain-r2-twelve-intake-20261228-1125.md) 及631/Lipp2011、Emilien2012的既有证据；不是新增论文或已实现功能。

## 共同边界与交付
精确产品基线 handlast/vector-world c24d267347167d932f0bc8b84139ff7ddfd53852 / tree 031f1e56c44b5c59385326641c1f3e8a7841e388，或明确声明实际已获授权的可逆候选累积树。仅虚构游戏普通场景与建造/生活玩法准备；以实际现有向量几何、公共地形/路网、稳定构件/地块ID及现有命令为事实，不能另建生成器、重复工具、编造输入来源或用合成数据充当真实体验。种子、风格、地形、路网、用途独立，自动生成遵循美术规则，玩家编辑不受审美约束。现有默认场景保持等价。只读或独立纯文本patch与报告、精确树/SHA256/bytes、复跑命令、真实原始数据、至少5正8反（缺真实输入时明确减为研究证据/WAIT，不冒充）及适用历史失败回归，联合真实入口尽可能；使用[自测合同](../HELIUM-SELF-CHECK.md)与现有测试框架。原生GPU、实际游戏、联机/玩家访问未验均 WAIT_INPUT。不得写生产main、推远端分支/PR、擅自外联/自派代理；只交所有者授权回执。严禁同时重领在途任务。

## 11:50 研究增量（原号，不重复领取）
地表先按共享真实区域划分再布树/路径/围栏，现有全域沥青和固定街树不能充当院落；依公共地块和真实几何/材质，曲线能力按已有接口。 [三源与真实源码取证](../batches/research-20261228-1150-settlement-purpose-open-space.md)。

## 2026-12-28 12:18 独验：REVISE
有共享构件候选清单，真实seed23 lot0菜园正位于已生成nw_01实心core中心(-19.6540779568,-17.2)，却ok；1000m宽深且y50的悬空样本也ok。须通过真实占用/地表/尺寸与跨源身份读现有构件，不能只验证中心点或信布尔标记。 [两批11项对照](../batches/helium-settlement-eleven-independent-review-20261228-1218.md)。

## 12:20 所有者明确继续派发（原号接入前置）
真实core中心/整件几何/垂向接触，由现有公共接口判；若无空地等676。 [本批六包](../batches/helium-real-settlement-consumer-prep-20261228-1220.md)；[三源研究](../batches/research-20261228-1220-semantic-ground-geometry-consumption.md)。状态保持，不重复领在途任务。

## 13:20–26 三封回执根独验
真实core输入时可拒，但A缺buildingParts默认[]、B coreBounds缺失及未验excludeBuilding都绕过。原REVISE。 [18份独立复验](../batches/helium-terrain-twin-and-visual-eighteen-review-20261228-1320.md)，原编号/旧有效结果/优先级保留。新候选未通过的不可视为已封装；无真实浏览器/GPU/生产证据保持WAIT，不重复首版。

## 13:50 三源与实源补证（原号）
待676真实区域，不信任缺失占用或匿名排除，放置须由同源真实地表与已有构件消费。 [三源与真实取数](../batches/research-20261228-1350-vegetation-actual-placement.md)。原优先级/状态保留，不重复领取在途，缺真实区域仍WAIT。

## 2026-12-28 15:06 根独验新回执
已拒伪造占用记录；真实seed23 nw_01 core中心普通记录拒，但通过getRealLotOccupancy(...,{excludeBuilding:true})仍错误放行，必须读取676真实共享地表及用途源，保REVISE。 [独验报告](../batches/helium-rev2-eight-and-mirror-selection-review-20261228-1506.md)。保持可证范围，原工具/主线不改，不重复任务。

## 16:20 三源与真实地表/邻楼显示增量
[真实三seed同高重叠100%、实际邻楼aCol与色键证据](../batches/research-20261228-1620-ground-ownership-and-adjacent-color.md)。复用GROUND-STREET-1与现有渲染域，真实地表分配/共用身份，不用叠面或假区域；保留真实邻楼记录和色键。若实际地表角色/接口未支持，诚实WAIT。原编号、状态、优先级及已指派范围不变。


## 17:27｜实际增量补证
旧excludeBuilding绕过已拒；实际90地块54306个合法尺寸候选全无正例，doorClearBox非真实门口方向，真正用地/共享地表缺。 [复核](../batches/helium-four-sun-ground-revision-independent-review-20261228-1727.md)。 原优先级、旧通过范围与既有在途保持，不重复认领，不改main。


## 19:00｜用户试玩实际反馈任务
[Helium 无网格与真实材质七包](../batches/helium-gridless-and-material-quality-20261228-1900.md)。按本编号对应原范围，真实消费者、8正12反/联合6正8反；原优先级、已验范围、依赖保留，重复已领跳过。Sol当前虚影/无网格与另一显示绑定在途，不写现有品级app，不推main。


## 19:43｜旧四件返修独验
[原测试34/34与真实反例 ](../batches/helium-sun-and-shared-surface-rev2-review-20261228-1943.md)。独立精确树/回退，原已验范围不擦除，尚未实证范围保持；不重新派现有整合任务。

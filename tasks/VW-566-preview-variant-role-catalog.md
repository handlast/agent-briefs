# VW-566｜可选建筑外观方案目录

状态：READY（仅所有者指派后领取），优先级 P2；独立预览实现，不等其他候选。

## 来源
OpenUSD 官方教程 Authoring Variants，24.08 版本：https://openusd.org/24.08/tut_authoring_variants.html 。借鉴备选方案、局部覆盖强弱顺序、编辑层与合成导出分离；不引入USD依赖或照搬其完整优先级规则。

## 工作
从实际 TOKYO_PALETTES、CITY_ROLE_SEM 与真实生成器的角色输出建立可读选项目录，按适用角色显示可用/不可用。创建两个自主配色方案，每个实际预览两种楼型且保留原结构、ID与所有洞口；与543的随机选择/用户锁定分开，本项确定性目录。

## 验收
真实角色覆盖率、未知材质拒绝、不同建筑同一规则、无可选方案保持原样；交两楼A/B可见图、目录及可运行入口，禁止仅定几种无关颜色的假模型。

## 共同约束与交付
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。从实际 `web/tw-buildings/city/district.mjs:planDistrict`、`grammar.mjs:generateBuilding` 与 `bake.mjs:bakeSector` 获取真实成员、缓冲；使用 seed11 和至少另一真实楼作例。已有 VW425/R3 可作为静态来源门禁，不能把复验报告当实际新画面。若需要不同实际源，报告其路径、hash及运行命令；缺输入标 WAIT_INPUT。三层独立候选不在main且不得凭空假设可用。
独立新增 `web/tw-buildings/research/vw-566/`（用实际编号替换ID）及必要独立测试/文档，不改生产核心、现有工具、真实游戏权威或碰撞；不涉及现实工程/武器、不自行派代理、不推main/建远端分支/PR。只有浏览器真实采集才称像素证据；软件WebGL不是原生GPU。完整独立纯文本patch、精确基线/候选tree、SHA256、字节、实际命令、实际来源、结果与未测项；可视化成果用实际截图或可运行预览，不用合成数据冒充真实产物。若条件不足则真实部分交付+WAIT_INPUT。每项独立交回，所有者手动确认发邮件。

## 2026-12-27 10:24 Dot 独立复验：PARTIAL
固定 c24d267 实际基线，原件SHA/字节、独立候选tree及单件正反应用均吻合；10组原测试脚本在真实Node24/Three r180全部通过，但独立探针结果如下。5类方案、原角色调色有用，未改角色/几何；未修改成员与poly共享可变引用，不能宣称独立可编辑副本。 保留已证核心，针对本反例最小范围返工，以真正独立来源和实际消费复跑，不重开新编号、不以自报通过为验收。 浏览器/GPU/生产入口均WAIT_INPUT，不改main。

## 2026-12-27 10:50 R2独立验收（PARTIAL）
PARTIAL：part.poly/origin/z已不共享，但输出paletteColors、spec、instances仍与原对象同一可变引用，需快照/所有权边界（不能改原楼）。保留角色换色。
九份R2原件和报告10/10字节/SHA、9/9独立基线树及反向应用、原自测9/9（真实Node24/Three r180）；7个不涉及grammar的联合树 c38cec3a791957cc14b0cd4a3072291c58ace912，另加588八件 ea193a5ee2251f43c30411468aed345c936c6a7b；590不能直接共同应用，grammar.mjs:222冲突。保留旧反例真实修复及合法核心，独立定向4 REVISE、5 PARTIAL；GPU/浏览器/生产WAIT。
详见[本批精准返工](../batches/helium-rework-r2-20261227-1050.md)。保留已证部分，不重写、不认定生产通过。


## 2026-12-28 03:20 共同封装准备（未新派发）
PARTIAL不变：真实角色目录及实际候选方案可保留；旧paletteColors/spec/instances别名不代表独立快照。仅支持明确数据复制，与ENGINE角色色/局部覆盖同源，真实两楼改方案/改返回值/清除恢复，检查原楼与非目标不变。 [三源与候选复验矩阵](../batches/research-20261228-0320-appearance-history-reversible-state.md)。


## 2026-12-28 06:20 已验A2接口下的历史准备（非新派发）
目录仅展开当前真实可选角色/静态RGB，未具真实原子组前不直接批量写；返回palette/spec/instances独立或只读普通数据。两真实楼可作为B-HISTORY消费场景，不复制另一套写口。 [三源与实际待执行序列](../batches/research-20261228-0620-appearance-history-transition-tests.md)。本轮仅接口与历史证据核对，无新实测、旧状态/优先级保持。


## 06:48 VARIANT-ROLE-1 已领取
唯一云 Astra High Standard，实际5h43%周35% credits0；566原8正12反已复跑、旧别名已由本次原件修，基于B-HISTORY实际当前角色与线性RGB/唯一写者，限制单次2–32件，整楼超限诚实报告。只做静态显示，待独立复验，不重复领或改原优先级/生产main。


## 06:58 VARIANT-ROLE-1结案
第22套 VARIANT-ROLE-1 已根独验：566限定静态PARTIAL，47项及额外seed47 all/53 detail，413/322个适用件如实报告超限，显式组72/48顶点，仅颜色变化、撤销重做七数组精确。原8正12反通过，旧深拷贝修复保留，旧扩展字段和当前性缺口通过真实当前源规避。2–32件，64组既有容量；全楼/GPU/生产/旧425 WAIT。不重领，优先级不变。
[报告](../batches/variant-role-1-packaging-20261228-0658.md)

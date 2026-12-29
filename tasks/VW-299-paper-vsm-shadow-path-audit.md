# VW-299｜论文拆解：实际街景投影阴影链路与锯齿来源审计

状态：READY（Helium；论文研究第16批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：William Donnelly, Andrew Lauritzen (2006), *Variance Shadow Maps*, I3D 2006, pp. 161–165，DOI [10.1145/1111411.1111440](https://doi.org/10.1145/1111411.1111440)，[Waterloo发表目录](https://cgl.uwaterloo.ca/publication.html)，[I3D会议](https://users.cs.northwestern.edu/~bgooch/i3d06/papers.htm)。借鉴用可过滤的深度统计量近似投影阴影的覆盖比例，减轻采样锯齿；与VW-260～267的环境遮蔽、VW-284～291的低频环境光互补，不是无误差遮挡或真实全局光照。合法阅读、原创推导与自制样本，不复制受保护图文/源码。

只读查明正式和独立展示入口中阴影深度图、光视角投影、偏移、分辨率、采样、过滤、动态更新的真实消费者；分别标记实际投影、贴图材质线、AO和假光。以现有合法建筑外观和自制室内固定场景记录阴影边缘误差来源，可用观测记录，不替换生产；没有可复跑输入写WAIT_INPUT。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

## 12:44 所有者派发画面表现学习批（复用原号）
实际近远景定位已存在的深度图投影阴影质量，复用真实参数和原有AO，配609，不另起渲染器。 [六包与公开资料](../batches/helium-visual-lookdev-learning-20261228-1244.md)。原优先级/验收状态不变，已有在途跳过，未证真屏幕保持WAIT，不碰生产。

## 13:20–26 三封回执根独验
新数组事务不兼容真uniform；三seed90楼实际阴影盒及18次CPU烘焙研究见同轮三源。当前证据明确非像素。 [18份独立复验](../batches/helium-terrain-twin-and-visual-eighteen-review-20261228-1320.md)，原编号/旧有效结果/优先级保留。新候选未通过的不可视为已封装；无真实浏览器/GPU/生产证据保持WAIT，不重复首版。

## 2026-12-28 14:07 LOOKDEV-1 独立归档
原深度图实际正逆切换和屏幕确认，仍为体块阴影，未实现VSM/原生GPU计时；原阴影细节研究保留，非全完成。 [已验归档](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/LOOKDEV-1)，[根验收报告](../batches/lookdev-1-packaging-20261228-1407.md)。只虚构静态显示，保留原编号，不重复派发已验范围，不改产品main。

## 2026-12-28 14:44 用户指定阴影主线（Helium 增量）
复用现有深度图、LOOKDEV-1 和 VW-609；按[两项真实街道阴影前置与验收合同](../batches/shadow-street-1-prep-20261228-1444.md)处理本号，原在途优先，不重复开工具；无浏览器/GPU证据保持WAIT。当前不改生产，不靠楼名/种子/相机名做特例。

## 2026-12-28 14:50｜浏览器环境阻塞处理
所有者允许先交真实可执行离线增量，实际屏幕留WAIT_INPUT；Dot已有独立软件WebGL2，接手实际截图。随件固定真实入口、依赖、seed、相机、尺寸、A/B/A命令、预期画面。原自测合同和真实消费者不变，禁止假截图或自报GPU。[三源和交接](../batches/research-20261228-1450-webgl2-capability-handoff.md)。

## 16:50｜正上方真实退化反例
三 seed 真实建筑盒，原影图 [0,1,0] 时 U/V 皆零、深度全0而所有值有限。沿原修复任务补稳定非共线投影基及正常路径回归，不能以轻微更改光方向或假AO解决。[已复跑的三源与数值](../batches/research-20261228-1650-shadow-direction-degeneracy.md)。原优先级和在途不变。

## 17:06｜真实返回的独立复核：候选 REVISE
49/49，三组软件WebGL2同机位A/B/A恢复，真实新增600盒；但关闭 props/geo 后真实新投影图逐字节不变（即使同预设重烘焙），正上方退化未修，且部分细部完全在旧盒内虚占预算。按原任务修有效来源、稳定投影基、真实树冠轮廓和预算去冗余；不重复发新编号、不改产品main。 [复跑与反例](../batches/vw299-shadow-real-consumer-independent-review-20261228-1706.md)。


## 17:16｜五件独立回执复核
另一路只读审计件未知role错误接受、世界texel固定；不替代实际影图来源，沿17:06 REVISE。 [精确复跑报告](../batches/helium-five-visual-prep-independent-review-20261228-1716.md)。不重复派发、新开编号或改产品main。


## 17:27｜实际增量补证
四件main回执共享正上方投影CPU有限修复真三seed 0→27819/27753/27997，正常昼暮六图逐字相同；极大有限向量仍退化，另路线显隐投影待修。 [复核](../batches/helium-four-sun-ground-revision-independent-review-20261228-1727.md)。 原优先级、旧通过范围与既有在途保持，不重复认领，不改main。


## 19:43｜旧四件返修独验
[原测试34/34与真实反例 ](../batches/helium-sun-and-shared-surface-rev2-review-20261228-1943.md)。独立精确树/回退，原已验范围不擦除，尚未实证范围保持；不重新派现有整合任务。


## 2026-12-29 04:20 P3→P1（沿既有F组，不重复领取）
最新CREATIVE-SOUND-1真实浏览器：7原材质画面组6537手建像素样本0响应动态影图，1847被遮挡候选点同样0；同一真实几何临时标准材质正控制506/506响应，真实阴影平台可用。见[完整独立复跑与7项验收](../batches/research-20261229-0420-creative-dynamic-shadow-receiver.md)。明确静态城市影图和玩家动态接收缺口；优先既有负责人真实消费者定向返工，不降低先前已验范围、不重造阴影工具、不自动合main，不因旗标/GL0假通过。


## 2026-12-29 10:00｜所有者指定材质主线优先
[实际材质专项12条验收与分工](../batches/helium-material-first-20261229-1000.md)。沿本编号尚未解决的真实范围，保留已证原件、旧反例、已领取与WAIT；Helium仅做前置定向返修/证据，Neon联合消费范围已给用户提示词，待真实启动确认，避免重复整合。无新VW号，不改产品main。


## 2026-12-29 15:38｜玩家体验原号优先队列
[具体证据、范围与验收](../batches/helium-p012-playability-priority-20261229-1538.md)。保留原状态/P级/既有负责人；只在真实输入明确且无人领时领取，已领取增量转原负责人，P2人工；不重复M材质/G拖绘、共用验收器，不改产品main。

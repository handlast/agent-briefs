# VW-306｜论文拆解：都市实时投影边缘、漏光及成本独立A/B门禁

状态：READY（Helium；论文研究第16批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：William Donnelly, Andrew Lauritzen (2006), *Variance Shadow Maps*, I3D 2006, pp. 161–165，DOI [10.1145/1111411.1111440](https://doi.org/10.1145/1111411.1111440)，[Waterloo发表目录](https://cgl.uwaterloo.ca/publication.html)，[I3D会议](https://users.cs.northwestern.edu/~bgooch/i3d06/papers.htm)。借鉴用可过滤的深度统计量近似投影阴影的覆盖比例，减轻采样锯齿；与VW-260～267的环境遮蔽、VW-284～291的低频环境光互补，不是无误差遮挡或真实全局光照。合法阅读、原创推导与自制样本，不复制受保护图文/源码。

用自建办公窗框、近远建筑、窄街、家具室内四类场景；固定光源、材质、几何、曝光和相机，比较常规深度图、逐样本参考、独立双矩候选；测可见区域误差、假亮假暗、移动相机闪烁、内存、更新CPU/GPU成本与A/B/A可回退。区分画面阴影和眼睛/碰撞权威；若未接真实场景或无法原生GPU测试则WAIT_INPUT，不套用论文收益。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

## 2026-12-28 14:44 用户指定阴影主线（Helium 增量）
复用现有深度图、LOOKDEV-1 和 VW-609；按[两项真实街道阴影前置与验收合同](../batches/shadow-street-1-prep-20261228-1444.md)处理本号，原在途优先，不重复开工具；无浏览器/GPU证据保持WAIT。当前不改生产，不靠楼名/种子/相机名做特例。

## 16:50｜共享原影图坐标基验收
三 seed 正上方/近正上方/普通预设实际深度与投影范围，零/非有限输入不得改旧状态，真实屏幕单独验收。[已复跑的三源与数值](../batches/research-20261228-1650-shadow-direction-degeneracy.md)。不创建独立算法平台，不重复原任务。

## 17:06｜独验进度
三组真实软件 WebGL2 A1/B/A2 逐像素恢复，发现 299 的关闭设施投影残留、共线太阳方向和预算浪费；[候选独立复跑](../batches/vw299-shadow-real-consumer-independent-review-20261228-1706.md)。原真实屏幕合同保留，修订前停止其余耗时图，原生GPU/生产仍 WAIT。


## 17:27｜实际增量补证
实际六个普通方向原图精确一致，正上方三seed恢复；极大有限输入反例待修，不替代真实屏幕/GPU验收。 [复核](../batches/helium-four-sun-ground-revision-independent-review-20261228-1727.md)。 原优先级、旧通过范围与既有在途保持，不重复认领，不改main。


## 19:43｜旧四件返修独验
[原测试34/34与真实反例 ](../batches/helium-sun-and-shared-surface-rev2-review-20261228-1943.md)。独立精确树/回退，原已验范围不擦除，尚未实证范围保持；不重新派现有整合任务。

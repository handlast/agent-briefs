# VW-223｜论文拆解：沿方向场追踪干路支路的最小算法

状态：READY（Helium；论文研究第06批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他回执。论文：Guoning Chen, Gregory Esch, Peter Wonka, Pascal Müller, Eugene Zhang (2008), *Interactive Procedural Street Modeling*, ACM Transactions on Graphics 27(3), Article 103, DOI [10.1145/1360612.1360702](https://doi.org/10.1145/1360612.1360702)，[作者研究页](https://www2.cs.uh.edu/~chengu/Publications/streetModeling/street_modeling.html)，[ASU研究记录](https://experts.azregents.edu/en/publications/interactive-procedural-street-modeling-2/)。借鉴用连续方向场引导道路图生成及编辑，不将程序化图当现实东京道路或实际可通行状态。合法读文，原创转述、测试与实现，不复制受保护原文、图或代码。

原创纯离线追踪，使用自建方向场/起点和明确步进规则，分别形成主方向/次方向候选道路中心线；检测低幅/奇点、方向符号翻转、边界、短路径、闭环和过近重复。用直线、解析圆弧、障碍绕行、不同步长做可复跑误差与终止对照，严格记录失败路径，避免随机无限增殖。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例及未测项，论文事实与本引擎工程推论分开。只用自制或已有授权参考数据，既有现实地图、实战碰撞、物理、眼睛与权威源只读，不改生产，不推产品、不建远端分支/PR/自行派代理。没有真实输入写WAIT_INPUT；分批4–10项一封汇总回执，各编号独立补丁和哈希，仍遵守原人工发送确认。

## 2026-12-28 11:05 地形和道路新要求（原号增量）
已有方向场追踪内核只能做候选；准备同一真实地形版本、主/支路层级与拓扑调整入口，混合方向和曲线示例必须从实际中心线几何抽取；不只旋转原网格。等待673/465实际公共源，原状态不升。 [实际取证和三源调研](../batches/research-20261228-1105-terrain-organic-street-source.md)

## 2026-12-28 11:25 根复核：REVISE
原13/13。传入heightSource:()=>NaN仍ATTACHED（未调用/核真实source）；有限坐标[-1e308,0]→[1e308,0]得Infinity长度仍ok。保留类别和有限常规折线度量，只对真实有版本高程消费者取样；无依赖WAIT，有限结果/重复ID/方向测试修实。 [两批原件审查](../batches/helium-terrain-r2-twelve-intake-20261228-1125.md)

## 2026-12-28 11:53 rev2 独验：REVISE
14/14原测；旧NaN高度/单段溢出已修。实际673 seed11和17的两个回调拼成连续街段仍ATTACHED，二段合计1e308+1e308返回Infinity。优先公共地形源身份/version和交点同高，实际调用使用一份源；不要另写检查器。 [共同复核](../batches/helium-terrain-seven-rev2-independent-review-20261228-1153.md)。

## 2026-12-28 12:18 独验：REVISE
旧非有限采样/长度拒；两个不同真673源接于(2,0)，两段均ATTACHED，却端点高程-1.252017356与-1.836571102，约0.585m断层。新候选只是单线检查，缺真实共享sourceId/完整版本及连续路图；前版可保，停独立重写。 [两批11项对照](../batches/helium-settlement-eleven-independent-review-20261228-1218.md)。

## 12:20 所有者明确继续派发（原号接入前置）
只做同源路段实际接头与端点连续，使用已返673；保持真实路图依赖。 [本批六包](../batches/helium-real-settlement-consumer-prep-20261228-1220.md)；[三源研究](../batches/research-20261228-1220-semantic-ground-geometry-consumption.md)。状态保持，不重复领在途任务。

## 13:20–26 三封回执根独验
A伪source+零长段仍ok；B forged source与自报回调仍ok。真实坡地WAIT，由当前同源街段包处理。 [18份独立复验](../batches/helium-terrain-twin-and-visual-eighteen-review-20261228-1320.md)，原编号/旧有效结果/优先级保留。新候选未通过的不可视为已封装；无真实浏览器/GPU/生产证据保持WAIT，不重复首版。

## 13:30 GROUND-STREET-1 有限PARTIAL（已入仓）
原真实直段接入共享地表并通过13测试、独立文字seed17点/484三角；[根验收](../batches/ground-street-1-packaging-20261228-1330.md)。不重复领取已验切片；完整世界风格/街区路网/路边地块和UI、GPU待验，原优先级不变。

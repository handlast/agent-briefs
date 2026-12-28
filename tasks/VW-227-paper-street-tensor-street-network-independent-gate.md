# VW-227｜论文拆解：城市道路生成的独立质量与性能验收

状态：READY（Helium；论文研究第06批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他回执。论文：Guoning Chen, Gregory Esch, Peter Wonka, Pascal Müller, Eugene Zhang (2008), *Interactive Procedural Street Modeling*, ACM Transactions on Graphics 27(3), Article 103, DOI [10.1145/1360612.1360702](https://doi.org/10.1145/1360612.1360702)，[作者研究页](https://www2.cs.uh.edu/~chengu/Publications/streetModeling/street_modeling.html)，[ASU研究记录](https://experts.azregents.edu/en/publications/interactive-procedural-street-modeling-2/)。借鉴用连续方向场引导道路图生成及编辑，不将程序化图当现实东京道路或实际可通行状态。合法读文，原创转述、测试与实现，不复制受保护原文、图或代码。

自建多风格小型街区及多个种子，固定随机数、障碍和输入边界，独立检查道路图连通、闭合地块、几何相交漏检、方向场追踪收敛、无权重逃过约束、最小服务连接、编辑前后稳定性和预算。输出几何原始数据、可独立计算的指标、实际CPU p50/p95/max与失败案例；视觉图仅辅助，自报可达/截图不能证明实际玩法，不将论文建模时长当本项目性能。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例及未测项，论文事实与本引擎工程推论分开。只用自制或已有授权参考数据，既有现实地图、实战碰撞、物理、眼睛与权威源只读，不改生产，不推产品、不建远端分支/PR/自行派代理。没有真实输入写WAIT_INPUT；分批4–10项一封汇总回执，各编号独立补丁和哈希，仍遵守原人工发送确认。

## 2026-12-28 11:05 地形和道路新要求（原号增量）
按同seed横竖格网/混合有机、平/丘陵四组合做实际源、方向分布、节点度数、T/Y、断头路、高差、共边/地表缝、旧平地A/B/A；真实浏览器及实际几何而非标签，生产WAIT。 [实际取证和三源调研](../batches/research-20261228-1105-terrain-organic-street-source.md)

## 2026-12-28 11:25 根复核：REVISE
原13/13。仅2个端节点加双向重复同一边被计为2条，使平均度2、断头比例0（实际独立无向一边平均度1、断头比例1）；保留非重复边的方位熵及高差诊断，重复边和源拓扑验证复用224，不能以合成有机小样当真实地图指标。 [两批原件审查](../batches/helium-terrain-r2-twelve-intake-20261228-1125.md)

## 2026-12-28 11:53 rev2 独验：PARTIAL
14/14原测；A↔B重复原例已修，edgeCount=1 duplicateEdgeCount=1 meanDegree=1 deadEndRatio=1；可保留有限无向图指标内核。空ID及极端高差Infinity接纳，按真实坐标范围及224共同图合同收口；未消费实际非格网道路，只PARTIAL、无需再造指标工具。 [共同复核](../batches/helium-terrain-seven-rev2-independent-review-20261228-1153.md)。

## 2026-12-28 12:18 独验：PARTIAL
双向重复旧修，但合法不同边(a|b,c)与(a,b|c)同键，实际2边被算1边、重复1；此备选比旧JSON无歧义键退化，不替换旧PARTIAL。 [两批11项对照](../batches/helium-settlement-eleven-independent-review-20261228-1218.md)。

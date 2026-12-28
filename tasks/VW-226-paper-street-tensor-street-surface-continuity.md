# VW-226｜论文拆解：道路图到可解释接缝的表面草稿

状态：READY（Helium；论文研究第06批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他回执。论文：Guoning Chen, Gregory Esch, Peter Wonka, Pascal Müller, Eugene Zhang (2008), *Interactive Procedural Street Modeling*, ACM Transactions on Graphics 27(3), Article 103, DOI [10.1145/1360612.1360702](https://doi.org/10.1145/1360612.1360702)，[作者研究页](https://www2.cs.uh.edu/~chengu/Publications/streetModeling/street_modeling.html)，[ASU研究记录](https://experts.azregents.edu/en/publications/interactive-procedural-street-modeling-2/)。借鉴用连续方向场引导道路图生成及编辑，不将程序化图当现实东京道路或实际可通行状态。合法读文，原创转述、测试与实现，不复制受保护原文、图或代码。

独立自建路段和路口几何，按道路边缘偏移、转角相接与全体边界给出车道/步道铺面候选；核查凹角、尖角、斜交、多路交汇、宽度变化、地块越界、道路表面裂隙重叠和人行道连续性，输出面积/共边/边界误差。来源有道路等级宽度仅作游戏示例，不声称真实交通规范或可驾驶/碰撞。与225独立，不改生产。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例及未测项，论文事实与本引擎工程推论分开。只用自制或已有授权参考数据，既有现实地图、实战碰撞、物理、眼睛与权威源只读，不改生产，不推产品、不建远端分支/PR/自行派代理。没有真实输入写WAIT_INPUT；分批4–10项一封汇总回执，各编号独立补丁和哈希，仍遵守原人工发送确认。

## 2026-12-28 11:05 地形和道路新要求（原号增量）
街面、步道、路缘、标线和静态街景位置均用同一可追溯边及高程值，非零高度真实网格，拒单个恒定ROAD_Y；不做现实道路工程，缺真实地表/图WAIT。 [实际取证和三源调研](../batches/research-20261228-1105-terrain-organic-street-source.md)

## 2026-12-28 11:25 根复核：PARTIAL
原13/13；真实seed23、30地块、buildStreetscape 137 parts、asphalt top0、sidewalk top0.16、20路灯y0.16均重现。可作为旧平地来源审计保留，不是地形生成/非平铺面/真实调用入口成功，连接建议仍WAIT，暂不独立封装。 [两批原件审查](../batches/helium-terrain-r2-twelve-intake-20261228-1125.md)

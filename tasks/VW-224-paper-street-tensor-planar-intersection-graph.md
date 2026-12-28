# VW-224｜论文拆解：道路中心线相交后的图拓扑整理

状态：READY（Helium；论文研究第06批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他回执。论文：Guoning Chen, Gregory Esch, Peter Wonka, Pascal Müller, Eugene Zhang (2008), *Interactive Procedural Street Modeling*, ACM Transactions on Graphics 27(3), Article 103, DOI [10.1145/1360612.1360702](https://doi.org/10.1145/1360612.1360702)，[作者研究页](https://www2.cs.uh.edu/~chengu/Publications/streetModeling/street_modeling.html)，[ASU研究记录](https://experts.azregents.edu/en/publications/interactive-procedural-street-modeling-2/)。借鉴用连续方向场引导道路图生成及编辑，不将程序化图当现实东京道路或实际可通行状态。合法读文，原创转述、测试与实现，不复制受保护原文、图或代码。

从自建二维中心线生成显式节点边图，精确处理 T/Y/X 交叉、端点贴近、近共线、重叠和重复路段，分级道路ID、单边通行建议与交点连接只做拓扑草稿。分层桥/隧道的投影相交不能误连，缺高度标 UNKNOWN；独立全对枚举 oracle 核验实际边数节点数、连通分量和闭合路径，不改真实碰撞或导航。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例及未测项，论文事实与本引擎工程推论分开。只用自制或已有授权参考数据，既有现实地图、实战碰撞、物理、眼睛与权威源只读，不改生产，不推产品、不建远端分支/PR/自行派代理。没有真实输入写WAIT_INPUT；分批4–10项一封汇总回执，各编号独立补丁和哈希，仍遵守原人工发送确认。

## 2026-12-28 11:05 地形和道路新要求（原号增量）
增量仅处理存在的真实图节点与三维高程关联；T/Y、死路、回路允许，投影交叉但高度层不同不虚接。沿旧接口扩，不新造图工具，等待输入。 [实际取证和三源调研](../batches/research-20261228-1105-terrain-organic-street-source.md)

## 2026-12-28 11:25 根复核：REVISE
原13/13。有交点(a0→b10高度渐变)在x=1真实高度1，与另一边高度1，应同层却用两整边中点5/1判错层放行；T点未分段和两不同ID同坐标零长边均ok。保留结构化边key，必须按实际交点插值与明确拓扑关系，T/Y/端点/共线和零长反例修复；不伪造桥层。 [两批原件审查](../batches/helium-terrain-r2-twelve-intake-20261228-1125.md)

## 2026-12-28 11:53 rev2 独验：REVISE
16/16原测；交点插值、未分T、零长度旧反例修。实际同一两连通分量（其一明确plannedIsland）仅颠倒节点输入顺序，由PASS变UNPLANNED_ISLAND_COMPONENT；两身份同坐标路端且未共享节点仍可标planned通过。需要稳定主分量/明确岛身份和同层共端点拓扑，不假定第一个分量。有限数溢出边仍通过；不再重复出独立校验器。 [共同复核](../batches/helium-terrain-seven-rev2-independent-review-20261228-1153.md)。

## 2026-12-28 12:18 独验：REVISE
真实交点参数修复可保；同层共线重叠(0,0)-(4,0)与(2,0)-(6,0)仍ok collinear，独立路对不等完整拓扑；前版也有岛顺序问题，统一图上解决。 [两批11项对照](../batches/helium-settlement-eleven-independent-review-20261228-1218.md)。

## 12:20 所有者明确继续派发（原号接入前置）
与223同图验证相交/共端/共线，保留实际道路身份，禁止只做另一对线检查器。 [本批六包](../batches/helium-real-settlement-consumer-prep-20261228-1220.md)；[三源研究](../batches/research-20261228-1220-semantic-ground-geometry-consumption.md)。状态保持，不重复领在途任务。

## 13:20–26 三封回执根独验
两变体各自真测试通过但无实际坡地街图消费；保已过拓扑辅助，不以独立校验器升级。原REVISE。 [18份独立复验](../batches/helium-terrain-twin-and-visual-eighteen-review-20261228-1320.md)，原编号/旧有效结果/优先级保留。新候选未通过的不可视为已封装；无真实浏览器/GPU/生产证据保持WAIT，不重复首版。

# VW-233｜论文拆解：简化显示网格的材质与构件映射合同

状态：READY（Helium；论文研究第07批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Michael Garland, Paul S. Heckbert (1997), *Surface Simplification Using Quadric Error Metrics*, SIGGRAPH '97, pp. 209–216, DOI [10.1145/258734.258849](https://doi.org/10.1145/258734.258849)，[作者研究页](https://mgarland.org/research/quadrics.html)，[作者论文](https://mgarland.org/files/papers/quadrics.pdf)。借鉴通过局部二次型几何误差选择逐步顶点收缩，生成显示精度近似；本文允许改变拓扑，故引擎必须额外禁止破坏门窗、材质边界和各构件身份。仅适用于研究显示副本，既不替代真实向量实体，也不补出不存在的细节。只读合法来源，原创转述，不复制受保护图文/代码。

独立离线夹具：保留材料角色、UV缝、原始向量构件ID和输出三角面的可追溯关系，模拟简化前后同点材质查找、不同材质边界、窗口与墙骨架、重复实例及翻转面。不能用显示三角形替代实战碰撞/破坏/眼睛权威，也不把1997原论文几何度量当作完整纹理保真算法。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、原始数据、环境和未测项。区分论文事实与工程附加约束；仅静态显示网格研究，不改生产、实战碰撞/物理、眼睛权威、现有地图，不推产品/建远端分支/PR/自派代理。缺真实输入标WAIT_INPUT。每批4–10项可一次汇总回执，各编号独立补丁及哈希，按原人工发送确认。

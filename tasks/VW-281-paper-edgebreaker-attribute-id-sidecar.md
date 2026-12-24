# VW-281｜论文拆解：几何属性与构件身份原样恢复的旁路合同

状态：READY（Helium；论文研究第13批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Jarek Rossignac (1999), *Edgebreaker: Connectivity Compression for Triangle Meshes*, IEEE Transactions on Visualization and Computer Graphics, 5(1), 47–61, DOI [10.1109/2945.764870](https://doi.org/10.1109/2945.764870)，[Georgia Tech 作者项目](https://faculty.cc.gatech.edu/~jarek/edgebreaker/)，[公开作者报告](https://faculty.cc.gatech.edu/~jarek/papers/EdgeBreaker.pdf)。 借鉴将相邻面之间的连接关系编码，减少需要反复存储的索引；连接关系保真与顶点位置/属性压缩是不同问题。仅研究静态显示副本，不替换向量权威、物理或眼睛。合法阅读、原创转述和自制样本，不复制受保护图文/源码。

研究顶点/三角编号置换时位置、方向、UV、颜色、材质和构件ID如何复原。设计只供离线实验的明确版本映射表；完全按原字节恢复浮点、负零及离散属性，不在这批做有损量化。对不连续UV、同点不同法线、材质共享边以及重复实例测字节和映射开销；保持眼睛与原始实体身份只读。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

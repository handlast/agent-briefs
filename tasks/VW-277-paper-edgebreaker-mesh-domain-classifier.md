# VW-277｜论文拆解：连通性压缩适用网格的分类与反例

状态：READY（Helium；论文研究第13批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Jarek Rossignac (1999), *Edgebreaker: Connectivity Compression for Triangle Meshes*, IEEE Transactions on Visualization and Computer Graphics, 5(1), 47–61, DOI [10.1109/2945.764870](https://doi.org/10.1109/2945.764870)，[Georgia Tech 作者项目](https://faculty.cc.gatech.edu/~jarek/edgebreaker/)，[公开作者报告](https://faculty.cc.gatech.edu/~jarek/papers/EdgeBreaker.pdf)。 借鉴将相邻面之间的连接关系编码，减少需要反复存储的索引；连接关系保真与顶点位置/属性压缩是不同问题。仅研究静态显示副本，不替换向量权威、物理或眼睛。合法阅读、原创转述和自制样本，不复制受保护图文/源码。

建立原创拓扑检查器：按有向边统计相邻三角、连通分量、顶点扇区、边界环和 Euler 特征 V−E+F；区分闭合简单曲面、开口薄片、多洞、多分量和非流形。门窗开口、独立薄板、两片共一点、重复三角与反向绕序为自制反例；不通过者明确走原格式候选，不自动焊接不同身份顶点。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

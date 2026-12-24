# VW-283｜论文拆解：静态建筑网格无损压缩的真实收益独立基准

状态：READY（Helium；论文研究第13批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Jarek Rossignac (1999), *Edgebreaker: Connectivity Compression for Triangle Meshes*, IEEE Transactions on Visualization and Computer Graphics, 5(1), 47–61, DOI [10.1109/2945.764870](https://doi.org/10.1109/2945.764870)，[Georgia Tech 作者项目](https://faculty.cc.gatech.edu/~jarek/edgebreaker/)，[公开作者报告](https://faculty.cc.gatech.edu/~jarek/papers/EdgeBreaker.pdf)。 借鉴将相邻面之间的连接关系编码，减少需要反复存储的索引；连接关系保真与顶点位置/属性压缩是不同问题。仅研究静态显示副本，不替换向量权威、物理或眼睛。合法阅读、原创转述和自制样本，不复制受保护图文/源码。

自制固定种子小型网格、多栋建筑外观副本与许多独立小组件，以原索引+属性、通用无损压缩、原创拓扑事件编码候选对比包含头部及映射的实际总字节、压缩/解码ms、峰值内存、首次加载和重复加载；独立核查恢复后的原索引、属性、ID与不适用网格备用路径。报告小包亏损和实际瓶颈；无真实浏览器测量/原生GPU写WAIT_INPUT，不用原论文数字代替本项目。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

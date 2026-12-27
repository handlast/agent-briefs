# VW-282｜论文拆解：分块数据的边界检验、成本上限与安全回退

状态：READY（Helium；论文研究第13批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Jarek Rossignac (1999), *Edgebreaker: Connectivity Compression for Triangle Meshes*, IEEE Transactions on Visualization and Computer Graphics, 5(1), 47–61, DOI [10.1109/2945.764870](https://doi.org/10.1109/2945.764870)，[Georgia Tech 作者项目](https://faculty.cc.gatech.edu/~jarek/edgebreaker/)，[公开作者报告](https://faculty.cc.gatech.edu/~jarek/papers/EdgeBreaker.pdf)。 借鉴将相邻面之间的连接关系编码，减少需要反复存储的索引；连接关系保真与顶点位置/属性压缩是不同问题。仅研究静态显示副本，不替换向量权威、物理或眼睛。合法阅读、原创转述和自制样本，不复制受保护图文/源码。

设计隔离的静态显示数据包，头部声明版本、长度、计数、摘要与可用备用原始格式；验证未知版本、过大计数、截断、重复块、错序块和摘要不符，先验边界再分配。测试中断/重试保留已有不可变显示副本，不混用不同数据版本；记录解码工作内存与最长耗时；不改线上WS协议，也不把坏包当真实世界状态。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

## 2026-12-27 10:12 独立返工复验：PREP_REVIEWED（仅单块封解包核心）
固定 c24d267，原件 SHA/字节、独立候选树8ed0b707bc1aa06d11eb228c84556d6fd09c65ef及正反应用吻合。原随附自测真实通过。根另对wrap/unwrap执行22次非法容量/不足容量拒绝、3个合法边界往返均正确；原NaN cap已修，header digest保持。仅单块封解包，真实网络/重复块跨包顺序、整体缓存与实际引擎仍未证，不视为完整网络接入。可作为受限离线模块保留，不重复返修。

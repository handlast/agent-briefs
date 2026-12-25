# VW-307｜论文拆解：建筑几何编译中的浮点符号判断实际链路审查

状态：READY（Helium；论文研究第17批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Jonathan Richard Shewchuk (1997), *Adaptive Precision Floating-Point Arithmetic and Fast Robust Geometric Predicates*, Discrete & Computational Geometry 18(3), 305–363，DOI [10.1007/PL00009321](https://doi.org/10.1007/PL00009321)，[作者项目](https://www.cs.cmu.edu/~quake/robust.html)，[出版原文](https://link.springer.com/content/pdf/10.1007/PL00009321.pdf)。借鉴先快速计算、在无法肯定符号时增加精度的办法，针对自制静态建筑轮廓和显示几何的数学判断。精确符号只是已表示数值的判断，不保证新构造坐标无误，不能修复输入量化造成的损失。合法阅读、原创推导及自制样本，不复制受保护图文/源码。

只读定位通用建筑造型、二维轮廓、显示三角化的实际方向/共面/圆内测试、容差及float32/float64/定点输入来源，标明同一数值在不同消费者是否被不同判定。制作自制近共线窗格、斜屋面细边、远处坐标平移反例，区分真实存在的误判和仅理论风险；不审查受限支撑/高度核心、不改生产。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

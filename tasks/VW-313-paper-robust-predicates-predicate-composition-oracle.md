# VW-313｜论文拆解：稳健符号组合的轮廓交叉与洞口证据门禁

状态：READY（Helium；论文研究第17批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Jonathan Richard Shewchuk (1997), *Adaptive Precision Floating-Point Arithmetic and Fast Robust Geometric Predicates*, Discrete & Computational Geometry 18(3), 305–363，DOI [10.1007/PL00009321](https://doi.org/10.1007/PL00009321)，[作者项目](https://www.cs.cmu.edu/~quake/robust.html)，[出版原文](https://link.springer.com/content/pdf/10.1007/PL00009321.pdf)。借鉴先快速计算、在无法肯定符号时增加精度的办法，针对自制静态建筑轮廓和显示几何的数学判断。精确符号只是已表示数值的判断，不保证新构造坐标无误，不能修复输入量化造成的损失。合法阅读、原创推导及自制样本，不复制受保护图文/源码。

针对自制通用建筑平面轮廓设计离线段相交、共线重叠、点在水平方向边界、洞口包含的组合判定，独立给出边界接触与真正穿越的明确区分。检验顺序反向、重复顶点、近似但非相同端点、环自交；不能用模糊容差吞掉细小合法构件或借此改变生产几何，只报告有证据的问题。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

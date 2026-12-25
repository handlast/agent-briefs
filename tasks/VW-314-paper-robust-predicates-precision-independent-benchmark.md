# VW-314｜论文拆解：自适应符号判断的跨语言等价及性能门禁

状态：READY（Helium；论文研究第17批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Jonathan Richard Shewchuk (1997), *Adaptive Precision Floating-Point Arithmetic and Fast Robust Geometric Predicates*, Discrete & Computational Geometry 18(3), 305–363，DOI [10.1007/PL00009321](https://doi.org/10.1007/PL00009321)，[作者项目](https://www.cs.cmu.edu/~quake/robust.html)，[出版原文](https://link.springer.com/content/pdf/10.1007/PL00009321.pdf)。借鉴先快速计算、在无法肯定符号时增加精度的办法，针对自制静态建筑轮廓和显示几何的数学判断。精确符号只是已表示数值的判断，不保证新构造坐标无误，不能修复输入量化造成的损失。合法阅读、原创推导及自制样本，不复制受保护图文/源码。

在隔离原型以固定随机种子和故意退化集合，比较简单浮点、始终精确以及独立自适应候选；按输入位串传递，经独立大整数/有理数真值检验符号、零、拒绝结果；统计回退率、p50/p95/p99、构建条件、最坏输入与数据转换时间。可选Python/JS/Rust已可用环境，缺环境写WAIT_INPUT；不做生产重写或声称Rust收益。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

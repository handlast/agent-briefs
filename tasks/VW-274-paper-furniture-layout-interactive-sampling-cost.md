# VW-274｜论文拆解：家具方案生成的可取消任务与成本上界

状态：READY（Helium；论文研究第12批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Paul Merrell, Eric Schkufza, Zeyang Li, Maneesh Agrawala, Vladlen Koltun (2011), *Interactive Furniture Layout Using Interior Design Guidelines*, ACM Transactions on Graphics 30(4), Article 87, DOI [10.1145/1964921.1964982](https://doi.org/10.1145/1964921.1964982)，[Stanford作者项目](https://graphics.stanford.edu/projects/furniture/)，[Berkeley发表页](https://graphics.berkeley.edu/papers/Merrell-IFL-2011-08/)。借鉴将布置的功能与视觉规则作为软/硬约束，采样多个布局建议并支持锁定家具。原研究的室内设计结果不直接推断都市商业/办公用途或实际游戏行走。合法阅读、原创转述和自制样本，不复制受保护图文/代码。

原创独立CPU实验，对预设对象数及关系表模拟局部代价更新 vs 全量重算，固定输入和seed检验增量评分一致、队列中止、进程取消、失效结果不覆盖用户最新锁定布局。记录实际CPU p50/p95/max、proposal数、内存，展示10/50/100件或合理规模的代价；论文硬件加速不等于本引擎实际GPU，不擅自强改生产。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

# VW-271｜论文拆解：室内视觉平衡与几何轴线的可解释软代价

状态：READY（Helium；论文研究第12批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Paul Merrell, Eric Schkufza, Zeyang Li, Maneesh Agrawala, Vladlen Koltun (2011), *Interactive Furniture Layout Using Interior Design Guidelines*, ACM Transactions on Graphics 30(4), Article 87, DOI [10.1145/1964921.1964982](https://doi.org/10.1145/1964921.1964982)，[Stanford作者项目](https://graphics.stanford.edu/projects/furniture/)，[Berkeley发表页](https://graphics.berkeley.edu/papers/Merrell-IFL-2011-08/)。借鉴将布置的功能与视觉规则作为软/硬约束，采样多个布局建议并支持锁定家具。原研究的室内设计结果不直接推断都市商业/办公用途或实际游戏行走。合法阅读、原创转述和自制样本，不复制受保护图文/代码。

原创自建矩形/不规则房间样本，用视觉占比、分布中心、主轴对齐与局部集群等中性参数刻画布局风格；分别展示办公、商铺、公共休息区等不同用途下权重变化，比较密集、全靠墙、完全对称和偏置反例。指标只是软建议，不能硬套住宅审美、违反有效净空或将低分判成几何违法；为Opus保留艺术决策空间。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

# VW-270｜论文拆解：功能组距离、朝向与关系评分

状态：READY（Helium；论文研究第12批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Paul Merrell, Eric Schkufza, Zeyang Li, Maneesh Agrawala, Vladlen Koltun (2011), *Interactive Furniture Layout Using Interior Design Guidelines*, ACM Transactions on Graphics 30(4), Article 87, DOI [10.1145/1964921.1964982](https://doi.org/10.1145/1964921.1964982)，[Stanford作者项目](https://graphics.stanford.edu/projects/furniture/)，[Berkeley发表页](https://graphics.berkeley.edu/papers/Merrell-IFL-2011-08/)。借鉴将布置的功能与视觉规则作为软/硬约束，采样多个布局建议并支持锁定家具。原研究的室内设计结果不直接推断都市商业/办公用途或实际游戏行走。合法阅读、原创转述和自制样本，不复制受保护图文/代码。

原创独立公式/小实现，将桌椅、办公工位、沙发茶几、展台货架等语义组合写成可解释相对距离/朝向/邻接区间的软代价，区分必须协同使用、可选和冲突关系；同组ID、重复关系去重、反向关系、0邻居、并排及对角反例。不能凭组合评分判定实战可达，不绑定特定家具模型。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

# VW-241｜论文拆解：动态材质与透明/UI层的历史策略

状态：READY（Helium；论文研究第08批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Lei Yang, Diego Nehab, Pedro V. Sander, Pitchaya Sitthi-amorn, Jason Lawrence, Hugues Hoppe (2009), *Amortized Supersampling*, ACM Transactions on Graphics 28(5), Article 135, DOI [10.1145/1618452.1618481](https://doi.org/10.1145/1618452.1618481)，[作者研究页](https://www.hhoppe.com/proj/supersample/)，[HKUST发表记录](https://researchportal.hkust.edu.hk/en/publications/amortized-supersampling-2/)。借鉴慢变着色的跨帧样本复用、重投影及模糊控制；并不直接修复角色位姿跳变、玩法或碰撞。合法阅读、原创转述与自制样本，不复制受保护图文/代码。

独立研究慢变与快速变化着色样本的适配边界：灯牌闪烁、透明叠层、玻璃反射、近景窗框、角色装饰、HUD用自建视觉序列；明确分层、失效标志、短历史或禁用原则与验真标准。输出时间响应延迟、拖影量和原始帧对照。默认仅慢变不透明显示层作为研究对象；不将一阶画面历史用于角色或地图权威。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、原始指标、设备与未测项；论文方法与本引擎推论分开。仅显示研究/离线/隔离探针，不改变正式渲染或权威玩法/实体/眼睛，不推产品、不建远端分支/PR/自派代理。缺真实输入明确WAIT_INPUT。每批4–10项可一次汇总回执，按原人工确认，逐项独立补丁和哈希。

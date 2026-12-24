# VW-299｜论文拆解：实际街景投影阴影链路与锯齿来源审计

状态：READY（Helium；论文研究第16批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：William Donnelly, Andrew Lauritzen (2006), *Variance Shadow Maps*, I3D 2006, pp. 161–165，DOI [10.1145/1111411.1111440](https://doi.org/10.1145/1111411.1111440)，[Waterloo发表目录](https://cgl.uwaterloo.ca/publication.html)，[I3D会议](https://users.cs.northwestern.edu/~bgooch/i3d06/papers.htm)。借鉴用可过滤的深度统计量近似投影阴影的覆盖比例，减轻采样锯齿；与VW-260～267的环境遮蔽、VW-284～291的低频环境光互补，不是无误差遮挡或真实全局光照。合法阅读、原创推导与自制样本，不复制受保护图文/源码。

只读查明正式和独立展示入口中阴影深度图、光视角投影、偏移、分辨率、采样、过滤、动态更新的真实消费者；分别标记实际投影、贴图材质线、AO和假光。以现有合法建筑外观和自制室内固定场景记录阴影边缘误差来源，可用观测记录，不替换生产；没有可复跑输入写WAIT_INPUT。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

# VW-305｜论文拆解：WebGL2双通道矩纹理能力与成本隔离探针

状态：READY（Helium；论文研究第16批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：William Donnelly, Andrew Lauritzen (2006), *Variance Shadow Maps*, I3D 2006, pp. 161–165，DOI [10.1145/1111411.1111440](https://doi.org/10.1145/1111411.1111440)，[Waterloo发表目录](https://cgl.uwaterloo.ca/publication.html)，[I3D会议](https://users.cs.northwestern.edu/~bgooch/i3d06/papers.htm)。借鉴用可过滤的深度统计量近似投影阴影的覆盖比例，减轻采样锯齿；与VW-260～267的环境遮蔽、VW-284～291的低频环境光互补，不是无误差遮挡或真实全局光照。合法阅读、原创推导与自制样本，不复制受保护图文/源码。

隔离页面尝试实际支持的浮点矩纹理渲染、过滤及多尺度路径；逐项检查创建、FBO状态、真实读回验证、纹理字节、过滤临时缓冲、更新频率及CPU提交和GPU计时能力。对普通深度贴图及多样本比较使用同分辨率、遮挡几何和相机，缺扩展/软件渲染只能报告自己的事实，合理拒绝或备用路径。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

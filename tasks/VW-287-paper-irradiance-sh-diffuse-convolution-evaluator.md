# VW-287｜论文拆解：低频漫反射卷积与法线着色公式原型

状态：READY（Helium；论文研究第14批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Ravi Ramamoorthi, Pat Hanrahan (2001), *An Efficient Representation for Irradiance Environment Maps*, SIGGRAPH 2001, pp. 497–500，DOI [10.1145/383259.383317](https://doi.org/10.1145/383259.383317)，[作者项目](https://cseweb.ucsd.edu/~ravir/papers/envmap/)，[Stanford论文](https://graphics.stanford.edu/papers/envmap/envmap.pdf)。借鉴用少量低频方向系数表示远场漫反射环境照明；这是表面填充光近似，不等价动态局部灯、真正全局光照、阴影或镜面反射。合法阅读、原创推导和自制样本，不复制受保护图文/源码。

从半球余弦加权积分出发推导各阶系数缩放，并独立设计常数、一次、二次项的评价函数。用自制高精度积分参考检查均匀场、天空地面梯度、斜向光源与窄亮源；分别报告有符号逼近误差、负值处理前后、单位与颜色通道。明确不近似镜面反射、局部投影或多次反弹。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

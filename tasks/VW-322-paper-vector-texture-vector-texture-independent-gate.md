# VW-322｜论文拆解：向量图案清晰度、资源与成本独立A/B验收

状态：READY（Helium；论文研究第18批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Zheng Qin, Michael D. McCool, Craig S. Kaplan (2008), *Precise vector textures for real-time 3D rendering*, SI3D '08, 199–206，DOI [10.1145/1342250.1342281](https://doi.org/10.1145/1342250.1342281)，[作者机构论文列表及摘要](https://cs.uwaterloo.ca/~csk/publications/)。借鉴用路径距离进行分辨率无关图案边缘采样；作者摘要限定曲率及单调分段条件，全文暂未独立取得，不把以下研究设想冒充论文原算法。只用合法资料、自制抽象图案及原创实现，不复制论文图、文本、源码或商标。

用自制图形的离线或隔离 WebGL2 样机比较普通栅格纹理+mipmap、距离/曲线候选与独立高分辨率真值，固定视角路径/亮度/分辨率，报告边缘误差、斜角覆盖、时间波动、数据/上传字节和 CPU/GPU 分开实测。缺环境写WAIT_INPUT；不得将软件渲染或论文数字冒充本机收益。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

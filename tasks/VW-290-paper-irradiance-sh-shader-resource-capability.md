# VW-290｜论文拆解：九系数着色的数据上传及隔离WebGL性能探针

状态：READY（Helium；论文研究第14批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Ravi Ramamoorthi, Pat Hanrahan (2001), *An Efficient Representation for Irradiance Environment Maps*, SIGGRAPH 2001, pp. 497–500，DOI [10.1145/383259.383317](https://doi.org/10.1145/383259.383317)，[作者项目](https://cseweb.ucsd.edu/~ravir/papers/envmap/)，[Stanford论文](https://graphics.stanford.edu/papers/envmap/envmap.pdf)。借鉴用少量低频方向系数表示远场漫反射环境照明；这是表面填充光近似，不等价动态局部灯、真正全局光照、阴影或镜面反射。合法阅读、原创推导和自制样本，不复制受保护图文/源码。

在隔离浏览器测试页比较常量环境光、9个RGB系数逐顶点/逐像素评价、同条件参考；记录 uniform 真实字节、更新次数、顶点/像素数量和绘制提交时间。若支持GPU计时，区分查询结果与CPU计时、失效标记；若软件渲染或缺能力则如实标注。自制简单表面与不同法线细分，不改正式着色器。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

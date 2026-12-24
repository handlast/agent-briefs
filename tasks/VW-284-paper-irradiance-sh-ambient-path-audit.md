# VW-284｜论文拆解：现有假光、环境光和材质消费链路审计

状态：READY（Helium；论文研究第14批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Ravi Ramamoorthi, Pat Hanrahan (2001), *An Efficient Representation for Irradiance Environment Maps*, SIGGRAPH 2001, pp. 497–500，DOI [10.1145/383259.383317](https://doi.org/10.1145/383259.383317)，[作者项目](https://cseweb.ucsd.edu/~ravir/papers/envmap/)，[Stanford论文](https://graphics.stanford.edu/papers/envmap/envmap.pdf)。借鉴用少量低频方向系数表示远场漫反射环境照明；这是表面填充光近似，不等价动态局部灯、真正全局光照、阴影或镜面反射。合法阅读、原创推导和自制样本，不复制受保护图文/源码。

只读追踪真实环境光、天空预设、材质方向、直接光与贴图着色消费者，记录实际入口、变量、颜色空间、坐标约定及测量方式。辨别只用常量底光和已有方向光的场景，找出可替换的漫反射环境项，不能把近处广告牌、窗内灯或实际遮蔽吞进同一常量。给出具体可验证适用范围和缺输入标记。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

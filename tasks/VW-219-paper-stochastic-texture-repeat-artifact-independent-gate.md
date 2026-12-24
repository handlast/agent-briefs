# VW-219｜论文拆解：都市材质抗重复的独立验收门禁

状态：READY（Helium；论文研究第05批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他回执。论文：Eric Heitz, Fabrice Neyret (2018), *High-Performance By-Example Noise using a Histogram-Preserving Blending Operator*, Proc. ACM Computer Graphics and Interactive Techniques 1(2), Article 31, DOI [10.1145/3233304](https://doi.org/10.1145/3233304)，[作者原始研究页](https://eheitzresearch.wordpress.com/722-2/)，[Inria 研究记录](https://radar.inria.fr/rapportsactivite/RA2018/maverick/bibliography.html)。核心借鉴：以小样本生成较少显露周期的随机纹理，混合时尽量保留统计特征和反差；并不适用于所有规则/结构纹理。只读合法来源、原创转述和实现，不复制受保护原文、图或代码。

自建同尺度大墙、地板、道路材质样本，固定光照/机位/表面尺度，比较重复铺贴、随机偏移、普通混合和自建统计保真候选的周期峰、色彩分布、局部反差、边界连续性、结构保留和运行成本。含真实几何缝与规则砖线负例，不能以过度模糊消灭周期峰；真实材质调用链和原生GPU无证据标 WAIT_INPUT。提交原始指标与可合法自制独立A/B图片，而非复制论文图。

交付：独立 docs/data/tools/tests 草稿与可复跑正反例，准确base/tree/SHA256、实际测量环境、方法与本引擎推论/未测项。仅独立研究或隔离探针，不改生产、物理/碰撞/实体/眼睛权威，不推产品、创建远端分支/PR或自派代理。自制/已有授权样本，禁止上传私密原材质或日志。按每批4–10项合并回执，各补丁独立，仍遵守原人工发送确认。

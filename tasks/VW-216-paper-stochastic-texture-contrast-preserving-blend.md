# VW-216｜论文拆解：多贴片混合中的反差保留公式与反例

状态：READY（Helium；论文研究第05批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他回执。论文：Eric Heitz, Fabrice Neyret (2018), *High-Performance By-Example Noise using a Histogram-Preserving Blending Operator*, Proc. ACM Computer Graphics and Interactive Techniques 1(2), Article 31, DOI [10.1145/3233304](https://doi.org/10.1145/3233304)，[作者原始研究页](https://eheitzresearch.wordpress.com/722-2/)，[Inria 研究记录](https://radar.inria.fr/rapportsactivite/RA2018/maverick/bibliography.html)。核心借鉴：以小样本生成较少显露周期的随机纹理，混合时尽量保留统计特征和反差；并不适用于所有规则/结构纹理。只读合法来源、原创转述和实现，不复制受保护原文、图或代码。

独立推导并实现线性混合与标准化后方差校正的最小对照，说明样本独立、标准差或相关性假设。用三组生成样本（独立近似正态、强相关、偏态）、权重等/不等、退化权重、分位变换后色域边界，量化均值/方差、直方图差和异常值；禁止用只匹配均值方差就宣称完整直方图保真。与215无交付依赖，自建输入参考。

交付：独立 docs/data/tools/tests 草稿与可复跑正反例，准确base/tree/SHA256、实际测量环境、方法与本引擎推论/未测项。仅独立研究或隔离探针，不改生产、物理/碰撞/实体/眼睛权威，不推产品、创建远端分支/PR或自派代理。自制/已有授权样本，禁止上传私密原材质或日志。按每批4–10项合并回执，各补丁独立，仍遵守原人工发送确认。

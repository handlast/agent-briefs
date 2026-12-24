# VW-214｜论文拆解：三角域随机贴片采样与连续坐标

状态：READY（Helium；论文研究第05批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他回执。论文：Eric Heitz, Fabrice Neyret (2018), *High-Performance By-Example Noise using a Histogram-Preserving Blending Operator*, Proc. ACM Computer Graphics and Interactive Techniques 1(2), Article 31, DOI [10.1145/3233304](https://doi.org/10.1145/3233304)，[作者原始研究页](https://eheitzresearch.wordpress.com/722-2/)，[Inria 研究记录](https://radar.inria.fr/rapportsactivite/RA2018/maverick/bibliography.html)。核心借鉴：以小样本生成较少显露周期的随机纹理，混合时尽量保留统计特征和反差；并不适用于所有规则/结构纹理。只读合法来源、原创转述和实现，不复制受保护原文、图或代码。

原创独立纯CPU草稿，以表面物理坐标和稳定seed为输入构造三角分区及三角顶点随机偏移；验证权重和为1、共享边连续，负坐标、不同块尺寸、旋转墙面、相邻构件、移动相机和非有限输入；表面坐标系应来自固定角色/面而非相机或单块重置。以两个共面构件的同世界点为参考，不改生产材质和结构。

交付：独立 docs/data/tools/tests 草稿与可复跑正反例，准确base/tree/SHA256、实际测量环境、方法与本引擎推论/未测项。仅独立研究或隔离探针，不改生产、物理/碰撞/实体/眼睛权威，不推产品、创建远端分支/PR或自派代理。自制/已有授权样本，禁止上传私密原材质或日志。按每批4–10项合并回执，各补丁独立，仍遵守原人工发送确认。

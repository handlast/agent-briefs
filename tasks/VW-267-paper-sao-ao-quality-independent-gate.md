# VW-267｜论文拆解：都市与室内接触阴影的独立画质性能门禁

状态：READY（Helium；论文研究第11批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Morgan McGuire, Michael Mara, David Luebke (2012), *Scalable Ambient Obscurance*, High Performance Graphics, pp.97–103, DOI [10.2312/EGGH/HPG12/097-103](https://doi.org/10.2312/EGGH/HPG12/097-103)，[出版机构](https://diglib.eg.org/items/8c96d57d-3df3-43da-8663-07b3ecd60dde)，[作者研究页](https://casual-effects.com/research/McGuire2012SAO/index.html)。借鉴深度预过滤、从深度重建位置/方向、受控采样成本的屏幕空间环境遮蔽；这是环境光近似，不是直接光照、全局真实光照或物理遮挡。合法阅读、原创转述与自制样本，不复制受保护图文/代码。

自制相同光照的室内桌椅、街边窗框、建筑檐口、墙角、桥下和无遮挡正负例，固定相机对比无AO、已有光场/简单参考与自建屏幕空间候选；输出原始像素样本、接触遮蔽、平面不误暗、轮廓晕影、画面边缘/不可见遮挡缺失及路径CPU/GPU证据。不要把论文7倍性能当本引擎实测；原生GPU/真实入口缺失写未测，不改游戏。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、原始测量和未测项，论文结果与本引擎推论分开。只做离线/隔离显示研究，正式渲染、碰撞/物理/实体/眼睛权威保持原状，不推产品、建远端分支/PR、自派代理。缺真实输入写WAIT_INPUT；按每批4–10项一次汇总回执，各编号独立补丁和哈希，照原人工发送确认。

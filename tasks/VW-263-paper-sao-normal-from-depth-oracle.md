# VW-263｜论文拆解：重建表面方向与深度边缘误差独立实验

状态：READY（Helium；论文研究第11批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Morgan McGuire, Michael Mara, David Luebke (2012), *Scalable Ambient Obscurance*, High Performance Graphics, pp.97–103, DOI [10.2312/EGGH/HPG12/097-103](https://doi.org/10.2312/EGGH/HPG12/097-103)，[出版机构](https://diglib.eg.org/items/8c96d57d-3df3-43da-8663-07b3ecd60dde)，[作者研究页](https://casual-effects.com/research/McGuire2012SAO/index.html)。借鉴深度预过滤、从深度重建位置/方向、受控采样成本的屏幕空间环境遮蔽；这是环境光近似，不是直接光照、全局真实光照或物理遮挡。合法阅读、原创转述与自制样本，不复制受保护图文/代码。

在自制已知平面、斜面、转角、窄窗框、前后墙遮挡边缘与法线贴图样本上，原创比较邻域深度差分与参考几何法线，处理缺失背景、深度突变、非有限值、倒置方向。区分几何显示法线和材质微法线；在不可信位置保守回退，量化角度误差、边界失败率。不要把重建结果说成后端接触真值。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、原始测量和未测项，论文结果与本引擎推论分开。只做离线/隔离显示研究，正式渲染、碰撞/物理/实体/眼睛权威保持原状，不推产品、建远端分支/PR、自派代理。缺真实输入写WAIT_INPUT；按每批4–10项一次汇总回执，各编号独立补丁和哈希，照原人工发送确认。

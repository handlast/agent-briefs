# VW-265｜论文拆解：遮蔽噪声过滤与墙边漏光/晕影反例

状态：READY（Helium；论文研究第11批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Morgan McGuire, Michael Mara, David Luebke (2012), *Scalable Ambient Obscurance*, High Performance Graphics, pp.97–103, DOI [10.2312/EGGH/HPG12/097-103](https://doi.org/10.2312/EGGH/HPG12/097-103)，[出版机构](https://diglib.eg.org/items/8c96d57d-3df3-43da-8663-07b3ecd60dde)，[作者研究页](https://casual-effects.com/research/McGuire2012SAO/index.html)。借鉴深度预过滤、从深度重建位置/方向、受控采样成本的屏幕空间环境遮蔽；这是环境光近似，不是直接光照、全局真实光照或物理遮挡。合法阅读、原创转述与自制样本，不复制受保护图文/代码。

独立自建深度/法线/遮蔽数组，比较普通模糊和深度边缘感知过滤；针对窗洞、轮廓交叠、桌边、前后墙距离、细栏杆和屏幕边缘测试暗影侵入/漏光。输出边缘误差、残留噪声与过滤成本；原遮蔽未知则不强抹，全程保留材质与显示结构；不要模糊真实几何缝来假称去网格。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、原始测量和未测项，论文结果与本引擎推论分开。只做离线/隔离显示研究，正式渲染、碰撞/物理/实体/眼睛权威保持原状，不推产品、建远端分支/PR、自派代理。缺真实输入写WAIT_INPUT；按每批4–10项一次汇总回执，各编号独立补丁和哈希，照原人工发送确认。

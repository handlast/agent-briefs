# VW-261｜论文拆解：从显示深度重建视空间位置的数学与精度

状态：READY（Helium；论文研究第11批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Morgan McGuire, Michael Mara, David Luebke (2012), *Scalable Ambient Obscurance*, High Performance Graphics, pp.97–103, DOI [10.2312/EGGH/HPG12/097-103](https://doi.org/10.2312/EGGH/HPG12/097-103)，[出版机构](https://diglib.eg.org/items/8c96d57d-3df3-43da-8663-07b3ecd60dde)，[作者研究页](https://casual-effects.com/research/McGuire2012SAO/index.html)。借鉴深度预过滤、从深度重建位置/方向、受控采样成本的屏幕空间环境遮蔽；这是环境光近似，不是直接光照、全局真实光照或物理遮挡。合法阅读、原创转述与自制样本，不复制受保护图文/代码。

原创纯CPU公式和自制测试：给定投影矩阵、像素中心与深度，重建视空间位置，覆盖透视/正交、近远平面、清屏背景、负坐标、反向深度（仅在已声明启用时）及极端量化。以解析平面/点的投影逆映射为独立参考，记录绝对/相对误差，不能把小数深度当物理坐标或直接距离，非法输入明确拒绝。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、原始测量和未测项，论文结果与本引擎推论分开。只做离线/隔离显示研究，正式渲染、碰撞/物理/实体/眼睛权威保持原状，不推产品、建远端分支/PR、自派代理。缺真实输入写WAIT_INPUT；按每批4–10项一次汇总回执，各编号独立补丁和哈希，照原人工发送确认。

# VW-266｜论文拆解：环境遮蔽缓冲预算与假光兼容合同

状态：READY（Helium；论文研究第11批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Morgan McGuire, Michael Mara, David Luebke (2012), *Scalable Ambient Obscurance*, High Performance Graphics, pp.97–103, DOI [10.2312/EGGH/HPG12/097-103](https://doi.org/10.2312/EGGH/HPG12/097-103)，[出版机构](https://diglib.eg.org/items/8c96d57d-3df3-43da-8663-07b3ecd60dde)，[作者研究页](https://casual-effects.com/research/McGuire2012SAO/index.html)。借鉴深度预过滤、从深度重建位置/方向、受控采样成本的屏幕空间环境遮蔽；这是环境光近似，不是直接光照、全局真实光照或物理遮挡。合法阅读、原创转述与自制样本，不复制受保护图文/代码。

独立隔离浏览器/数学探针，核对实际 WebGL2 能力、深度格式、目标分辨率、缓冲大小、清理、resize和回退；测试线性颜色空间下环境项与直接光/自发光的分离组合，防止窗口发光被AO错误压黑和烘焙AO重复叠乘。实际成本按分配字节、CPU和可信GPU查询分别记录，不假设计算着色器或原生设备。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、原始测量和未测项，论文结果与本引擎推论分开。只做离线/隔离显示研究，正式渲染、碰撞/物理/实体/眼睛权威保持原状，不推产品、建远端分支/PR、自派代理。缺真实输入写WAIT_INPUT；按每批4–10项一次汇总回执，各编号独立补丁和哈希，照原人工发送确认。

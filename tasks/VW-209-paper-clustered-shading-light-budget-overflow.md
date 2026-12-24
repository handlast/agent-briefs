# VW-209｜论文拆解：多灯成本封顶、重复与溢出可解释退化

状态：READY（Helium；论文研究第04批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其它回执。论文：Ola Olsson, Markus Billeter, Ulf Assarsson (2012), *Clustered Deferred and Forward Shading*, High Performance Graphics, 87–96, DOI [10.2312/EGGH/HPG12/087-096](https://doi.org/10.2312/EGGH/HPG12/087-096)，[出版机构原始研究页](https://diglib.eg.org/items/6342d4d6-5220-4376-a5c6-a153058f4a3c)，[作者机构](https://research.chalmers.se/en/publication/161725)。借鉴按视空间深度和局部空间范围组织照明列表，减少无关光源求值；不是完整真实光照、阴影或全局照明方案。只读合法来源、原创转述，不复制受保护原文、图、代码。

原创纯离线预算草稿，比较所有有效灯、按范围贡献上界排序的稳定子集、可解释的近似聚合；上限溢出必须可观察且不得静默遗漏，评估密集窗户广告牌和夜晚多灯场景的线性色彩误差、最坏分区、排序一致性与急转变化。固定预算不足时保留基准或明示降级，不把论文性能照搬成本。

交付：论文方法与本引擎推论分开，独立 docs/data/tools/tests 草稿、可复跑正反例、精确基线/tree/SHA256、测试环境与边界。无真实输入或设备写 WAIT_INPUT/未测；不将论文或软件渲染性能当原生GPU表现。不改变生产代码、物理、碰撞与眼睛权威，不推产品/建远端分支/PR/自行派代理。每批4–10项可一次汇总回执，各补丁独立，仍按原人工发送确认。

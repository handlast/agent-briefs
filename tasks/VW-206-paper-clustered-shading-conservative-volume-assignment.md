# VW-206｜论文拆解：局部光源与分区的保守相交测试

状态：READY（Helium；论文研究第04批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其它回执。论文：Ola Olsson, Markus Billeter, Ulf Assarsson (2012), *Clustered Deferred and Forward Shading*, High Performance Graphics, 87–96, DOI [10.2312/EGGH/HPG12/087-096](https://doi.org/10.2312/EGGH/HPG12/087-096)，[出版机构原始研究页](https://diglib.eg.org/items/6342d4d6-5220-4376-a5c6-a153058f4a3c)，[作者机构](https://research.chalmers.se/en/publication/161725)。借鉴按视空间深度和局部空间范围组织照明列表，减少无关光源求值；不是完整真实光照、阴影或全局照明方案。只读合法来源、原创转述，不复制受保护原文、图、代码。

独立离线初稿，把虚构街灯和橱窗有限影响半径与视空间子视锥/保守包围体相交，必要时用宽松上界避免误删，和全灯逐样点距离及几何参考核对；测试球心在分区外但范围相交、裁剪边界、灯覆盖多个层、半径零及极大值。记录误保留率而非掩盖漏灯，不做阴影/碰撞，也不依赖205输出。

交付：论文方法与本引擎推论分开，独立 docs/data/tools/tests 草稿、可复跑正反例、精确基线/tree/SHA256、测试环境与边界。无真实输入或设备写 WAIT_INPUT/未测；不将论文或软件渲染性能当原生GPU表现。不改变生产代码、物理、碰撞与眼睛权威，不推产品/建远端分支/PR/自行派代理。每批4–10项可一次汇总回执，各补丁独立，仍按原人工发送确认。

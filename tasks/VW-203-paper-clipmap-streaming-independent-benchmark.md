# VW-203｜论文拆解：大地图缓存增量的独立 A/B 性能与画质门禁

状态：READY（Helium；论文研究第03批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其它候选。源论文：Frank Losasso, Hugues Hoppe (2004), *Geometry Clipmaps: Terrain Rendering Using Nested Regular Grids*, ACM Transactions on Graphics 23(3), 769–776, DOI [10.1145/1015706.1015799](https://doi.org/10.1145/1015706.1015799)，[作者研究页](https://hhoppe.com/proj/geomclipmap/)。借鉴分辨率分层、移动窗口增量补充和连续过渡；论文面向地形高度场，不是任意三维城市或碰撞的现成方案。只读合法可访问资料、原创转述和独立实现，不复制原文、图或受保护代码。

制定/实现独立可重放离线路线（静止、直行、斜行、折返、传送、跨负坐标边界），对全窗口重填和自建增量基线分别输出采样数、生成次数、连续性/错误格点、实际CPU p50/p95/max、内存和上传请求字节；固定seed和位置序列、记录环境与原始数据，含缺层/乱序/缓存同槽错位反例。实际WebGL GPU计时需独立能力及可信证据，缺输入写WAIT_INPUT；CPU测量不当GPU/FPS。仅视图地表，保持实战实体不变。

交付：标明论文方法与本引擎推论，原创独立 docs/data/tools/tests 草稿、真实可复跑正负例、完整基线/tree/SHA256、测量环境及未测项；不得修改生产代码、推送产品、建远端分支/PR或自派代理。对现有游戏状态、碰撞、实体、眼睛等权威只读，不以渲染缓存替代。测试无法获得真实输入时明确 WAIT_INPUT。可按每批4–10项一次汇总回执，逐项独立补丁和哈希，仍遵守原发送确认。

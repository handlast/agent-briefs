# VW-294｜论文拆解：字节级差分与普通压缩的四路独立样机

状态：READY（Helium；论文研究第15批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Jeffrey C. Mogul, Fred Douglis, Anja Feldmann, Balachander Krishnamurthy (1997), *Potential Benefits of Delta Encoding and Data Compression for HTTP*, SIGCOMM 1997, pp. 181–194，DOI [10.1145/263105.263162](https://doi.org/10.1145/263105.263162)，[会议全文](https://conferences.sigcomm.org/sigcomm/1997/papers/p156.pdf)，[作者发表记录](https://research.google/pubs/potential-benefits-of-delta-encoding-and-data-compression-for-http/)。借鉴对连续版本的差分传输、普通压缩及真实操作轨迹的实证对照；HTTP原研究不能直接外推为当前游戏WebSocket收益。区别VW-046局部内存写回及VW-276～283静态网格拓扑压缩，聚焦一般展示快照的网络成本与版本完整性。合法阅读、原创转述和自制样本，不复制受保护图文/源码或私人轨迹。

对自制合法的静态和编辑版向量展示快照比较完整原始、完整无损压缩、原创通用差分、差分后无损压缩四路。固定内容并检验完全字节往返，使用独立生成的零改动、局部编辑、插入删除、重排和完全换图，计入基线ID/头部等真实总字节与编码/解码耗时。别重复VW-276至283网格拓扑编码，也不改生产协议或物理状态。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

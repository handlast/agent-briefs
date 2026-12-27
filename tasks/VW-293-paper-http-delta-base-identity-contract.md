# VW-293｜论文拆解：差分数据基线版本与接收方确认的离线合同

状态：READY（Helium；论文研究第15批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Jeffrey C. Mogul, Fred Douglis, Anja Feldmann, Balachander Krishnamurthy (1997), *Potential Benefits of Delta Encoding and Data Compression for HTTP*, SIGCOMM 1997, pp. 181–194，DOI [10.1145/263105.263162](https://doi.org/10.1145/263105.263162)，[会议全文](https://conferences.sigcomm.org/sigcomm/1997/papers/p156.pdf)，[作者发表记录](https://research.google/pubs/potential-benefits-of-delta-encoding-and-data-compression-for-http/)。借鉴对连续版本的差分传输、普通压缩及真实操作轨迹的实证对照；HTTP原研究不能直接外推为当前游戏WebSocket收益。区别VW-046局部内存写回及VW-276～283静态网格拓扑压缩，聚焦一般展示快照的网络成本与版本完整性。合法阅读、原创转述和自制样本，不复制受保护图文/源码或私人轨迹。

为自制展馆/街区显示快照草拟资源ID、epoch、编码版本、基线摘要及目标摘要的互斥校验；模拟接收端已保存的一个或多个不可变基线，只有准确匹配才能解差分。验证同ID不同内容、状态过期、重连无缓存、错版本、同长度不同字节；失败时只能请求原始完整副本或WAIT_INPUT，不覆盖权威状态，不改现有协议。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、实际原始测量和未测边界。只做离线研究、正式场景、物理/碰撞/实体/眼睛保持只读，不改生产、不推产品/建远端分支/PR/自派代理。真实接入缺输入标WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立、按原人工确认发送。

## 2026-12-27 10:12 独立返工复验：PARTIAL（旧别名问题已修）
固定c24d267，原件SHA/字节、独立tree bbffb1d981e9b7b620d9db51d83657a59e398f60与正反应用吻合，3/3原测。根直接变更调用方源Buffer和返回的Buffer后，内部正例仍返回原始demo，旧别名缺陷已修。新边界：confirmBaseline/validateDeltaHeader接受Number.MAX_SAFE_INTEGER+1的epoch；该值与MAX_SAFE_INTEGER+2在JS中相等，无法保持版本身份及单调合同。若要普遍身份门禁，统一所有epoch/codecVersion输入为安全整数明确上限或采用规范身份编码，非法值不得写状态；保留已过普通安全整数合同，独立网络接入仍WAIT_INPUT。原编号修最小边界，不重造。

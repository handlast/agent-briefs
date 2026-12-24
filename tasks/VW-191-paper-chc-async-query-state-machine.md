# VW-191｜论文拆解：异步查询队列与时间连贯性

状态：READY（Helium；论文研究第02批）。基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其它任务回执。论文：Jiří Bittner, Michael Wimmer, Harald Piringer, Werner Purgathofer (2004), *Coherent Hierarchical Culling: Hardware Occlusion Queries Made Useful*, Computer Graphics Forum 23(3), 615–624, DOI [10.1111/j.1467-8659.2004.00793.x](https://doi.org/10.1111/j.1467-8659.2004.00793.x)，[TU Wien 原始研究页](https://www.cg.tuwien.ac.at/research/publications/2004/Bittner-2004-CHC/)，[作者项目资料](https://www.cg.tuwien.ac.at/research/vr/chcull/)。关键借鉴：空间层次和时序可见性结合减少同步等待，而不降低场景权威内容。只阅读合法可访问来源，自己转述，不复制受保护原文、图或代码。

提炼论文查询延迟与利用前帧可见性减少等待的原则，原创离线状态机/模拟器（unknown/pending/visible/occluded、查询时间戳、帧/场景版本、超时和队列上限）。比较同步等待/异步保守继续的事件序列；模拟结果延迟、丢失、乱序和不可用时保守绘制。记录状态和计数，不宣称模拟延迟为真实GPU时间；不照抄伪代码。

交付：区分论文方法/本引擎推论、明确当前真实调用链和证据，原创独立草稿/工具/数据及可复跑正反例，准确base/tree/SHA256、测试边界和未测项。必要时保留WAIT_INPUT，不发布生产，不推、不建远端分支/PR、不自派代理，不替代用户已有实战碰撞等权威逻辑。可与本批其它编号一封汇总回执，各补丁独立。

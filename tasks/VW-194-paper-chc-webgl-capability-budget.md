# VW-194｜论文深化：WebGL2查询能力与成本测量合同

状态：READY（Helium；论文研究第02批）。基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其它任务回执。论文：Jiří Bittner, Michael Wimmer, Harald Piringer, Werner Purgathofer (2004), *Coherent Hierarchical Culling: Hardware Occlusion Queries Made Useful*, Computer Graphics Forum 23(3), 615–624, DOI [10.1111/j.1467-8659.2004.00793.x](https://doi.org/10.1111/j.1467-8659.2004.00793.x)，[TU Wien 原始研究页](https://www.cg.tuwien.ac.at/research/publications/2004/Bittner-2004-CHC/)，[作者项目资料](https://www.cg.tuwien.ac.at/research/vr/chcull/)。关键借鉴：空间层次和时序可见性结合减少同步等待，而不降低场景权威内容。只阅读合法可访问来源，自己转述，不复制受保护原文、图或代码。

以论文方法为来源，另查官方WebGL2规范/当前Three.js真实已锁版本，区分是否提供查询、可用性查询、结果读取、真实失效/上下文丢失；不可用时不改变画面。给查询对象池上限、避免同步读回、draw提交和真正GPU耗时分离的设计，明确硬件不可测则UNKNOWN。只离线技术合同或独立WebGL2 capability探针，不修改生产renderer，不伪装原生GPU。

交付：区分论文方法/本引擎推论、明确当前真实调用链和证据，原创独立草稿/工具/数据及可复跑正反例，准确base/tree/SHA256、测试边界和未测项。必要时保留WAIT_INPUT，不发布生产，不推、不建远端分支/PR、不自派代理，不替代用户已有实战碰撞等权威逻辑。可与本批其它编号一封汇总回执，各补丁独立。

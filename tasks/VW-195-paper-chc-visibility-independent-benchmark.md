# VW-195｜论文深化：正式场景可见性 A/B 验收和性能判据

状态：READY（Helium；论文研究第02批）。基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其它任务回执。论文：Jiří Bittner, Michael Wimmer, Harald Piringer, Werner Purgathofer (2004), *Coherent Hierarchical Culling: Hardware Occlusion Queries Made Useful*, Computer Graphics Forum 23(3), 615–624, DOI [10.1111/j.1467-8659.2004.00793.x](https://doi.org/10.1111/j.1467-8659.2004.00793.x)，[TU Wien 原始研究页](https://www.cg.tuwien.ac.at/research/publications/2004/Bittner-2004-CHC/)，[作者项目资料](https://www.cg.tuwien.ac.at/research/vr/chcull/)。关键借鉴：空间层次和时序可见性结合减少同步等待，而不降低场景权威内容。只阅读合法可访问来源，自己转述，不复制受保护原文、图或代码。

为论文方案给独立可复跑验证：同一真实城市/同机位/同帧数据，纯视锥 vs 候选遮挡调度 A/B/A，分别量可见构件集、draw、三角形、查询次数、CPU提交、真正GPU与内存、frame time p50/p95/max，误剔零容忍（像素真值仅在实际渲染可得时）。覆盖开阔道路、街谷、门洞、快速转向、镜头穿包围盒、变化后首次帧；现有生产路径不增加新诊断则WAIT_INPUT，任何未实测标灰；不能用软件GPU结果冒充Windows原生帧率。不改生产或替代172热力图。

交付：区分论文方法/本引擎推论、明确当前真实调用链和证据，原创独立草稿/工具/数据及可复跑正反例，准确base/tree/SHA256、测试边界和未测项。必要时保留WAIT_INPUT，不发布生产，不推、不建远端分支/PR、不自派代理，不替代用户已有实战碰撞等权威逻辑。可与本批其它编号一封汇总回执，各补丁独立。

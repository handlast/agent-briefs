# VW-252｜论文拆解：建筑需求到房间布局的真实接口审查

状态：READY（Helium；论文研究第10批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Paul Merrell, Eric Schkufza, Vladlen Koltun (2010), *Computer-Generated Residential Building Layouts*, ACM Transactions on Graphics 29(6), Article 181, DOI [10.1145/1866158.1866203](https://doi.org/10.1145/1866158.1866203)，[作者研究页](https://vladlen.info/publications/computer-generated-residential-building-layouts/)。借鉴先从高层需求产生建筑功能方案，再通过随机优化形成平面并生成内部结构的工作流。原研究着重住宅，现代都市办公/商住/商业需要额外约束验证，不将居住规律直接外推或声称符合建筑法规。合法阅读、原创转述和实现，不复制受保护图文、原始数据或代码。

只读当前main正式场景、TW预览、现有房间/楼层/家具和向量编译链，标出哪些输入已有房间角色/面积/邻接需求，哪些是固体壳体或实际不可达。对照论文先生成建筑功能需求后搜索布局的流程，找出可接入的中性契约而非为每种楼造特例。明确资料/独立草稿和正式运行差别，与VW178的门禁修订不重复。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例、原创数据、测试环境与未测项。原权威建筑、世界/碰撞/支撑/高度/眼睛只读，不改生产，不推产品/建远端分支/PR/自派代理；缺真实游戏输入标 WAIT_INPUT。每批4–10项可合为一次汇总回执，各编号独立补丁及哈希，保留原人工发送确认。

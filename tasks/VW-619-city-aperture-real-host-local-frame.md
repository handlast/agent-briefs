# VW-619｜实际门窗宿主与墙面局部坐标提取

状态：REVISE（北京13:40最新根独验；仅离线工具）

seed11/17真实nw_01都有gf/front/doorTransom、doorStile及plinth/lintel，实际几何位置、中心不同。使用真实构件选择与确定性局部坐标/逆变换，明确tier、face、当前宿主几何版本、边界范围；实际成员ID作为引用而不是猜类型，仅明确提供的真实宿主；同时区别可编辑局部窗口候选与整楼仍有core堵住。用真实两樓、旋转不同面、变尺寸旧引用、伪宿主/面法线/错误边界/NaN独验。与177合法尺寸规则、590生成时标签、538端点不同，输出门窗分区实际调用的host frame。

## 来源
#192 Susan Hert，[CGAL 6.2.1 2D Polygon Partitioning](https://doc.cgal.org/latest/Partition_2/index.html)，简单CCW多边形的内部不交、并集等于原域，凸分片；有洞须另外处理，非新依赖。#193 Three r180 [ShapeUtils.js](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/extras/ShapeUtils.js)，实际Earcut索引与孔序列、闭环去重复点会原地修改输入；只在真实仓库已有接口限定使用，三角化不自动保证源/合法性。#194 Angus Johnson [Clipper2 2.0.0 Overview](https://angusj.com/clipper2/Docs/Overview.htm)，2025-12-17，真实集合并/差、孔和外轮廓方向、整数范围与接触边界歧义，区别#153偏移文档；Vatti 1992 DOI10.1145/129902.129906为作者所引，原论文出版页未取得全文，不视为第4个研究。

## 共同约束与交付
固定 `c24d267347167d932f0bc8b84139ff7ddfd53852` / `031f1e56c44b5c59385326641c1f3e8a7841e388`。只做虚构游戏通用建筑编辑与静态预览，真实Three r180/district/grammar/bake的合法可调用源，不修改生产入口、权威实战/碰撞、现实工程/武器、不推main、不建远端分支、不自行派代理/外联。真实正例、至少3独立适用反例、历史失败复跑并尽可能实际联合，按[原合同](../HELIUM-SELF-CHECK.md)。交独立可应用纯文本patch、精确tree/SHA256/bytes、命令、实际输入输出、回退与限制。UI/显示像素/原生GPU等缺输入必须WAIT。所有者人工确认收件。


## 2026-12-27 11:54 独立复验
REVISE：lot/host nw_01传ne_01实际building及ne_01/gf/front/doorTransom，竟返回host nw_01。严格绑定真实building/member owner、版本，同一事实源，拒跨楼及伪造。。证据与原件见[14项复验](../batches/profile-opening-rework-20261227-1154.md)。原生GPU/UI/实战 WAIT_INPUT。


## 2026-12-27 12:10 R2 独立复验
REVISE：历史异楼已拒；同一真实lot nw_01上generateBuilding(lot,17)作为seed11输入却被接受（sourceRev 8cfa45dc001ba5fb）。真实building缺seed字段，必须从真实生成/编辑版本绑定，并拒不同seed/缺身份；不重写坐标提取。 [六项复验](../batches/profile-opening-r2-20261227-1210.md)。原生GPU/UI/实战 WAIT_INPUT。


## 2026-12-27 13:40 根独验
VW-619 REVISE：实际同 lot seed17 冒充11旧缺陷已拒 VERSION_MISMATCH；但复制同 ID 第二构件且平移+5m仍接受，sourceRev 4be1975f48a6a9f2，真实588合法 groundH8 的 lintel 被判错版本（actual8 expected5.045067926333286）。按真实可编辑来源统一明确版本及唯一构件，不以重新生成默认楼替代实际合法编辑。既有坐标核心保留。。详[20项独验](../batches/helium-20-rework-g3-20261227-1340.md)；保持真实GPU/UI/生产WAIT，不推产品main，不重复派现有号。


## 2026-12-27 13:50 三份来源与真实反例补充
按[屋顶覆盖与参数特征身份合同](../batches/research-20261227-1350-roof-coverage-feature-identity.md)中本编号的条目，保留已证功能，真实核当前生成或编辑版本和局部面属性；未满足依赖标WAIT。不重复编号，状态维持REVISE。


## 2026-12-27 19:20 真联合取证
619宿主/版本仍原号修；真实手动z中心与617单侧偏.2，657仅其后用明确锚点与源边界，不掩盖本原任务假源。 [详细报告](../batches/research-20261227-1920-tiny-glade-building-chemistry.md)。原状态不变。

## 2026-12-28 01:28 共同封装（PARTIAL）
已根独验 [HOST-PORT-SHELL-1](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/HOST-PORT-SHELL-1)，静态真当前605同源的主段单层单面成员、显示壳/锚点共同API。9正34反、根额外27真拒绝、累计及增量逆向精确；旧裸输入仅UNVERIFIED。已过部分不重领，真实物理/生产/屏幕和旧固定源WAIT。详 [结案](../batches/host-port-shell-1-packaging-20261228-0128.md)。

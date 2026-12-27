# VW-616｜凹形轮廓转换为现有凸棱柱接口

状态：PREP_REVIEWED（北京12:10 R2根验；限定离线工具待封装）

参考#192/193，现有city/bake单poly端盖扇形不能表凹面。做独立实际显示适配，简单凹形（U、L及至少一组真实生成尺寸变化的合法虚拟轮廓）转换为有限互不重叠凸片，再用真实bakeSector，不引入新库，保持宿主语义ID以及片段ID的映射。用独立面积/并集范围、凹口射线、每片凸性、旧凸片保持，禁止面积正确却重叠/漏区；不宣称完整真实墙洞/碰撞。与615前置互补，不复制旧泛三角化工具。

## 来源
#192 Susan Hert，[CGAL 6.2.1 2D Polygon Partitioning](https://doc.cgal.org/latest/Partition_2/index.html)，简单CCW多边形的内部不交、并集等于原域，凸分片；有洞须另外处理，非新依赖。#193 Three r180 [ShapeUtils.js](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/extras/ShapeUtils.js)，实际Earcut索引与孔序列、闭环去重复点会原地修改输入；只在真实仓库已有接口限定使用，三角化不自动保证源/合法性。#194 Angus Johnson [Clipper2 2.0.0 Overview](https://angusj.com/clipper2/Docs/Overview.htm)，2025-12-17，真实集合并/差、孔和外轮廓方向、整数范围与接触边界歧义，区别#153偏移文档；Vatti 1992 DOI10.1145/129902.129906为作者所引，原论文出版页未取得全文，不视为第4个研究。

## 共同约束与交付
固定 `c24d267347167d932f0bc8b84139ff7ddfd53852` / `031f1e56c44b5c59385326641c1f3e8a7841e388`。只做虚构游戏通用建筑编辑与静态预览，真实Three r180/district/grammar/bake的合法可调用源，不修改生产入口、权威实战/碰撞、现实工程/武器、不推main、不建远端分支、不自行派代理/外联。真实正例、至少3独立适用反例、历史失败复跑并尽可能实际联合，按[原合同](../HELIUM-SELF-CHECK.md)。交独立可应用纯文本patch、精确tree/SHA256/bytes、命令、实际输入输出、回退与限制。UI/显示像素/原生GPU等缺输入必须WAIT。所有者人工确认收件。


## 2026-12-27 11:54 独立复验
REVISE：有效U形但origin=[NaN,0]真实bakeConcaveParts产生NaN position。补完整棱柱变换/属性/分片身份前置，保留凹分成功路线。。证据与原件见[14项复验](../batches/profile-opening-rework-20261227-1154.md)。原生GPU/UI/实战 WAIT_INPUT。


## 2026-12-27 12:10 R2 独立复验
PREP_REVIEWED：历史NaN origin拒绝，U/L凹片真实bake有限；仅合法输入、非泛孔/任意材质。 [六项复验](../batches/profile-opening-r2-20261227-1210.md)。原生GPU/UI/实战 WAIT_INPUT。

## 2026-12-27 17:50 真样本与研究补充
#232借曲线部件参数化，653负责显示弧段合法凸片消费；复用原凹轮廓/凸片接口，不新造大范围布尔或假通行。 详[三源及实测](../batches/research-20261227-1750-window-groups-curves-corners.md)。原优先级/验收状态不变。

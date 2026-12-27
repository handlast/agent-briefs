# VW-615｜真实城市烘焙器的轮廓适用域

状态：PREP_REVIEWED（北京12:10 R2根验；限定离线工具待封装）

真实stock bakeSector对多边形面使用从顶点0展开的扇形三角；根用明确人工U形夹具[(0,0),(4,0),(4,4),(3,4),(3,1),(1,1),(1,4),(0,4)]（z[0,.2]、合法concrete）独立测：解析面积10、前盖面积19、穿空处(2,3)射线仍有2命中；真实Three r180 ShapeUtils得到6三角面积10。本项不更改原baker，做供实际编辑器调用的薄前置：有限简单CCW凸轮廓才直传；凹形/含洞送合法适配器或明确拒绝；拒自交、重复/退化边、反向、小尺度假有效，保留实际seed11/17合法原构件与七缓冲。不是重写183泛轮廓验证，目标是实际city/bake入口的域。

## 来源
#192 Susan Hert，[CGAL 6.2.1 2D Polygon Partitioning](https://doc.cgal.org/latest/Partition_2/index.html)，简单CCW多边形的内部不交、并集等于原域，凸分片；有洞须另外处理，非新依赖。#193 Three r180 [ShapeUtils.js](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/extras/ShapeUtils.js)，实际Earcut索引与孔序列、闭环去重复点会原地修改输入；只在真实仓库已有接口限定使用，三角化不自动保证源/合法性。#194 Angus Johnson [Clipper2 2.0.0 Overview](https://angusj.com/clipper2/Docs/Overview.htm)，2025-12-17，真实集合并/差、孔和外轮廓方向、整数范围与接触边界歧义，区别#153偏移文档；Vatti 1992 DOI10.1145/129902.129906为作者所引，原论文出版页未取得全文，不视为第4个研究。

## 共同约束与交付
固定 `c24d267347167d932f0bc8b84139ff7ddfd53852` / `031f1e56c44b5c59385326641c1f3e8a7841e388`。只做虚构游戏通用建筑编辑与静态预览，真实Three r180/district/grammar/bake的合法可调用源，不修改生产入口、权威实战/碰撞、现实工程/武器、不推main、不建远端分支、不自行派代理/外联。真实正例、至少3独立适用反例、历史失败复跑并尽可能实际联合，按[原合同](../HELIUM-SELF-CHECK.md)。交独立可应用纯文本patch、精确tree/SHA256/bytes、命令、实际输入输出、回退与限制。UI/显示像素/原生GPU等缺输入必须WAIT。所有者人工确认收件。


## 2026-12-27 11:54 独立复验
REVISE：五点CCW含连续共线[(0,0),(2,0),(4,0),(4,2),(0,2)]仍DIRECT_BAKE，首扇会出退化三角；holes:'fake'也直传。仅补当前门禁：非法holes/容差及退化扇形拒绝或安全规范化。。证据与原件见[14项复验](../batches/profile-opening-rework-20261227-1154.md)。原生GPU/UI/实战 WAIT_INPUT。


## 2026-12-27 12:10 R2 独立复验
PREP_REVIEWED：历史共线扇及非法holes拒绝；仅真实合法凸轮廓门禁，凹/孔路由不冒充真洞。 [六项复验](../batches/profile-opening-r2-20261227-1210.md)。原生GPU/UI/实战 WAIT_INPUT。

## 2026-12-27 17:50 真样本与研究补充
#232提示独立圆形坐标域；当前凸片适用域保持。新653仅真实有限弧饰边消费，凸片与源及边界验证，不泛化至真实拱洞。 详[三源及实测](../batches/research-20261227-1750-window-groups-curves-corners.md)。原优先级/验收状态不变。

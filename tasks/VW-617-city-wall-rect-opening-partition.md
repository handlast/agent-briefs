# VW-617｜玩家任意尺寸矩形窗门的可调用墙面分区

状态：PREP_REVIEWED（北京12:10 R2根验；限定离线工具待封装）

真实城市front立面由独立lintel/plinth/pier/frame/pane及后退整core组成。限定一个显式选定真实墙面板/宿主、局部坐标+厚度，接受一个或多个矩形开口的参数；从W减去开口并集得到不重叠、可由原bake表达的凸矩形片，开口可在端部贴边或为内部孔，不许越界/隐式挪动、零/负面积或非法重叠，填充/框另作为独立件。不是177覆盖率校验；提供实际几何生成模块和米制开口参数，不处理整楼core、角色/碰撞/破坏。真实seed11、17面板局部夹具；分析W减并集面积、体积为面积×厚度、实际洞中心射线穿局部面板，取消恢复七缓冲。

## 来源
#192 Susan Hert，[CGAL 6.2.1 2D Polygon Partitioning](https://doc.cgal.org/latest/Partition_2/index.html)，简单CCW多边形的内部不交、并集等于原域，凸分片；有洞须另外处理，非新依赖。#193 Three r180 [ShapeUtils.js](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/extras/ShapeUtils.js)，实际Earcut索引与孔序列、闭环去重复点会原地修改输入；只在真实仓库已有接口限定使用，三角化不自动保证源/合法性。#194 Angus Johnson [Clipper2 2.0.0 Overview](https://angusj.com/clipper2/Docs/Overview.htm)，2025-12-17，真实集合并/差、孔和外轮廓方向、整数范围与接触边界歧义，区别#153偏移文档；Vatti 1992 DOI10.1145/129902.129906为作者所引，原论文出版页未取得全文，不视为第4个研究。

## 共同约束与交付
固定 `c24d267347167d932f0bc8b84139ff7ddfd53852` / `031f1e56c44b5c59385326641c1f3e8a7841e388`。只做虚构游戏通用建筑编辑与静态预览，真实Three r180/district/grammar/bake的合法可调用源，不修改生产入口、权威实战/碰撞、现实工程/武器、不推main、不建远端分支、不自行派代理/外联。真实正例、至少3独立适用反例、历史失败复跑并尽可能实际联合，按[原合同](../HELIUM-SELF-CHECK.md)。交独立可应用纯文本patch、精确tree/SHA256/bytes、命令、实际输入输出、回退与限制。UI/显示像素/原生GPU等缺输入必须WAIT。所有者人工确认收件。


## 2026-12-27 11:54 独立复验
REVISE：4×3×0.4墙origin=[NaN,0]实际bake输出非有限position；补origin/role及完整真实bake入参门禁，保留矩形开口分区。。证据与原件见[14项复验](../batches/profile-opening-rework-20261227-1154.md)。原生GPU/UI/实战 WAIT_INPUT。


## 2026-12-27 12:10 R2 独立复验
PREP_REVIEWED：历史NaN origin拒绝，真实矩形洞口墙片有限，旧core不自动通行。 [六项复验](../batches/profile-opening-r2-20261227-1210.md)。原生GPU/UI/实战 WAIT_INPUT。


## 2026-12-27 19:20 真联合取证
617真实4×3厚.4、窗面积1/实11、4块、洞0交点；与材质621直接相加洞12交点。单项状态不变，由658消费并作联合反例。 [详细报告](../batches/research-20261227-1920-tiny-glade-building-chemistry.md)。原状态不变。

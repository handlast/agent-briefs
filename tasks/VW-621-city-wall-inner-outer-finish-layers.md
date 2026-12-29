# VW-621｜墙体内外不同材质的实际显示分层

状态：PREP_REVIEWED（北京12:10 R2根验；限定离线工具待封装）

实际city/bake一个part整件只能一个role/color，用户要同一墙内外、顶部不同材质。只用现有语义palette和合法有限墙片/材料输入设计非重合显示层或清晰真实面绑定：两侧材质差异不靠伪色、不开重复面、不能写回权威；真实同一墙片两侧的实际aCol/aSem，原几何轮廓、厚度、边界和member关联保持可检查；错误role/厚度、换侧、层顺序和重复提交拒。区别105室内用途配色与591色转换，本项是真实墙片的内外面/层级消费。

## 来源
#192 Susan Hert，[CGAL 6.2.1 2D Polygon Partitioning](https://doc.cgal.org/latest/Partition_2/index.html)，简单CCW多边形的内部不交、并集等于原域，凸分片；有洞须另外处理，非新依赖。#193 Three r180 [ShapeUtils.js](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/extras/ShapeUtils.js)，实际Earcut索引与孔序列、闭环去重复点会原地修改输入；只在真实仓库已有接口限定使用，三角化不自动保证源/合法性。#194 Angus Johnson [Clipper2 2.0.0 Overview](https://angusj.com/clipper2/Docs/Overview.htm)，2025-12-17，真实集合并/差、孔和外轮廓方向、整数范围与接触边界歧义，区别#153偏移文档；Vatti 1992 DOI10.1145/129902.129906为作者所引，原论文出版页未取得全文，不视为第4个研究。

## 共同约束与交付
固定 `c24d267347167d932f0bc8b84139ff7ddfd53852` / `031f1e56c44b5c59385326641c1f3e8a7841e388`。只做虚构游戏通用建筑编辑与静态预览，真实Three r180/district/grammar/bake的合法可调用源，不修改生产入口、权威实战/碰撞、现实工程/武器、不推main、不建远端分支、不自行派代理/外联。真实正例、至少3独立适用反例、历史失败复跑并尽可能实际联合，按[原合同](../HELIUM-SELF-CHECK.md)。交独立可应用纯文本patch、精确tree/SHA256/bytes、命令、实际输入输出、回退与限制。UI/显示像素/原生GPU等缺输入必须WAIT。所有者人工确认收件。


## 2026-12-27 11:54 独立复验
REVISE：origin=[NaN,0]仍生成非有限层；各闭合棱柱内部共享面不可宣称零重合面，补共享边界和实际缓冲反例，保留颜色规则。。证据与原件见[14项复验](../batches/profile-opening-rework-20261227-1154.md)。原生GPU/UI/实战 WAIT_INPUT。


## 2026-12-27 12:10 R2 独立复验
PREP_REVIEWED：历史NaN origin拒绝，明确zeroCoincidentFaces=false；sharedInterfaces仅审计，非证明去面或实际显示无闪烁。 [六项复验](../batches/profile-opening-r2-20261227-1210.md)。原生GPU/UI/实战 WAIT_INPUT。


## 2026-12-27 19:20 真联合取证
621独立分层有界可用；整面层直接加入有洞墙会变12交点，658针对共享实际剩余域而非重写原材质。 [详细报告](../batches/research-20261227-1920-tiny-glade-building-chemistry.md)。原状态不变。

## 2026-12-28 15:00 所有者增量要求
按[共同尺寸/漆面/开窗三包](../batches/architectural-proportion-paint-window-prep-20261228-1500.md)执行该编号相关范围，复用现有已验核心，不重领初版，保留原状态与优先级。缺真实浏览器按14:50交接由Dot复拍。

## 2026-12-28 15:20 三源与实际数据
[真实180栋比例、墙漆、窗节奏](../batches/research-20261228-1520-proportion-wall-paint-window-variation.md)。原编号增量；现有已验工具和默认保留，真实消费者/WAIТ分开（缺实际入口时WAIT_INPUT）。


## 2026-12-28 15:50 真实饰面与感知明度增量
[三源、原11墙色数值和真实bake/shader路径](../batches/research-20261228-1550-finish-variants-perceptual-palette.md)；不把现行paint函数/道路paint role当新漆层，使用真实可表达的饰面参数和原身份、原几何、先验A/B/A。原任务与状态不变，不重复认领或新增工具。


## 17:16｜五件独立回执复核
新饰面描述真实bake五缓冲零变化且引用可变，旧通过范围保留；新增实际面域消费待修。 [精确复跑报告](../batches/helium-five-visual-prep-independent-review-20261228-1716.md)。不重复派发、新开编号或改产品main。


## 17:20｜三源与真实材质坐标反例补证
同一墙内外实际面材质区分，描述符不算消费。新质感共同材质源、实际响应、原厚度/道路标线和几何不变。 [三源及真实取数](../batches/research-20261228-1720-material-coordinate-and-wood-response.md)。原任务号/优先级/已验范围保留，已有在途不重复、无屏幕证据仍WAIT，不改main。


## 17:27｜实际增量补证
外部开发者用表面分层描述、实际PBR通道；同墙真实面绑定且原厚度/几何不变。先用有限合法参考材检测光学，不把色卡当物理albedo。 [外部案例](../batches/ai-game-developer-workflows-20261228-1727.md)。 原优先级、旧通过范围与既有在途保持，不重复认领，不改main。


## 17:41｜所有者定向发Helium真实开发者解析
按[六包任务清单](../batches/helium-external-ai-game-developer-decomposition-20261228-1741.md)工作包 A 执行原范围增量。保留原任务优先级/状态/原已验范围，已在途不重复领；无真实前置不擅自解除。既有工具复用、仅取证/有限候选，真显示待独验、不推产品main。


## 17:50｜外部开发者工作流及实证入口
墙面材质变体真实存在/被消费/可见，而不是添加未支持字段；A/B/A几何与ID不变。 [三位开发者及真WebGL2复跑](../batches/research-20261228-1750-developer-feedback-and-real-consumer.md)。沿17:41六包，原任务状态与优先级保留，不重派、不新增工具或推main。


## 18:04｜A/B/C三包四件真实独验
真实面域反例三seed内外全部24顶点sem16且五缓冲相同；旧原验范围保留，新面域需修。 [89/89与真实隔离出图](../batches/helium-abc-material-real-consumer-independent-review-20261228-1804.md)。原范围与优先级保留，新增REVISE不冒充生产接入，不重复新增工具。


## 18:20｜三源与可玩Demo真实入口补证
[源码/真实输入与验收](../batches/research-20261228-1820-first-person-creative-feedback.md)，沿18:10原工作包，只增可区分的实际消费验收，不重领或重写原工具；原状态、依赖、优先级不变。缺实际浏览器时WAIT，Dot补测，不推产品main。


## 19:00｜用户试玩实际反馈任务
[Helium 无网格与真实材质七包](../batches/helium-gridless-and-material-quality-20261228-1900.md)。按本编号对应原范围，真实消费者、8正12反/联合6正8反；原优先级、已验范围、依赖保留，重复已领跳过。Sol当前虚影/无网格与另一显示绑定在途，不写现有品级app，不推main。


## 19:04｜虚影与真实渲染消费，继续玩家反馈
[精确联合与反例](../batches/creative-ghost-material-1-actual-review-20261228-1904.md)，限定真实材质/虚影试跑范围；用户需要更醒目、触屏、放置反馈。原已过范围及WAIT保留，Sol UI在途不重复，按19:00自身原号独立修质感，不推main。


## 2026-12-28 19:37｜新回执独验及精准调度
**最新增量 REVISE**：同一真实棱柱木材与全域wood语义覆盖的aUv不一致：faceBasis仍用旧sem；道路paint仅限制semOverride，albedoOverride=[1,0,0]实际改变aCol。必须明确材质基材与显示域，完整保护禁止覆盖的两种属性及内外套件，不让饰面覆盖真实洞。 [验收记录](../batches/helium-gridless-material-independent-review-20261228-1937.md)。 [19:37 定向工作包](../batches/helium-player-building-priority-20261228-1937.md)。不改变旧有限验收范围和产品main，不修改现有UI，与Sol地板修复不重复。

## 2026-12-28 20:35｜Sol 独验返修调度
**最新增量 PREP_REVIEWED**：C：六种world/local×all/inner/outer真实UV逐值差0；三类road override全拒；真旋转墙洞孔中心0 hit、实体2 hit，仅离线显示验收，不推main。 [复验与返工合同](../batches/helium-material-gridless-rev3-real-consumer-20261228-2035.md)。原有限可用范围保留，不推main；未真消费的范围仍WAIT。

## 2026-12-29 10:20｜真实同色材质光照和独立饰面
[三源、六件真实软件WebGL2测量与接口反例](../batches/research-20261229-1020-creative-finish-response.md)。沿本号当前边界追加真实材质差异及饰面/基材/构法分离验收，旧范围和反例保持，未支持仍WAIT；Helium仅独立准备，Neon联合范围保留。无新VW号、无重复认领或状态升级，不改产品main。


## 2026-12-29 11:20｜回执真实消费返工与材料采样实证
[两批真实复验](../batches/helium-material-craft-opening-independent-20261229-1120.md)：真实锁定砖6/8视觉尺寸缩短、非有限template仍接受；真实自定义基色被目录色覆盖。沿原号现有负责范围及依赖，保持旧优先级/状态/认领；无重复领取，不把原型当已接入，不推产品main。

## 2026-12-29 12:50｜工艺s2独立实证 REVISE
[真实定位与射线.](../batches/helium-course-real-cut-independent-20261229-1250.md) 三方向实际开洞内0命中正确，但洞上/洞下/顶端9处应实体却空；按真实二维剪裁及顶部余量回归本号原范围，不重新认领、不升状态、不推产品main。


## 2026-12-29 15:55｜构件联动与天然材质专项
按[用户方向、12项切片及真实补丁筛选](../batches/helium-contextual-composition-natural-material-20261229-1555.md)在本原号对应范围推进；[长期待办](../TODO.md)持续追踪。既有M/G/ABC/F负责人继续，不重复领取；已有有限验收保留、失败精准返工、优先级不变。不改产品main。


## 2026-12-29 16:03｜三渲二原号细切片
[六组20项具体任务与验收](../batches/helium-cel-shading-granular-20261229-1603.md)；按本编号对应的任务切片、真实依赖和原认领推进。20项是工作切片，不新编号/工具；不重复领初版、不改产品main。

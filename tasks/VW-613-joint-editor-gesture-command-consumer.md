# VW-613｜屏幕拖动到一次真实建造提交的联合消费

状态：PARTIAL，P1；22:35已实际联合封装并公开归档。单真实静态画布软件WebGL鼠标程序化交互、宽高厚度水平移动和一次事务均通过；真人、触控、大场景、原生GPU、生产仍WAIT。勿重复领取已封装子任务。

等待593/594/595/596/597/598/599的实际修订及FREEDRAW-1有权原件，复用各现有模块，不重造坐标或控制器。以真实玩家事件→选择→轴/面量→stage合法宽深→一次commit或cancel/undo的端到端链与确定性事件交错验收；明确SCXML式完整步骤边界，在真正发布后才通知回调；高频事件、重入、取消、画布重建、旧rev不修改原建筑。只针对真实编辑玩法的整合，缺依赖不得发布实现。

## 参考来源
#189 W3C [SCXML 1.0](https://www.w3.org/TR/2015/REC-scxml-20150901/)，2015-09-01，完整处理一次外部事件再处理后续事件；不引入状态机库。#190 Paul C. Bryan/Mark Nottingham (eds.), [RFC 6902 JSON Patch](https://www.rfc-editor.org/rfc/rfc6902), 2013-04；test前提、不成功的整个操作组不能被当成功；本项目本地原子性自行实现，不照搬HTTP协议。#191 Three.js r180 [WebGLGeometries.js](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/renderers/webgl/WebGLGeometries.js) 8–45/49–57，实际geometry dispose回调移除attributes和binding state且移除监听；CPU事件并非原生显存，不以重复事件直接声称双重GL删除。

## 共同交付与约束
固定产品main `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`，仅虚构游戏的静态城市/建造显示工具；可逆独立候选，不改生产入口、权威实战、真实工程/武器，不推main、不建远端分支、不自行派代理或外联。优先真实仓内Three r180、city/app.mjs、render.mjs、grammar.mjs、bake.mjs；既有真实API与原号优先。至少真实正例与3独立适用反例及历史反例，按[自测合同](../HELIUM-SELF-CHECK.md)；精确纯文本patch、基线/候选tree、SHA256/字节、复跑命令、实际来源和结果、回退；无真实依赖或浏览器/GPU/像素标WAIT_INPUT，不伪造。所有者确认回执。


## 2026-12-27 18:50 研究与实际取证补充
真实拖动入口使用已有600的有限候选，先实际有效viewport和明确遮挡、真实来源、整次提交边界。新656只真实显示建议，不能替代联合事件/几何。 [三源实证](../batches/research-20261227-1850-snap-dragging-real-consumer.md)。原P级/状态不变。


## 22:15 实际真实前置
已验证FREE-BUILD-CLOSURE-1+659R2+EDIT-INPUT-1+真实594/597/598/599同树63331e23bfbd3b18fa0a8edf9b2b33ed5a657526，相关41/41，仅真实输入原测不是完整UI。保留真实鼠标事件/OrbitControls独立条件；只调用现有静态事务，不造第二套编辑工具。 [实测](../batches/manual-material-1-and-editor-joint-prep-20261227-2215.md)。

## 22:36 真实鼠标工具封装
76/76根独验、软件WebGL实际A/B/A，DPR2额外三项（真宽2.3→2.76747、隐藏取消、外部栈顶保护）；正反树精确。 [归档](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/EDITOR-GESTURE-1) / [验收报告](../batches/editor-gesture-1-packaging-20261227-2236.md)。只单网格独立静态矩形编辑，不假证完整游戏。


## 2026-12-28 09:20 降重前置：三源与真实补丁
[三源和真实diff核对](../batches/research-20261228-0920-module-boundaries-and-single-loader.md)：318 Sangal2005依赖矩阵、319 Node24明确入口、320 WHATWG模块映射。EDITOR累计与659独立两个文件新增正文189/247行完全相同；EDIT-INPUT index仅185→188行，新增共享视图检查导出，旧行保留，仍须共同调用。直接复用现有入口，不因路径重合重写原工具。586/587既有11件首阶段与新26件区分，Helium仅公开前置、禁止认领私有保留或已验范围；613/570只补真实跨消费者和模块身份证据。无新任务编号，原P级和验收状态不变，缺实际输入WAIT；不改产品main或生产。


## 18:10｜所有者定向发布第一人称可玩建造Demo
按[六包具体分工](../batches/helium-first-person-creative-demo-20261228-1810.md)复用原有接口，严格真实消费/8正12反及联合6正8反；原状态、已验范围及认领不变，缺依赖或实际浏览器标WAIT，不重复领，不改main。


## 18:20｜三源与可玩Demo真实入口补证
[源码/真实输入与验收](../batches/research-20261228-1820-first-person-creative-feedback.md)，沿18:10原工作包，只增可区分的实际消费验收，不重领或重写原工具；原状态、依赖、优先级不变。缺实际浏览器时WAIT，Dot补测，不推产品main。


## 18:40｜第一版真实试玩及用户反馈
[街角工坊真入口和用户反馈](../batches/creative-browser-1-real-playable-20261228-1839.md)。已通过的有限展示/编辑链保留，用户明确要求 Tiny Glade 式直接操作而非工程数字表单，原生Sol独立UI增量在途。原编号未完范围仍REVISE/WAIT；第一人称、花枝鼠与存档待独立合格修订。不重复领取及改产品main。


## 18:48｜第二版实际用户反馈改动
[CREATIVE-DIRECT-1真实入口](../batches/creative-direct-1-ui-feedback-20261228-1848.md)。仅已实际支持的场景拖拽、选中、颜色/三轴尺寸与撤销有效；未完范围仍REVISE/WAIT，保原有验收/优先级、不重领及改main。


## 19:00｜用户试玩实际反馈任务
[Helium 无网格与真实材质七包](../batches/helium-gridless-and-material-quality-20261228-1900.md)。按本编号对应原范围，真实消费者、8正12反/联合6正8反；原优先级、已验范围、依赖保留，重复已领跳过。Sol当前虚影/无网格与另一显示绑定在途，不写现有品级app，不推main。


## 19:04｜虚影与真实渲染消费，继续玩家反馈
[精确联合与反例](../batches/creative-ghost-material-1-actual-review-20261228-1904.md)，限定真实材质/虚影试跑范围；用户需要更醒目、触屏、放置反馈。原已过范围及WAIT保留，Sol UI在途不重复，按19:00自身原号独立修质感，不推main。


## 19:08｜三源：预览反馈、实际声音和真操作
[开发者一手源码及开发日志](../batches/research-20261228-1908-creative-preview-feedback.md)。沿本编号和19:00方案，真实提交、可见预览、动画及声音验证区分；Sol在途不重复，保持原状态/范围，不改main。


## 19:13｜第四版真操作验收和本轮玩家反馈
[反馈候选及下一步](../batches/creative-feedback-1-real-touch-animation-audio-20261228-1913.md)。原有精确有限范围保留；用户要求自由旋转/可浏览的构件类型，现有独立原事务与工具接入，两个增量在途不重领，未完仍WAIT。产品main不动。


## 19:27｜五类可读构件与自由旋转真实合装
[真实结果和三源补证](../batches/research-20261228-1920-readable-building-tool-feedback.md)。已实现有限矩形地面放置、连续整数角度真实几何、独立转视角和五工具目录；软件浏览器合装20+10已过。真人理解、原生设备、组选择、高处连接与门窗等原缺口保留 WAIT/REVISE；只补对应未完边界，不领已交范围，不推产品 main。


## 2026-12-29 06:20｜真实模拟触屏按钮释放命中
[16组真实CDP触点及当前P1精准返工](../batches/research-20261229-0620-creative-touch-release.md)。确认按钮内2px按下、外2px释放（4px位移），两视口四边8/8仍实际建造/音次+1；正常tap和长拖/cancel对照有效。capture的原事件target并非实际释放区域。沿原C/D/G范围补真pointer命中/事务/声动效单次，旧通过范围、认领、优先级不变，不重领。真手机仍WAIT。

## 2026-12-29 09:20｜真实虚影的深度提示与合法性分离
[9真实鼠标虚影、三实际点击独验](../batches/research-20261229-0920-creative-ghost-depth.md)：1566真实前景遮挡采样中1564仍被原填色覆盖；单独开启depthTest诊断1565恢复背景，而可见4808/4810不变。合法部分遮挡两真实点击各一次准确提交、撤销；完全遮挡非法一次不写。沿原真实交互范围补可见填充与遮挡提示分别显示、显式透视模式及合法性独立；勿盲关虚影、勿改认领与状态优先级、产品main不动。


## 2026-12-29 10:05｜所有者纠正实时建造语义
[真实轨迹驱动建造、不同构法与动态墙路关系](../batches/creative-gesture-grammar-20261229-1005.md)。普通单件虚影不满足此需求，确认起点后根据玩家连续输入及真实交互关系生成实际候选，确认后一次事务；取消不写。按本编号边界补验收，保留旧已验、原P级/状态与认领，未满足依赖仍WAIT；材质专项优先且不重复联合。


## 2026-12-29 10:50｜真实端部与接边候选增量
[独立真实几何与局部射线返修](../batches/helium-end-envelope-real-20261229-1050.md)。沿本号实际范围，砖与水泥缝隙不可因逻辑端点相同就称接触；裁切、有限数值与稳定子ID按现有真实构法校验。保留旧验收级别/认领，不重领，材质联合Neon不重复、缺依赖WAIT，不推产品main。


## 2026-12-29 11:07｜玩家反馈必须过关
[两项真实复现和优先工作包](../batches/creative-player-feedback-20261229-1107-grain-and-draw.md)。实际8m墙拖绘虚影消失/0写；真实轨迹→候选几何、真实墙路联动、一次确认和撤销。沿本号边界补正反例，原认领/状态保留，不新造工具、不推main。


## 2026-12-29 11:20｜回执真实消费返工与材料采样实证
[两批真实复验](../batches/helium-material-craft-opening-independent-20261229-1120.md)：真实旋转墙目标1m洞，yaw .37返回.932328m且边缘多2命中，π/2拒，真实局部基、实体洞与联动拖绘。沿原号现有负责范围及依赖，保持旧优先级/状态/认领；无重复领取，不把原型当已接入，不推产品main。

## 2026-12-29 12:20｜G包真实多段预算
[真实端口矩阵与联合反例](../batches/research-20261229-1220-gesture-budget-real.md)。实际单段合法而六段8m砖1050子、五段1225子、已有90加980均超1024；须整组真实预算、单次原子确认/撤销，不能部分提交、删真件或放宽限额。沿原编号边界与已领G包，保留旧P级、状态和认领，不新增工具，不推产品main。

## 2026-12-29 12:50｜工艺s2独立实证 REVISE
[真实定位与射线.](../batches/helium-course-real-cut-independent-20261229-1250.md) 三方向实际开洞内0命中正确，但洞上/洞下/顶端9处应实体却空；按真实二维剪裁及顶部余量回归本号原范围，不重新认领、不升状态、不推产品main。

## 2026-12-29 14:50｜10:05 G前置真实独验 REVISE
[新回件独验及三个一手研究补充](../batches/helium-gesture-prerequisite-independent-20261229-1450.md)：同8m直线取样造成175/240/800真实子件、161点拒；真35合法构法仅3被支持且草稿不是真源；两旋转墙洞失败、错层地面路径误挖；原gate仍valid。沿本号原范围修R1–R4，不新编号/新工具、不重领或更改状态优先级，不推产品main。


## 2026-12-29 15:55｜构件联动与天然材质专项
按[用户方向、12项切片及真实补丁筛选](../batches/helium-contextual-composition-natural-material-20261229-1555.md)在本原号对应范围推进；[长期待办](../TODO.md)持续追踪。既有M/G/ABC/F负责人继续，不重复领取；已有有限验收保留、失败精准返工、优先级不变。不改产品main。


## 2026-12-30 22:04 附：Tiny Glade 公开开发参考
[原作者参考文档包](../references/tiny-glade-developer-reference-pack-20261230.md)，本任务查阅：TG-03 / TG-04 / TG-10，控制点源、真实预览/事务及架构A/B。仅参考公开证据与原创工程路线，沿本任务真实入口、原状态/领取及验收继续；不新增工具、分支或重复任务。


## 12月30日22:45｜CREATIVE-CONTROL-POINT-AB 有限实际试玩候选
[20文件公开授权归档与独立验收](https://github.com/handlast/vector-world/tree/7ad2d45a49b756d2f9fcb66790c9c81917137ccb/reviewed-receipts/CREATIVE-CONTROL-POINT-AB-20261230-2238)。**最新窄实验玩家树 dbf3d3521d802af47274b6c674efe3551aa4482f**，精确第11步27e92b3a65f5cc31b84a2fb2b2bb34dd2f8935aa→正→逆→再正，根重包HTML 1801747B SHA256 3c6dd4cf0653b9b29515dd1ced1b1aa21fe33622a8456a4b2d206aaad3e8a68c，根实际Node602/602、原浏览器76/76、新控制点33/33，0 GL/页面/外联错；已交用户试玩。A为原连绘，B是可切换实验：原木/陶砖直墙、单折角的实时真实虚影、同一路径疏/密同源ID与六缓冲，确认一次事务、草稿可拖端点和转角、显式拉直/取消/撤销、第一人称与鸟瞰共用账本。原始窄交叉、闭环及361°过画零写。**LIMITED_PLAYABLE_PASS 仅本子项**，真人手感、B触屏、圆弧/多折角/闭合确认、已放整组控制点持久化、墙/路/屋顶联动与完整美术仍WAIT；15核心不勾、不以测试数量代替体验。后续Helium原I01/02、FPSP06、VW613/680只做独立数据合同和消融（固定密度无关的自适应段、真实5cm/预算、稳定点/边身份、闭合意图），既有原领取按原精确前置树完成并注明兼容；共享app/gesture/stroke_input不并发改。新实际玩家入口才从第12步树复建，先用户反馈，不新增正式VW编号、不新建branch、不动产品main。

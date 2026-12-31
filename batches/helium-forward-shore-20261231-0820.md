# SHORE-01–08｜小世界里的清澈浅水与手绘岸边（前瞻技术任务；已进入待领队列，未实施）

目标：小鼠走到自己建的小屋旁，有浅水暖色波光、草岸与河石。不是通用流体仿真，也不是当前P0三渲二画风的替代任务。前瞻假定既有地形、路径、花园及日系手绘完成；实际依赖 VW-673/678/HOUSEP-18 仍按真源验收。复用 VW-678、VW-223–227（水陆/道路）、VW-328/329（自然布置）、VW-431/434（材质）、VW-424/425（资源）原编号，不重复旧桥梁或 WEATHER 雨滴、GROUND 地表绘画。先研究/离线前置，非擅自领原P2代码。

精确公开入口：按 handlast/agent-briefs / REBUILD_PLAYER.md 重建第14步 ee9bf7321eac1730f894f1dbf511ef675c70a6ff；当前内部源证据基于累计内部候选（未公开，仅事实核验），新增动作与水无关。旧 form/finish 为真实独立预览，不是玩家 city 的水域消费者。不要另做第二个地形账本或复制整套渲染器。

## 已查的真实能力
- 实际 form/sources.json 的 lakeside_cottage 143格中24水格，compose 真12个水面实体，Y顶.28m；地面顶.48m。四邻岸边24 terrain + 4 path_stone + 4外域（非岸）。gable_inn_2f 无水，真0水实体。finish/env.mjs 从源建立13×11 RGBA地图，24红像素精确对应24水格；seed11两跑和seed23地图SHA相同，芦苇/岩石依种子分布。finish/shaders.mjs waterShade 已有双尺度噪声、Fresnel、天空近似色、实际日影/环境光与灯光近似；其深浅源是水域红通道（不可叫真实深度或实际建筑倒影）。
- node --test web/tests/tw-form.test.mjs web/tests/tw-finish.test.mjs 实际21/21通过；water-probe.mjs/json 是直接调用原 compose/buildEnv 的独立CPU源码探针，未做画面验收，非玩家可用。
- city 与 creative_corner 当前没有真实水域入口。VW-678 原样板桥源缺失，禁止伪造桥或水面。任务以原样板真实源作正/反控，只有真实地形消费者到位才进入玩家联测。

## 一手参考（查到正文）
1. Mark Finch / Cyan Worlds, GPU Gems Ch.1 [Effective Water Simulation from Physical Models](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-1-effective-water-simulation-physical-models)：少数方向性/圆波与高频法线分层，避免高成本完整流体；保既有噪声并做消融，不照搬海浪。
2. Tiago Sousa / Crytek, GPU Gems 2 Ch.19 [Generic Refraction Simulation](https://developer.nvidia.com/gpugems/gpugems2/part-ii-shading-lighting-and-shadows/chapter-19-generic-refraction-simulation)：屏幕纹理渲染的折射遮罩及前景伪影；本阶段低成本不要求真实折射，默认不使用额外通场景pass。
3. Three.js [Reflector](https://threejs.org/docs/pages/Reflector.html)：WebGL反射相机和内部目标的真实成本；只有实际反射额外渲染才叫建筑倒影，天空色则明确近似；严控资源和自反射。

## 8个独立工作（5P1/3P2；实际优先级原VW不变）
| 切片 | 前瞻级别 / 原号 | 交付/门禁 |
|---|---|---|
| SHORE-01 | P1 / 678/673 | 真 source water→显示水域和同源世界版本；现有24格/12实体/0水对照，4侧边共享，拒重叠/越界/非有限/无源、外域不伪岸。12正20反。 |
| SHORE-02 | P1 / 678/431 | 逐真实岸段距离或真实高度差的浅水色带，不能把R通道=真实深度；24岸边地块、4石路边、内水、外域、干地、边缘变体，纯显示不写权威高度/碰撞。10正14反。 |
| SHORE-03 | P1 / 431/434 | 原 waterShade 低频有机色块和弱波纹的三渲二风格迁移，沿真实太阳方向、色温和视角Fresnel，禁止条纹闪烁与全场滤镜。晴/暮同机位A/B/A2、旗标0原图，近中远与静止/时间对照。12正20反。 |
| SHORE-04 | P1 / 678/328/329 | 复用 buildEnv 实际芦苇与河石，真实岸段ID、稳定种子、路径/门口不被挡，局部变化只更新对应岸段；现有真水与无水样板，水内外、外域、删除/撤销。10正14反。 |
| SHORE-05 | P1 / 678/223–227 | 实际地形宿主到位后水域呈现与通行一致，不允许水面视觉覆盖正常地面或把无桥水域当可建地；已有桥接任务不重复，仅测试真实水岸、桥头、取消/同一源变化。12正20反，缺真地形/桥 WAIT_INPUT。 |
| SHORE-06 | P2 / 678/434 | 只有必要时用小尺寸、限定可见近场的真实反射试验；同机位真实房/树移动反射随动，天空近似与真实倒影消融；相机在水下/背面、无水、低配、失焦、多个相邻水区，有限单一pass且资源可释放。8正12反；无真实消费者则只做技术参考。 |
| SHORE-07 | P2 / 424/425 | 动画沿实际共享时钟，静止按需帧和可见时才调度，水域为空/远处/暂停/切档不造成永久RAF；测场景帧调用、资源释放、同源无编辑，实际软件GL对照。8正12反。 |
| SHORE-08 | P2 / 678/569 | 联合真实小屋水陆路径一笔修改、撤销、存档重开，原水角色和land map从权威源重建，不保存派生动画缓存。至少联合10正14反；缺真实creative地形则WAIT。 |

01–04离线独立、05/08依赖真实地形，06/07联合预算。单一实际 shader/renderer owner 按顺序接入，不重新实现原水面、不要新分支或改main。所有代码包确切BASE/TREE、SHA256、正逆再正、旧21回归和现用实际玩家回归，真实软件WebGL2产图及消融，真机GPU、真人审美/触控另验。禁止未经批准公开原件。仅当前候选研究，不升级任何真实验收状态。

**发布状态：** 2026-12-31 补充前瞻技术任务，供独立准备，真实原验收及正式优先级不变。

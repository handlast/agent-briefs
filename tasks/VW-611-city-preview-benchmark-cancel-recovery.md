# VW-611｜基准或场景循环失败后恢复玩家状态

状态：PREP_REVIEWED（北京13:40最新根独验；仅离线工具）

city/app.mjs 257–345 bench/runLifecycleTest设置benching=true，经过多个await和state修改，结尾才恢复；异常或取消可能令正常loop永远跳过。仅现有测量控制流程，明确一次运行所有权、失败finally恢复相机/seed/count/benching/dirty，异步结果不能覆盖新测量。复用真实现有city与相机、受控frame故障；不造新GPU计时器，真实GPU缺则WAIT。

## 参考来源
#189 W3C [SCXML 1.0](https://www.w3.org/TR/2015/REC-scxml-20150901/)，2015-09-01，完整处理一次外部事件再处理后续事件；不引入状态机库。#190 Paul C. Bryan/Mark Nottingham (eds.), [RFC 6902 JSON Patch](https://www.rfc-editor.org/rfc/rfc6902), 2013-04；test前提、不成功的整个操作组不能被当成功；本项目本地原子性自行实现，不照搬HTTP协议。#191 Three.js r180 [WebGLGeometries.js](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/renderers/webgl/WebGLGeometries.js) 8–45/49–57，实际geometry dispose回调移除attributes和binding state且移除监听；CPU事件并非原生显存，不以重复事件直接声称双重GL删除。

## 共同交付与约束
固定产品main `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`，仅虚构游戏的静态城市/建造显示工具；可逆独立候选，不改生产入口、权威实战、真实工程/武器，不推main、不建远端分支、不自行派代理或外联。优先真实仓内Three r180、city/app.mjs、render.mjs、grammar.mjs、bake.mjs；既有真实API与原号优先。至少真实正例与3独立适用反例及历史反例，按[自测合同](../HELIUM-SELF-CHECK.md)；精确纯文本patch、基线/候选tree、SHA256/字节、复跑命令、实际来源和结果、回退；无真实依赖或浏览器/GPU/像素标WAIT_INPUT，不伪造。所有者确认回执。

## 2026-12-27 北京11:40 新回独立复验（REVISE）
REVISE：getState首次抛错在try之前已设置activeRunId，随后运行RUN_ALREADY_ACTIVE永久卡住；snapshot/初始set/恢复/重建异常均保证finally释放run所有权，明确恢复失败不假称成功。
29项（P3最后22 READY，P1 606–612七项）实际回稿，33/33附件字节、29/29patch SHA及独立树、反向应用全部精确，P1联合tree5d0434f400a0343e785261496931fd23b7cf887f、29联合tree0f48a25b8005ddbdfac55abaa369ef82a8083753。根实际Node24真实Three r180七P1 32/32断言；P3原测试固定其他环境fixture目录，根以仓内R3真实重新采集seed11 nw/ne及seed17 nw、同rev独立A2，测试代码不改仅运行时绑定本次实际目录，60/60通过；另rev3 A2七缓冲相等但3门禁拒及550旧快照拒。GPU/浏览器/实际眼睛/生产均未验；2 PREP、18 PARTIAL、9 REVISE。三族common分别6/8/7份字节一致，归组时去重。
详见[本批复验](../batches/p3-cleanup-and-p1-lifecycle-20261227-1140.md)，原编号处理，缺真实GPU/实战保持WAIT，未改main。


## 2026-12-27 12:26 R2 独立复验
REVISE：旧getState锁泄漏已修；setState改benching=true后抛异常导致active=false但benching=true遗留。标记需要恢复早于调用，部分失败仍恢复或明确recoveryFailed。。详[九项复验](../batches/lifecycle-p3-r2-20261227-1226.md)。不修改产品main、未验真实GPU/生产。


## 2026-12-27 13:40 根独验
VW-611 PREP_REVIEWED（限现有状态恢复函数）：7/7原测；根额外部分setState修改benching后抛错，恢复后benching=false, active=false, dirty=true；不证明真实持续UI/取消/相机全覆盖，后续与真实应用层联合。。详[20项独验](../batches/helium-20-rework-g3-20261227-1340.md)；保持真实GPU/UI/生产WAIT，不推产品main，不重复派现有号。

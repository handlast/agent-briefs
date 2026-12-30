# VW-612｜虚构建筑宽深参数配方保存与重开

状态：PARTIAL（北京13:40最新根独验；仅离线工具）

569只保存外观schemeId/showHints及seed/lotId，缺几何编辑参数；此项仅实际城市生成器已有合法frontageW/lotDepth的可再编辑配方，保存seed、districtCount、lotId、稳定源版本、显式宽深、恢复时校验当前实际lot，真实同源geometry A/B/A；未知字段/旧版本/失败全不写。不要复制几何数组或声称高度已通过；高度依赖588/605标WAIT。不重新实现569外观保存和561历史栈。

## 参考来源
#189 W3C [SCXML 1.0](https://www.w3.org/TR/2015/REC-scxml-20150901/)，2015-09-01，完整处理一次外部事件再处理后续事件；不引入状态机库。#190 Paul C. Bryan/Mark Nottingham (eds.), [RFC 6902 JSON Patch](https://www.rfc-editor.org/rfc/rfc6902), 2013-04；test前提、不成功的整个操作组不能被当成功；本项目本地原子性自行实现，不照搬HTTP协议。#191 Three.js r180 [WebGLGeometries.js](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/renderers/webgl/WebGLGeometries.js) 8–45/49–57，实际geometry dispose回调移除attributes和binding state且移除监听；CPU事件并非原生显存，不以重复事件直接声称双重GL删除。

## 共同交付与约束
固定产品main `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`，仅虚构游戏的静态城市/建造显示工具；可逆独立候选，不改生产入口、权威实战、真实工程/武器，不推main、不建远端分支、不自行派代理或外联。优先真实仓内Three r180、city/app.mjs、render.mjs、grammar.mjs、bake.mjs；既有真实API与原号优先。至少真实正例与3独立适用反例及历史反例，按[自测合同](../HELIUM-SELF-CHECK.md)；精确纯文本patch、基线/候选tree、SHA256/字节、复跑命令、实际来源和结果、回退；无真实依赖或浏览器/GPU/像素标WAIT_INPUT，不伪造。所有者确认回执。

## 2026-12-27 北京11:40 新回独立复验（REVISE）
REVISE：与真实FREEDRAW宽深6–40合同不兼容，save+materialize接受80m×4m并生成1039构件；expectedSourceVersion可省略的材质化不核源版本；绑定真实已支持域、源和完整七缓冲，不冒充可直接复用保存。
29项（P3最后22 READY，P1 606–612七项）实际回稿，33/33附件字节、29/29patch SHA及独立树、反向应用全部精确，P1联合tree5d0434f400a0343e785261496931fd23b7cf887f、29联合tree0f48a25b8005ddbdfac55abaa369ef82a8083753。根实际Node24真实Three r180七P1 32/32断言；P3原测试固定其他环境fixture目录，根以仓内R3真实重新采集seed11 nw/ne及seed17 nw、同rev独立A2，测试代码不改仅运行时绑定本次实际目录，60/60通过；另rev3 A2七缓冲相等但3门禁拒及550旧快照拒。GPU/浏览器/实际眼睛/生产均未验；2 PREP、18 PARTIAL、9 REVISE。三族common分别6/8/7份字节一致，归组时去重。
详见[本批复验](../batches/p3-cleanup-and-p1-lifecycle-20261227-1140.md)，原编号处理，缺真实GPU/实战保持WAIT，未改main。


## 2026-12-27 12:26 R2 独立复验
PARTIAL：旧80x4/缺版本拒，6–40宽深配方有限可用；七hash实际第七是paletteColors非triangle_member，不能宣称包含真实构件归属。后续复用R3并与624/619绑定版本，非重写宽深。。详[九项复验](../batches/lifecycle-p3-r2-20261227-1226.md)。不修改产品main、未验真实GPU/生产。


## 2026-12-27 13:40 根独验
VW-612 PARTIAL：真宽深配方现有真实七缓冲含triangle_member，原6/6；但 caller-declared sourceVersion='deadbee' 配对 expectedSourceVersion 同为deadbee仍生成387件；区别受信任调用者比较与实际产品源码验证。绑定真实版本和风格/种子约束前不得宣称可信存档权威；高度仍WAIT，保留实际宽深。。详[20项独验](../batches/helium-20-rework-g3-20261227-1340.md)；保持真实GPU/UI/生产WAIT，不推产品main，不重复派现有号。

## 2026-12-28 01:50 共同封装（PARTIAL）
真实静态配方/LOD/房间来源限定域已根独验。 [第14套可用归档](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/PREVIEW-CONSUMER-SAVE-1)，详[结案](../batches/preview-consumer-save-1-packaging-20261228-0150.md)；已验部分不重领，旧固定源/GPU/生产WAIT。


## 18:10｜所有者定向发布第一人称可玩建造Demo
按[六包具体分工](../batches/helium-first-person-creative-demo-20261228-1810.md)复用原有接口，严格真实消费/8正12反及联合6正8反；原状态、已验范围及认领不变，缺依赖或实际浏览器标WAIT，不重复领，不改main。


## 18:35｜根与原生Sol首次真实Demo复核
[具体反例和正常浏览器阻塞](../batches/helium-fp-demo-independent-sol-review-20261228-1835.md)。新回件7份145/145通过但整体REVISE，已有真实有限函数/原验收范围及原依赖保持，不将临时诊断冒充正式可玩。按本编号相关缺口最小返工；Astra联合入口在途、不重做同路径，不推main。


## 18:40｜第一版真实试玩及用户反馈
[街角工坊真入口和用户反馈](../batches/creative-browser-1-real-playable-20261228-1839.md)。已通过的有限展示/编辑链保留，用户明确要求 Tiny Glade 式直接操作而非工程数字表单，原生Sol独立UI增量在途。原编号未完范围仍REVISE/WAIT；第一人称、花枝鼠与存档待独立合格修订。不重复领取及改产品main。


## 2026-12-29 15:38｜玩家体验原号优先队列
[具体证据、范围与验收](../batches/helium-p012-playability-priority-20261229-1538.md)。保留原状态/P级/既有负责人；只在真实输入明确且无人领时领取，已领取增量转原负责人，P2人工；不重复M材质/G拖绘、共用验收器，不改产品main。


## 2026-12-30 22:04 附：Tiny Glade 公开开发参考
[原作者参考文档包](../references/tiny-glade-developer-reference-pack-20261230.md)，本任务查阅：TG-02 / TG-05，合法源与挂接关系可保存/重建。仅参考公开证据与原创工程路线，沿本任务真实入口、原状态/领取及验收继续；不新增工具、分支或重复任务。

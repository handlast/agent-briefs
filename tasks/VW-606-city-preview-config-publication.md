# VW-606｜街区切换时界面配置与实际场景一致

状态：PARTIAL（02:34 最新独验，静态实际配置及关闭异常通过；GPU/UI/生产WAIT）

city/app.mjs 151–160先remove/dispose旧city再createCity；233–236先改S.count/seed再buildCity。限定独立预览应用层配置提交：成功才发布新seed/count/coldLog与显示状态，失败告知并保留上次合法画面和控件；复用584资源交换，不再发明复用池，也不改生产。真实1/10栋和seed11/17、受控失败、重复请求；无浏览器仅真Three Scene、实际配置状态，界面像素WAIT。

## 参考来源
#189 W3C [SCXML 1.0](https://www.w3.org/TR/2015/REC-scxml-20150901/)，2015-09-01，完整处理一次外部事件再处理后续事件；不引入状态机库。#190 Paul C. Bryan/Mark Nottingham (eds.), [RFC 6902 JSON Patch](https://www.rfc-editor.org/rfc/rfc6902), 2013-04；test前提、不成功的整个操作组不能被当成功；本项目本地原子性自行实现，不照搬HTTP协议。#191 Three.js r180 [WebGLGeometries.js](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/renderers/webgl/WebGLGeometries.js) 8–45/49–57，实际geometry dispose回调移除attributes和binding state且移除监听；CPU事件并非原生显存，不以重复事件直接声称双重GL删除。

## 共同交付与约束
固定产品main `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`，仅虚构游戏的静态城市/建造显示工具；可逆独立候选，不改生产入口、权威实战、真实工程/武器，不推main、不建远端分支、不自行派代理或外联。优先真实仓内Three r180、city/app.mjs、render.mjs、grammar.mjs、bake.mjs；既有真实API与原号优先。至少真实正例与3独立适用反例及历史反例，按[自测合同](../HELIUM-SELF-CHECK.md)；精确纯文本patch、基线/候选tree、SHA256/字节、复跑命令、实际来源和结果、回退；无真实依赖或浏览器/GPU/像素标WAIT_INPUT，不伪造。所有者确认回执。

## 2026-12-27 北京11:40 新回独立复验（REVISE）
REVISE：实际同seed/count/preset改geo=false被sameBuildConfig误去重（geo仍true）。更严重：真实scene/createCity，onConfigPublished抛错后返回fail但state.seed=17，旧scene已dispose、新scene从scene移除，children=0。需发布先后明确，回调异常不破坏已提交场景，旧资源仅一次释放。
29项（P3最后22 READY，P1 606–612七项）实际回稿，33/33附件字节、29/29patch SHA及独立树、反向应用全部精确，P1联合tree5d0434f400a0343e785261496931fd23b7cf887f、29联合tree0f48a25b8005ddbdfac55abaa369ef82a8083753。根实际Node24真实Three r180七P1 32/32断言；P3原测试固定其他环境fixture目录，根以仓内R3真实重新采集seed11 nw/ne及seed17 nw、同rev独立A2，测试代码不改仅运行时绑定本次实际目录，60/60通过；另rev3 A2七缓冲相等但3门禁拒及550旧快照拒。GPU/浏览器/实际眼睛/生产均未验；2 PREP、18 PARTIAL、9 REVISE。三族common分别6/8/7份字节一致，归组时去重。
详见[本批复验](../batches/p3-cleanup-and-p1-lifecycle-20261227-1140.md)，原编号处理，缺真实GPU/实战保持WAIT，未改main。


## 2026-12-27 12:26 R2 独立复验
REVISE：真实createCityFn使用未知preset仍ok=true，publisher.state.preset=not-a-preset，city实际night。复用610合法配置并确认真实消费，保留原flag去重和提交后回调隔离。。详[九项复验](../batches/lifecycle-p3-r2-20261227-1226.md)。不修改产品main、未验真实GPU/生产。


## 2026-12-27 13:40 根独验
VW-606 REVISE：未知preset已拒，真city.publish({on:{geo:true}})仍ok=true且真实uFa四个NaN；复用已通过610/608的完整字段或明确默认合并，验证真实消费者，不另造配置工具。。详[20项独验](../batches/helium-20-rework-g3-20261227-1340.md)；保持真实GPU/UI/生产WAIT，不推产品main，不重复派现有号。

## 2026-12-28 02:08 第15套归档（PARTIAL，异常关闭REVISE）
正常真实配置替换及发布时scene.add/remove注入恢复通过，新增根实际dispose异常：removed监听器在移除后抛错，group已脱离但getCity仍旧。此异常关闭REVISE，其他已验静态域PARTIAL，不能宣称完整异常关闭。 [工具与独立复跑](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/DISPLAY-RESOURCE-1)，详[结案](../batches/display-resource-1-packaging-20261228-0208.md)。已过部分不重领，main不动。


## 2026-12-28 02:34 第17套归档
已独立复现及修复第15套真实移除后异常。移除前抛错保留记录及资源，移除后清空并释放一次，显式错误，重复关闭及重新发布正确。根3/3、旧20/20、资源37/37，seed17额外复验，正逆精确。[增量工具](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/RESOURCE-CLOSE-1)；[结案](../batches/resource-close-1-packaging-20261228-0234.md)。不重复派；回收自身异常/外部重挂、GPU/UI/生产未验。

## 2026-12-29 10:28｜新回执 REVISE（05:20真实缓冲绝对长度/重复ID/同名不同真实数组漏上传）
[七批实际根复验与精准返工](../batches/helium-seven-batches-20261229-1028-material-first-review.md)。本编号当前范围受新候选失败影响；原已验范围与门禁保留，无擅升旧状态/P级，不重领、不重造通用工具。优先补本批真实反例及实际消费；Neon联合材质范围只保留，不重复。缺实际输入仍WAIT，不推产品main。


## 2026-12-29 11:03｜Neon 材质联合独验精准返修
[独立实证及前置分工](../batches/creative-material-realism-1-independent-20261229-1103.md)：真实批量恢复入unknownRecipe且烘焙失败、异常undo仍推进版本及退役ID；原子验证实际材料消费者与回退。保留旧有限通过、状态/优先级/认领；按本号对应边界，缺依赖WAIT，不重复启动整个Neon联合包，产品main不动。

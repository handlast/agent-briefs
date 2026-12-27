# 今晚第二批：实际预览、存档与资源准备（23:52，北京）

所有者说明夜间无法手动确认发送回执；趁现在选择可并行的八项既有精准返工/前置，由 Helium 自测后分别交纯文本补丁和报告。只在原号未被领取、原材料和真实入口具备时执行；此前已通过的范围不重做，缺输入记 WAIT_INPUT。此批为当前可领取，不自行另派、更不修改产品 main。高等级模型留给夜间对实际收到补丁的联合封装，不依赖夜间用户再次确认邮件。

## 三份一手技术资料（#267–269）
- #267 Khronos [WEBGL_lose_context](https://registry.khronos.org/webgl/extensions/WEBGL_lose_context/)：显式模拟上下文丢失及恢复是异步事件；仅在实际恢复回调后使用新上下文资源。旧的CPU/GL资源记录不能冒充复原结果。
- #268 WHATWG [HTML Canvas](https://html.spec.whatwg.org/multipage/canvas.html)：canvas实际位图读取、尺寸为零、序列化失败及跨源限制；保持合法来源，绝不绕过保护，失败诚实标WAIT。
- #269 W3C [WebDriver 截屏](https://www.w3.org/TR/webdriver2/)：真实可视视口和元素截图的区别，尺寸、当前浏览上下文与错误边界；不能只靠字符串renderer或PNG路径自称真实采集。

## A｜实际预览输入与保存（同类夜间封装素材）
1. [VW-572](../tasks/VW-572-room-json-browser-adapter.md) 原号REVISE：真实MAGNET/Koen/QFRONT仓内房间输入及合法导出；NaN/反向/缺门洞边界结构化拒绝，重复ID、伪源拒；保留未测绘标签。用真实家具显示消费而不是造另一个房间。
2. [VW-573](../tasks/VW-573-preview-member-consumer-bridge.md) 原号REVISE：旧同world/rev/member键漏检不同真实seed几何。调用当前真实bakeSector/memberAt绑定实际快照来源；切seed、LOD、版本后旧键失效。使用现有工具，不再造版本框架。
3. [VW-612](../tasks/VW-612-editable-building-recipe-source-roundtrip.md) 限定PARTIAL：宽深6–40及七缓冲已经可用；原假deadbee对deadbee仍过。最小修订将真实源码/种子/样式版本绑定保存与重新打开，测试未知版本、跨seed、只改材质、撤销保存。它不负责新高度，605单独封装。
4. [VW-575](../tasks/VW-575-preview-real-capture-handoff.md) 原号REVISE：已有真实city入口，实际同镜头恢复采集；拒不存在PNG/仅填renderer/复用A1。用真实可运行命令、原始PNG/源参数/分辨率/摄像机；无浏览器只交可核程序与WAIT，不为复杂证据链造新平台。

## B｜真实显示资源生命周期（可并行前置，各自范围不重叠）
5. [VW-582](../tasks/VW-582-three-shared-material-texture-ownership.md) 原号REVISE：同一个实际Three材质对象a/b双登记导致仍用时隐藏释放；只绑定对象身份并合法释放最后一个引用，独立共享/重复释放/错误owner反例。
6. [VW-606](../tasks/VW-606-city-preview-config-publication.md) 原号REVISE：真实scene publish({on:{geo:true}})通过但uFa非有限。复用610/608真实合法默认合并，确认发布前后真实配置和绘制属性一致；回调异常不得摧毁原场景。
7. [VW-614](../tasks/VW-614-preview-webgl-resource-context-boundary.md) 本轮手动指派：实际app.mjs17–40原全局WebGL2.prototype ResourceMeter不按上下文区分，两个真canvas分别创建/删除buffer/texture，隔离计数，丢失与恢复不混代；无真实上下文标WAIT。不要优化drawcall、声称GPU显存。
8. [VW-585](../tasks/VW-585-three-renderer-info-visual-lifecycle.md) 原号REVISE：假renderer.info geometries=-1/textures=NaN仍CAPTURED。只观察真实renderer及实际上下文（可使用614独立报告；没拿到就各自实际renderer测试，不重写614），拒负数/NaN/不同context diff，场景A/B/A及上下文丢失后禁止自证正常；CPU/计数与真实GPU时长分列。

共同规则：真实仓库c24d267/tree031f1e56c44b5c59385326641c1f3e8a7841e388及既有原件；静态虚构游戏预览，不触碰生产、实战、现实工程/武器。每项至少真正例、3个独立反例、原失败复现与修复、条件联合入口、可逆独立patch/hash/tree/bytes/复跑，不得造证据或外联。无原件/浏览器，保留已过边界并WAIT，不重写。交付分两组，每组4份独立patch与单报告，所有者人工确认发送。

## 23:51已收的夜间封装材料（勿重复领）
本轮已有四封六补丁及四报告，178976B，真实6补丁SHA、独立6树精确，五件产品基线逆向恢复，647艺术基线逆向恢复。588+590两个叠加顺序共同树00e0eb03cb211910d1c290bb249a480cf156544f；五产品补丁实际共同树cd4f9277bc9b2a8001e3fa521bba668b0cd7e4bb，5/5原测试脚本、共同反向check。588/590材料明确四个待修：非函数标签回调静默忽略、实际lot平移仍接受旧标签、伪tagStatus/geomRev仍接受、合法高度覆盖标签验证缺入口。P0 605由Dot保留夜间Astra共同封装，不再让Helium重领。619/620/538真实源/宿主/端口待进一步联合反例和同一真实来源；原已证局部能力保留，夜间下一包。647 R5原测试1/1（5正、14反），根三seed混合、错楼和矛盾绑定9组真实通过；单楼独立恢复精确，预算和楼均WAIT未知灯；静态限定通过，完整屏幕仍WAIT。待实际归档后另发布14项冷启动。

原优先级、652个登记任务不变，269份来源。研究继续三源/半小时；夜间只有确切收到且充分准备的候选才启动Astra标准速度。无主线变动。

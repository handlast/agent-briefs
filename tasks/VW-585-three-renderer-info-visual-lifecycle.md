# VW-585｜真实浏览器预览资源变化观测

状态：READY（所有者指派）；P2。
## 来源
Three.js 官方手册 How to dispose of Objects：https://threejs.org/manual/pages/how-to-dispose-of-objects.html 。几何、材质、纹理、渲染目标分别管理，场景移除不是释放；共享资源不能随任一实例删除，renderer.info只是计数且部分内部缓存会复用。当前仓有真实r180，先用仓内 loader/API 而非模拟。
## 实际任务
独立页面接入现有真实渲染器的 renderer.info，比较实际同一城市页面多次切换配置后的 geometries/textures/programs 等范围，列出已知内部缓存与保留对象。面向定位真问题，不用无意义的自报计数，也不自称真实显存字节。
## 验收
实际浏览器可用时至少两轮打开/关闭/恢复，记录每次真实画面与计数及基线复用；若浏览器不可用提交可运行入口和原生GPU WAIT，不生成假统计。
## 交付边界
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。优先仓内真实 city/district、grammar、bake、render、app 与真实 Three r180 加载器 `tools/vw138_three_loader.mjs`，非测试模拟。当前任务只作虚拟装饰与展示、后续自由建造前置，原始权威只读，不改实战、碰撞、结构、角色能力，不做现实工程/武器或物理损伤。使用实际可获得的源；三层独立候选不在main不能冒充。独立纯文本patch、新增预览/模块/文档、基线/候选tree、SHA256与字节、实际输入输出及复跑命令，真截图才叫像素证据，软件CPU/GPU/实机分列，无环境标WAIT_INPUT。禁止推产品main、远端分支/PR、自行派代理或外联，由所有者确认发送回执。

## 2026-12-26 23:46 独立复验失败专项返工（REVISE，已指派Helium）
实际失败：captureRendererInfo({info:{memory:{geometries:-1,textures:NaN}}}) 返回CAPTURED，geometries=-1,textures=NaN。
验收边界：假renderer/非法计数不能判真实捕获；缺真实浏览器上下文、非有限/负计数、不同采集上下文diff均WAIT_INPUT/拒。真实 renderer.info 仅是实际计数非显存/GPU耗时。
本轮必须先复现上面旧失败，再改最小有效范围，按 [HELIUM-SELF-CHECK.md](../HELIUM-SELF-CHECK.md) 完成真实正例、原反例和至少3个独立适用新旧反例、联合入口或诚实WAIT_INPUT，保留预先期望与实际结果。交回精确原件 SHA/字节、基线/候选tree、补丁、真实测试命令。不得更换原反例使其假绿，不改生产或擅自推main；默认优先复用原已回JS候选，不重造独立假校验器。

## 2026-12-28 02:08 第15套归档（WAIT_INPUT / 离线UNVERIFIED）
旧模拟CAPTURED已明确不合契约；未核验离线数值、拒非法代次或等待上下文，真正浏览器/GPU WAIT_INPUT，无CAPTURED路径。 [工具与独立复跑](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/DISPLAY-RESOURCE-1)，详[结案](../batches/display-resource-1-packaging-20261228-0208.md)。已过部分不重领，main不动。

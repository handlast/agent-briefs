# VW-583｜实际预览阴影目标与控制器的回收边界

状态：READY（所有者指派）；P1。
## 来源
Three.js 官方手册 How to dispose of Objects：https://threejs.org/manual/pages/how-to-dispose-of-objects.html 。几何、材质、纹理、渲染目标分别管理，场景移除不是释放；共享资源不能随任一实例删除，renderer.info只是计数且部分内部缓存会复用。当前仓有真实r180，先用仓内 loader/API 而非模拟。
## 实际任务
从现有 city/render.mjs / app.mjs 找出真实渲染目标、阴影纹理、控制器生命周期。准备独立预览关闭/重开流程，区分独有和共享；仅释放本模块拥有的对象、取消监听和待执行更新。不改生产。
## 验收
真实运行入口；场景关闭再打开，控制器/目标状态、旧引用释放，真实浏览器支持则验证，缺则WAIT；不把文档推断当作显存测量。
## 交付边界
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。优先仓内真实 city/district、grammar、bake、render、app 与真实 Three r180 加载器 `tools/vw138_three_loader.mjs`，非测试模拟。当前任务只作虚拟装饰与展示、后续自由建造前置，原始权威只读，不改实战、碰撞、结构、角色能力，不做现实工程/武器或物理损伤。使用实际可获得的源；三层独立候选不在main不能冒充。独立纯文本patch、新增预览/模块/文档、基线/候选tree、SHA256与字节、实际输入输出及复跑命令，真截图才叫像素证据，软件CPU/GPU/实机分列，无环境标WAIT_INPUT。禁止推产品main、远端分支/PR、自行派代理或外联，由所有者确认发送回执。

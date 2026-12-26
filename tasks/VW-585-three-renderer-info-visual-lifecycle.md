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

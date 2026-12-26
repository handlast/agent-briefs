# VW-582｜真实共享材质和纹理所有权

状态：READY（所有者指派）；P1。
## 来源
Three.js 官方手册 How to dispose of Objects：https://threejs.org/manual/pages/how-to-dispose-of-objects.html 。几何、材质、纹理、渲染目标分别管理，场景移除不是释放；共享资源不能随任一实例删除，renderer.info只是计数且部分内部缓存会复用。当前仓有真实r180，先用仓内 loader/API 而非模拟。
## 实际任务
在真实 Three.js r180 使用现有城市预览可用材质/纹理及多个独立展示对象，准备共享引用与释放的小模块：从一个对象移除时保持另一个仍用的材质/纹理，最后合法释放，区别565几何替换。仅显示资源。
## 验收
实际实例和dispose事件，先释放一个实例不释放仍共享资源，末尾才释放；重复操作和未知引用拒绝；CPU事件不是原生显存/渲染通过。
## 交付边界
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。优先仓内真实 city/district、grammar、bake、render、app 与真实 Three r180 加载器 `tools/vw138_three_loader.mjs`，非测试模拟。当前任务只作虚拟装饰与展示、后续自由建造前置，原始权威只读，不改实战、碰撞、结构、角色能力，不做现实工程/武器或物理损伤。使用实际可获得的源；三层独立候选不在main不能冒充。独立纯文本patch、新增预览/模块/文档、基线/候选tree、SHA256与字节、实际输入输出及复跑命令，真截图才叫像素证据，软件CPU/GPU/实机分列，无环境标WAIT_INPUT。禁止推产品main、远端分支/PR、自行派代理或外联，由所有者确认发送回执。

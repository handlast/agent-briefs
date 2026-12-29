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

## 2026-12-26 23:46 独立复验失败专项返工（REVISE，已指派Helium）
实际失败：实际Three MeshBasicMaterial 同一对象 register('a',mat,'material') 和 register('b',mat,'material')，ownerA/B各acquire，release(ownerA,'a') 结果b.refCount=1但b.disposed=true。
验收边界：同一个实际引用不能被独立所有权重复登记，或必须统一计数；释放a禁止销毁b仍使用的资源；末尾一次真实dispose，重复释放、对象别名与跨registry/错误owner不可错计。仅展示资源。
本轮必须先复现上面旧失败，再改最小有效范围，按 [HELIUM-SELF-CHECK.md](../HELIUM-SELF-CHECK.md) 完成真实正例、原反例和至少3个独立适用新旧反例、联合入口或诚实WAIT_INPUT，保留预先期望与实际结果。交回精确原件 SHA/字节、基线/候选tree、补丁、真实测试命令。不得更换原反例使其假绿，不改生产或擅自推main；默认优先复用原已回JS候选，不重造独立假校验器。

## 2026-12-28 02:08 第15套归档（PARTIAL）
材质/纹理/几何真实跨registry保有与释放根实测最终各一次，已过范围PARTIAL；不称显存回收。 [工具与独立复跑](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/DISPLAY-RESOURCE-1)，详[结案](../batches/display-resource-1-packaging-20261228-0208.md)。已过部分不重领，main不动。

## 2026-12-29 10:28｜新回执 REVISE（05:20真实缓冲绝对长度/重复ID/同名不同真实数组漏上传）
[七批实际根复验与精准返工](../batches/helium-seven-batches-20261229-1028-material-first-review.md)。本编号当前范围受新候选失败影响；原已验范围与门禁保留，无擅升旧状态/P级，不重领、不重造通用工具。优先补本批真实反例及实际消费；Neon联合材质范围只保留，不重复。缺实际输入仍WAIT，不推产品main。

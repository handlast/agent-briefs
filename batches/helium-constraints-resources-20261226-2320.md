# Helium 23:20｜自由建造约束与真实预览资源管理12项
Greg J. Badros, Alan Borning, Peter J. Stuckey (2001), The Cassowary Linear Arithmetic Constraint Solving Algorithm, ACM TOCHI 8(4):267–306, DOI 10.1145/504704.504705. 作者稿：https://people.eng.unimelb.edu.au/pstuckey/papers/cassowary-tochi.pdf#page=1 。借鉴增量线性等式/不等式与必需/软偏好层次；仅限虚拟建造布局，非物理结构求解。
Sofien Bouaziz, Mario Deuss, Yuliy Schwartzburg, Thibaut Weise, Mark Pauly (2012), Shape-Up: Shaping Discrete Geometry with Projections, Computer Graphics Forum 31(5):1657–1667, DOI 10.1111/j.1467-8659.2012.03171.x. EPFL 原文：https://infoscience.epfl.ch/record/183433/files/shapeup.pdf#page=1 。§2、3与局限：局部形状投影和最小二乘折中适合装饰几何的可见编辑；不保证全局最优、自相交检测或拓扑变更，不能冒充工程/碰撞合法性。
Three.js 官方手册 How to dispose of Objects：https://threejs.org/manual/pages/how-to-dispose-of-objects.html 。几何、材质、纹理、渲染目标分别管理，场景移除不是释放；共享资源不能随任一实例删除，renderer.info只是计数且部分内部缓存会复用。当前仓有真实r180，先用仓内 loader/API 而非模拟。

同类P3已有执行端正在成组领取，勿重复220–227/364–371或其他已接手组。当前8项高模前置已收到两版，JS真实Three优先，Python离线清单不重复封装。此批专注长期美术可编辑性与当前真实展示资源管理，新10项+既有2项，不新增P3；与23:05前置不同。旧174/177仅在其他执行者未领取时按本批狭义真实源工作。

|任务|优先级|目标|
|---|---|---|
| [VW-576](../tasks/VW-576-linear-layout-required-priority.md) | P2 | 真实建筑参数的必需约束与可选软偏好 |
| [VW-577](../tasks/VW-577-linear-layout-edit-constraint-session.md) | P2 | 连续编辑的约束会话与锁定边界 |
| [VW-578](../tasks/VW-578-shape-projection-planar-decoration.md) | P2 | 虚拟装饰面的平面拟合与可编辑预览 |
| [VW-579](../tasks/VW-579-shape-projection-regular-ornament.md) | P2 | 虚拟装饰的规则圆形与矩形候选 |
| [VW-580](../tasks/VW-580-shape-projection-locked-detail-alignment.md) | P2 | 自由装饰编辑中的接缝对齐与固定端点 |
| [VW-581](../tasks/VW-581-shape-projection-visible-residual-overlay.md) | P2 | 候选装饰形状误差可视化 |
| [VW-582](../tasks/VW-582-three-shared-material-texture-ownership.md) | P1 | 真实共享材质和纹理所有权 |
| [VW-583](../tasks/VW-583-three-render-target-control-lifecycle.md) | P1 | 实际预览阴影目标与控制器的回收边界 |
| [VW-584](../tasks/VW-584-three-preview-scene-switch-reuse.md) | P1 | 真实街区预览切换的显示资源复用 |
| [VW-585](../tasks/VW-585-three-renderer-info-visual-lifecycle.md) | P2 | 真实浏览器预览资源变化观测 |
| [VW-174](../tasks/VW-174-building-constraint-grammar-schema-priority.md) | P2 | 借Cassowary优先级，具体接现有真实外观布局参数，整理可表达的必需/可选关系和有限输入样例，明确冲突规则；保留已审原型，若拿不到旧原件勿声称复用。不是复写旧语法草稿。 |
| [VW-177](../tasks/VW-177-building-opening-facade-edit-constraints.md) | P2 | 从现有真实开口成员读出合法虚拟装饰尺寸/边界，在独立可见预览尝试仅线性可表达的布局选项；保留原洞口/门窗物理表示，不冒充生产开口编辑，不做各建筑特例。 |

固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。优先仓内真实 city/district、grammar、bake、render、app 与真实 Three r180 加载器 `tools/vw138_three_loader.mjs`，非测试模拟。当前任务只作虚拟装饰与展示、后续自由建造前置，原始权威只读，不改实战、碰撞、结构、角色能力，不做现实工程/武器或物理损伤。使用实际可获得的源；三层独立候选不在main不能冒充。独立纯文本patch、新增预览/模块/文档、基线/候选tree、SHA256与字节、实际输入输出及复跑命令，真截图才叫像素证据，软件CPU/GPU/实机分列，无环境标WAIT_INPUT。禁止推产品main、远端分支/PR、自行派代理或外联，由所有者确认发送回执。

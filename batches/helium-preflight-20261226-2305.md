# Helium｜高级模型启动前的联合接入准备（2026-12-26 23:05 北京）
所有者最新要求：今后每次计划启动高级模型，先把前置材料与可并行工作交给Helium，节省高级模型token。当前明确派发8项，6新编号+2旧编号窄范围前置；前两批20项已完整回执，不重领。高阶模型仅待原定额度检查，不能因任务发布就启动。

固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。已有真实城市入口 `web/tw-buildings/city/index.html` importmap 指向 /vendor/three/build/three.module.min.js，并有实际 core module。前两批20份已静审，使用模拟Three而非真正库。青檐三层独立候选未入main，拿不到时不能冒用；本次优先当前真实城市预览。仅虚构游戏展示与非物理建造，原始生成数据只读，禁止改生产核心、实战、碰撞、真实世界结构或武器。

|任务|分级|具体产物|
|---|---|---|
| [VW-570](../tasks/VW-570-vendor-three-real-node-loader.md) | P1 | 真实仓内 Three.js Node 加载器 |
| [VW-571](../tasks/VW-571-browser-real-city-preview-bootstrap.md) | P1 | 复用真实城市预览的独立浏览器入口 |
| [VW-572](../tasks/VW-572-room-json-browser-adapter.md) | P2 | 真实家具输入的浏览器适配 |
| [VW-573](../tasks/VW-573-preview-member-consumer-bridge.md) | P1 | 真实展示成员统一消费接口 |
| [VW-574](../tasks/VW-574-preview-patch-reuse-bundle.md) | P1 | 20份返稿的可逆联合交接包 |
| [VW-575](../tasks/VW-575-preview-real-capture-handoff.md) | P1 | 真实同机位采集的启动与交接 |
| [VW-404](../tasks/VW-404-paper-build-tools-dependency-footprint.md) | P2 | 真实运行依赖清单：对当前城市预览和本轮返回实际模块（若本地存在）逐项列真实import、vendor文件、Node/浏览器API、输入路径与运行命令；这里只整理实际依赖，不另造校验工具。缺原件就明确WAIT。 |
| [VW-565](../tasks/VW-565-preview-buffer-capacity-lifecycle.md) | P1 | 仅真实Three资源替换的前置实验：拿本轮已回代码在实际vendor、真实几何上复跑，记录真实dispose事件和共享属性所有权。依赖570真实loader时等待它或自行使用实际vendor；没有真实环境不得再用模拟通过，不重复改原型，不涉及正式实战。 |

570为真实库基础，565若需要可等570；其余独立推进或诚实报告缺失。574不替代代码接入/最终验收，575不把未生成截图当成完成。所有者手动确认回执；禁止另启高模、修改产品main或外联。不新造纯模拟测试或重复工具，交接材料必须可直接被后续模型消费。

# VW-572｜真实家具输入的浏览器适配

状态：READY（所有者指派），P2。

## 范围
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。已有真实城市入口 `web/tw-buildings/city/index.html` importmap 指向 /vendor/three/build/three.module.min.js，并有实际 core module。前两批20份已静审，使用模拟Three而非真正库。青檐三层独立候选未入main，拿不到时不能冒用；本次优先当前真实城市预览。仅虚构游戏展示与非物理建造，原始生成数据只读，禁止改生产核心、实战、碰撞、真实世界结构或武器。

## 实际任务
复用已返回272/269的真实房间来源（engine/data/interiors/magnet_street_shop.json 等）和家具逻辑，把Node fs读文件与浏览器可加载JSON的消费分离，允许用户提供合法导出数据或使用仓内明确授权的静态副本。保留源hash、房间ID及未测绘标签。不引入第二套虚构房间，不将内部目录无条件全部公开，不重写布局算法。

## 验收
同一仓内输入分别经Node与浏览器适配后字段一致；浏览器缺输入、无家具场景显示WAIT，拒路径越界/未知schema，合法家具辅助显示可供下一模型串接。

## 交付
新增独立目录与必要文档/代码（可逆、无生产改动）；真实输入/运行命令、实际输出SHA/字节、独立patch与候选tree。明确能真实运行的部分与WAIT_INPUT。禁止代传凭据、自动邮件、push、远端分支/PR、自派代理、模拟器冒充真实结果；只由所有者人工确认回执。

## 2026-12-26 23:46 独立复验失败专项返工（REVISE，已指派Helium）
实际失败：parseRoomJson({building_id:'b',cell:.4,furniture:[{id:'f',x:0,z:0}],portals:[{id:'p',bounds_xz:[1,0,NaN,4]}]}) 返回OK；缺 bounds_xz 抛TypeError。
验收边界：拒绝非法或缺失门洞、反向/NaN边界并返回结构化错误而非异常；合法仓内MAGNET/Koen/QFRONT来源标未测绘；核重复ID、伪路径与来源缺失。
本轮必须先复现上面旧失败，再改最小有效范围，按 [HELIUM-SELF-CHECK.md](../HELIUM-SELF-CHECK.md) 完成真实正例、原反例和至少3个独立适用新旧反例、联合入口或诚实WAIT_INPUT，保留预先期望与实际结果。交回精确原件 SHA/字节、基线/候选tree、补丁、真实测试命令。不得更换原反例使其假绿，不改生产或擅自推main；默认优先复用原已回JS候选，不重造独立假校验器。

## 2026-12-28 01:50 共同封装（PARTIAL）
真实静态配方/LOD/房间来源限定域已根独验。 [第14套可用归档](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/PREVIEW-CONSUMER-SAVE-1)，详[结案](../batches/preview-consumer-save-1-packaging-20261228-0150.md)；已验部分不重领，旧固定源/GPU/生产WAIT。

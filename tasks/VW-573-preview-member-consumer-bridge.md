# VW-573｜真实展示成员统一消费接口

状态：READY（所有者指派），P1。

## 范围
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。已有真实城市入口 `web/tw-buildings/city/index.html` importmap 指向 /vendor/three/build/three.module.min.js，并有实际 core module。前两批20份已静审，使用模拟Three而非真正库。青檐三层独立候选未入main，拿不到时不能冒用；本次优先当前真实城市预览。仅虚构游戏展示与非物理建造，原始生成数据只读，禁止改生产核心、实战、碰撞、真实世界结构或武器。

## 实际任务
把本轮已回的458/459/563/564可用部分作为参考，建立一个直接读取实际 bakeSector/memberAt 与属性集合的轻量消费模块：同一个当前实际场景记录连接选中、显示ID、可编辑颜色的目标，禁止每个模块各重新生成一栋、自报world/rev或用虚构数组。仅手工外观调整，用户原始源只读。若返回原件不在环境，说明并只使用当前仓支持接口。

## 验收
两栋、不同机位及LOD、版本更换时已选对象正确失效；使用实际真实缓冲检验一件与另一件的值变化及其他稳定。交模块、真实输入输出和一次可见入口；无浏览器标WAIT，不重复新造验收框架。

## 交付
新增独立目录与必要文档/代码（可逆、无生产改动）；真实输入/运行命令、实际输出SHA/字节、独立patch与候选tree。明确能真实运行的部分与WAIT_INPUT。禁止代传凭据、自动邮件、push、远端分支/PR、自派代理、模拟器冒充真实结果；只由所有者人工确认回执。

## 2026-12-26 23:46 独立复验失败专项返工（REVISE，已指派Helium）
实际失败：对seed11、17真实生成器的nw_01/core/main，position SHA确实不同；同 worldId/revision/building/memberId 的旧键仍 lookup.ok=true。
验收边界：身份绑定真实场景版本/种子或独立生成摘要，变更前旧键不能命中不同几何；真实两楼、切seed、LOD变动、缺version与重复key反例；不得把任意自报版本当来源。
本轮必须先复现上面旧失败，再改最小有效范围，按 [HELIUM-SELF-CHECK.md](../HELIUM-SELF-CHECK.md) 完成真实正例、原反例和至少3个独立适用新旧反例、联合入口或诚实WAIT_INPUT，保留预先期望与实际结果。交回精确原件 SHA/字节、基线/候选tree、补丁、真实测试命令。不得更换原反例使其假绿，不改生产或擅自推main；默认优先复用原已回JS候选，不重造独立假校验器。

## 2026-12-28 01:50 共同封装（PARTIAL）
真实静态配方/LOD/房间来源限定域已根独验。 [第14套可用归档](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/PREVIEW-CONSUMER-SAVE-1)，详[结案](../batches/preview-consumer-save-1-packaging-20261228-0150.md)；已验部分不重领，旧固定源/GPU/生产WAIT。


## 18:10｜所有者定向发布第一人称可玩建造Demo
按[六包具体分工](../batches/helium-first-person-creative-demo-20261228-1810.md)复用原有接口，严格真实消费/8正12反及联合6正8反；原状态、已验范围及认领不变，缺依赖或实际浏览器标WAIT，不重复领，不改main。


## 18:35｜根与原生Sol首次真实Demo复核
[具体反例和正常浏览器阻塞](../batches/helium-fp-demo-independent-sol-review-20261228-1835.md)。新回件7份145/145通过但整体REVISE，已有真实有限函数/原验收范围及原依赖保持，不将临时诊断冒充正式可玩。按本编号相关缺口最小返工；Astra联合入口在途、不重做同路径，不推main。

# VW-565｜几何属性容量变化时安全替换展示资源

状态：READY（仅所有者指派后领取），优先级 P1；独立预览实现，不等其他候选。

## 来源
Three.js 官方 BufferAttribute 文档（技术文档，未标单篇出版日期）：https://threejs.org/docs/pages/BufferAttribute.html 。属性元素数与itemSize不同，局部上传范围按元素、needsUpdate触发下一次更新、版本增加；先检仓内Three.js实际版本与方法，不能把在线最新API当成本仓已支持。

## 工作
在独立展示页用真实两种合法建筑配置生成不同缓冲长度，验证保留原资源到新展示资源完整就绪后原子切换；属性数组固定容量不能强行复用时创建新几何，并只释放本模块实际持有的旧显示资源。仅合法建筑设计选项与渲染资源生命周期，不处理实战或现实物理。

## 验收
连续20次真实配置切换；采实际BufferGeometry计数、dispose事件、旧展示资源引用与新memberAt；失败或取消保持当前显示，共享属性不得误释放；真实截图和如实软件/硬件区分。不重写VW170实战渲染器。

## 共同约束与交付
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。从实际 `web/tw-buildings/city/district.mjs:planDistrict`、`grammar.mjs:generateBuilding` 与 `bake.mjs:bakeSector` 获取真实成员、缓冲；使用 seed11 和至少另一真实楼作例。已有 VW425/R3 可作为静态来源门禁，不能把复验报告当实际新画面。若需要不同实际源，报告其路径、hash及运行命令；缺输入标 WAIT_INPUT。三层独立候选不在main且不得凭空假设可用。
独立新增 `web/tw-buildings/research/vw-565/`（用实际编号替换ID）及必要独立测试/文档，不改生产核心、现有工具、真实游戏权威或碰撞；不涉及现实工程/武器、不自行派代理、不推main/建远端分支/PR。只有浏览器真实采集才称像素证据；软件WebGL不是原生GPU。完整独立纯文本patch、精确基线/候选tree、SHA256、字节、实际命令、实际来源、结果与未测项；可视化成果用实际截图或可运行预览，不用合成数据冒充真实产物。若条件不足则真实部分交付+WAIT_INPUT。每项独立交回，所有者手动确认发邮件。

## 2026-12-28 00:50 B组增量独立复验（REVISE）
真实三seed借阅geometry→替换→最后releaseReader后dispose事件0。保留20次原切换测试；必须真实释放一次，两个独立读者、失败切换、跨注册表引用，不误释。与582/568合看。 8/8 原测保留；本失败实证详[本轮架构论文与B组联合反例](../batches/research-20261228-0050-shared-module-contracts-and-appearance.md)。先积累共同封装，等待所有者指派，不重复派、新编号或推main；真实运行/GPU仍按未测声明。

## 2026-12-28 02:08 第15套归档（PARTIAL）
真实三seed借阅释放漏事件已通过共同工具消除；只支持真实同步单模块受限资源，生产/GPU WAIT。 [工具与独立复跑](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/DISPLAY-RESOURCE-1)，详[结案](../batches/display-resource-1-packaging-20261228-0208.md)。已过部分不重领，main不动。

## 2026-12-29 10:28｜新回执 REVISE（05:20真实缓冲绝对长度/重复ID/同名不同真实数组漏上传）
[七批实际根复验与精准返工](../batches/helium-seven-batches-20261229-1028-material-first-review.md)。本编号当前范围受新候选失败影响；原已验范围与门禁保留，无擅升旧状态/P级，不重领、不重造通用工具。优先补本批真实反例及实际消费；Neon联合材质范围只保留，不重复。缺实际输入仍WAIT，不推产品main。

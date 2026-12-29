# VW-563｜成员身份到实际属性缓冲元素范围

状态：READY（仅所有者指派后领取），优先级 P1；独立预览实现，不等其他候选。

## 来源
Three.js 官方 BufferAttribute 文档（技术文档，未标单篇出版日期）：https://threejs.org/docs/pages/BufferAttribute.html 。属性元素数与itemSize不同，局部上传范围按元素、needsUpdate触发下一次更新、版本增加；先检仓内Three.js实际版本与方法，不能把在线最新API当成本仓已支持。

## 工作
从当前 bakeSector 实际 macro/detail 生成的 indexed BufferGeometry 读取真实 position/normal/aCol/aUv/aSem/index 和 memberAt，形成可供预览选择与着色局部更新使用的成员→属性元素范围查询。不是新增权威身份或VW348绘制溯源替代，复用已有映射；不得按固定每构件顶点数推算。

## 验收
对真实两楼的多个不连续成员查实际顶点索引，验证 itemSize 3/2/4，重复/共享顶点、LOD重排和跨批时明确共享/不支持；禁止把三角index偏移等同属性元素偏移。提供实际范围和可运行高亮页或调试入口。

## 共同约束与交付
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。从实际 `web/tw-buildings/city/district.mjs:planDistrict`、`grammar.mjs:generateBuilding` 与 `bake.mjs:bakeSector` 获取真实成员、缓冲；使用 seed11 和至少另一真实楼作例。已有 VW425/R3 可作为静态来源门禁，不能把复验报告当实际新画面。若需要不同实际源，报告其路径、hash及运行命令；缺输入标 WAIT_INPUT。三层独立候选不在main且不得凭空假设可用。
独立新增 `web/tw-buildings/research/vw-563/`（用实际编号替换ID）及必要独立测试/文档，不改生产核心、现有工具、真实游戏权威或碰撞；不涉及现实工程/武器、不自行派代理、不推main/建远端分支/PR。只有浏览器真实采集才称像素证据；软件WebGL不是原生GPU。完整独立纯文本patch、精确基线/候选tree、SHA256、字节、实际命令、实际来源、结果与未测项；可视化成果用实际截图或可运行预览，不用合成数据冒充真实产物。若条件不足则真实部分交付+WAIT_INPUT。每项独立交回，所有者手动确认发邮件。

## 2026-12-28 00:50 B组增量独立复验（REVISE）
真实三seed 11/17/23 的 nw_01 detail frameT0：tier-local范围错读全局index，返回另一成员顶点。必须消费原bakeSector.lists[tier]及独立真实memberAt/LOD验证；不能靠固定阈值。 8/8 原测保留；本失败实证详[本轮架构论文与B组联合反例](../batches/research-20261228-0050-shared-module-contracts-and-appearance.md)。先积累共同封装，等待所有者指派，不重复派、新编号或推main；真实运行/GPU仍按未测声明。

## 2026-12-28 02:24 共同接口结案（PARTIAL）
已验归档 [ENGINE-CONTRACT-1](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/ENGINE-CONTRACT-1)，三真实seed错写24→0、真实目标24、逐字节恢复，同一activeBuffers和共用颜色写。只可信独占静态副本，外部post-open几何改动不作连续来源证明，GPU/生产WAIT。见[结案](../batches/engine-contract-1-packaging-20261228-0224.md)，勿重领通过部分。

## 2026-12-29 10:28｜新回执 REVISE（05:20真实缓冲绝对长度/重复ID/同名不同真实数组漏上传）
[七批实际根复验与精准返工](../batches/helium-seven-batches-20261229-1028-material-first-review.md)。本编号当前范围受新候选失败影响；原已验范围与门禁保留，无擅升旧状态/P级，不重领、不重造通用工具。优先补本批真实反例及实际消费；Neon联合材质范围只保留，不重复。缺实际输入仍WAIT，不推产品main。

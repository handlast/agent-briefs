# VW-564｜真实预览选择成员的局部颜色上传

状态：READY（仅所有者指派后领取），优先级 P1；独立预览实现，不等其他候选。

## 来源
Three.js 官方 BufferAttribute 文档（技术文档，未标单篇出版日期）：https://threejs.org/docs/pages/BufferAttribute.html 。属性元素数与itemSize不同，局部上传范围按元素、needsUpdate触发下一次更新、版本增加；先检仓内Three.js实际版本与方法，不能把在线最新API当成本仓已支持。

## 工作
在独立城市预览中对真实选中构件更换显示颜色，复用当前 bakeSector 的 actual aCol 属性，更新相应真实范围（若仓内版本支持）或诚实回退完整aCol上传。保持坐标/法线/UV/语义/index和其他成员不变。只处理固定布局下显示色，不做新材质模型或改变游戏状态。

## 验收
同机位A1/B/A2实际截图、前后六缓冲哈希与调用日志；两个分散目标、共享顶点影响域、错误范围、无变化不上传，回退后画面同源。日志区分API提交字节和真实GPU，不能宣称硬件收益。

## 共同约束与交付
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。从实际 `web/tw-buildings/city/district.mjs:planDistrict`、`grammar.mjs:generateBuilding` 与 `bake.mjs:bakeSector` 获取真实成员、缓冲；使用 seed11 和至少另一真实楼作例。已有 VW425/R3 可作为静态来源门禁，不能把复验报告当实际新画面。若需要不同实际源，报告其路径、hash及运行命令；缺输入标 WAIT_INPUT。三层独立候选不在main且不得凭空假设可用。
独立新增 `web/tw-buildings/research/vw-564/`（用实际编号替换ID）及必要独立测试/文档，不改生产核心、现有工具、真实游戏权威或碰撞；不涉及现实工程/武器、不自行派代理、不推main/建远端分支/PR。只有浏览器真实采集才称像素证据；软件WebGL不是原生GPU。完整独立纯文本patch、精确基线/候选tree、SHA256、字节、实际命令、实际来源、结果与未测项；可视化成果用实际截图或可运行预览，不用合成数据冒充真实产物。若条件不足则真实部分交付+WAIT_INPUT。每项独立交回，所有者手动确认发邮件。

## 2026-12-26 23:46 独立复验失败专项返工（REVISE，已指派Helium）
实际失败：真实createColorSubrangeSession()；对同一member两次应用0x445566，第二次 uploadBytes=288，version 1→2。
验收边界：无变化时不修改数组、不追加updateRange、不增version、uploadBytes=0；对真实不连续/共享范围报告限制或确证隔离；覆盖不同成员、恢复原色与非目标缓冲哈希。
本轮必须先复现上面旧失败，再改最小有效范围，按 [HELIUM-SELF-CHECK.md](../HELIUM-SELF-CHECK.md) 完成真实正例、原反例和至少3个独立适用新旧反例、联合入口或诚实WAIT_INPUT，保留预先期望与实际结果。交回精确原件 SHA/字节、基线/候选tree、补丁、真实测试命令。不得更换原反例使其假绿，不改生产或擅自推main；默认优先复用原已回JS候选，不重造独立假校验器。

## 2026-12-28 00:50 B组增量独立复验（REVISE）
真实三seed detail frameT0 改色返回ok，非目标24顶点变化，目标24顶点变化0。优先复用563真实范围；原同色零上传已修，不重复。 8/8 原测保留；本失败实证详[本轮架构论文与B组联合反例](../batches/research-20261228-0050-shared-module-contracts-and-appearance.md)。先积累共同封装，等待所有者指派，不重复派、新编号或推main；真实运行/GPU仍按未测声明。

## 2026-12-28 02:24 共同接口结案（PARTIAL）
已验归档 [ENGINE-CONTRACT-1](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/ENGINE-CONTRACT-1)，三真实seed错写24→0、真实目标24、逐字节恢复，同一activeBuffers和共用颜色写。只可信独占静态副本，外部post-open几何改动不作连续来源证明，GPU/生产WAIT。见[结案](../batches/engine-contract-1-packaging-20261228-0224.md)，勿重领通过部分。

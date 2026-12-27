# VW-567｜默认外观与局部手工覆盖的显式顺序

状态：READY（仅所有者指派后领取），优先级 P2；独立预览实现，不等其他候选。

## 来源
OpenUSD 官方教程 Authoring Variants，24.08 版本：https://openusd.org/24.08/tut_authoring_variants.html 。借鉴备选方案、局部覆盖强弱顺序、编辑层与合成导出分离；不引入USD依赖或照搬其完整优先级规则。

## 工作
定义本项目简明的外观优先规则：明确用户局部覆盖>当前选中方案>原生成显示。使用真实单栋三个成员展示切换整栋配色后局部手工选择保持，并支持仅移除局部覆盖。独立预览，不改真实生成源；区别VW466地块合成与VW462结构重绑定。

## 验收
两楼同role、同栋不同成员、无覆盖/空值区别、非法版本拒绝；切换/恢复连续操作，独立重生成真实基础对照；不能丢弃既有覆盖或跨楼串色。

## 共同约束与交付
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。从实际 `web/tw-buildings/city/district.mjs:planDistrict`、`grammar.mjs:generateBuilding` 与 `bake.mjs:bakeSector` 获取真实成员、缓冲；使用 seed11 和至少另一真实楼作例。已有 VW425/R3 可作为静态来源门禁，不能把复验报告当实际新画面。若需要不同实际源，报告其路径、hash及运行命令；缺输入标 WAIT_INPUT。三层独立候选不在main且不得凭空假设可用。
独立新增 `web/tw-buildings/research/vw-567/`（用实际编号替换ID）及必要独立测试/文档，不改生产核心、现有工具、真实游戏权威或碰撞；不涉及现实工程/武器、不自行派代理、不推main/建远端分支/PR。只有浏览器真实采集才称像素证据；软件WebGL不是原生GPU。完整独立纯文本patch、精确基线/候选tree、SHA256、字节、实际命令、实际来源、结果与未测项；可视化成果用实际截图或可运行预览，不用合成数据冒充真实产物。若条件不足则真实部分交付+WAIT_INPUT。每项独立交回，所有者手动确认发邮件。

## 2026-12-27 10:24 Dot 独立复验：PARTIAL
固定 c24d267 实际基线，原件SHA/字节、独立候选tree及单件正反应用均吻合；10组原测试脚本在真实Node24/Three r180全部通过，但独立探针结果如下。真实矩形成员局部颜色与恢复可保；未知role接受并提升revision，顶点范围按固定四边形比例推算而非读真实index；限定已验证范围。 保留已证核心，针对本反例最小范围返工，以真正独立来源和实际消费复跑，不重开新编号、不以自报通过为验收。 浏览器/GPU/生产入口均WAIT_INPUT，不改main。

## 2026-12-27 10:50 R2独立验收（PARTIAL）
PARTIAL：已按实际index定位，未知role旧例拒；但dispose()后setLocalOverride真实成员仍返回rev2并写buffer，需终态幂等释放且旧引用不再编辑。保留颜色核心。
九份R2原件和报告10/10字节/SHA、9/9独立基线树及反向应用、原自测9/9（真实Node24/Three r180）；7个不涉及grammar的联合树 c38cec3a791957cc14b0cd4a3072291c58ace912，另加588八件 ea193a5ee2251f43c30411468aed345c936c6a7b；590不能直接共同应用，grammar.mjs:222冲突。保留旧反例真实修复及合法核心，独立定向4 REVISE、5 PARTIAL；GPU/浏览器/生产WAIT。
详见[本批精准返工](../batches/helium-rework-r2-20261227-1050.md)。保留已证部分，不重写、不认定生产通过。

## 2026-12-28 00:50 B组增量独立复验（REVISE）
真实三seed setLocalOverride→clearLocalOverride 后aCol与原生成逐元素不同；复用实际urbanAlbedoFor/buildingKey及563正确范围，不以getter替代缓冲。保留dispose终态修复。 8/8 原测保留；本失败实证详[本轮架构论文与B组联合反例](../batches/research-20261228-0050-shared-module-contracts-and-appearance.md)。先积累共同封装，等待所有者指派，不重复派、新编号或推main；真实运行/GPU仍按未测声明。

## 2026-12-28 02:24 共同接口结案（PARTIAL）
已验归档 [ENGINE-CONTRACT-1](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/ENGINE-CONTRACT-1)，三真实seed错写24→0、真实目标24、逐字节恢复，同一activeBuffers和共用颜色写。只可信独占静态副本，外部post-open几何改动不作连续来源证明，GPU/生产WAIT。见[结案](../batches/engine-contract-1-packaging-20261228-0224.md)，勿重领通过部分。

# VW-569｜外观编辑会话保存与可见结果导出

状态：PREP_REVIEWED（北京11:54根独验；限定离线，等待封装）

## 来源
OpenUSD 官方教程 Authoring Variants，24.08 版本：https://openusd.org/24.08/tut_authoring_variants.html 。借鉴备选方案、局部覆盖强弱顺序、编辑层与合成导出分离；不引入USD依赖或照搬其完整优先级规则。

## 工作
在独立展示页提供可下载的会话JSON和合成展示快照两个明确产物。会话包含实际来源/版本、用户选择、局部覆盖与选项；再次读取同源时恢复可见效果，合成输出只描述当时画面，不能反写原生成器或伪装成可继续编辑的权威文件。

## 验收
真实两栋会话A→B→重新启动加载，逐对象外观与原来的显示核对；未知版本/字段/缺失源拒绝或等待，保存不改基础源；合成快照与可编辑会话不能混用。至少一次真实页面关闭/重新加载与截图。

## 共同约束与交付
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。从实际 `web/tw-buildings/city/district.mjs:planDistrict`、`grammar.mjs:generateBuilding` 与 `bake.mjs:bakeSector` 获取真实成员、缓冲；使用 seed11 和至少另一真实楼作例。已有 VW425/R3 可作为静态来源门禁，不能把复验报告当实际新画面。若需要不同实际源，报告其路径、hash及运行命令；缺输入标 WAIT_INPUT。三层独立候选不在main且不得凭空假设可用。
独立新增 `web/tw-buildings/research/vw-569/`（用实际编号替换ID）及必要独立测试/文档，不改生产核心、现有工具、真实游戏权威或碰撞；不涉及现实工程/武器、不自行派代理、不推main/建远端分支/PR。只有浏览器真实采集才称像素证据；软件WebGL不是原生GPU。完整独立纯文本patch、精确基线/候选tree、SHA256、字节、实际命令、实际来源、结果与未测项；可视化成果用实际截图或可运行预览，不用合成数据冒充真实产物。若条件不足则真实部分交付+WAIT_INPUT。每项独立交回，所有者手动确认发邮件。

## 2026-12-27 10:24 Dot 独立复验：REVISE
固定 c24d267 实际基线，原件SHA/字节、独立候选tree及单件正反应用均吻合；10组原测试脚本在真实Node24/Three r180全部通过，但独立探针结果如下。revision5→负1仍applied，且仅会话字段无真实重新烘焙结果。 保留已证核心，针对本反例最小范围返工，以真正独立来源和实际消费复跑，不重开新编号、不以自报通过为验收。 浏览器/GPU/生产入口均WAIT_INPUT，不改main。

## 2026-12-27 10:50 R2独立验收（REVISE）
REVISE：负rev/回退已拒，但Number.MAX_SAFE_INTEGER+1=9007199254740992被序列化、重载并提交。版本必须safe integer且溢出fail-closed；重复/旧版本拒绝，保留实际rebake。
九份R2原件和报告10/10字节/SHA、9/9独立基线树及反向应用、原自测9/9（真实Node24/Three r180）；7个不涉及grammar的联合树 c38cec3a791957cc14b0cd4a3072291c58ace912，另加588八件 ea193a5ee2251f43c30411468aed345c936c6a7b；590不能直接共同应用，grammar.mjs:222冲突。保留旧反例真实修复及合法核心，独立定向4 REVISE、5 PARTIAL；GPU/浏览器/生产WAIT。
详见[本批精准返工](../batches/helium-rework-r2-20261227-1050.md)。保留已证部分，不重写、不认定生产通过。


## 2026-12-27 11:54 独立复验
PREP_REVIEWED：超安全整数rev序列化/加载均拒，旧反例过；保留有限variant会话工具。。证据与原件见[14项复验](../batches/profile-opening-rework-20261227-1154.md)。原生GPU/UI/实战 WAIT_INPUT。


## 2026-12-28 19:37｜有依赖的玩家体验准备包
仅在原真实接口依赖及无重复认领明确时执行；保留现有成果和WAIT范围。 [19:37 定向工作包](../batches/helium-player-building-priority-20261228-1937.md)。不改变旧有限验收范围和产品main，不修改现有UI，与Sol地板修复不重复。


## 2026-12-29 03:50 优先P1（原P2；此前限定验收及认领不变）
原ABC实际浏览器QuotaExceeded后仍提示保存成功，B只在当前textarea，重开恢复旧A；正常跨种子控件不同步、真实存档恢复异常导致源与画面不一致。[独立真实复跑及7项验收](../batches/research-20261229-0350-creative-save-durable-restore.md)。沿同一ABC存档返工者、612/606既有依赖补实际写入、回读及导出/重开保护，不重复派初版。原限定离线PREP范围不升，真实新消费者验收待返工。


## 2026-12-29 11:03｜Neon 材质联合独验精准返修
[独立实证及前置分工](../batches/creative-material-realism-1-independent-20261229-1103.md)：真实批量恢复入unknownRecipe且烘焙失败、异常undo仍推进版本及退役ID；原子验证实际材料消费者与回退。保留旧有限通过、状态/优先级/认领；按本号对应边界，缺依赖WAIT，不重复启动整个Neon联合包，产品main不动。


## 2026-12-29 15:38｜玩家体验原号优先队列
[具体证据、范围与验收](../batches/helium-p012-playability-priority-20261229-1538.md)。保留原状态/P级/既有负责人；只在真实输入明确且无人领时领取，已领取增量转原负责人，P2人工；不重复M材质/G拖绘、共用验收器，不改产品main。


## 2026-12-30 22:04 附：Tiny Glade 公开开发参考
[原作者参考文档包](../references/tiny-glade-developer-reference-pack-20261230.md)，本任务查阅：TG-02 / TG-03，源身份及风格/方案保存。仅参考公开证据与原创工程路线，沿本任务真实入口、原状态/领取及验收继续；不新增工具、分支或重复任务。

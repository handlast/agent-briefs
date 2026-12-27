# VW-562｜可见编辑历史、撤销与重做

状态：READY（仅所有者指派后领取），优先级 P2；独立预览实现，不等其他候选。

## 来源
Robert Nystrom (2014), Game Programming Patterns, Command（作者书稿，非论文）：https://github.com/munificent/game-programming-patterns/blob/master/book/command.markdown 。借鉴将用户操作与执行分离、记录必要旧值、历史游标和可撤销操作；不复制示例代码。

## 工作
独立城市展示页，记录实际外观编辑命令历史游标并提供撤销/重做按钮或键位；用当前可证源ID、源版本和每次变更必要的旧显示值。仅编辑预览，非生产或联机命令；不重写VW181的拖拽几何入口。

## 验收
实际至少三步异构外观操作；撤销两次、重做一次再编辑，旧redo尾部不能复活；重复点击、空历史、切换建筑/版本、复原后未选择者不变。提供连续截图/真实导出的状态，不以假nonce证明。

## 共同约束与交付
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。从实际 `web/tw-buildings/city/district.mjs:planDistrict`、`grammar.mjs:generateBuilding` 与 `bake.mjs:bakeSector` 获取真实成员、缓冲；使用 seed11 和至少另一真实楼作例。已有 VW425/R3 可作为静态来源门禁，不能把复验报告当实际新画面。若需要不同实际源，报告其路径、hash及运行命令；缺输入标 WAIT_INPUT。三层独立候选不在main且不得凭空假设可用。
独立新增 `web/tw-buildings/research/vw-562/`（用实际编号替换ID）及必要独立测试/文档，不改生产核心、现有工具、真实游戏权威或碰撞；不涉及现实工程/武器、不自行派代理、不推main/建远端分支/PR。只有浏览器真实采集才称像素证据；软件WebGL不是原生GPU。完整独立纯文本patch、精确基线/候选tree、SHA256、字节、实际命令、实际来源、结果与未测项；可视化成果用实际截图或可运行预览，不用合成数据冒充真实产物。若条件不足则真实部分交付+WAIT_INPUT。每项独立交回，所有者手动确认发邮件。


## 2026-12-28 03:20 共同封装准备（未新派发）
PARTIAL不变：历史游标必须与同一真实颜色事务的成功结果一起提交。三笔→撤两→重做一→新编辑，丢弃旧redo尾且失败不移游标；新加载版本不能用旧键。UI/GPU/生产WAIT。 [三源与候选复验矩阵](../batches/research-20261228-0320-appearance-history-reversible-state.md)。


## 2026-12-28 05:20 共事务边界补证（非新派发）
真实外观共同写入成功才移动游标并截断redo尾；失败、过期、取消、零变更不追加，重新载入旧引用失效，必要时同步重入检查。仅现存静态接口。 [三源及待实跑矩阵](../batches/research-20261228-0520-commit-boundary-and-stale-command.md)。本轮仅准备文档，旧状态、优先级保持。


## 2026-12-28 06:20 已验A2接口下的历史准备（非新派发）
在同一真实A2写者的状态下，有限状态序列 A→B→C→撤2→重做1→D；每步独立读回实际色/历史/游标/账本及容量，分支丢弃和失效代不得复活。容量不足的恢复前置拒绝或明确不可用，不用假历史掩盖。 [三源与实际待执行序列](../batches/research-20261228-0620-appearance-history-transition-tests.md)。本轮仅接口与历史证据核对，无新实测、旧状态/优先级保持。


## 2026-12-28 06:33 B-HISTORY共同封装已领取
唯一云 Astra High Standard 开始561/562真实多件静态外观组和线性撤销/重做，共用已验实际写者及身份范围。保持原状态/优先级，不重复领取，等待独验。 [共同接口计划](../batches/cloud-astra-shared-interface-roadmap-20261228-0029.md)。


## 2026-12-28 06:46 B-HISTORY 独立验收结案
第21套 APPEARANCE-HISTORY-1 已独验并入独立归档，561/562限定静态PARTIAL，不重复领取。真实2–32件同楼线性颜色组、独占64成功组且满额仍可撤销重做；根55项与额外seed41/43，48顶点每组、恢复七缓冲全等、正逆精确。旧425/屏幕/GPU/生产WAIT，暂存整份色数组，未改权威几何。不改变原任务整体优先级；[报告](../batches/appearance-history-1-packaging-20261228-0646.md)。

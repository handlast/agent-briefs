# VW-561｜预览多件外观编辑的原子操作组

状态：READY（仅所有者指派后领取），优先级 P2；独立预览实现，不等其他候选。

## 来源
Robert Nystrom (2014), Game Programming Patterns, Command（作者书稿，非论文）：https://github.com/munificent/game-programming-patterns/blob/master/book/command.markdown 。借鉴将用户操作与执行分离、记录必要旧值、历史游标和可撤销操作；不复制示例代码。

## 工作
真实两栋的生成成员与当前外观选项，做可直接在页面试用的多选外观指令组；例如同时切换若干窗框颜色或装饰显示。只更新明确选择的显示副本，统一提交/取消；其中任一成员指向未知版本时失败，不把已经编辑过的其他件恢复成默认。

## 验收
先局部预览，成功后一次提交；组内无效ID、失败后旧数组逐字节、同角色不同楼、重复组操作及两楼相继编辑。交实际页面和至少一组可见提交/撤销图。

## 共同约束与交付
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。从实际 `web/tw-buildings/city/district.mjs:planDistrict`、`grammar.mjs:generateBuilding` 与 `bake.mjs:bakeSector` 获取真实成员、缓冲；使用 seed11 和至少另一真实楼作例。已有 VW425/R3 可作为静态来源门禁，不能把复验报告当实际新画面。若需要不同实际源，报告其路径、hash及运行命令；缺输入标 WAIT_INPUT。三层独立候选不在main且不得凭空假设可用。
独立新增 `web/tw-buildings/research/vw-561/`（用实际编号替换ID）及必要独立测试/文档，不改生产核心、现有工具、真实游戏权威或碰撞；不涉及现实工程/武器、不自行派代理、不推main/建远端分支/PR。只有浏览器真实采集才称像素证据；软件WebGL不是原生GPU。完整独立纯文本patch、精确基线/候选tree、SHA256、字节、实际命令、实际来源、结果与未测项；可视化成果用实际截图或可运行预览，不用合成数据冒充真实产物。若条件不足则真实部分交付+WAIT_INPUT。每项独立交回，所有者手动确认发邮件。

## 2026-12-26 23:46 独立复验失败专项返工（REVISE，已指派Helium）
实际失败：真实createAtomicAppearanceGroup()；同一member先组A设0x112233，后组B设0x445566，调用A.undo()实际变13946823（旧色），覆盖了B。
验收边界：旧命令拒绝或明确版本化冲突，不覆盖最新状态；正常按序撤销与其他成员未选状态保持；重复/跨楼错源组必须拒。
本轮必须先复现上面旧失败，再改最小有效范围，按 [HELIUM-SELF-CHECK.md](../HELIUM-SELF-CHECK.md) 完成真实正例、原反例和至少3个独立适用新旧反例、联合入口或诚实WAIT_INPUT，保留预先期望与实际结果。交回精确原件 SHA/字节、基线/候选tree、补丁、真实测试命令。不得更换原反例使其假绿，不改生产或擅自推main；默认优先复用原已回JS候选，不重造独立假校验器。


## 2026-12-28 03:20 共同封装准备（未新派发）
REVISE不变：历史A→B后旧A直接undo覆盖B是真旧反例。统一ENGINE当前写色会话、原子回退及失败不移历史，真实两楼、多目标/跨源/失效版本、按序撤B再撤A，实际缓冲恢复；不承诺选择性撤销。 [三源与候选复验矩阵](../batches/research-20261228-0320-appearance-history-reversible-state.md)。

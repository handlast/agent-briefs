# Helium｜可逆预览编辑、真实缓冲及外观变体（2026-12-26 22:50 北京）
三份原始资料（不是三篇学术论文）#117–119：
- Robert Nystrom (2014), Game Programming Patterns, Command（作者书稿，非论文）：https://github.com/munificent/game-programming-patterns/blob/master/book/command.markdown 。借鉴将用户操作与执行分离、记录必要旧值、历史游标和可撤销操作；不复制示例代码。
- Three.js 官方 BufferAttribute 文档（技术文档，未标单篇出版日期）：https://threejs.org/docs/pages/BufferAttribute.html 。属性元素数与itemSize不同，局部上传范围按元素、needsUpdate触发下一次更新、版本增加；先检仓内Three.js实际版本与方法，不能把在线最新API当成本仓已支持。
- OpenUSD 官方教程 Authoring Variants，24.08 版本：https://openusd.org/24.08/tut_authoring_variants.html 。借鉴备选方案、局部覆盖强弱顺序、编辑层与合成导出分离；不引入USD依赖或照搬其完整优先级规则。

本轮12项（新编号561–569九项、既有180/503/543三项）。22:44的8项及先前已返回的批次请不要重复领。前一批仍可独立处理。当前先做可见的通用游戏展示状态/建筑自由编辑前置，不触及实战/角色事件、现实损伤、武器或生产权威。各任务并行，若已被其他执行者领取则跳过并注明，不覆盖。463既有命令合同保留参考，不重复派。

|编号|优先级|实际交付|
|---|---|---|
| [VW-561](../tasks/VW-561-preview-command-atomic-group.md) | P2 | 预览多件外观编辑的原子操作组 |
| [VW-562](../tasks/VW-562-preview-command-history-cursor.md) | P2 | 可见编辑历史、撤销与重做 |
| [VW-563](../tasks/VW-563-preview-buffer-member-spans.md) | P1 | 成员身份到实际属性缓冲元素范围 |
| [VW-564](../tasks/VW-564-preview-buffer-color-subrange.md) | P1 | 真实预览选择成员的局部颜色上传 |
| [VW-565](../tasks/VW-565-preview-buffer-capacity-lifecycle.md) | P1 | 几何属性容量变化时安全替换展示资源 |
| [VW-566](../tasks/VW-566-preview-variant-role-catalog.md) | P2 | 可选建筑外观方案目录 |
| [VW-567](../tasks/VW-567-preview-variant-override-precedence.md) | P2 | 默认外观与局部手工覆盖的显式顺序 |
| [VW-568](../tasks/VW-568-preview-variant-instance-isolation.md) | P2 | 共享模板的独立实例外观选择 |
| [VW-569](../tasks/VW-569-preview-variant-session-roundtrip.md) | P2 | 外观编辑会话保存与可见结果导出 |
| [VW-180](../tasks/VW-180-building-incremental-edit-identity-budget.md) | P2 | 命令旧值与增量预算实际化：实际预览外观编辑前后记录真实被改的属性/成员旧值和字节，比较全量副本与小增量的实际CPU、历史内存；只做记录器，不重写181 UI或562游标，真实范围来源明确。 |
| [VW-503](../tasks/VW-503-paper-self-adjusting-granularity-benchmark.md) | P3 | 真实局部更新资源成本：在实际城市预览比较一次真实色彩编辑时局部属性更新和重新bake完整几何的CPU与API上传字节，1/5/30栋、不同选择比例，控制相同画面与数据来源；原生GPU缺失WAIT，不把算式当实测。与563–565实现分离。 |
| [VW-543](../tasks/VW-543-paper-example-graph-grammar-bounded-rule-variation-and-user-locks.md) | P2 | 真实多方案选择保留用户锁定：只利用实际生成器可支持的建筑外观配置与真实角色，做多个合法候选选择面板；固定用户指定角色的外观后重新产生候选，锁定不丢，不要求随机几何或伪造不可用属性。与566目录确定性、567覆盖顺序分离。 |

共同基线 c24d267347167d932f0bc8b84139ff7ddfd53852，tree 031f1e56c44b5c59385326641c1f3e8a7841e388。实际调用真实生成器与现有工具，缺真实输入等候。每项独立、可运行的可见产物优先，不再制造纯验证器；截图必须实际软件/原生环境所得，报告二者区别。既有项仅上述实际窄切片，原状态/分级不变；新编号READY不等于验收。
每项补丁、树、SHA256与字节及报告；由所有者确认邮件发送。禁止自行外联、派代理、推动产品main或创建远端PR。

# VW-463｜交互建筑语法与自由建造：未来联机编辑的单一事实命令草稿

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源与范围
Markus Lipp, Peter Wonka, Michael Wimmer (2008), *Interactive Visual Editing of Grammars for Procedural Architecture*, ACM TOG 27(3), 102:1–10，[DOI 10.1145/1360612.1360701](https://doi.org/10.1145/1360612.1360701)，[TU Wien 原文与项目](https://www.cg.tuwien.ac.at/research/publications/2008/LIPP-2008-IEV/)。核心思想是通过形状生成层次、精确定位和语义定位，保存对生成实例的局部修改，允许整体重新生成时保留用户单独定制，而不为每扇窗建立独立规则。不复制论文图/源码。结合用户公开学习Tiny Glade建造的目标，学公开开发理念而不猜闭源实现；黑客松前只为现有真实都市组件和统一SSOT准备可复用契约，不改玩法。与VW173–182几何编辑与约束门禁、449–456构件与游戏破碎区别，本组研究‘生成规则—玩家编辑—生成实体’持久绑定，后续多人是本项目扩展，不声称原论文实现联机。

## 独立工作
将规则编辑与局部覆盖作为可版本化的有限命令（scene、lot、base_rev、exact/semantic定位、变更、命令ID），研究两玩家对不同节点、同一节点和跨层编辑的冲突处理；权威后端接受/拒绝、前端只读重算。明确这是在论文局部编辑之上的自家联机扩展，不是论文已实现。

## 验收与反例
在真实生成数据上独立三序列演练，同命令重复不重复生成、旧revision明确拒、不同玩家竞争有一致结果/冲突记录、局部编辑不跨所有者、重连恢复的真实版本证明；只离线无实际网络性能结论，区别VW292–298传输差分。

## 交付
- 仅新增 `tools/vw_interactive_grammar_463/`、`tests/test_vw_interactive_grammar_463.*`、`docs/research/VW-463-INTERACTIVE-GRAMMAR.md` 独立必要文件；不改生产/原工具、不推、不自行派代理、不依赖未回候选。
- 精确基线/tree、真实来源及全部必要身份和几何属性，输入输出SHA/字节、独立正反例、范围、错误恢复与CPU实测；浏览器、原生GPU、联机、实战未实测明确WAIT_INPUT。
- 每项独立纯文本patch、报告及SHA与字节，4–10项合并一次所有者人工确认发送，不打ZIP、不含私人文件。


## 18:45 独立真实生成器补充反例（原编号，非新任务）
固定产品main `9b03fe4767bcee809bf2a7d79878bca23d84a215`，Node24.24.0 实际重新执行 `planDistrict(11,1).lots[0]`（nw_01，frontageW=14.743406224530188m），只修改 frontageW 再调用 `generateBuilding({...lot, frontageW:lot.frontageW+delta},11)`。滤出 parts 中 ID 匹配 `/main/f1/front/win数字` 的件，取两个相邻角点X的平均，注意建筑局部X而非世界X：

| 宽度变化(m) | 总构件数 | 窗中心局部X(m)，按win0..排序 |
| --- | --- | --- |
| 0 | 387 | -4.587352, 0, 4.587352 |
| +1 | 387 | -4.898635, 0, 4.898635 |
| +2 | 423 | -5.822029, -1.880426, 1.880426, 5.822029 |
| +6 | 471 | -7.800667, -3.808681, 0, 3.808681, 7.800667 |
| 重跑0 | 387 | -4.587352, 0, 4.587352 |

增加一条真实迟到消息：旧rev的exact `nw_01/main/f1/front/win1`，到+2m新版本时同名仍在但位置已经变更。旧exact命令须拒绝或明确重新授权，不自动转换为中心semantic命令；新rev中心semantic若两个候选同距，也须显式冲突且两者不改。+6m唯一中心win2仍需合法当前rev和明确语义意图。此仅离线命令序列，非联机实测。
仅真实离线输入反例，不称当前编辑器、碰撞或网络已实现；此处参数变化并非对现行地块实际编辑。与已有验收合同一起复跑，不重复领取、不修改产品main。


## 独立复验返工（12月25日 20:53 回执）
状态：REVISE。真实旧rev拒绝通过，但同命令ID重放、当期rev旧窗身份、同目标并发冲突、+2m歧义中心、ghost/跨owner、任意字段/NaN/bool/负rev均OK。必须以真实源与当前revision、owner、命令身份、允许操作和值类型校验，拒旧/重复/冲突、未经授权语义重绑；原始生成数据不受候选修改。不要宣称网络联机实现。


## 21:02 扩展版本独立复验（更新上一版判定）
最新状态：PARTIAL。扩展顺序版本、重复ID、声明scope拒绝/忽略有普通域实证；同ID异payload甚至跨scope均duplicate_ignored，伪称scope可写另一楼target、ghost、member_id/空poly/NaN、空字段、bool revision均accepted。保留简单账本内核；须真实身份与字段白名单、同ID异payload冲突、严格类型和事务校验，联机保持WAIT。 GPU/编辑器实战/联机未验；不改生产。


## 2026-12-28 02:50 封装准备补证（非新派发）
PARTIAL不变。参考RFC8785合法消息的可重复序列化，同ID同内容幂等，异内容冲突；先核当前对象及允许的intent、字段，历史状态与真实显示不得在拒绝时改变。A2待A1，联机WAIT。 详[三源与共同调用计划](../batches/research-20261228-0250-identity-path-and-edit-contract.md).


## 2026-12-28 05:20 共事务边界补证（非新派发）
请求标识幂等与当前版本条件分开：只同一实际会话已成功记录的同ID同合法payload认重试，不写新代/不增历史；不同payload、跨scope/旧身份、未知intent拒绝。 [三源及待实跑矩阵](../batches/research-20261228-0520-commit-boundary-and-stale-command.md)。本轮仅准备文档，旧状态、优先级保持。


## 2026-12-28 06:05 A2 共同封装已领取
唯一云 Astra High Standard 已开始461/463真实静态局部外观与命令合同共同封装，保持现有状态/优先级，勿重复领，等根独验。 [夜间共同接口计划](../batches/cloud-astra-shared-interface-roadmap-20261228-0029.md)。


## 2026-12-28 06:18 LOCAL-EDIT-COMMAND-1 独验归档（PARTIAL）
真实当前活键＋严格单件命令白名单、同ID同内容幂等、异载荷及错scope/过期拒绝；账本不冒充网络或完整历史。 根60项、前置58项及22脚本过，额外seed31两栋真实复验。 [关闭本批与明确未验域](../batches/local-edit-command-1-packaging-20261228-0618.md)。不重复领原片，旧425/GPU/生产WAIT。

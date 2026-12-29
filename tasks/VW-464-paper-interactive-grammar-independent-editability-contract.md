# VW-464｜交互建筑语法与自由建造：实际建筑编辑A/B/A和用户局部定制保留验收

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源与范围
Markus Lipp, Peter Wonka, Michael Wimmer (2008), *Interactive Visual Editing of Grammars for Procedural Architecture*, ACM TOG 27(3), 102:1–10，[DOI 10.1145/1360612.1360701](https://doi.org/10.1145/1360612.1360701)，[TU Wien 原文与项目](https://www.cg.tuwien.ac.at/research/publications/2008/LIPP-2008-IEV/)。核心思想是通过形状生成层次、精确定位和语义定位，保存对生成实例的局部修改，允许整体重新生成时保留用户单独定制，而不为每扇窗建立独立规则。不复制论文图/源码。结合用户公开学习Tiny Glade建造的目标，学公开开发理念而不猜闭源实现；黑客松前只为现有真实都市组件和统一SSOT准备可复用契约，不改玩法。与VW173–182几何编辑与约束门禁、449–456构件与游戏破碎区别，本组研究‘生成规则—玩家编辑—生成实体’持久绑定，后续多人是本项目扩展，不声称原论文实现联机。

## 独立工作
使用真实当前城市、刚归档R3材料和已有编辑原型，设计实际一栋现代建筑和一栋小屋的通用编辑序列：拖轮廓、变高度、选局部窗、全层修改、重新生成、撤销回退及重新应用。操作应共享模板而非为房屋加特例；统计需更改构件、未动身份数和明确冲突。只有真实源与实际验证才可PASS。

## 验收与反例
独立A1/B/A2，真实生成数据/完整属性/identity/LOD等价，原始输入存档与局部编辑可靠复现，负例错误目标/跨scene/伪造源/假A2/局部修改丢失。无浏览器或玩家编辑功能只报离线契约WAIT，不以静态效果图称交互建造完成。

## 交付
- 仅新增 `tools/vw_interactive_grammar_464/`、`tests/test_vw_interactive_grammar_464.*`、`docs/research/VW-464-INTERACTIVE-GRAMMAR.md` 独立必要文件；不改生产/原工具、不推、不自行派代理、不依赖未回候选。
- 精确基线/tree、真实来源及全部必要身份和几何属性，输入输出SHA/字节、独立正反例、范围、错误恢复与CPU实测；浏览器、原生GPU、联机、实战未实测明确WAIT_INPUT。
- 每项独立纯文本patch、报告及SHA与字节，4–10项合并一次所有者人工确认发送，不打ZIP、不含私人文件。


## 独立复验返工（12月25日 20:53 回执）
状态：REVISE。真实独立5次Node运行：A1/A2 parts+七缓冲逐字节相等，B宽度+2m七缓冲均变，独立真值拒删除A2成员。但候选对同一base哈希两次，既无真实B/A2接口也无真实源/身份，缺目标、假源、空base、全伪记录和NaN仍PASS。须独立真实A1/B/A2生成与七缓冲校验、显式修改范围及实际覆盖内容，真实B差异、A2恢复和合法语义覆盖保持均通过；伪A2、伪源码/重复/空/非法输入或越权操作拒。GPU/实战/联机仍WAIT。


## 21:02 扩展版本独立复验（更新上一版判定）
最新状态：REVISE。真实独立R3 A1/A2各387件七缓冲逐字节一致，seed17 B578件七缓冲均不同；扩展loader可拒未重签损坏，但重签index=999999仍load+PASS；gate只比较caller hash，B仅改内存role，删A2构件、改拓扑、伪building_id及全假输入仍PASS。必须调用真实R3完整校验并验证实际B生成与独立A2、非空/源/身份/几何/属性，不能把字段替换当真实编辑。 GPU/编辑器实战/联机未验；不改生产。


## 2026-12-26 PR #3 替换返修独立复核：REVISE（P0）
- [替换候选PR #3](https://github.com/handlast/vector-world/pull/3)，head `218dec9e3306d1460468eb0c879743143a762e69`；该任务独立SHA/bytes/候选tree/新增文件manifest精确核对。
- 真实387/578成员、七缓冲完整B；复制A1目录为A2并写伪distinct capture_id，仍OFFLINE_PREP_PASS。必须实际独立采集，而非凭目录/inode/自报ID证明。
- 保留已修正功能、维持P0/REVISE；离线范围，GPU/实战WAIT_INPUT。不合入，不自动重新派发。


## 2026-12-28 02:50 封装准备补证（非新派发）
REVISE不变。不能用复制A2/新token/自报摘要证明重跑；由当前源执行真实独立A1/B/A2，检查完整几何/实际活动索引及目标外一致性；不改旧R3/VW425 pin，跨进程真链缺失WAIT。A3待真实A1/A2消费。 详[三源与共同调用计划](../batches/research-20261228-0250-identity-path-and-edit-contract.md).


## 2026-12-28 04:20 当前实例与重新定位补证（非新派发）
独立真实重新生成的A2必须取得新当前键；A2内容相等但旧A键仍失效，且复制记录换token不能证明独立。保持旧源码门禁与真实完整缓冲/源域/目标外检查。 [三源与实际待复跑矩阵](../batches/research-20261228-0420-current-instance-and-rebinding.md)。本轮仅资料/归档接口核对，不升级既有状态或优先级。


## 2026-12-28 06:20 A3 共同封装已领取
唯一Astra High Standard 已开始真实独立A/B/A静态复跑，复用归档A1/A2，现状态REVISE/P0不改、勿重复领，等待实际独立证据。不修改旧固定源pin或生产main。 [夜间共同接口计划](../batches/cloud-astra-shared-interface-roadmap-20261228-0029.md)。


## 2026-12-28 06:32 EDITABILITY-ABA-1独验归档（静态PARTIAL，完整P0仍REVISE）
真实独立三次同进程源及A1/A2共同消费、七缓冲A2差异0，46项、前置60+58项、22脚本根验；额外seed37双LOD通过。本工具不接受外部伪A2、仅实际当前静态改色范围。跨进程、宽深/高度、真实UI、旧固定源、GPU、生产WAIT；不升完整状态，没有重复领旧片。 [实际归档与边界](../batches/editability-aba-1-packaging-20261228-0632.md)。


## 2026-12-28 20:00｜用户授权的构件关系准备
[F｜反应链局部重算、用户手改不丢失的真验收](../batches/helium-contextual-building-chemistry-20261228-2000.md)：按对应本编号负责边界，复用真实已有工具，不重复领已验范围，不改app等在途UI，缺真实依赖标WAIT，原历史状态不变。当前实际创作基线2e765715a8374dad915da1013450cc52818ac246，玩家确认优先，不强制网格/美学。

## 2026-12-29 10:20｜真实同色材质光照和独立饰面
[三源、六件真实软件WebGL2测量与接口反例](../batches/research-20261229-1020-creative-finish-response.md)。沿本号当前边界追加真实材质差异及饰面/基材/构法分离验收，旧范围和反例保持，未支持仍WAIT；Helium仅独立准备，Neon联合范围保留。无新VW号、无重复认领或状态升级，不改产品main。


## 2026-12-29 11:03｜Neon 材质联合独验精准返修
[独立实证及前置分工](../batches/creative-material-realism-1-independent-20261229-1103.md)：真实批量恢复入unknownRecipe且烘焙失败、异常undo仍推进版本及退役ID；原子验证实际材料消费者与回退。保留旧有限通过、状态/优先级/认领；按本号对应边界，缺依赖WAIT，不重复启动整个Neon联合包，产品main不动。


## 2026-12-29 11:07｜玩家反馈必须过关
[两项真实复现和优先工作包](../batches/creative-player-feedback-20261229-1107-grain-and-draw.md)。实际8m墙拖绘虚影消失/0写；真实轨迹→候选几何、真实墙路联动、一次确认和撤销。沿本号边界补正反例，原认领/状态保留，不新造工具、不推main。

## 2026-12-29 12:20｜G包真实多段预算
[真实端口矩阵与联合反例](../batches/research-20261229-1220-gesture-budget-real.md)。实际单段合法而六段8m砖1050子、五段1225子、已有90加980均超1024；须整组真实预算、单次原子确认/撤销，不能部分提交、删真件或放宽限额。沿原编号边界与已领G包，保留旧P级、状态和认领，不新增工具，不推产品main。

## 2026-12-29 14:50｜10:05 G前置真实独验 REVISE
[新回件独验及三个一手研究补充](../batches/helium-gesture-prerequisite-independent-20261229-1450.md)：同8m直线取样造成175/240/800真实子件、161点拒；真35合法构法仅3被支持且草稿不是真源；两旋转墙洞失败、错层地面路径误挖；原gate仍valid。沿本号原范围修R1–R4，不新编号/新工具、不重领或更改状态优先级，不推产品main。


## 2026-12-29 15:55｜构件联动与天然材质专项
按[用户方向、12项切片及真实补丁筛选](../batches/helium-contextual-composition-natural-material-20261229-1555.md)在本原号对应范围推进；[长期待办](../TODO.md)持续追踪。既有M/G/ABC/F负责人继续，不重复领取；已有有限验收保留、失败精准返工、优先级不变。不改产品main。

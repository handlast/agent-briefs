# VW-457｜交互建筑语法与自由建造：真实建筑生成层次与实例身份审计

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源与范围
Markus Lipp, Peter Wonka, Michael Wimmer (2008), *Interactive Visual Editing of Grammars for Procedural Architecture*, ACM TOG 27(3), 102:1–10，[DOI 10.1145/1360612.1360701](https://doi.org/10.1145/1360612.1360701)，[TU Wien 原文与项目](https://www.cg.tuwien.ac.at/research/publications/2008/LIPP-2008-IEV/)。核心思想是通过形状生成层次、精确定位和语义定位，保存对生成实例的局部修改，允许整体重新生成时保留用户单独定制，而不为每扇窗建立独立规则。不复制论文图/源码。结合用户公开学习Tiny Glade建造的目标，学公开开发理念而不猜闭源实现；黑客松前只为现有真实都市组件和统一SSOT准备可复用契约，不改玩法。与VW173–182几何编辑与约束门禁、449–456构件与游戏破碎区别，本组研究‘生成规则—玩家编辑—生成实体’持久绑定，后续多人是本项目扩展，不声称原论文实现联机。

## 独立工作
从当前city/district.mjs、grammar.mjs、R3 capture_building真实记录读取 seed/lot/archetype、实际成员 role/ID、局部尺寸和全局LOD。审查目前是否有可用生成层级、规则版本、父节点、语义tag；如果仅有平面构件ID，明确需如何附加只读生成索引，不伪造既有层次。

## 验收与反例
至少三类真实都市楼体和R3单栋七属性/索引。用实际成员逐件对照，不同seed同名仍分开、父节点不存在/重复/假来源、LOD错偏移拒；不能把几何数组自建假parent说现有层级。

## 交付
- 仅新增 `tools/vw_interactive_grammar_457/`、`tests/test_vw_interactive_grammar_457.*`、`docs/research/VW-457-INTERACTIVE-GRAMMAR.md` 独立必要文件；不改生产/原工具、不推、不自行派代理、不依赖未回候选。
- 精确基线/tree、真实来源及全部必要身份和几何属性，输入输出SHA/字节、独立正反例、范围、错误恢复与CPU实测；浏览器、原生GPU、联机、实战未实测明确WAIT_INPUT。
- 每项独立纯文本patch、报告及SHA与字节，4–10项合并一次所有者人工确认发送，不打ZIP、不含私人文件。


## 21:02 扩展版本独立复验（更新上一版判定）
最新状态：PARTIAL。六栋真实3,130项身份统计，原生parent缺失如实标记，缓冲单比特篡改及重复ID、反range能拒绝。仍接受重签伪source/seed/role、越界/重叠/分数范围、空ID、ghost parent。仅保留真实数据审计，必须用R3完整来源校验，不把声明当层级。 GPU/编辑器实战/联机未验；不改生产。


## 2026-12-28 02:50 封装准备补证（非新派发）
PARTIAL不变。605真实generateTaggedBuilding同次证据优先，父级/材质/列无真标签不造；用validateTagsAgainstBuilding校验当前实际楼与标签，读到同名异seed/新对象须拒。A1候选。 详[三源与共同调用计划](../batches/research-20261228-0250-identity-path-and-edit-contract.md).


## 2026-12-28 05:48 A1 共同封装已领取
已由唯一云 Astra High Standard 开始实际 VW-457/458/459 共同封装。此编号暂勿重复领取、原状态/优先级保持，待独立验收后更新。详[夜间共同接口计划](../batches/cloud-astra-shared-interface-roadmap-20261228-0029.md)。


## 2026-12-28 06:04 SEMANTIC-SOURCE-1 独验归档（PARTIAL）
同源真实源统计与活动索引，原生父路径缺失诚实UNKNOWN_MISSING；旧错源已拒。 限实际静态工具共同域，58项与22前置脚本根复跑通过，seed29额外真源验证。 [根复验报告](../batches/semantic-source-1-packaging-20261228-0604.md)。不重复领旧补丁，旧固定源、生产、GPU等WAIT；不改main。


## 2026-12-28 20:00｜用户授权的构件关系准备
[A｜局部关系规则的统一真数据入口](../batches/helium-contextual-building-chemistry-20261228-2000.md)：按对应本编号负责边界，复用真实已有工具，不重复领已验范围，不改app等在途UI，缺真实依赖标WAIT，原历史状态不变。当前实际创作基线2e765715a8374dad915da1013450cc52818ac246，玩家确认优先，不强制网格/美学。


## 2026-12-29 15:55｜构件联动与天然材质专项
按[用户方向、12项切片及真实补丁筛选](../batches/helium-contextual-composition-natural-material-20261229-1555.md)在本原号对应范围推进；[长期待办](../TODO.md)持续追踪。既有M/G/ABC/F负责人继续，不重复领取；已有有限验收保留、失败精准返工、优先级不变。不改产品main。

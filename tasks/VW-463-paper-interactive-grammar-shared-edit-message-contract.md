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

# VW-459｜交互建筑语法与自由建造：楼层、立面、列与材质的语义选择器

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源与范围
Markus Lipp, Peter Wonka, Michael Wimmer (2008), *Interactive Visual Editing of Grammars for Procedural Architecture*, ACM TOG 27(3), 102:1–10，[DOI 10.1145/1360612.1360701](https://doi.org/10.1145/1360612.1360701)，[TU Wien 原文与项目](https://www.cg.tuwien.ac.at/research/publications/2008/LIPP-2008-IEV/)。核心思想是通过形状生成层次、精确定位和语义定位，保存对生成实例的局部修改，允许整体重新生成时保留用户单独定制，而不为每扇窗建立独立规则。不复制论文图/源码。结合用户公开学习Tiny Glade建造的目标，学公开开发理念而不猜闭源实现；黑客松前只为现有真实都市组件和统一SSOT准备可复用契约，不改玩法。与VW173–182几何编辑与约束门禁、449–456构件与游戏破碎区别，本组研究‘生成规则—玩家编辑—生成实体’持久绑定，后续多人是本项目扩展，不声称原论文实现联机。

## 独立工作
设计玩家一次选取特定一扇窗、某楼层所有窗、某立面/边、某房间的所有部件的通用语义查询，精确定位与层级/标签联合；必须从真实生成语义导出，不能仅字符串截取ID猜楼层，不改实际眼睛API。

## 验收与反例
实际三楼的成员role、尺寸及真实生成元数据，独立抽样地理与身份验证；单窗、同层/同立面、跨选择包含关系，未知tag、同名语义、重复、多层混选、层级缺值、镜像/旋转拒或明确未知。

## 交付
- 仅新增 `tools/vw_interactive_grammar_459/`、`tests/test_vw_interactive_grammar_459.*`、`docs/research/VW-459-INTERACTIVE-GRAMMAR.md` 独立必要文件；不改生产/原工具、不推、不自行派代理、不依赖未回候选。
- 精确基线/tree、真实来源及全部必要身份和几何属性，输入输出SHA/字节、独立正反例、范围、错误恢复与CPU实测；浏览器、原生GPU、联机、实战未实测明确WAIT_INPUT。
- 每项独立纯文本patch、报告及SHA与字节，4–10项合并一次所有者人工确认发送，不打ZIP、不含私人文件。

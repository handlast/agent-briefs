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

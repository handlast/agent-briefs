# VW-460｜交互建筑语法与自由建造：拖动建筑尺寸后语义锚点与重复构件重排

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源与范围
Markus Lipp, Peter Wonka, Michael Wimmer (2008), *Interactive Visual Editing of Grammars for Procedural Architecture*, ACM TOG 27(3), 102:1–10，[DOI 10.1145/1360612.1360701](https://doi.org/10.1145/1360612.1360701)，[TU Wien 原文与项目](https://www.cg.tuwien.ac.at/research/publications/2008/LIPP-2008-IEV/)。核心思想是通过形状生成层次、精确定位和语义定位，保存对生成实例的局部修改，允许整体重新生成时保留用户单独定制，而不为每扇窗建立独立规则。不复制论文图/源码。结合用户公开学习Tiny Glade建造的目标，学公开开发理念而不猜闭源实现；黑客松前只为现有真实都市组件和统一SSOT准备可复用契约，不改玩法。与VW173–182几何编辑与约束门禁、449–456构件与游戏破碎区别，本组研究‘生成规则—玩家编辑—生成实体’持久绑定，后续多人是本项目扩展，不声称原论文实现联机。

## 独立工作
研究在玩家扩大/缩小轮廓或楼层时，用左/右/中心、底/顶等明确锚点选择器保留原定制，不需要逐个重新建；支持重复窗槽增删后的有限域新位置映射，不允许把不存在的目标悄悄换成别的对象。不是旧VW180增量事务重做。

## 验收与反例
真实R3至少一栋，给明确的受控生成参数变更并独立标注锚点语义；扩窗/减层、首节点/末节点/中心同距冲突、旋转、孤立原修改、跨lot、invalid path，输出保留/冲突/暂不可解析，不伪造成功。

## 交付
- 仅新增 `tools/vw_interactive_grammar_460/`、`tests/test_vw_interactive_grammar_460.*`、`docs/research/VW-460-INTERACTIVE-GRAMMAR.md` 独立必要文件；不改生产/原工具、不推、不自行派代理、不依赖未回候选。
- 精确基线/tree、真实来源及全部必要身份和几何属性，输入输出SHA/字节、独立正反例、范围、错误恢复与CPU实测；浏览器、原生GPU、联机、实战未实测明确WAIT_INPUT。
- 每项独立纯文本patch、报告及SHA与字节，4–10项合并一次所有者人工确认发送，不打ZIP、不含私人文件。

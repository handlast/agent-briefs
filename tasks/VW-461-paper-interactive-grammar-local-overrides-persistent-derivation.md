# VW-461｜交互建筑语法与自由建造：局部修改与全体规则分离、重新生成不丢修改

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源与范围
Markus Lipp, Peter Wonka, Michael Wimmer (2008), *Interactive Visual Editing of Grammars for Procedural Architecture*, ACM TOG 27(3), 102:1–10，[DOI 10.1145/1360612.1360701](https://doi.org/10.1145/1360612.1360701)，[TU Wien 原文与项目](https://www.cg.tuwien.ac.at/research/publications/2008/LIPP-2008-IEV/)。核心思想是通过形状生成层次、精确定位和语义定位，保存对生成实例的局部修改，允许整体重新生成时保留用户单独定制，而不为每扇窗建立独立规则。不复制论文图/源码。结合用户公开学习Tiny Glade建造的目标，学公开开发理念而不猜闭源实现；黑客松前只为现有真实都市组件和统一SSOT准备可复用契约，不改玩法。与VW173–182几何编辑与约束门禁、449–456构件与游戏破碎区别，本组研究‘生成规则—玩家编辑—生成实体’持久绑定，后续多人是本项目扩展，不声称原论文实现联机。

## 独立工作
将玩家对单个窗变宽、某层换材质、某处装饰调整等存为单独覆盖条目，冻结输入参数+规则版本+定位地址+操作值，再从原参数重新派生；与全局模板修改明确不同，避免为每件编写特例。不接生产editor。

## 验收与反例
实际真实楼体R3 A1、基于真实原参数的独立局部编辑草稿B、同种子重新生成A2/重新应用B，其他不应改变的成员及全局LOD/几何身份对照；未知模板、覆盖冲突、删除/复生、版本不匹配、更新全局后不动局部，缺真实生成能力标WAIT。

## 交付
- 仅新增 `tools/vw_interactive_grammar_461/`、`tests/test_vw_interactive_grammar_461.*`、`docs/research/VW-461-INTERACTIVE-GRAMMAR.md` 独立必要文件；不改生产/原工具、不推、不自行派代理、不依赖未回候选。
- 精确基线/tree、真实来源及全部必要身份和几何属性，输入输出SHA/字节、独立正反例、范围、错误恢复与CPU实测；浏览器、原生GPU、联机、实战未实测明确WAIT_INPUT。
- 每项独立纯文本patch、报告及SHA与字节，4–10项合并一次所有者人工确认发送，不打ZIP、不含私人文件。


## 21:02 扩展版本独立复验（更新上一版判定）
最新状态：PARTIAL。深复制基线、规则版本失配拒绝已有改善；仍接受任意字段、ID/role/LOD/空poly/NaN/负版本；override值本身别名污染、重复覆盖计2，真实+2/+6m盲用旧win1。仅普通同ID覆盖，不能用来反写权威或未经确认重绑。 GPU/编辑器实战/联机未验；不改生产。


## 2026-12-28 02:50 封装准备补证（非新派发）
PARTIAL不变。覆盖只支持真实可消费编辑字段，使用HOST当前代与ENGINE真实会话，禁止旧同名自动重绑；恢复、重复、跨seed、重新载入、不可变基线真联合。A2待A1。 详[三源与共同调用计划](../batches/research-20261228-0250-identity-path-and-edit-contract.md).

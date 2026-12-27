# VW-458｜交互建筑语法与自由建造：跨编辑的精确构件定位地址

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源与范围
Markus Lipp, Peter Wonka, Michael Wimmer (2008), *Interactive Visual Editing of Grammars for Procedural Architecture*, ACM TOG 27(3), 102:1–10，[DOI 10.1145/1360612.1360701](https://doi.org/10.1145/1360612.1360701)，[TU Wien 原文与项目](https://www.cg.tuwien.ac.at/research/publications/2008/LIPP-2008-IEV/)。核心思想是通过形状生成层次、精确定位和语义定位，保存对生成实例的局部修改，允许整体重新生成时保留用户单独定制，而不为每扇窗建立独立规则。不复制论文图/源码。结合用户公开学习Tiny Glade建造的目标，学公开开发理念而不猜闭源实现；黑客松前只为现有真实都市组件和统一SSOT准备可复用契约，不改玩法。与VW173–182几何编辑与约束门禁、449–456构件与游戏破碎区别，本组研究‘生成规则—玩家编辑—生成实体’持久绑定，后续多人是本项目扩展，不声称原论文实现联机。

## 独立工作
原创独立生成层级中的确定性定位地址，包含scene/lot、rule_revision、父路径中命名和索引、真实角色/ID。区分场景ID、稳定原始身份和临时渲染序号，真实同一成员精确查询，不以数组位置代替地址。

## 验收与反例
从实际当前R3真实建筑取得稳定身份，再对明确的生成树草稿做合法定位/反向查找；测试不同seed、同名规则、不同生成层级、重排LOD、重复/缺失/非法路径，不能自动猜或跨楼改；实际层级未存在标WAIT。

## 交付
- 仅新增 `tools/vw_interactive_grammar_458/`、`tests/test_vw_interactive_grammar_458.*`、`docs/research/VW-458-INTERACTIVE-GRAMMAR.md` 独立必要文件；不改生产/原工具、不推、不自行派代理、不依赖未回候选。
- 精确基线/tree、真实来源及全部必要身份和几何属性，输入输出SHA/字节、独立正反例、范围、错误恢复与CPU实测；浏览器、原生GPU、联机、实战未实测明确WAIT_INPUT。
- 每项独立纯文本patch、报告及SHA与字节，4–10项合并一次所有者人工确认发送，不打ZIP、不含私人文件。


## 独立复验返工（12月25日 20:53 回执）
状态：REVISE。真实六栋共3,130件/37,560三角；在1,982个可映射成员上，候选地址与真实ID同名0项、同seed重复地址525项（窗台/窗楣及竖框冲突）、跨seed重复145项。斜杠路径构造可制造相同地址；bool/NaN/非整数/空白接受。不能用楼层+列+role拼接当exact地址。返工要求实际合法完整member/owner/world/revision及生成层级、同层多个角色实例消歧、可逆编码解析，严格真实来源校验、重复/歧义拒绝。


## 21:02 扩展版本独立复验（更新上一版判定）
最新状态：PARTIAL。3,130/3,130真实member定位及逆序查找命中，跨seed及重复命中拒绝。rule_revision完全未参与resolve，旧revision/scene_revision、rev0/NaN/bool与伪源均仍命中，分隔符可造成key碰撞。保留有界真实ID定位内核；仍须严格revision/owner/源绑定及可逆地址编码。 GPU/编辑器实战/联机未验；不改生产。


## 2026-12-28 02:50 封装准备补证（非新派发）
PARTIAL不变。当前真实对象/源与定位地址分离；参考RFC6901/9562，任意分隔地址须可逆，ID相同不证明当前对象，旧rev/同名错seed/跨host及重复明确拒。A1候选。 详[三源与共同调用计划](../batches/research-20261228-0250-identity-path-and-edit-contract.md).


## 2026-12-28 04:20 当前实例与重新定位补证（非新派发）
同seed同几何独立会话、回到A内容但新对象代，以及旧605原件在自身上下文有效但当前HOST已切换三类必须区别。复用当前的PREVIEW/host而不新建registry；真实范围和临时渲染索引不是身份。 [三源与实际待复跑矩阵](../batches/research-20261228-0420-current-instance-and-rebinding.md)。本轮仅资料/归档接口核对，不升级既有状态或优先级。


## 2026-12-28 05:48 A1 共同封装已领取
已由唯一云 Astra High Standard 开始实际 VW-457/458/459 共同封装。此编号暂勿重复领取、原状态/优先级保持，待独立验收后更新。详[夜间共同接口计划](../batches/cloud-astra-shared-interface-roadmap-20261228-0029.md)。


## 2026-12-28 06:04 SEMANTIC-SOURCE-1 独验归档（PARTIAL）
真实与当前同桥活键、结构化地址共查；同seed独立实例、同内容恢复新代、旧键及跨楼拒绝。 限实际静态工具共同域，58项与22前置脚本根复跑通过，seed29额外真源验证。 [根复验报告](../batches/semantic-source-1-packaging-20261228-0604.md)。不重复领旧补丁，旧固定源、生产、GPU等WAIT；不改main。

# VW-654 真实后立面槽位角色及受约束布局消费（P1 REVISE）

实际90栋1338个上层背面槽全部固定棋盘格，6种楼型无差别。目标是在既有生成器 back 的真实 (tier,floor,bay) 源循环，加入显式可调用的有限布局配方（例如按列成组、按层成组、保留旧棋盘默认），依照实际楼型与槽位需求生成实际玻璃/实墙，不臆造室内卧室。随机选择同一合法 seed/domain，手工锁定可优先但不能越位。保留真实墙角、层间、柱、开间边界、玻璃凹深与真实既有亮度字段；不能透过实墙。现有 651 只主面宽度、648 亮窗和 650 主面入口，不重领。至少两栋不同楼型及主/退台范围的实际合法不同布局，B 真实位/角色/六缓冲，A1/A2还原。旧未选主侧面/屋面/附属及随机相邻楼不被扰动；非法重复槽/跨楼/负或超范围bay/floor/不存在tier/假role/非法遮盖须拒。真实角色对应，源循环写入不反解ID套标签，不能把替换窗当洞。支持仅可证范围，方案不默认修改既有生成。

## 同一真实基线与交付边界
公开 art/terrace 基线 [review/art-grammar-1](https://github.com/handlast/vector-world/tree/review/art-grammar-1) commit 60b086bf24ee2de539083231789032951184d3bb tree9c7ac29492ce8518ccd5242b0c2521561c07c578。实际 planDistrict(seed,30,'terrace')→generateBuilding→bakeSector({keyColors: paletteColors,owner: id})，原默认连续seed与完整6缓冲和逐三角来源保持，真实同源独立AB/A回退；精确tree/SHA/bytes/命令；至少3个适用独立反例、实际联合、失败不写回。仅虚构游戏静态显示；无原生GPU/屏幕/玩家输入/生产接入均WAIT_INPUT；不得假证真实房间、开洞或通行；没有现实工程或攻击优化。不推远端，不自派代理，不外联。不改现有工具，不做单栋特例，按[自测合同](../HELIUM-SELF-CHECK.md)，所有者确认回件。[三源及真测](../batches/research-20261227-1820-rear-facade-role-rules.md)。

## 20:50 已回件独立复核
真实office列变更14、原默认保留，重复实际槽ID仍被接受且输出1重复；REVISE验证原始槽唯一、合法宿主版本，明确拒绝不改变原状。
[真实复核及三源](../batches/research-20261227-2050-repeat-edit-and-ownership-review.md)。按原号定向处理，不重复领取初版；仅虚构游戏静态显示/编辑。

## 21:44 根独立复核及最新状态
PREP_REVIEWED：真实旧重复构件拒绝、columns→checker aSem恢复；有限静态核心PREP_REVIEWED。与655联用悬件42，联合待。勿重新领取初版。 详[七项真复核](../batches/art-track2-seven-review-20261227-2144.md)。保持原编号和优先级，旧状态为历史；只虚构游戏静态建造显示，UI/生产仍WAIT。


## 22:00 已完成共同工具封装（PARTIAL静态范围，覆盖旧REVISE/PREP状态）
FACADE-TRIM-JOINT-1已根8/8+10/10独验、正反tree精确；真实窗源与衍生饰件一致，原同类功能不重复领。现可从[固定公开独立归档](https://github.com/handlast/vector-world/tree/0816378b38fd1982c896dd0f431938d77adc18c8/archives/verified-tools/FACADE-TRIM-JOINT-1)调用工具；产品/真实GPU/实际画面仍WAIT。 [说明](../batches/facade-trim-joint-1-packaging-20261227-2200.md)。

## 2026-12-28 15:00 所有者增量要求
按[共同尺寸/漆面/开窗三包](../batches/architectural-proportion-paint-window-prep-20261228-1500.md)执行该编号相关范围，复用现有已验核心，不重领初版，保留原状态与优先级。缺真实浏览器按14:50交接由Dot复拍。

## 2026-12-28 15:20 三源与实际数据
[真实180栋比例、墙漆、窗节奏](../batches/research-20261228-1520-proportion-wall-paint-window-variation.md)。原编号增量；现有已验工具和默认保留，真实消费者/WAIТ分开（缺实际入口时WAIT_INPUT）。


## 17:16｜五件独立回执复核
真实相邻层统计复现，单玻璃变窄未更新窗框和墙面宿主，真ray证实，REVISE新组。 [精确复跑报告](../batches/helium-five-visual-prep-independent-review-20261228-1716.md)。不重复派发、新开编号或改产品main。

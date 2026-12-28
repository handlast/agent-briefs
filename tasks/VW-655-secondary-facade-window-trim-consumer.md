# VW-655 非主立面真实窗边与阴影层次消费者（P1 REVISE）

原90栋所有后面窗没有真实窗框/竖梃，原代码只有 isPrimary 才生成 sill/head/vmul，用户需要非机械立面。基于真实现有非主面 window 构件、面局部轴和实际宿主净宽，给选定合法非主面窗加有限独立边框（仅现有显示材料角色和真实棱柱），如窗台/上楣、可选竖梃及细深度，以可复用参数控制，默认不变，不给每个楼型写特例。选中原真实窗、边界不越入相邻柱/实墙、颜色与角色合法、按正面坐标的真实变换而非全局轴复制。不可依赖未公开 HOUSE-ART-2 或 654 完成；先用真实 stock/terrace 后窗，后续可联合 654 的合法窗结果。至少两楼两个实际非主方向，以真实顶点、六缓冲、memberAt、源ID、近远LOD验证，非选定窗/屋面/其它楼不改；错误 face/错层桩/实墙宿主/厚度非有限或超槽/非法角色/重复ID/回退负例，不画假 AO。无真洞口或真实像素未测不可冒称。

## 同一真实基线与交付边界
公开 art/terrace 基线 [review/art-grammar-1](https://github.com/handlast/vector-world/tree/review/art-grammar-1) commit 60b086bf24ee2de539083231789032951184d3bb tree9c7ac29492ce8518ccd5242b0c2521561c07c578。实际 planDistrict(seed,30,'terrace')→generateBuilding→bakeSector({keyColors: paletteColors,owner: id})，原默认连续seed与完整6缓冲和逐三角来源保持，真实同源独立AB/A回退；精确tree/SHA/bytes/命令；至少3个适用独立反例、实际联合、失败不写回。仅虚构游戏静态显示；无原生GPU/屏幕/玩家输入/生产接入均WAIT_INPUT；不得假证真实房间、开洞或通行；没有现实工程或攻击优化。不推远端，不自派代理，不外联。不改现有工具，不做单栋特例，按[自测合同](../HELIUM-SELF-CHECK.md)，所有者确认回件。[三源及真测](../batches/research-20261227-1820-rear-facade-role-rules.md)。

## 20:50 已回件独立复核
真实office背窗42饰边正常；同一个输出再调用生成42重复ID，仍烘焙；REVISE需全宿主ID唯一/同意图重复策略、改参替换和拒绝保持，保留原窗真实几何。
[真实复核及三源](../batches/research-20261227-2050-repeat-edit-and-ownership-review.md)。按原号定向处理，不重复领取初版；仅虚构游戏静态显示/编辑。

## 21:44 根独立复核及最新状态
REVISE：重复实际42饰件已去重；先加背面饰件，再654 solid_all产生42悬件，无原窗ID。共同源更新、删仅本源衍生饰件，真实逆向；联合待。 详[七项真复核](../batches/art-track2-seven-review-20261227-2144.md)。保持原编号和优先级，旧状态为历史；只虚构游戏静态建造显示，UI/生产仍WAIT。


## 22:00 已完成共同工具封装（PARTIAL静态范围，覆盖旧REVISE/PREP状态）
FACADE-TRIM-JOINT-1已根8/8+10/10独验、正反tree精确；真实窗源与衍生饰件一致，原同类功能不重复领。现可从[固定公开独立归档](https://github.com/handlast/vector-world/tree/0816378b38fd1982c896dd0f431938d77adc18c8/archives/verified-tools/FACADE-TRIM-JOINT-1)调用工具；产品/真实GPU/实际画面仍WAIT。 [说明](../batches/facade-trim-joint-1-packaging-20261227-2200.md)。


## 2026-12-29 06:15｜实际 stock 侧背近景显示 R1 联合验收 REVISE
[根/Sol独立结果及精确返工](../batches/creative-facade-detail-1-r1-independent-20261229-0615.md)。原655离线归档与已验范围保持；新R1真实生成56 seeds×6栋，8/44/47出现16处实际角柱交叠。原窗净宽不是有效净空；依据真实邻接体积裁剪或跳过成对饰件，默认旧源及画面不变。普通编辑视角收益很弱。**同一云任务正在精准修复，不重复领**。产品与硬件WAIT。


## 2026-12-29 06:30｜真实 stock 可选显示 R2 有限验收
[根/Sol实际独验](../batches/creative-facade-detail-1-r2-independent-20261229-0630.md)。R1 16处角柱重叠已排除，真实44等种子不留假饰件。新增有限显示候选归档29/29；冷启显式使用、默认维持旧画面，普通工坊美术收益弱，不当通用建造工具。原已验范围保留、旧状态/认领不擅升、不重领，真机/生产WAIT。

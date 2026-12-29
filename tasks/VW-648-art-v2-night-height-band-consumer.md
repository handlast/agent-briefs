# VW-648｜影格 V2 夜间三段亮度和成组亮窗显示消费

P1 / PARTIAL（23:00 STYLE-SOURCE-1 静态有限成果已独验归档，屏幕/生产WAIT）

沿用实际 terrace 按户/层亮窗及现有 day/dusk/night 预设；在不改运行时实战材质接口、身份或权威几何前提下，研究首层/主体/冠部三段亮度分布的最小实际预览消费，Opus 的1:0.35:0.6是设计目标不是硬性物理或实测。优先复用旧 d55e2bb 显示候选、VW-162 与已有光照工具，禁止另造测试台。真实同机位昼夜截图和可追溯语义分区有条件才给数值；用户可见结果不能仅从色板或自报pixel字段推出。正例真实夜间变化+昼间不损，负例错preset、无合法mask仍宣称量化、几何或昼夜不当变化、复制A2，至少三组；真实GPU/实战 WAIT，逆向回退。

## 共同真实前置（领取前核实）
- 这是 Helium 前置工程小项，Opus 仅负责审美，不能把本文当工程已完成。执行者直接拉取所有者已批准公开的真实候选分支（等同此前交付的 `ART-GRAMMAR-1.patch` 原件）（42471 B SHA256 4b502aecd3b30e678040c54cba66c1440d4a1b71e61780ab4a5d0e3a2f8d5912）；基线 main c24d267347167d932f0bc8b84139ff7ddfd53852/tree031f1e56c44b5c59385326641c1f3e8a7841e388，申请候选 tree 9c7ac29492ce8518ccd5242b0c2521561c07c578。当前远端已证输入可取得，实际拉取失败才 WAIT_INPUT；所有者已授权该独立候选，按任务列表无重复领取。参见 [实际独验](../batches/art-grammar-1-review-20261227-1508.md)、[树位漂移复现](../batches/research-20261227-1520-street-placement-stability.md)、[Opus V2 原文](https://github.com/handlast/vector-world/blob/581bc731fc44c5f12827a35c4e26e2b4163894c0/docs/vw_art_grammar_v2.md)（DRAFT）。候选明确非实战，默认 stock 不变；未取得真实候选时不要在 stock 上冒充已经有 terrace。641–643已有验收和已知树位漂移修复，不重复派。
- 交真实最小可调用实现或有界可行性材料，具体失败就指出现有缺口并标 WAIT_INPUT；明确独立增量 patch 相对确切候选 tree、测试/反例及回退，按 [自测门槛](../HELIUM-SELF-CHECK.md) 至少三类适用反例。不能靠新孤立验证器或对单栋硬编码美观来代替实际消费。只作虚构游戏非战斗建筑显示，不做武器/现实毁伤、真实承重或实际碰撞；不推产品 main。所有者确认邮件发送，不能自行外联。

## 2026-12-27 16:05 所有者批准独立候选分支，输入已解锁
真实 [ART-GRAMMAR-1 公开独立候选](https://github.com/handlast/vector-world/tree/review/art-grammar-1)，commit `60b086bf24ee2de539083231789032951184d3bb`，tree `9c7ac29492ce8518ccd5242b0c2521561c07c578`，九路径已逐一回读，main 仍 c24d267。执行者可 `git fetch origin review/art-grammar-1` 后 `git worktree add --detach ../vw-art-review 60b086bf24ee2de539083231789032951184d3bb` 验 `git write-tree`；不必手动等待原件。仍只在独立工作区、不能推 main/远端分支，不假证实际GPU或实战。详[分支交接](../batches/art-grammar-1-public-handoff-20261227-1605.md)。

## 2026-12-27 17:50 真样本与研究补充
实际110house上层1393窗571emis>0，865显示分组中528双窗组占用状态全同，但room字段是暖色因子、528组内均不同；背面326槽163solid且棋盘规则100%。真实窗source+显式房间资料可用性、显示组/明暗/冷暖分离，现分组不等于真房间；像素证据仍WAIT。 详[三源及实测](../batches/research-20261227-1750-window-groups-curves-corners.md)。原优先级/验收状态不变。


## 21:44 根独立复核及最新状态
REVISE：空mask {}被当作 PROVIDED，实际重复night aSem继续衰减。必须使用原始状态、无屏幕证据WAIT，杜绝伪mask。 详[七项真复核](../batches/art-track2-seven-review-20261227-2144.md)。保持原编号和优先级，旧状态为历史；只虚构游戏静态建造显示，UI/生产仍WAIT。


## 21:50 三源及六栋真实楼回归
6/6夜间重复衰减及night→day未恢复原始aSem；以真实原发光而非前一派生输出计算、选择幂等、恢复准确，屏幕mask未经真实绑定不声称PROVIDED。保留原几何/合法显示。 [三源及实测](../batches/research-20261227-2150-pure-style-overrides-and-659-review.md)。

## 22:25 R2 根独验：精准返工，不重做通过部分
R2六楼night/dusk/day切回幂等已过，保留。1280×720但pixels=[0]、source=fake，6/6标PROVIDED。真实数据尺寸/长度和源楼/相机/帧/语义绑定不可缺；未真实屏幕捕获则WAIT_INPUT，不将公式当像素，不发明真实住房分组。 [三源及 R2 独验](../batches/research-20261227-2220-street-datum-sign-atomic-r2.md)。原编号、优先级和REVISE状态保留；只虚构静态建筑显示，真实屏幕/生产仍WAIT。

## 22:40 R3 根独验
R3原假短mask拒、切换部分正常；多seed恢复4/6，合法真源无lot/seed/version，完整伪2×2只有任意文字仍6/6 PROVIDED。必须保持WAIT无真捕获，和645统一源身份，Dot联合勿重领。 [复核](../batches/art-track2-r3-review-20261227-2240.md)。P1 REVISE不变。

## 23:00 联合工具独验归档
真实共同源 34/34及额外六楼12分叉，昼夜与色调独立切换恢复，无真实像素一律WAIT。第九套[可用工具](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/STYLE-SOURCE-1)，[报告](../batches/style-source-1-recovered-20261227-2300.md)。限静态属性可用P1 PARTIAL，不复领此范围。真实屏幕/生产仍待验。

## 12:44 所有者派发画面表现学习批（复用原号）
最后实际昼暮夜同机位联合截图，对已有显示值做配方，不重做静态亮窗接口。 [六包与公开资料](../batches/helium-visual-lookdev-learning-20261228-1244.md)。原优先级/验收状态不变，已有在途跳过，未证真屏幕保持WAIT，不碰生产。

## 12:50 三份一手材料与原公式实数对照
[研究补证](../batches/research-20261228-1250-lighting-reflection-tone-coherence.md)；继续12:44同一视觉批，不新增工作包或重写已验模块。实际渲染前不得宣称视觉质感通过，数学转写非GPU像素。

## 13:20–26 三封回执根独验
同上；真实day→warm_oblique_dusk落night，曝光1.08；仅数学数据，与645共同实际消费，原PARTIAL。 [18份独立复验](../batches/helium-terrain-twin-and-visual-eighteen-review-20261228-1320.md)，原编号/旧有效结果/优先级保留。新候选未通过的不可视为已封装；无真实浏览器/GPU/生产证据保持WAIT，不重复首版。

## 2026-12-28 14:07 LOOKDEV-1 独立归档
新两档真实图及旧夜窗状态保持，亮窗仍用原状态；没有新增按户/高度分配的真实像素归属，原PARTIAL保留。 [已验归档](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/LOOKDEV-1)，[根验收报告](../batches/lookdev-1-packaging-20261228-1407.md)。只虚构静态显示，保留原编号，不重复派发已验范围，不改产品main。

## 2026-12-28 15:06 根独验新回执
新选择器只备料，无真实夜窗/预设消费者；STYLE-SOURCE与LOOKDEV旧验收保持。 [独验报告](../batches/helium-rev2-eight-and-mirror-selection-review-20261228-1506.md)。保持可证范围，原工具/主线不改，不重复任务。

## 2026-12-29 16:00｜美术目标改为三渲二
[六项原号增量/真实验收](../batches/creative-cel-shading-direction-20261229-1600.md)；原M/F/美术负责人继续，本号范围按新手绘动画风格约束，不再把照片级光泽/密集微观纹理当默认目标。真实几何、材质身份、旧有限成果保留，G不依赖新视觉预设，不开新号或改main。


## 2026-12-29 16:03｜三渲二原号细切片
[六组20项具体任务与验收](../batches/helium-cel-shading-granular-20261229-1603.md)；按本编号对应的任务切片、真实依赖和原认领推进。20项是工作切片，不新编号/工具；不重复领初版、不改产品main。

# VW-645｜影格 V2 街段调性键与真实材质选择端口

P1 / PARTIAL（23:00 STYLE-SOURCE-1 静态有限成果已独验归档，屏幕/生产WAIT）

在 ART-GRAMMAR-1 实际 terraceSpec 之上，先从现有真实楼型 palette/role 与街段数据生成街段共享的调性选择，然后让现有 spec 的 wall/metal/spandrel 等真实消费；冷灰/暖砂/中性仅是可换默认建议、幕墙适度保留对位差异。现有 626/627/628 风格注册/消费者如有合格原件可复用，不另造 registry，不把 14 套旧色板硬套成统一颜色。以同一实际楼型跨街段不同调性、同街段不同楼型身份和材质层次均可区分为正例；未知调性、错 seed/版本、NaN 色域或规则覆盖未编辑楼等至少三个独立反例。用现有实际 bake 记录 aCol/role，颜色派生不得改权威几何。实际渲染有条件给相同机位，未有标 WAIT。

## 共同真实前置（领取前核实）
- 这是 Helium 前置工程小项，Opus 仅负责审美，不能把本文当工程已完成。执行者直接拉取所有者已批准公开的真实候选分支（等同此前交付的 `ART-GRAMMAR-1.patch` 原件）（42471 B SHA256 4b502aecd3b30e678040c54cba66c1440d4a1b71e61780ab4a5d0e3a2f8d5912）；基线 main c24d267347167d932f0bc8b84139ff7ddfd53852/tree031f1e56c44b5c59385326641c1f3e8a7841e388，申请候选 tree 9c7ac29492ce8518ccd5242b0c2521561c07c578。当前远端已证输入可取得，实际拉取失败才 WAIT_INPUT；所有者已授权该独立候选，按任务列表无重复领取。参见 [实际独验](../batches/art-grammar-1-review-20261227-1508.md)、[树位漂移复现](../batches/research-20261227-1520-street-placement-stability.md)、[Opus V2 原文](https://github.com/handlast/vector-world/blob/581bc731fc44c5f12827a35c4e26e2b4163894c0/docs/vw_art_grammar_v2.md)（DRAFT）。候选明确非实战，默认 stock 不变；未取得真实候选时不要在 stock 上冒充已经有 terrace。641–643已有验收和已知树位漂移修复，不重复派。
- 交真实最小可调用实现或有界可行性材料，具体失败就指出现有缺口并标 WAIT_INPUT；明确独立增量 patch 相对确切候选 tree、测试/反例及回退，按 [自测门槛](../HELIUM-SELF-CHECK.md) 至少三类适用反例。不能靠新孤立验证器或对单栋硬编码美观来代替实际消费。只作虚构游戏非战斗建筑显示，不做武器/现实毁伤、真实承重或实际碰撞；不推产品 main。所有者确认邮件发送，不能自行外联。

## 2026-12-27 16:05 所有者批准独立候选分支，输入已解锁
真实 [ART-GRAMMAR-1 公开独立候选](https://github.com/handlast/vector-world/tree/review/art-grammar-1)，commit `60b086bf24ee2de539083231789032951184d3bb`，tree `9c7ac29492ce8518ccd5242b0c2521561c07c578`，九路径已逐一回读，main 仍 c24d267。执行者可 `git fetch origin review/art-grammar-1` 后 `git worktree add --detach ../vw-art-review 60b086bf24ee2de539083231789032951184d3bb` 验 `git write-tree`；不必手动等待原件。仍只在独立工作区、不能推 main/远端分支，不假证实际GPU或实战。详[分支交接](../batches/art-grammar-1-public-handoff-20261227-1605.md)。

## 2026-12-27 16:50 住宅回执与研究补充
8栋2/3层与两墙色完全绑定、其它3个paletteColors一样，补同楼同seed独立选择调性、固定楼层及全部非显示几何；同种子不同楼型仍协调，禁止只改meta标签。 详[真实验收及三来源](../batches/research-20261227-1650-house-viewer-roof-variants.md)。原优先级及验收状态不改。

## 2026-12-27 17:20 实际扩大样本与研究补充
扩大样本实际110住宅两墙色完全由层数决定，其余5种调色固定。补合法颜色选择与楼层/布局/局部编辑独立，实际aCol与未改几何核对；主辅色关系只软偏好，区域308模拟图不可复制为普世规则。 详[1200栋实际生成与三源](../batches/research-20261227-1720-constrained-facade-variation.md)。原验收/优先级不变。


## 21:44 根独立复核及最新状态
REVISE：真实相同cool重复导致色hash e6dd6576682b→ef2891e3e22e；缺真实version仍接受伪期望。保留真实变色不变几何，从可信原始色板派生并严查版本。 详[七项真复核](../batches/art-track2-seven-review-20261227-2144.md)。保持原编号和优先级，旧状态为历史；只虚构游戏静态建造显示，UI/生产仍WAIT。


## 21:50 三源及六个真实楼回归
6/6重复/切换/stock恢复颜色失败，真实几何不变。由可信原始颜色和当前选择计算，同选择幂等、A→B=原→B、stock恢复原色、真实token绑定，旧版不明拒绝/WAIT；玩家显式选色优先。不要创建新框架。 [三源与实测](../batches/research-20261227-2150-pure-style-overrides-and-659-review.md)。

## 22:25 R2 根独验：精准返工，不重做通过部分
R2正常六楼配色幂等/stock恢复已过，保留。实际伪造携带 toneBase 的真实构件原色，6/6 stock恢复被污染。原可信源状态需绑定楼体/真实version，不能由调用方伪字段覆盖；合法玩家选色/版本更新不能被旧缓存复写。 [三源及 R2 独验](../batches/research-20261227-2220-street-datum-sign-atomic-r2.md)。原编号、优先级和REVISE状态保留；只虚构静态建筑显示，真实屏幕/生产仍WAIT。

## 22:40 R3 根独验
R3伪toneBase已拒；真多seed恢复仅4/6，同ID合法改色6/6错恢复，原因真实生成器没有lot/seed/version返回。共享真实源身份、每次合法显示源变更正确恢复；Dot联合保留勿重领。 [复核](../batches/art-track2-r3-review-20261227-2240.md)。P1 REVISE不变。

## 23:00 联合工具独验归档
真实共同源 34/34及额外六楼12分叉，显式新色/版本独立恢复、跨源拒。第九套[可用工具](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/STYLE-SOURCE-1)，[报告](../batches/style-source-1-recovered-20261227-2300.md)。限静态属性可用P1 PARTIAL，不复领此范围。真实屏幕/生产仍待验。

## 12:44 所有者派发画面表现学习批（复用原号）
最后联合显示成果可选预设，依实际前置；复用STYLE-SOURCE-1，不重做色板/归档。 [六包与公开资料](../batches/helium-visual-lookdev-learning-20261228-1244.md)。原优先级/验收状态不变，已有在途跳过，未证真屏幕保持WAIT，不碰生产。

## 12:50 三份一手材料与原公式实数对照
[研究补证](../batches/research-20261228-1250-lighting-reflection-tone-coherence.md)；继续12:44同一视觉批，不新增工作包或重写已验模块。实际渲染前不得宣称视觉质感通过，数学转写非GPU像素。

## 13:20–26 三封回执根独验
selectDisplayPreset('constructor')无意义返回，stock_day.sunDir别名污染真实预设，未连接真实setPreset。保旧STYLE-SOURCE-1，候选REVISE。 [18份独立复验](../batches/helium-terrain-twin-and-visual-eighteen-review-20261228-1320.md)，原编号/旧有效结果/优先级保留。新候选未通过的不可视为已封装；无真实浏览器/GPU/生产证据保持WAIT，不重复首版。

## 2026-12-28 14:07 LOOKDEV-1 独立归档
新预设冻结深拷贝、拒原型键、真实显示已验证；STYLE-SOURCE-1独立色板兼容，不宣称所有楼型联合显示通过，原PARTIAL保留。 [已验归档](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/LOOKDEV-1)，[根验收报告](../batches/lookdev-1-packaging-20261228-1407.md)。只虚构静态显示，保留原编号，不重复派发已验范围，不改产品main。

## 2026-12-28 15:06 根独验新回执
改深冻结/拒原型键，但真实旧入口未消费，LOOKDEV-1已真用新两档，不能重复封新的选择器。 [独验报告](../batches/helium-rev2-eight-and-mirror-selection-review-20261228-1506.md)。保持可证范围，原工具/主线不改，不重复任务。

## 2026-12-29 16:00｜美术目标改为三渲二
[六项原号增量/真实验收](../batches/creative-cel-shading-direction-20261229-1600.md)；原M/F/美术负责人继续，本号范围按新手绘动画风格约束，不再把照片级光泽/密集微观纹理当默认目标。真实几何、材质身份、旧有限成果保留，G不依赖新视觉预设，不开新号或改main。


## 2026-12-29 16:03｜三渲二原号细切片
[六组20项具体任务与验收](../batches/helium-cel-shading-granular-20261229-1603.md)；按本编号对应的任务切片、真实依赖和原认领推进。20项是工作切片，不新编号/工具；不重复领初版、不改产品main。

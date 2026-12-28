# VW-646｜影格 V2 完整街段基准线与高低节奏候选

P1 / PARTIAL（23:16 DISTRICT-DATUM-1 真实静态范围已独验归档；生产/实际屏幕WAIT）

使用实际 ART-GRAMMAR-1 完整 planDistrict 与各 lot source spec/真实墙身高度；在切 count 前计算街段基座/冠部对齐或明确拉开，保留住宅低点与楼型比例，候选真正进入生成器而不是画标记。Opus 的0.8m及档位是美术目标，0.4m仅可选当前实战模数，不全局禁止尺寸。重点考察合法建筑身份、顶标高、开间和原地块；现有588/589/590相关内核先复用，禁止把凹壳/实心内核当真实门洞。相同 seed 不同 count 共享楼体与街段决策一致；对错街段、非法负/分数档超域、纯显示count导致邻楼改变三类反例；独立A/B/A。不要为达到样式重排真实道路或修改玩家未选楼。

## 共同真实前置（领取前核实）
- 这是 Helium 前置工程小项，Opus 仅负责审美，不能把本文当工程已完成。执行者直接拉取所有者已批准公开的真实候选分支（等同此前交付的 `ART-GRAMMAR-1.patch` 原件）（42471 B SHA256 4b502aecd3b30e678040c54cba66c1440d4a1b71e61780ab4a5d0e3a2f8d5912）；基线 main c24d267347167d932f0bc8b84139ff7ddfd53852/tree031f1e56c44b5c59385326641c1f3e8a7841e388，申请候选 tree 9c7ac29492ce8518ccd5242b0c2521561c07c578。当前远端已证输入可取得，实际拉取失败才 WAIT_INPUT；所有者已授权该独立候选，按任务列表无重复领取。参见 [实际独验](../batches/art-grammar-1-review-20261227-1508.md)、[树位漂移复现](../batches/research-20261227-1520-street-placement-stability.md)、[Opus V2 原文](https://github.com/handlast/vector-world/blob/581bc731fc44c5f12827a35c4e26e2b4163894c0/docs/vw_art_grammar_v2.md)（DRAFT）。候选明确非实战，默认 stock 不变；未取得真实候选时不要在 stock 上冒充已经有 terrace。641–643已有验收和已知树位漂移修复，不重复派。
- 交真实最小可调用实现或有界可行性材料，具体失败就指出现有缺口并标 WAIT_INPUT；明确独立增量 patch 相对确切候选 tree、测试/反例及回退，按 [自测门槛](../HELIUM-SELF-CHECK.md) 至少三类适用反例。不能靠新孤立验证器或对单栋硬编码美观来代替实际消费。只作虚构游戏非战斗建筑显示，不做武器/现实毁伤、真实承重或实际碰撞；不推产品 main。所有者确认邮件发送，不能自行外联。

## 2026-12-27 16:05 所有者批准独立候选分支，输入已解锁
真实 [ART-GRAMMAR-1 公开独立候选](https://github.com/handlast/vector-world/tree/review/art-grammar-1)，commit `60b086bf24ee2de539083231789032951184d3bb`，tree `9c7ac29492ce8518ccd5242b0c2521561c07c578`，九路径已逐一回读，main 仍 c24d267。执行者可 `git fetch origin review/art-grammar-1` 后 `git worktree add --detach ../vw-art-review 60b086bf24ee2de539083231789032951184d3bb` 验 `git write-tree`；不必手动等待原件。仍只在独立工作区、不能推 main/远端分支，不假证实际GPU或实战。详[分支交接](../batches/art-grammar-1-public-handoff-20261227-1605.md)。


## 21:44 根独立复核及最新状态
REVISE：真实前10栋计划变高但未实际消费新参数；空计划checked=0 invariant=true。实际几何生成和非零覆盖后才通过。 详[七项真复核](../batches/art-track2-seven-review-20261227-2144.md)。保持原编号和优先级，旧状态为历史；只虚构游戏静态建造显示，UI/生产仍WAIT。

## 22:25 R2 根独验：精准返工，不重做通过部分
R2从计划进入内部真实bake，但独验3种子90楼，84楼共474个真实非零Y构件被压扁。真实屋顶檐边/附属不得钳平，保留厚度和可调用真几何，屋身/女儿墙/屋顶附属不同高度。1/10/30共享楼按同配置实比、空/错街段拒；缺真正参数端口WAIT，不拿hash当通过。 [三源及 R2 独验](../batches/research-20261227-2220-street-datum-sign-atomic-r2.md)。原编号、优先级和REVISE状态保留；只虚构静态建筑显示，真实屏幕/生产仍WAIT。

## 22:40 R3 根独验
R3三seed90栋474压扁归零，保留。真实变高后464实例、197光源、233遮挡仍旧Y，stock 30/30变图，必须修实际完整显示状态、stock原几何，保持合法屋顶厚度和真实局部锚；无真实端口WAIT。 [复核](../batches/art-track2-r3-review-20261227-2240.md)。P1 REVISE不变。

## 22:50 三源及实际消费者补充
实际三seed各10楼，27遮挡盒324三角/组，诊断统一Y后AO实际4298/4454/4458字节变、局部灯16/16变高、AC实例底层缓冲改；2D光场只依赖XZ所以必须不变。保留原瞬时强度/半径和附件比例，明确分段宿主与保守遮挡；真消费者实证、stock不漂、1/10/30、A/B/A，未证实屏幕标WAIT。 [报告](../batches/research-20261227-2250-attached-display-transforms.md)。保持P1 REVISE，不新编号或重复首版。

## 23:16 R4 独立验收
真实90/90 stock原字段不变、0压扁、464实例197光源233遮挡同步，实际CPU三组下游验证与10楼示例过关，独立正反树精确。[第十套归档](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/DISTRICT-DATUM-1)，[根报告](../batches/district-datum-r4-review-20261227-2316.md)。限定PARTIAL勿再领取静态范围，真实生产/屏幕仍WAIT。

## 12:44 所有者派发画面表现学习批（复用原号）
复用已归档静态基准线成果，不重复领取，通过真实展示观察现有不同高度的街段层次。 [六包与公开资料](../batches/helium-visual-lookdev-learning-20261228-1244.md)。原优先级/验收状态不变，已有在途跳过，未证真屏幕保持WAIT，不碰生产。

## 13:20–26 三封回执根独验
旧归档保持，新的每楼65m报告不是真显示LOD，不重新做静态基准线。 [18份独立复验](../batches/helium-terrain-twin-and-visual-eighteen-review-20261228-1320.md)，原编号/旧有效结果/优先级保留。新候选未通过的不可视为已封装；无真实浏览器/GPU/生产证据保持WAIT，不重复首版。

## 2026-12-28 15:06 根独验新回执
固定机位数组可变、65m按楼估LOD非真实入口；保留DISTRICT-DATUM-1，不封该报告。 [独验报告](../batches/helium-rev2-eight-and-mirror-selection-review-20261228-1506.md)。保持可证范围，原工具/主线不改，不重复任务。
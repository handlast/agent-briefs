# VW-647｜影格 V2 一街一主角及真实招牌取舍

P1 / REVISE（21:44实际回件已复核，勿重复领取首版）

真实 ART-GRAMMAR-1 已减少楼身大招牌，保留类别差异。读取实际街段、真实招牌几何及其所在宿主语义，按 Opus 规则研究可复用的主角/背景选择与可见招牌预算，实际消费进入同一预览生成器，默认保留 stock。首要高收益是可让若干商业立面有一处焦点但不盖真实窗口，不能靠改贴图遮盖或硬编码某ID。优先真实构件面积/角色/位置；发光比例若无真正像素分区标WAIT，不定义任意美术总分。负例：伪造招牌ID/错所属楼、两个主角未经裁决、招牌实际与已有开口越界、预算非法，至少三组。输出几何/显示真实变化与精确回滚。

## 共同真实前置（领取前核实）
- 这是 Helium 前置工程小项，Opus 仅负责审美，不能把本文当工程已完成。执行者直接拉取所有者已批准公开的真实候选分支（等同此前交付的 `ART-GRAMMAR-1.patch` 原件）（42471 B SHA256 4b502aecd3b30e678040c54cba66c1440d4a1b71e61780ab4a5d0e3a2f8d5912）；基线 main c24d267347167d932f0bc8b84139ff7ddfd53852/tree031f1e56c44b5c59385326641c1f3e8a7841e388，申请候选 tree 9c7ac29492ce8518ccd5242b0c2521561c07c578。当前远端已证输入可取得，实际拉取失败才 WAIT_INPUT；所有者已授权该独立候选，按任务列表无重复领取。参见 [实际独验](../batches/art-grammar-1-review-20261227-1508.md)、[树位漂移复现](../batches/research-20261227-1520-street-placement-stability.md)、[Opus V2 原文](https://github.com/handlast/vector-world/blob/581bc731fc44c5f12827a35c4e26e2b4163894c0/docs/vw_art_grammar_v2.md)（DRAFT）。候选明确非实战，默认 stock 不变；未取得真实候选时不要在 stock 上冒充已经有 terrace。641–643已有验收和已知树位漂移修复，不重复派。
- 交真实最小可调用实现或有界可行性材料，具体失败就指出现有缺口并标 WAIT_INPUT；明确独立增量 patch 相对确切候选 tree、测试/反例及回退，按 [自测门槛](../HELIUM-SELF-CHECK.md) 至少三类适用反例。不能靠新孤立验证器或对单栋硬编码美观来代替实际消费。只作虚构游戏非战斗建筑显示，不做武器/现实毁伤、真实承重或实际碰撞；不推产品 main。所有者确认邮件发送，不能自行外联。

## 2026-12-27 16:05 所有者批准独立候选分支，输入已解锁
真实 [ART-GRAMMAR-1 公开独立候选](https://github.com/handlast/vector-world/tree/review/art-grammar-1)，commit `60b086bf24ee2de539083231789032951184d3bb`，tree `9c7ac29492ce8518ccd5242b0c2521561c07c578`，九路径已逐一回读，main 仍 c24d267。执行者可 `git fetch origin review/art-grammar-1` 后 `git worktree add --detach ../vw-art-review 60b086bf24ee2de539083231789032951184d3bb` 验 `git write-tree`；不必手动等待原件。仍只在独立工作区、不能推 main/远端分支，不假证实际GPU或实战。详[分支交接](../batches/art-grammar-1-public-handoff-20261227-1605.md)。


## 21:44 根独立复核及最新状态
REVISE：重复同一实际楼产生两座hero；唯一身份、街段和真实同面校验，不依据仅ID片段。 详[七项真复核](../batches/art-track2-seven-review-20261227-2144.md)。保持原编号和优先级，旧状态为历史；只虚构游戏静态建造显示，UI/生产仍WAIT。

## 22:25 R2 根独验：精准返工，不重做通过部分
R2重复楼3/3拒成功，保持。实际预算1仍在3种子只留下signBox而去掉signFace，招牌需完整分组保留或去除、真实街段与唯一主角、稳定并列/截断；实际局部宿主和世界面，勿通过ID字符串替代几何，也勿关闭窗口检查冒充全通过。 [三源及 R2 独验](../batches/research-20261227-2220-street-datum-sign-atomic-r2.md)。原编号、优先级和REVISE状态保留；只虚构静态建筑显示，真实屏幕/生产仍WAIT。

## 22:40 R3 根独验
R3预算1三seed实际箱面完整，保留。真实生成楼有block无lot，现仅检查lot.block会跳过。绑定真实lot/seed/街段，同面真实几何；不能仅靠ID片段、可选关闭开口检测来验收。 [复核](../batches/art-track2-r3-review-20261227-2240.md)。P1 REVISE不变。

## 22:50 三源及实际消费者补充
真实NW+NE输入 expectedBlock NW/allowCrossBlock false 三seed仍接受；真实b.block与lot源需显式绑定，不拿同block等同同街段、不得仅用名称判面。完整招牌分组保留，关联发光件一并处理（无可靠源关系WAIT，不猜），保持其他几何和灯。 [报告](../batches/research-20261227-2250-attached-display-transforms.md)。保持P1 REVISE，不新编号或重复首版。

## 23:16 R4 独验：最后一个精修R5
真实跨block3/3拒、箱面三seed完整、原测试2/2联合，全部保留。真实生成无绑定时WAIT已正确。三组混合输入压力测试，为一个真实sign-kind灯附明确被撤招牌ownerPartId，另一真实sign-kind灯无绑定；预算0后1个明确绑定灯移除，1个未知灯保留，却标BOUND及总状态BOUND_OR_NONE。**仅修该漏判**：在不完整/未知/错误归属情况下保守WAIT_INPUT，已知合法绑定单独移除；错楼/不存在组/owner冲突拒或WAIT，不能凭名称和距离猜，保留其它灯、零组孤儿/跨block/确定性和原测试。至少三独立反例全有绑定/部分绑定/错绑定或无绑定，实际三seed真楼，精确基线与逆向。不要重写646/645/648，不重复领原R4。完整街面真实性及真实屏幕仍WAIT。 [根报告](../batches/district-datum-r4-review-20261227-2316.md)。R5过关后发14项Helium冷启动综合验收。

## 23:54 R5 根独验：限定 PARTIAL
原件SHA与树匹配，真实独立 reverse，原测试1/1脚本及三真实种子额外9组（混合/错宿主/矛盾组）均通过。合法绑定移除、未知灯保留且building/budget都WAIT；跨块和箱面保留。第11套 [STREET-FOCUS-1](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/STREET-FOCUS-1)已归档。完整街段/真实面/真实屏幕/生产未验，勿重新领R5或已过静态范围。 [冷启动综合工具验收](../batches/helium-cold-start-tool-acceptance-20261227-2300.md)正式放行。

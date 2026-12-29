# VW-641｜旧高质量美术候选与当前展示的实际迁移预检

状态：PARTIAL（北京14:20根独验，保留真实可证部分）

当前HTML内嵌19模块与main逐字节一致；此前视觉改进候选 d55e2bbcd92f75ee9b01c2f457c76e53d32a94cb 确认改了city/shaders.mjs及tw_live_material_bridge.js和2测试，基线10a9fb36；Opus方向文档 art/vw-tokyo-art-direction / 792de394dce59c8e75dc7e30f439b7b88295b9f9。请在当前真实main的独立worktree只读核对可复用候选，比较源码和实际参数消费者，不直接合入；给Astra一份最小差异/依赖/冲突清单、可采纳的视觉改进片段和真实验证命令。沿用162/VW425而非造新测试台。实际同几何seed11/17、day/night 统一相机配置，验证真实七缓冲/材料及光照字段；实际WebGL2有环境才出像素，否则WAIT。明确旧候选没有改建筑语法，不能把材质改善冒充建筑设计。拒伪候选、错基线、重签伪几何、缺依赖时继续显示通过。

## 共同行为边界
产品main精确c24d267347167d932f0bc8b84139ff7ddfd53852 / tree031f1e56c44b5c59385326641c1f3e8a7841e388；只读分析/独立最小验证候选，不改产品main、正式入口、权威几何/实战、资源限制，不建远端分支/PR、不外联；按[HELIUM-SELF-CHECK.md](../HELIUM-SELF-CHECK.md) 给真实正例、至少3个适用独立反例、真实依赖证据和回退。交简明资料或独立纯文本补丁/报告/精确SHA及bytes，由所有者确认发送；未测浏览器/GPU/真实画面明示WAIT_INPUT，不制作假截图，不以漂亮样板代工具。已有任务复用，不重新制作159/160/162/627/628/631或风格注册器。若素材不可访问明确说明。


## 2026-12-27 14:20 根独验
VW-641 PARTIAL：来件明确外部候选未取得，真正重放的是stock；validatePreflightRequest在候选='deadbeef'、claimedGeometrySignature='forged_other'情况下仍返回true，所谓第七缓冲是palette而不是真实triangle_member，不作证明门禁。**根实际补齐其关键前置**：从公开仓取到 d55e2bbcd92f75ee9b01c2f457c76e53d32a94cb 视觉候选四个原件，检查基线10a9fb36与当前c24d267四路径blob全部逐字节一致（city/shaders b683177、tw_live_material_bridge 1b01fab、tw-city.test d8fb267、tw_live_material_bridge.test 34ccd8c）。原样四文件置入独立当前基线，git tree 902af7277228ce2d3511cb8807793b8959a8bfe3，Node24/Three真测试17/17、逆应用检查通过；未合入main，真实屏幕/GPU实战WAIT。逐字节候选patch 44946B，SHA256 88a299d3c19ed299785a9c4be3cab9962870c2dfcf6de94381adf430619b972f，根已保存。该候选只改善材料/光照，不改建筑语法。另Opus原文已核 [docs/vw_tokyo_art_direction.md](https://github.com/handlast/vector-world/blob/art/vw-tokyo-art-direction/docs/vw_tokyo_art_direction.md)，原blob de4bdf8a4d6ce61ffce4bf481ffd79ab3ce54389。。详[九项复验](../batches/art-prep-nine-review-20261227-1420.md)。 不重复新编号，不推main，不声称GPU/生产/真玩家交互通过。

## 2026-12-27 14:50 后续研究补充（仍 PARTIAL，等真实 ART-GRAMMAR-1 候选）
实际同机位比较、真实 role 关联的可见色与权威几何身份，禁止把原始色板Y作为像素指标。 见[三篇实证和源码量化](../batches/research-20261227-1450-art-composition-followup.md)。不另造验证器、不重复认领，无真候选暂待。

## 2026-12-27 15:08 ART-GRAMMAR-1 实际候选已交付
原件已私有送所有者，17/17独立复跑，11真PNG哈希核实；下一步复用实际同机位对照，不再制作合成证据或重复工具。 请由所有者提供真实候选原件并认领；PARTIAL 不改，见[独验与三项后续](../batches/art-grammar-1-review-20261227-1508.md)。

## 2026-12-27 16:05 所有者批准独立候选分支，输入已解锁
真实 [ART-GRAMMAR-1 公开独立候选](https://github.com/handlast/vector-world/tree/review/art-grammar-1)，commit `60b086bf24ee2de539083231789032951184d3bb`，tree `9c7ac29492ce8518ccd5242b0c2521561c07c578`，九路径已逐一回读，main 仍 c24d267。执行者可 `git fetch origin review/art-grammar-1` 后 `git worktree add --detach ../vw-art-review 60b086bf24ee2de539083231789032951184d3bb` 验 `git write-tree`；不必手动等待原件。仍只在独立工作区、不能推 main/远端分支，不假证实际GPU或实战。详[分支交接](../batches/art-grammar-1-public-handoff-20261227-1605.md)。
既有 PARTIAL 验收状态保留，后续实际候选工作现在可领取；不重复认领、不重做初版材料。


## 17:27｜实际增量补证
Reference-to-game真实style.json区分图像色样和物理albedo；小范围真实对照先锁美术，后增种子。 [外部案例](../batches/ai-game-developer-workflows-20261228-1727.md)。 原优先级、旧通过范围与既有在途保持，不重复认领，不改main。


## 17:41｜所有者定向发Helium真实开发者解析
按[六包任务清单](../batches/helium-external-ai-game-developer-decomposition-20261228-1741.md)工作包 D 执行原范围增量。保留原任务优先级/状态/原已验范围，已在途不重复领；无真实前置不擅自解除。既有工具复用、仅取证/有限候选，真显示待独验、不推产品main。


## 17:50｜外部开发者工作流及实证入口
借作者参考图→可用资产清单→小场景实际反馈模式，加固定真实机位及具体视觉差异。 [三位开发者及真WebGL2复跑](../batches/research-20261228-1750-developer-feedback-and-real-consumer.md)。沿17:41六包，原任务状态与优先级保留，不重派、不新增工具或推main。


## 18:10｜所有者定向发布第一人称可玩建造Demo
按[六包具体分工](../batches/helium-first-person-creative-demo-20261228-1810.md)复用原有接口，严格真实消费/8正12反及联合6正8反；原状态、已验范围及认领不变，缺依赖或实际浏览器标WAIT，不重复领，不改main。
D/E/F实际复跑见[独立报告](../batches/helium-def-independent-review-20261228-1810.md)；新回件不等于原任务全过关。


## 18:35｜根与原生Sol首次真实Demo复核
[具体反例和正常浏览器阻塞](../batches/helium-fp-demo-independent-sol-review-20261228-1835.md)。新回件7份145/145通过但整体REVISE，已有真实有限函数/原验收范围及原依赖保持，不将临时诊断冒充正式可玩。按本编号相关缺口最小返工；Astra联合入口在途、不重做同路径，不推main。


## 2026-12-29 16:00｜美术目标改为三渲二
[六项原号增量/真实验收](../batches/creative-cel-shading-direction-20261229-1600.md)；原M/F/美术负责人继续，本号范围按新手绘动画风格约束，不再把照片级光泽/密集微观纹理当默认目标。真实几何、材质身份、旧有限成果保留，G不依赖新视觉预设，不开新号或改main。


## 2026-12-29 16:03｜三渲二原号细切片
[六组20项具体任务与验收](../batches/helium-cel-shading-granular-20261229-1603.md)；按本编号对应的任务切片、真实依赖和原认领推进。20项是工作切片，不新编号/工具；不重复领初版、不改产品main。

# VW-642｜五类真实都市建筑的比例与层次输入取证

状态：PARTIAL（北京14:20根独验，保留真实可证部分）

在main真实 planDistrict(11/17/23,30) 和 generateBuilding/bakeSector 上，按现有5种原型、实际部件source/role和楼层参数抽取代表样本的可验证指标：建筑宽深高和体量轮廓、楼层/开间节奏、窗墙比（只在真实立面可测时）、首层与冠部区别、深度层次、现有色板/role。只用实际构件或标签、明确不支持/混合范围；对同seed不同原型及同类不同seed列对照，不以词语/主观分数代数据。输出小表/示意及真实可调参数边界给Astra自由设计，复用159/160/627与现有真R3，不改生成器、不预先替Astra规定美学上限。对错误lot、重复ID、把窗贴图算真洞口、缺少真实标签明确拒/WAIT。

## 共同行为边界
产品main精确c24d267347167d932f0bc8b84139ff7ddfd53852 / tree031f1e56c44b5c59385326641c1f3e8a7841e388；只读分析/独立最小验证候选，不改产品main、正式入口、权威几何/实战、资源限制，不建远端分支/PR、不外联；按[HELIUM-SELF-CHECK.md](../HELIUM-SELF-CHECK.md) 给真实正例、至少3个适用独立反例、真实依赖证据和回退。交简明资料或独立纯文本补丁/报告/精确SHA及bytes，由所有者确认发送；未测浏览器/GPU/真实画面明示WAIT_INPUT，不制作假截图，不以漂亮样板代工具。已有任务复用，不重新制作159/160/162/627/628/631或风格注册器。若素材不可访问明确说明。


## 2026-12-27 14:20 根独验
VW-642 PARTIAL：实际3种seed×5种真实原型代表共15楼的参数、真实bake与5类型已证，可直接用数据；首层/开间/退入参数有值，窗墙比诚实WAIT，勿当视觉偏好。另根实读实际90楼各类范围见下列研究补充。validateSampleInput接受lot={id:'fake',archetype:'office'},parts=[]，不能当真实源门禁；保留真实消费者数据，不要求再写一套验证平台。。详[九项复验](../batches/art-prep-nine-review-20261227-1420.md)。同轮补充[三源/90楼真实数据](../batches/research-20261227-1420-visual-composition-evidence.md)，供Astra设计参考。 不重复新编号，不推main，不声称GPU/生产/真玩家交互通过。

## 2026-12-27 14:50 后续研究补充（仍 PARTIAL，等真实 ART-GRAMMAR-1 候选）
住宅/都市不同尺度的变化，检查真实五类及多种子实际构件、楼体与街区关系，不机械最大化熵。 见[三篇实证和源码量化](../batches/research-20261227-1450-art-composition-followup.md)。不另造验证器、不重复认领，无真候选暂待。

## 2026-12-27 15:08 ART-GRAMMAR-1 实际候选已交付
根额外 11 种子共330楼生成成功且共享十栋数据 count10→30 不变；按真实候选与 Opus V2 原文对照提出三至五个高收益缺口。 请由所有者提供真实候选原件并认领；PARTIAL 不改，见[独验与三项后续](../batches/art-grammar-1-review-20261227-1508.md)。

## 2026-12-27 16:05 所有者批准独立候选分支，输入已解锁
真实 [ART-GRAMMAR-1 公开独立候选](https://github.com/handlast/vector-world/tree/review/art-grammar-1)，commit `60b086bf24ee2de539083231789032951184d3bb`，tree `9c7ac29492ce8518ccd5242b0c2521561c07c578`，九路径已逐一回读，main 仍 c24d267。执行者可 `git fetch origin review/art-grammar-1` 后 `git worktree add --detach ../vw-art-review 60b086bf24ee2de539083231789032951184d3bb` 验 `git write-tree`；不必手动等待原件。仍只在独立工作区、不能推 main/远端分支，不假证实际GPU或实战。详[分支交接](../batches/art-grammar-1-public-handoff-20261227-1605.md)。
既有 PARTIAL 验收状态保留，后续实际候选工作现在可领取；不重复认领、不重做初版材料。

## 2026-12-27 16:20 所有者住宅验收
针对实际公开候选的house变体，在seed11/17/23使用真实完整计划选住宅，根实测8栋可生成、2/3层和896–2132三角；屋顶同类，不能声称完整风格。交可交互HTML/实渲染截图（不可用则WAIT），不手工搭建或改生成器。详[三篇研究和真实数据](../batches/research-20261227-1620-house-generation-grammar.md)。不新增任务号，保持原工程消费边界。

## 2026-12-27 16:50 住宅回执与研究补充
16:50 住宅HTML实收：13/13真实候选模块与Three r180，根独立VM八栋记录、六缓冲和10612三角memberAt逐一一致。真实界面/GPU截图仍WAIT，PARTIAL；新屋面/住宅入口参见649/650。 详[真实验收及三来源](../batches/research-20261227-1650-house-viewer-roof-variants.md)。原优先级及验收状态不改。

## 2026-12-28 15:00 所有者增量要求
按[共同尺寸/漆面/开窗三包](../batches/architectural-proportion-paint-window-prep-20261228-1500.md)执行该编号相关范围，复用现有已验核心，不重领初版，保留原状态与优先级。缺真实浏览器按14:50交接由Dot复拍。

## 2026-12-28 15:20 三源与实际数据
[真实180栋比例、墙漆、窗节奏](../batches/research-20261228-1520-proportion-wall-paint-window-variation.md)。原编号增量；现有已验工具和默认保留，真实消费者/WAIТ分开（缺实际入口时WAIT_INPUT）。


## 17:16｜五件独立回执复核
180栋真实玻璃数复现；需把世界轴与局部开间深度区分，室内UNKNOWN；只读PARTIAL。 [精确复跑报告](../batches/helium-five-visual-prep-independent-review-20261228-1716.md)。不重复派发、新开编号或改产品main。


## 17:27｜实际增量补证
用真实住宅街道小样分别评估几何、材质、照明；尺寸世界/局部独立标记；不看纯截图作玩法结论。 [外部案例](../batches/ai-game-developer-workflows-20261228-1727.md)。 原优先级、旧通过范围与既有在途保持，不重复认领，不改main。


## 17:41｜所有者定向发Helium真实开发者解析
按[六包任务清单](../batches/helium-external-ai-game-developer-decomposition-20261228-1741.md)工作包 D 执行原范围增量。保留原任务优先级/状态/原已验范围，已在途不重复领；无真实前置不擅自解除。既有工具复用、仅取证/有限候选，真显示待独验、不推产品main。


## 18:10｜所有者定向发布第一人称可玩建造Demo
按[六包具体分工](../batches/helium-first-person-creative-demo-20261228-1810.md)复用原有接口，严格真实消费/8正12反及联合6正8反；原状态、已验范围及认领不变，缺依赖或实际浏览器标WAIT，不重复领，不改main。
D/E/F实际复跑见[独立报告](../batches/helium-def-independent-review-20261228-1810.md)；新回件不等于原任务全过关。


## 18:35｜根与原生Sol首次真实Demo复核
[具体反例和正常浏览器阻塞](../batches/helium-fp-demo-independent-sol-review-20261228-1835.md)。新回件7份145/145通过但整体REVISE，已有真实有限函数/原验收范围及原依赖保持，不将临时诊断冒充正式可玩。按本编号相关缺口最小返工；Astra联合入口在途、不重做同路径，不推main。

# VW-643｜街道与环境构图的真实可表达范围

状态：PARTIAL（北京14:20根独验，保留真实可证部分）

取现有真实街区10/20/30栋和seed11/17，读取planDistrict、buildStreetscape、createCity的实际地块/道路/绿色景物/街道家具/灯与水岸（仅有则列）输入、密度和位置。记录真实可调/固定/不支持：地块间退让、楼高组合、街宽/步行道、植被、出入口、广场、背景轮廓、视角高度与焦距。只量化当前可追溯数据，列若干小规模可改场景组合及缺失接口供Astra设计；不复制路网220–227/631，不写新地形或交通，不以硬编码漂亮场景充当规则。复用现有工具、实际geometry与源数据；标出哪些是摆景而非真正影响街区。错seed、假物件、地块之外位置、未消费字段不得标成功。若当前森林/乡野无法生成，列缺口而不是模拟。

## 共同行为边界
产品main精确c24d267347167d932f0bc8b84139ff7ddfd53852 / tree031f1e56c44b5c59385326641c1f3e8a7841e388；只读分析/独立最小验证候选，不改产品main、正式入口、权威几何/实战、资源限制，不建远端分支/PR、不外联；按[HELIUM-SELF-CHECK.md](../HELIUM-SELF-CHECK.md) 给真实正例、至少3个适用独立反例、真实依赖证据和回退。交简明资料或独立纯文本补丁/报告/精确SHA及bytes，由所有者确认发送；未测浏览器/GPU/真实画面明示WAIT_INPUT，不制作假截图，不以漂亮样板代工具。已有任务复用，不重新制作159/160/162/627/628/631或风格注册器。若素材不可访问明确说明。


## 2026-12-27 14:20 根独验
VW-643 PARTIAL：实际街道布局、固定道路宽及树数等提取有用；根实际三seed和两count树坐标/街道几何不变。validateLandscapeProbe({seed:11,count:30,propPosition:[1,100,1]})仍true，无真实实例绑定。只采真实读取的资料，不能自报fakeProp=false当来源；森林/水岸/曲道路仅提案，当前范围诚实。。详[九项复验](../batches/art-prep-nine-review-20261227-1420.md)。同轮补充[三源/90楼真实数据](../batches/research-20261227-1420-visual-composition-evidence.md)，供Astra设计参考。 不重复新编号，不推main，不声称GPU/生产/真玩家交互通过。

## 2026-12-27 14:50 后续研究补充（仍 PARTIAL，等真实 ART-GRAMMAR-1 候选）
区分实际街道位置、灯和绿植与可调颜色；比较真实人眼和街区远景，固定布局不伪称种子改变。 见[三篇实证和源码量化](../batches/research-20261227-1450-art-composition-followup.md)。不另造验证器、不重复认领，无真候选暂待。

## 2026-12-27 15:08 ART-GRAMMAR-1 实际候选已交付
根新增 11/11 种子同 seed count10→30 一棵树的位置漂移，先修实际完整计划/活动切片语义，树池树干树冠统一；不得顺手改道路。 请由所有者提供真实候选原件并认领；PARTIAL 不改，见[独验与三项后续](../batches/art-grammar-1-review-20261227-1508.md)。

## 2026-12-27 15:20 三篇来源及精确根因复验
11 seed真实同seed count10→30第16棵树位移1.954–2.400m；仅以 count30 完整真实 lot 作为街景输入对照，11/11整份街景JSON完全重合，根因已定位到活动lo ts查询。正式修复保持完整计划/活动切片语义（禁止混用手写数据），保留真实候选美术位置及默认stock。更远期非周期混合设施布局只在现有合法区域确立后考虑。见[三篇及真实证据](../batches/research-20261227-1520-street-placement-stability.md)；同编号精准补充，不重复认领、不推main。

## 2026-12-27 16:05 所有者批准独立候选分支，输入已解锁
真实 [ART-GRAMMAR-1 公开独立候选](https://github.com/handlast/vector-world/tree/review/art-grammar-1)，commit `60b086bf24ee2de539083231789032951184d3bb`，tree `9c7ac29492ce8518ccd5242b0c2521561c07c578`，九路径已逐一回读，main 仍 c24d267。执行者可 `git fetch origin review/art-grammar-1` 后 `git worktree add --detach ../vw-art-review 60b086bf24ee2de539083231789032951184d3bb` 验 `git write-tree`；不必手动等待原件。仍只在独立工作区、不能推 main/远端分支，不假证实际GPU或实战。详[分支交接](../batches/art-grammar-1-public-handoff-20261227-1605.md)。
既有 PARTIAL 验收状态保留，后续实际候选工作现在可领取；不重复认领、不重做初版材料。

## 2026-12-27 17:50 真样本与研究补充
真实110house中26双canopy（110front+26left），seed11 sw_05两面真实灯。优先街道/面向关系及共有转角语义；不以减少构件数作美术硬门槛，650正在Astra封装修订不重复领取。 详[三源及实测](../batches/research-20261227-1750-window-groups-curves-corners.md)。原优先级/验收状态不变。

## 12:44 所有者派发画面表现学习批（复用原号）
在已有效的虚构场景上学习视距/植被/前中后景层次，构图实验不改变共享街区数据。 [六包与公开资料](../batches/helium-visual-lookdev-learning-20261228-1244.md)。原优先级/验收状态不变，已有在途跳过，未证真屏幕保持WAIT，不碰生产。

## 13:20–26 三封回执根独验
构图报告实际源有价值；constructor预设NaN雾仍接受，LOD是每楼假阈值非真block。原PARTIAL。 [18份独立复验](../batches/helium-terrain-twin-and-visual-eighteen-review-20261228-1320.md)，原编号/旧有效结果/优先级保留。新候选未通过的不可视为已封装；无真实浏览器/GPU/生产证据保持WAIT，不重复首版。

## 13:50 三源与实源补证（原号）
真实固定16树/64冠簇/16格栅，三seed和两count位置一致，外观随seed变；保持旧路径，新增绿地区域才考虑可选有序/簇状/稀疏规则，同677共享真实源。 [三源与真实取数](../batches/research-20261228-1350-vegetation-actual-placement.md)。原优先级/状态保留，不重复领取在途，缺真实区域仍WAIT。

## 2026-12-28 15:06 根独验新回执
修原型键，新增反例FIXED_CAMERAS.pedestrian.pos[1]=100接受、LOD从18/12变0/30；仍65m按楼估算非真实blockBatches，REVISE此新报告，646旧归档不动。 [独验报告](../batches/helium-rev2-eight-and-mirror-selection-review-20261228-1506.md)。保持可证范围，原工具/主线不改，不重复任务。

## 17:16｜五件独立回执复核
深冻结原反例确实修复，明确65m均为启发式非真实街区LOD；有限PARTIAL。 [精确复跑报告](../batches/helium-five-visual-prep-independent-review-20261228-1716.md)。不重复派发、新开编号或改产品main。


## 17:27｜实际增量补证
参考实际开发者同机位迭代、明确场景观察位置、日夜近远和可复跑构建号，用户参与实际评审。 [外部案例](../batches/ai-game-developer-workflows-20261228-1727.md)。 原优先级、旧通过范围与既有在途保持，不重复认领，不改main。


## 17:41｜所有者定向发Helium真实开发者解析
按[六包任务清单](../batches/helium-external-ai-game-developer-decomposition-20261228-1741.md)工作包 E 执行原范围增量。保留原任务优先级/状态/原已验范围，已在途不重复领；无真实前置不擅自解除。既有工具复用、仅取证/有限候选，真显示待独验、不推产品main。


## 17:50｜外部开发者工作流及实证入口
已验证命名机位真消费、任意字段尚未支持；复用现有入口，反馈绑定实际 camera/target 与像素。 [三位开发者及真WebGL2复跑](../batches/research-20261228-1750-developer-feedback-and-real-consumer.md)。沿17:41六包，原任务状态与优先级保留，不重派、不新增工具或推main。


## 18:10｜所有者定向发布第一人称可玩建造Demo
按[六包具体分工](../batches/helium-first-person-creative-demo-20261228-1810.md)复用原有接口，严格真实消费/8正12反及联合6正8反；原状态、已验范围及认领不变，缺依赖或实际浏览器标WAIT，不重复领，不改main。
D/E/F实际复跑见[独立报告](../batches/helium-def-independent-review-20261228-1810.md)；新回件不等于原任务全过关。


## 18:20｜三源与可玩Demo真实入口补证
[源码/真实输入与验收](../batches/research-20261228-1820-first-person-creative-feedback.md)，沿18:10原工作包，只增可区分的实际消费验收，不重领或重写原工具；原状态、依赖、优先级不变。缺实际浏览器时WAIT，Dot补测，不推产品main。


## 19:00｜用户试玩实际反馈任务
[Helium 无网格与真实材质七包](../batches/helium-gridless-and-material-quality-20261228-1900.md)。按本编号对应原范围，真实消费者、8正12反/联合6正8反；原优先级、已验范围、依赖保留，重复已领跳过。Sol当前虚影/无网格与另一显示绑定在途，不写现有品级app，不推main。

# VW-425｜向量编译器与眼睛的有限转换校验：通用有界失败反例最小化与独立回放

状态：READY（所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Nuno P. Lopes, Juneyoung Lee, Chung-Kil Hur, Zhengyang Liu, John Regehr (2021), *Alive2: Bounded Translation Validation for LLVM*, PLDI 2021, DOI [10.1145/3453483.3454030](https://doi.org/10.1145/3453483.3454030)，[作者论文页](https://web.tecnico.ulisboa.pt/nuno.lopes/pubs.php?id=alive2-pldi21)。借鉴在有限资源内独立验证具体转换是否保持原语义、输出可复跑反例的思想，不引入LLVM/Alive2框架、不复制论文代码或图。有限覆盖不是全域证明。 先读[研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。396–411工具串联验收反复暴露伪来源/假通过，本批聚焦现有运行函数的输入→输出独立语义对照及有限可证范围，而不是再造工具注册表、缓存或简单自比hash。严格单一事实源：同一真实成员、版本、几何、属性；渲染与眼睛衍生记录不得篡改权威状态。禁止默认盒、假来源、固定hash自验；无接口或真实证据标WAIT_INPUT。不改生产或权威/碰撞/破坏/技能。各任务独立于未回候选。

## 独立工作
基于已有真实工具/编译器的有限输入，建设只读反例减小器：在保持同一失败类别和数据来源的前提下，缩减输入形状/事件序列/字段组合，生成最小可重跑反例及原输入hash与缩减关系。不是产出更多手工例或合并patch，不引入LLVM/SMT框架。

## 验收与反例
至少选择两个实际已记录的失败类型，如形状参数/场景帧转移/真实几何属性丢失；独立重跑原失败与最小失败，限制尝试次数/时间，对不稳定/依赖动态源/超时明确UNKNOWN，不能通过篡改真值或删除必需字段造反例。原有正例通过，记录最小化前后字节/运行次数及完整定位。

## 交付
- 只新增 `tools/vw_translation_validation_425/`、`tests/test_vw_translation_validation_425.*`、`docs/research/VW-425-TRANSLATION-VALIDATION.md` 中必要文件，实际原始入口只读，不推送、不自行派代理。
- 精确基线/候选tree，真实源码、输入输出SHA/字节、定义枚举域/边界/超时/状态、独立oracle及可复跑正负例、实际CPU成本。真实GPU/像素/实战未验标WAIT_INPUT；不把有界核验当形式化全域证明。
- 独立纯文本 `VW-425.patch` 附SHA256/字节及报告，4–10项一次人工确认回执，不打ZIP/合并patch，不含私人日志配置。


## 2026-12-26 10:25 所有者安排 Helium 前置工作
[本轮批次及领取规则](../batches/helium-prep-20261226-1025.md)。仅按实际缺口做前置证据/小型离线修订，后续高等模型需积累充分材料后另行启用；先查该原编号是否已在执行/有新回执，不重复领取。原优先级与验收状态保持；不得自动推送或改生产。

联合验收公共反例资料包（仅Astra前置，不实现新主门禁）：把424/464/472/488/504/512各已知失败做统一输入/预期输出表及可独立重跑最小夹具，覆盖整帧重标、复制A2改ID、改nonce/PID、空/仅A1/错误顺序、伪hash/B、零覆盖及错源。至少两类实际原入口负例复跑、正常实际情况保留。明确可信采集过程与自报元数据区别，形成一份供Astra集中封装的接口/契约草案，不能只写测试标签。



## 2026-12-26 10:53 两套Helium前置回执独立复核：PARTIAL
- 两套候选均固定9b03fe4，14/14原件字节/SHA/tree精确；实际随附单测A 48/48、B 13/13。A=02:48较早大包，B=02:49较晚小包，不因邮寄先后自动覆盖。
- A七类公共CX资料可保，伪hash/nonce/PID/raw_token及覆盖1仍PASS；B空C置A2之后且篡改A2 position hash仍ACCEPTED。先作为前置反例包，不将自报元数据当独立采集。P0 PARTIAL，未启动高等模型。
- 保留原优先级；只积累前置材料，GPU/实战/联机WAIT_INPUT，不自动启动高等模型或合并，不改产品。


## 17:27｜实际增量补证
复用真实预览/观察来源与现有脚本，附基线、构建号、真实机位/像素、操作流；勿新增报告平台。 [外部案例](../batches/ai-game-developer-workflows-20261228-1727.md)。 原优先级、旧通过范围与既有在途保持，不重复认领，不改main。


## 17:41｜所有者定向发Helium真实开发者解析
按[六包任务清单](../batches/helium-external-ai-game-developer-decomposition-20261228-1741.md)工作包 F（原工具只读复用） 执行原范围增量。保留原任务优先级/状态/原已验范围，已在途不重复领；无真实前置不擅自解除。既有工具复用、仅取证/有限候选，真显示待独验、不推产品main。


## 17:50｜外部开发者工作流及实证入口
仅只读复用原pixel/来源取证合同；新未知参数实测无消费，不能仅调用成功即判PASS。 [三位开发者及真WebGL2复跑](../batches/research-20261228-1750-developer-feedback-and-real-consumer.md)。沿17:41六包，原任务状态与优先级保留，不重派、不新增工具或推main。


## 18:10｜所有者定向发布第一人称可玩建造Demo
按[六包具体分工](../batches/helium-first-person-creative-demo-20261228-1810.md)复用原有接口，严格真实消费/8正12反及联合6正8反；原状态、已验范围及认领不变，缺依赖或实际浏览器标WAIT，不重复领，不改main。
D/E/F实际复跑见[独立报告](../batches/helium-def-independent-review-20261228-1810.md)；新回件不等于原任务全过关。


## 18:35｜根与原生Sol首次真实Demo复核
[具体反例和正常浏览器阻塞](../batches/helium-fp-demo-independent-sol-review-20261228-1835.md)。新回件7份145/145通过但整体REVISE，已有真实有限函数/原验收范围及原依赖保持，不将临时诊断冒充正式可玩。按本编号相关缺口最小返工；Astra联合入口在途、不重做同路径，不推main。


## 19:08｜三源：预览反馈、实际声音和真操作
[开发者一手源码及开发日志](../batches/research-20261228-1908-creative-preview-feedback.md)。沿本编号和19:00方案，真实提交、可见预览、动画及声音验证区分；Sol在途不重复，保持原状态/范围，不改main。


## 19:13｜第四版真操作验收和本轮玩家反馈
[反馈候选及下一步](../batches/creative-feedback-1-real-touch-animation-audio-20261228-1913.md)。原有精确有限范围保留；用户要求自由旋转/可浏览的构件类型，现有独立原事务与工具接入，两个增量在途不重领，未完仍WAIT。产品main不动。


## 2026-12-29 11:20｜回执真实消费返工与材料采样实证
[两批真实复验](../batches/helium-material-craft-opening-independent-20261229-1120.md)：凭空10项元数据、假pairings/布尔pixels通过，必须实际采集与真实独立A2。沿原号现有负责范围及依赖，保持旧优先级/状态/认领；无重复领取，不把原型当已接入，不推产品main。

# VW-590｜生成器原生楼层和立面标签的真实来源输出

状态：READY，优先级 P1。可由已获所有者授权的执行者按最新认领/依赖状态领取。

不同于459既有语义选择器、458定位及538图端口提取，本项填补**选择器拒绝的源数据字段**。已交FREEDRAW-1中VW459明确只支持role/material/LOD，floor/facade缺真实权威标签；不要从member.id字符串猜层或立面。参考 #182 [Jesus等2018](https://doi.org/10.1016/j.cag.2018.02.003) 的语义层级选择，借鉴显式真实来源，不引入遗传算法。

工作：跟踪生成器实际楼层循环、真实buildFacade(face,...)调用及构件创建位置，设计生成时赋予语义来源标签的最小独立consumer或默认兼容的候选端口，只给确知的标签；跨层、屋顶、角柱、连续墙/全楼材质明确multi/NOT_APPLICABLE，不能强行分到任一楼层。导出source/generator version、owner/member、role、真实生成标签并与R3实际成员对齐。真实两楼、不同朝向、退台/首层/屋顶，验证从生成过程独立确定的标签，拒跨宿主伪标签、错层、未知id、标签丢失或复制旧记录；原七缓冲、ID和原有生成默认输出不改变。实际原标签没法被合法端口消费时报告WAIT_INPUT，不改生产权威。交付可让现有459使用的字段说明/纯数据或薄适配，不重写选择器。

## 共同交付与边界
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`），若最新主线不同先报告精确关系，不混基线。只做虚构游戏的离线/预览工具和独立候选，不改正式入口、权威引擎、实战、碰撞或真实世界工程；不推产品 main、不建远端分支/PR、不自行派代理。现有真实 API、R3、VW425、原工具优先复用；不写假 loader、假截图或自报通过。现有未完成任务不得重复接单。缺实际文件、合法接口或环境时标 WAIT_INPUT，并交可验证部分。按 [HELIUM-SELF-CHECK.md](../HELIUM-SELF-CHECK.md) 执行真实正例、至少3个独立适用反例、历史失败复跑；交独立纯文本patch、SHA256/bytes、实际输入输出及树、测试命令、限制与回退，所有者手动确认回执。没有真实GPU/UI/实战证据一律未验。

## 2026-12-27 10:24 Dot 独立复验：REVISE
固定 c24d267 实际基线，原件SHA/字节、独立候选tree及单件正反应用均吻合；10组原测试脚本在真实Node24/Three r180全部通过，但独立探针结果如下。依赖ID字符串解析（与合同冲突），实源floor改为另一合法层、face改fake、sourceVersion改fake仍valid。 保留已证核心，针对本反例最小范围返工，以真正独立来源和实际消费复跑，不重开新编号、不以自报通过为验收。 浏览器/GPU/生产入口均WAIT_INPUT，不改main。

## 2026-12-27 10:50 R2独立验收（PARTIAL）
PARTIAL：真实循环直接打标签，387/1081且旧篡改floor/face等通过拒绝；但同seed/lot整体cx+5，真实origin变，旧tags仍验证true；任意tagStatus='FAKE',geomRev=-1也true。仅语义标签可用，不能作为真实帧/几何rev校验；同588 hook冲突，统一版本来源。
九份R2原件和报告10/10字节/SHA、9/9独立基线树及反向应用、原自测9/9（真实Node24/Three r180）；7个不涉及grammar的联合树 c38cec3a791957cc14b0cd4a3072291c58ace912，另加588八件 ea193a5ee2251f43c30411468aed345c936c6a7b；590不能直接共同应用，grammar.mjs:222冲突。保留旧反例真实修复及合法核心，独立定向4 REVISE、5 PARTIAL；GPU/浏览器/生产WAIT。
详见[本批精准返工](../batches/helium-rework-r2-20261227-1050.md)。保留已证部分，不重写、不认定生产通过。

## 2026-12-27 18:21 更新
保持源生成循环明确绑定真实面/tier/floor/bay分组，不能用ID拆字串当权威。既有状态不变。 [三源与真实后立面取证](../batches/research-20261227-1820-rear-facade-role-rules.md)。

## 2026-12-28 01:05 联合封装结案（PARTIAL）
真实 GENERATOR-HEIGHT-TAGS-1 已独立验收，精确正反树、52/52＋原2/2＋城市16/16，实际3seed18项额外反例；[归档与复跑](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/GENERATOR-HEIGHT-TAGS-1)。同进程真实生成记录和高度、标签静态可用；旧工具固定源门禁仍WAIT，不重领已过部分。详 [结案](../batches/generator-height-tags-1-packaging-20261228-0105.md)，main未改。

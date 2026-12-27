# VW-588｜真实城市生成器的自由高度与楼层参数端口

状态：PREP_REVIEWED（北京11:54根独验；限定离线，等待封装）

区别 VW174/175的规则草稿、181的交互会话、460的锚点重排，本项只补**现有真实生成器未消费height/floors的参数入口**。真实grammar.mjs 65–70只读frontageW/lotDepth，180计算groundH+(floors−1)*floorH，225–247重推spec；已交FREEDRAW-1实际仅支持宽/深/finish。全文参考 #181 [Krecklau/Kobbelt 2012](https://doi.org/10.1016/j.cag.2012.03.028)。

工作：现有生成器的独立研究候选提供最小可回退、显式opt-in的规范高度参数端口（如固定整数层数改变层高、或增减整数层并保持其余规则，两者输入不能含糊冲突），默认行为必须逐字节等同现有真实输出。优先可抽出的原规则；不得复制整个生成器、修改当前正式入口或用假mesh缩放。若真实接口只能经过待审批改动，在独立候选中清楚区分必要的最小新增hook与生产接入，不得启用/覆盖主线。用真实两地块不同楼型独立重生成，比对体量/屋面锚点、主顶高度（非女儿墙总包围）、floor数、实际烘焙索引及柱窗一致性；非法NaN/负高/小数层数、越界、固定层数目标冲突拒绝，不换seed或凭自报height通过。依赖随机流稳定性589及实际标签590仅用于扩大后续验收，不阻塞有限参数前置。

## 共同交付与边界
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`），若最新主线不同先报告精确关系，不混基线。只做虚构游戏的离线/预览工具和独立候选，不改正式入口、权威引擎、实战、碰撞或真实世界工程；不推产品 main、不建远端分支/PR、不自行派代理。现有真实 API、R3、VW425、原工具优先复用；不写假 loader、假截图或自报通过。现有未完成任务不得重复接单。缺实际文件、合法接口或环境时标 WAIT_INPUT，并交可验证部分。按 [HELIUM-SELF-CHECK.md](../HELIUM-SELF-CHECK.md) 执行真实正例、至少3个独立适用反例、历史失败复跑；交独立纯文本patch、SHA256/bytes、实际输入输出及树、测试命令、限制与回退，所有者手动确认回执。没有真实GPU/UI/实战证据一律未验。

## 2026-12-27 10:24 Dot 独立复验：REVISE
固定 c24d267 实际基线，原件SHA/字节、独立候选tree及单件正反应用均吻合；10组原测试脚本在真实Node24/Three r180全部通过，但独立探针结果如下。5.045m→8m首层lintel未变，occluders/instances原样；只按ID变换和克隆，未真实生成挂钩，未知参数接受。 保留已证核心，针对本反例最小范围返工，以真正独立来源和实际消费复跑，不重开新编号、不以自报通过为验收。 浏览器/GPU/生产入口均WAIT_INPUT，不改main。

## 2026-12-27 10:50 R2独立验收（REVISE）
REVISE：真实合法groundH=8通过，旧lintel/occluder/instances确已改走生成器；然而新增公开generateBuilding(lot,11,{floors:0,groundH:3,floorH:3,totalH:0})绕过wrapper仍生成78构件且spec.floors=0。统一真实入口验证，禁止原始spec spread；与590第三参数实际冲突，待联合。
九份R2原件和报告10/10字节/SHA、9/9独立基线树及反向应用、原自测9/9（真实Node24/Three r180）；7个不涉及grammar的联合树 c38cec3a791957cc14b0cd4a3072291c58ace912，另加588八件 ea193a5ee2251f43c30411468aed345c936c6a7b；590不能直接共同应用，grammar.mjs:222冲突。保留旧反例真实修复及合法核心，独立定向4 REVISE、5 PARTIAL；GPU/浏览器/生产WAIT。
详见[本批精准返工](../batches/helium-rework-r2-20261227-1050.md)。保留已证部分，不重写、不认定生产通过。


## 2026-12-27 11:54 独立复验
PREP_REVIEWED：raw spec非法调用被拒；真实高度重生成和590同调用387件/387tags/groundH8通过。605尚需联合合同，不宣称已完成。。证据与原件见[14项复验](../batches/profile-opening-rework-20261227-1154.md)。原生GPU/UI/实战 WAIT_INPUT。

## 2026-12-28 01:05 联合封装结案（PARTIAL）
真实 GENERATOR-HEIGHT-TAGS-1 已独立验收，精确正反树、52/52＋原2/2＋城市16/16，实际3seed18项额外反例；[归档与复跑](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/GENERATOR-HEIGHT-TAGS-1)。同进程真实生成记录和高度、标签静态可用；旧工具固定源门禁仍WAIT，不重领已过部分。详 [结案](../batches/generator-height-tags-1-packaging-20261228-0105.md)，main未改。

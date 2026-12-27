# VW-587｜十一批候选的独立消费者交错与冲突复验

状态：WAIT_INPUT，优先级 P0。依赖未解锁，不自动领取。

等待VW586真实联合候选与完整原patch、实际输入交付；不是再合并一次，不由同一提交方自验。仅在输入齐且无在途同范围后领取。参考 #177 Brun/Holmes/Ernst/Notkin 2013 [Early Detection of Collaboration Conflicts and Risks](https://doi.org/10.1109/TSE.2013.28)、#178 Da Silva等2024 [Detecting semantic conflicts with unit tests](https://doi.org/10.1016/j.jss.2024.112070)、#179 NIST [Practical Combinatorial Testing](https://doi.org/10.6028/NIST.SP.800-142)。复用现有425/R3真采集，不再造门禁。

工作：先独立跑原十一候选与联合版的合同，按实际共享宿主/源ID/LOD和材质释放分组。同一真实Three进程按前后不同顺序调用合法模块，分别检查失败后原输出、实际回退、跨宿主隔离和资源所有权；共同不变量baseline/left/right/merged对照，新API不存在原baseline时正常标N/A。参考交接中17行二阶调用开关方案（需按11个模块重算；合法性不足则显式不计）。强调真实调用记录与覆盖，拒空调用、重放复制证据及错帧。针对最小真实失败提取单包组合、给精确可重放反例及责任归属，不写所有模块的新实现、不声称未测生产。若阶段586已真实测试相关合同，复用结果而不是重复跑同一自带单测；独立只做必要反例和验证。

## 共同交付与边界
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`），若最新主线不同先报告精确关系，不混基线。只做虚构游戏的离线/预览工具和独立候选，不改正式入口、权威引擎、实战、碰撞或真实世界工程；不推产品 main、不建远端分支/PR、不自行派代理。现有真实 API、R3、VW425、原工具优先复用；不写假 loader、假截图或自报通过。现有未完成任务不得重复接单。缺实际文件、合法接口或环境时标 WAIT_INPUT，并交可验证部分。按 [HELIUM-SELF-CHECK.md](../HELIUM-SELF-CHECK.md) 执行真实正例、至少3个独立适用反例、历史失败复跑；交独立纯文本patch、SHA256/bytes、实际输入输出及树、测试命令、限制与回退，所有者手动确认回执。没有真实GPU/UI/实战证据一律未验。

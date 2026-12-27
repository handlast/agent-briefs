# VW-601｜编辑手柄和建筑表面竞争时的点选优先级

状态：REVISE，优先级 P2。由所有者手动指派，不能自动领。

#186 Raycaster layers，#187 TransformControls有独立gizmo/拾取部件。实际选择ray遇手柄、装饰线、楼体时按激活模式/有效host与当前rev显式优先，而非改变楼体深度或假命中。真实Three的简单手柄mesh和真实city烘焙同场，比较近远/层过滤、隐藏手柄不消费、同距冲突、取消/重建后旧手柄、重复选中，确保无有效手柄时沿594场景选择；不复制库控制器、不写生产。

## 共同交付
独立基线 `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`，仅虚构游戏的城市预览/editor独立模块，不能改生产入口、权威几何、实战或现实结构/武器，不推main、不建远端分支、不自行派代理。仓内真实Three r180与实际city/app.mjs、render.mjs、bake.mjs/grammar.mjs复用，不新建假框架。缺其他回执不冒用，独立输入优先；可见像素/真实浏览器/GPU没测就WAIT_INPUT。至少真实正例与3独立反例、历史适用失败回归按[自测合同](../HELIUM-SELF-CHECK.md)，交最小独立纯文本patch、精确tree/SHA/字节、实际输入输出、命令、回退与未证边界，所有者人工确认回执。当前新任务不代替旧编号返工。

## 2026-12-27 10:36 独立验收
REVISE：activeHostId='required',expectedRev=5但无mode/host/rev的手柄仍赢点选，返回hostId/rev=null；绑定有效host/rev/mode，回退594统一选择。
2026-12-27 10:36 北京，593–604两批全部收到：12独立patch+2报告，14/14附件字节与SHA一致，12/12单独树/逆向恢复一致，联合树4b1fe89a7d0ca15c45b0176fe98d4abc9d91febd；Node24真实Three r180合并后自带27/27通过，独立反例11 REVISE+1 PARTIAL。全数保留原件，合格核心可复用但不得宣称全工具可用。无真实浏览器/GPU/生产接入；不推产品main。
详见[精准返工批次](../batches/helium-rework-20261227-1036.md)。不另建任务号，不认定原件已可接入。
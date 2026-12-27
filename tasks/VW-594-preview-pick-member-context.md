# VW-594｜真实点选返回当前LOD成员与编辑上下文

状态：REVISE，优先级 P1。已获所有者授权的执行端按无重复认领状态领取。

#186 Raycaster r180；实际city/render.mjs 296–303 pickMember只返回id，过滤当前visible的block/street；bakeSector.memberAt映射当前启用索引。为编辑器提供最小真实选中记录（owner/member/明确场景及几何rev、active tier、真实hit.faceIndex、世界点/法线可用时），而非新眼睛权威或替换108/155。真两楼旋转、macro/detail切换、重建后旧pick、隐藏mesh、错索引/非目标host拒，明确不支持未纳入的实例/叶卡。

## 共同交付
独立基线 `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`，仅虚构游戏的城市预览/editor独立模块，不能改生产入口、权威几何、实战或现实结构/武器，不推main、不建远端分支、不自行派代理。仓内真实Three r180与实际city/app.mjs、render.mjs、bake.mjs/grammar.mjs复用，不新建假框架。缺其他回执不冒用，独立输入优先；可见像素/真实浏览器/GPU没测就WAIT_INPUT。至少真实正例与3独立反例、历史适用失败回归按[自测合同](../HELIUM-SELF-CHECK.md)，交最小独立纯文本patch、精确tree/SHA/字节、实际输入输出、命令、回退与未证边界，所有者人工确认回执。当前新任务不代替旧编号返工。

## 2026-12-27 10:36 独立验收
REVISE：真实Three射线命中box时，错误owner/伪memberAt/非法activeTier/缺geometryRev仍ok=true，返回wrong/fake/bogus；绑实际bake geometry、owner、LOD及版本，拒错host/缺版本，保留真实取点。
2026-12-27 10:36 北京，593–604两批全部收到：12独立patch+2报告，14/14附件字节与SHA一致，12/12单独树/逆向恢复一致，联合树4b1fe89a7d0ca15c45b0176fe98d4abc9d91febd；Node24真实Three r180合并后自带27/27通过，独立反例11 REVISE+1 PARTIAL。全数保留原件，合格核心可复用但不得宣称全工具可用。无真实浏览器/GPU/生产接入；不推产品main。
详见[精准返工批次](../batches/helium-rework-20261227-1036.md)。不另建任务号，不认定原件已可接入。
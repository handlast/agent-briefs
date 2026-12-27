# VW-593｜真实画布坐标与相机射线统一入口

状态：PREP_REVIEWED，优先级 P1。已获所有者授权的执行端按无重复认领状态领取。

#186 Three r180 [Raycaster](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/core/Raycaster.js)，实际city/app.mjs 241–243在dblclick中内联clientX/clientY→NDC，resize和DPR在71/119–135另处理。提取可直接调用的有限画布坐标→NDC→真实camera ray转换供编辑器所有指针操作复用，不引入新渲染器。真实相机、偏移canvas、不同宽高比和DPR情况下同一投影点应命中一致世界点；空rect、NaN、画布外、旧相机aspect/resize版本拒绝或明确无效。与594成员选择及597生命周期分开，不能把数学坐标当像素实测。

## 共同交付
独立基线 `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`，仅虚构游戏的城市预览/editor独立模块，不能改生产入口、权威几何、实战或现实结构/武器，不推main、不建远端分支、不自行派代理。仓内真实Three r180与实际city/app.mjs、render.mjs、bake.mjs/grammar.mjs复用，不新建假框架。缺其他回执不冒用，独立输入优先；可见像素/真实浏览器/GPU没测就WAIT_INPUT。至少真实正例与3独立反例、历史适用失败回归按[自测合同](../HELIUM-SELF-CHECK.md)，交最小独立纯文本patch、精确tree/SHA/字节、实际输入输出、命令、回退与未证边界，所有者人工确认回执。当前新任务不代替旧编号返工。

## 2026-12-27 10:36 独立验收
REVISE：真实相机60°、100×100画布，rect.revision=2、expectedRevision=3且省略viewportRevision时返回ok=true；必须绑定实际rect版本并拒缺失/过期，保留坐标数学。
2026-12-27 10:36 北京，593–604两批全部收到：12独立patch+2报告，14/14附件字节与SHA一致，12/12单独树/逆向恢复一致，联合树4b1fe89a7d0ca15c45b0176fe98d4abc9d91febd；Node24真实Three r180合并后自带27/27通过，独立反例11 REVISE+1 PARTIAL。全数保留原件，合格核心可复用但不得宣称全工具可用。无真实浏览器/GPU/生产接入；不推产品main。
详见[精准返工批次](../batches/helium-rework-20261227-1036.md)。不另建任务号，不认定原件已可接入。
## 2026-12-27 10:58 R2 独立验收
PREP_REVIEWED（有限）：旧缺viewport rev被拒；真实seed11/17同屏ray→实际构件命中正确。仅真实相机/rect/版本由调用端提供的坐标工具，未做真实UI。
593–604 R2独立证据：14/14附件字节/SHA吻合，12/12独立精确树和反向应用，联合tree 41f9f8f9bd407c60f38b3e93b34073283ee3f6e7，Node24真实Three r180联合39/39。根上轮12反例逐项复跑均消除；seed11/17独立真实bake→中心ray→真实构件→事件模型→coalescer最终(228,250)各一次。进一步发现4个具体阻塞：错误mesh/bake、release重入、start重入、视口外框误选。5 PREP_REVIEWED、3 PARTIAL、4 REVISE。不以事件模型冒充真实浏览器或实际几何提交。
[本批验收](../batches/editor-input-r2-20261227-1058.md)。
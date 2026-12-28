# VW-597｜真实拖动指针捕获、取消和唯一提交

状态：PREP_REVIEWED（北京11:54根独验；限定离线，等待封装）

#188 W3C [Pointer Events 3](https://www.w3.org/TR/2026/REC-pointerevents3-20260630/)（2026-06-30）。旧181/561事务逻辑不绑定浏览器事件，本任务仅做实际preview组件中的pointerId捕获/释放生命周期：pointerdown固定来源/版本，move只预览，up最多一次提交，pointercancel/lostpointercapture/Escape/detach取消且不遗留pending。绑定已有commit/cancel入口或真实依赖未到则只交事件组件。真浏览器事件有则复跑；无则清楚区分事件序列模型，异ID、重复up、移出画布、取消后迟到move不能改已提交状态。

## 共同交付
独立基线 `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`，仅虚构游戏的城市预览/editor独立模块，不能改生产入口、权威几何、实战或现实结构/武器，不推main、不建远端分支、不自行派代理。仓内真实Three r180与实际city/app.mjs、render.mjs、bake.mjs/grammar.mjs复用，不新建假框架。缺其他回执不冒用，独立输入优先；可见像素/真实浏览器/GPU没测就WAIT_INPUT。至少真实正例与3独立反例、历史适用失败回归按[自测合同](../HELIUM-SELF-CHECK.md)，交最小独立纯文本patch、精确tree/SHA/字节、实际输入输出、命令、回退与未证边界，所有者人工确认回执。当前新任务不代替旧编号返工。

## 2026-12-27 10:36 独立验收
REVISE：pointerDown(clientX/Y=NaN,rev=1)接受，随后无坐标/无rev的pointerUp提交NaN；拒非法起点/缺固定版本，不得提交，保留生命周期核心。
2026-12-27 10:36 北京，593–604两批全部收到：12独立patch+2报告，14/14附件字节与SHA一致，12/12单独树/逆向恢复一致，联合树4b1fe89a7d0ca15c45b0176fe98d4abc9d91febd；Node24真实Three r180合并后自带27/27通过，独立反例11 REVISE+1 PARTIAL。全数保留原件，合格核心可复用但不得宣称全工具可用。无真实浏览器/GPU/生产接入；不推产品main。
详见[精准返工批次](../batches/helium-rework-20261227-1036.md)。不另建任务号，不认定原件已可接入。
## 2026-12-27 10:58 R2 独立验收
REVISE：旧NaN/缺rev起点及终点已拒；但真实控制回调onRelease重入pointerUp，同一pointerId=1/rev=1得到两次commit，坐标(4,5)/(1,2)，commitCount=2。先终态/捕获状态再调用外部回调，异常/取消复跑。
593–604 R2独立证据：14/14附件字节/SHA吻合，12/12独立精确树和反向应用，联合tree 41f9f8f9bd407c60f38b3e93b34073283ee3f6e7，Node24真实Three r180联合39/39。根上轮12反例逐项复跑均消除；seed11/17独立真实bake→中心ray→真实构件→事件模型→coalescer最终(228,250)各一次。进一步发现4个具体阻塞：错误mesh/bake、release重入、start重入、视口外框误选。5 PREP_REVIEWED、3 PARTIAL、4 REVISE。不以事件模型冒充真实浏览器或实际几何提交。
[本批验收](../batches/editor-input-r2-20261227-1058.md)。

## 2026-12-27 11:54 独立复验
PREP_REVIEWED：onRelease重入pointerUp旧例仅一次提交；真实浏览器顺序仍WAIT。。证据与原件见[14项复验](../batches/profile-opening-rework-20261227-1154.md)。原生GPU/UI/实战 WAIT_INPUT。


## 2026-12-29 06:20｜真实模拟触屏按钮释放命中
[16组真实CDP触点及当前P1精准返工](../batches/research-20261229-0620-creative-touch-release.md)。确认按钮内2px按下、外2px释放（4px位移），两视口四边8/8仍实际建造/音次+1；正常tap和长拖/cancel对照有效。capture的原事件target并非实际释放区域。沿原C/D/G范围补真pointer命中/事务/声动效单次，旧通过范围、认领、优先级不变，不重领。真手机仍WAIT。

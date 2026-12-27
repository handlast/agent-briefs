# VW-599｜高频拖动合并与最终实际输入一致

状态：PREP_REVIEWED（北京11:54根独验；限定离线，等待封装）

#188 Pointer Events3 §10区分coalesced真实样本和predicted预测，现有city app 212已有按dirty的rAF循环。独立最小调度适配保存同一活跃pointer最新有效真实样本、每渲染周期至多一可用预览；up前须处理真实最后坐标，预测绝不作为最终提交。与597生命周期和504后端重算分开。独立100/1000事件有界重放、不同分批同最终输入、取消/迟到/重入/重复时间、空队列反例，真实候选生成成本分列，无实机不能声称FPS。

## 共同交付
独立基线 `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`，仅虚构游戏的城市预览/editor独立模块，不能改生产入口、权威几何、实战或现实结构/武器，不推main、不建远端分支、不自行派代理。仓内真实Three r180与实际city/app.mjs、render.mjs、bake.mjs/grammar.mjs复用，不新建假框架。缺其他回执不冒用，独立输入优先；可见像素/真实浏览器/GPU没测就WAIT_INPUT。至少真实正例与3独立反例、历史适用失败回归按[自测合同](../HELIUM-SELF-CHECK.md)，交最小独立纯文本patch、精确tree/SHA/字节、实际输入输出、命令、回退与未证边界，所有者人工确认回执。当前新任务不代替旧编号返工。

## 2026-12-27 10:36 独立验收
REVISE：onPreview回调内重入commitUp产生两次提交，第二次pointerId=null；提交前原子置终态并防重入，测试取消/异常/重复时间及真实最后坐标。
2026-12-27 10:36 北京，593–604两批全部收到：12独立patch+2报告，14/14附件字节与SHA一致，12/12单独树/逆向恢复一致，联合树4b1fe89a7d0ca15c45b0176fe98d4abc9d91febd；Node24真实Three r180合并后自带27/27通过，独立反例11 REVISE+1 PARTIAL。全数保留原件，合格核心可复用但不得宣称全工具可用。无真实浏览器/GPU/生产接入；不推产品main。
详见[精准返工批次](../batches/helium-rework-20261227-1036.md)。不另建任务号，不认定原件已可接入。
## 2026-12-27 10:58 R2 独立验收
REVISE：旧直接重入commitUp只一次；新onPreview回调内start(同pointer)→push→commit，重置guard后旧外层仍提交，实测两次(7,8)及(1,2)。禁止处理中start/cancel改变活跃事务，或显式队列次级事件；限定同一真实手势唯一提交。
593–604 R2独立证据：14/14附件字节/SHA吻合，12/12独立精确树和反向应用，联合tree 41f9f8f9bd407c60f38b3e93b34073283ee3f6e7，Node24真实Three r180联合39/39。根上轮12反例逐项复跑均消除；seed11/17独立真实bake→中心ray→真实构件→事件模型→coalescer最终(228,250)各一次。进一步发现4个具体阻塞：错误mesh/bake、release重入、start重入、视口外框误选。5 PREP_REVIEWED、3 PARTIAL、4 REVISE。不以事件模型冒充真实浏览器或实际几何提交。
[本批验收](../batches/editor-input-r2-20261227-1058.md)。

## 2026-12-27 11:54 独立复验
PREP_REVIEWED：onPreview重入start/cancel旧例仅一次提交；仅事件事务模型。。证据与原件见[14项复验](../batches/profile-opening-rework-20261227-1154.md)。原生GPU/UI/实战 WAIT_INPUT。

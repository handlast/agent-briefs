# VW-595｜玩家沿构件轴拉伸的真实米制增量

状态：PREP_REVIEWED，优先级 P1。已获所有者授权的执行端按无重复认领状态领取。

#187 Three r180 [TransformControls](https://raw.githubusercontent.com/mrdoob/three.js/r180/examples/jsm/controls/TransformControls.js)。现有181/460/588负责参数/编辑会话，本项只构建屏幕射线→实际构件局部轴上的有符号米制增量，保持初始锚点/单位，不给整个网格scale，不写新生成器。实际两栋不同yaw的宽、深、竖轴，透视相机不同距离，真实相机射线和独立已知位移对照；射线近乎平行、轴为零、相机突然改变、越界/NaN拒绝或冻结；候选合法参数交现有控制器，588未验时高度提交WAIT。

## 共同交付
独立基线 `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`，仅虚构游戏的城市预览/editor独立模块，不能改生产入口、权威几何、实战或现实结构/武器，不推main、不建远端分支、不自行派代理。仓内真实Three r180与实际city/app.mjs、render.mjs、bake.mjs/grammar.mjs复用，不新建假框架。缺其他回执不冒用，独立输入优先；可见像素/真实浏览器/GPU没测就WAIT_INPUT。至少真实正例与3独立反例、历史适用失败回归按[自测合同](../HELIUM-SELF-CHECK.md)，交最小独立纯文本patch、精确tree/SHA/字节、实际输入输出、命令、回退与未证边界，所有者人工确认回执。当前新任务不代替旧编号返工。

## 2026-12-27 10:36 独立验收
REVISE：创建会话cameraSignature='a'后，update不提供签名仍返回0.5m；maxDelta=NaN创建成功。锁定真实相机版本并验证配置，保留米制轴数学和高度WAIT。
2026-12-27 10:36 北京，593–604两批全部收到：12独立patch+2报告，14/14附件字节与SHA一致，12/12单独树/逆向恢复一致，联合树4b1fe89a7d0ca15c45b0176fe98d4abc9d91febd；Node24真实Three r180合并后自带27/27通过，独立反例11 REVISE+1 PARTIAL。全数保留原件，合格核心可复用但不得宣称全工具可用。无真实浏览器/GPU/生产接入；不推产品main。
详见[精准返工批次](../batches/helium-rework-20261227-1036.md)。不另建任务号，不认定原件已可接入。
## 2026-12-27 10:58 R2 独立验收
PREP_REVIEWED（有限）：旧缺cameraSignature及NaN界限均拒，轴米制候选可复用；摄像机签名由真实调用端生成，height提交保持WAIT。
593–604 R2独立证据：14/14附件字节/SHA吻合，12/12独立精确树和反向应用，联合tree 41f9f8f9bd407c60f38b3e93b34073283ee3f6e7，Node24真实Three r180联合39/39。根上轮12反例逐项复跑均消除；seed11/17独立真实bake→中心ray→真实构件→事件模型→coalescer最终(228,250)各一次。进一步发现4个具体阻塞：错误mesh/bake、release重入、start重入、视口外框误选。5 PREP_REVIEWED、3 PARTIAL、4 REVISE。不以事件模型冒充真实浏览器或实际几何提交。
[本批验收](../batches/editor-input-r2-20261227-1058.md)。
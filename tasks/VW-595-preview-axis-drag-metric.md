# VW-595｜玩家沿构件轴拉伸的真实米制增量

状态：READY，优先级 P1。已获所有者授权的执行端按无重复认领状态领取。

#187 Three r180 [TransformControls](https://raw.githubusercontent.com/mrdoob/three.js/r180/examples/jsm/controls/TransformControls.js)。现有181/460/588负责参数/编辑会话，本项只构建屏幕射线→实际构件局部轴上的有符号米制增量，保持初始锚点/单位，不给整个网格scale，不写新生成器。实际两栋不同yaw的宽、深、竖轴，透视相机不同距离，真实相机射线和独立已知位移对照；射线近乎平行、轴为零、相机突然改变、越界/NaN拒绝或冻结；候选合法参数交现有控制器，588未验时高度提交WAIT。

## 共同交付
独立基线 `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`，仅虚构游戏的城市预览/editor独立模块，不能改生产入口、权威几何、实战或现实结构/武器，不推main、不建远端分支、不自行派代理。仓内真实Three r180与实际city/app.mjs、render.mjs、bake.mjs/grammar.mjs复用，不新建假框架。缺其他回执不冒用，独立输入优先；可见像素/真实浏览器/GPU没测就WAIT_INPUT。至少真实正例与3独立反例、历史适用失败回归按[自测合同](../HELIUM-SELF-CHECK.md)，交最小独立纯文本patch、精确tree/SHA/字节、实际输入输出、命令、回退与未证边界，所有者人工确认回执。当前新任务不代替旧编号返工。

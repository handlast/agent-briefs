# VW-597｜真实拖动指针捕获、取消和唯一提交

状态：READY，优先级 P1。已获所有者授权的执行端按无重复认领状态领取。

#188 W3C [Pointer Events 3](https://www.w3.org/TR/2026/REC-pointerevents3-20260630/)（2026-06-30）。旧181/561事务逻辑不绑定浏览器事件，本任务仅做实际preview组件中的pointerId捕获/释放生命周期：pointerdown固定来源/版本，move只预览，up最多一次提交，pointercancel/lostpointercapture/Escape/detach取消且不遗留pending。绑定已有commit/cancel入口或真实依赖未到则只交事件组件。真浏览器事件有则复跑；无则清楚区分事件序列模型，异ID、重复up、移出画布、取消后迟到move不能改已提交状态。

## 共同交付
独立基线 `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`，仅虚构游戏的城市预览/editor独立模块，不能改生产入口、权威几何、实战或现实结构/武器，不推main、不建远端分支、不自行派代理。仓内真实Three r180与实际city/app.mjs、render.mjs、bake.mjs/grammar.mjs复用，不新建假框架。缺其他回执不冒用，独立输入优先；可见像素/真实浏览器/GPU没测就WAIT_INPUT。至少真实正例与3独立反例、历史适用失败回归按[自测合同](../HELIUM-SELF-CHECK.md)，交最小独立纯文本patch、精确tree/SHA/字节、实际输入输出、命令、回退与未证边界，所有者人工确认回执。当前新任务不代替旧编号返工。

# VW-605｜真实高度与生成时语义标签端口联合

状态：WAIT_INPUT，优先级 P0。依赖未到，不自动领取。

588与590 R2均独立改grammar.mjs第三参数，单项树各自通过，但588先应用时590在222行冲突。等待两项可用修订原件，统一可选参数对象：合法高度输入和只读标签回调互不覆盖；默认调用七缓冲、ID、实例及种子不变。不重写生成器或随机流。真实seed11/17同楼，分别无参数/仅高度/仅标签/两者联合；拒非法高度、未知选项、过期来源，回退完全相同。此任务只做两原号合接，不重复其各自返工。

## 参考来源
#189 W3C [SCXML 1.0](https://www.w3.org/TR/2015/REC-scxml-20150901/)，2015-09-01，完整处理一次外部事件再处理后续事件；不引入状态机库。#190 Paul C. Bryan/Mark Nottingham (eds.), [RFC 6902 JSON Patch](https://www.rfc-editor.org/rfc/rfc6902), 2013-04；test前提、不成功的整个操作组不能被当成功；本项目本地原子性自行实现，不照搬HTTP协议。#191 Three.js r180 [WebGLGeometries.js](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/renderers/webgl/WebGLGeometries.js) 8–45/49–57，实际geometry dispose回调移除attributes和binding state且移除监听；CPU事件并非原生显存，不以重复事件直接声称双重GL删除。

## 共同交付与约束
固定产品main `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`，仅虚构游戏的静态城市/建造显示工具；可逆独立候选，不改生产入口、权威实战、真实工程/武器，不推main、不建远端分支、不自行派代理或外联。优先真实仓内Three r180、city/app.mjs、render.mjs、grammar.mjs、bake.mjs；既有真实API与原号优先。至少真实正例与3独立适用反例及历史反例，按[自测合同](../HELIUM-SELF-CHECK.md)；精确纯文本patch、基线/候选tree、SHA256/字节、复跑命令、实际来源和结果、回退；无真实依赖或浏览器/GPU/像素标WAIT_INPUT，不伪造。所有者确认回执。

## 2026-12-28 01:05 联合封装结案（PARTIAL）
真实 GENERATOR-HEIGHT-TAGS-1 已独立验收，精确正反树、52/52＋原2/2＋城市16/16，实际3seed18项额外反例；[归档与复跑](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/GENERATOR-HEIGHT-TAGS-1)。同进程真实生成记录和高度、标签静态可用；旧工具固定源门禁仍WAIT，不重领已过部分。详 [结案](../batches/generator-height-tags-1-packaging-20261228-0105.md)，main未改。

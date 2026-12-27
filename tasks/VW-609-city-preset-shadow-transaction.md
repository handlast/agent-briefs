# VW-609｜昼夜预设与新阴影纹理原子切换

状态：READY，优先级 P1。已获所有者授权的执行端按无重复认领状态领取。

city/render.mjs 212–253先写S.preset及统一光照uniform，再rebakeShadow；如果后段失败可能出现新预设颜色+旧阴影。仅做现有preset切换的实际有效显示资源协调，失败保留原均匀值、原纹理及状态，成功新旧只交接一次；不改美术参数或重做阴影。真实day/dusk/night A/B/A（按仓实际preset键），独立注入阴影构建失败并核真实uniform/texture引用与dispose；CPU和像素分列。

## 参考来源
#189 W3C [SCXML 1.0](https://www.w3.org/TR/2015/REC-scxml-20150901/)，2015-09-01，完整处理一次外部事件再处理后续事件；不引入状态机库。#190 Paul C. Bryan/Mark Nottingham (eds.), [RFC 6902 JSON Patch](https://www.rfc-editor.org/rfc/rfc6902), 2013-04；test前提、不成功的整个操作组不能被当成功；本项目本地原子性自行实现，不照搬HTTP协议。#191 Three.js r180 [WebGLGeometries.js](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/renderers/webgl/WebGLGeometries.js) 8–45/49–57，实际geometry dispose回调移除attributes和binding state且移除监听；CPU事件并非原生显存，不以重复事件直接声称双重GL删除。

## 共同交付与约束
固定产品main `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`，仅虚构游戏的静态城市/建造显示工具；可逆独立候选，不改生产入口、权威实战、真实工程/武器，不推main、不建远端分支、不自行派代理或外联。优先真实仓内Three r180、city/app.mjs、render.mjs、grammar.mjs、bake.mjs；既有真实API与原号优先。至少真实正例与3独立适用反例及历史反例，按[自测合同](../HELIUM-SELF-CHECK.md)；精确纯文本patch、基线/候选tree、SHA256/字节、复跑命令、实际来源和结果、回退；无真实依赖或浏览器/GPU/像素标WAIT_INPUT，不伪造。所有者确认回执。

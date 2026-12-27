# 2026-12-27 10:50｜真实编辑状态与资源生命周期、参数保存

#189 W3C [SCXML 1.0](https://www.w3.org/TR/2015/REC-scxml-20150901/)，2015-09-01，完整处理一次外部事件再处理后续事件；不引入状态机库。#190 Paul C. Bryan/Mark Nottingham (eds.), [RFC 6902 JSON Patch](https://www.rfc-editor.org/rfc/rfc6902), 2013-04；test前提、不成功的整个操作组不能被当成功；本项目本地原子性自行实现，不照搬HTTP协议。#191 Three.js r180 [WebGLGeometries.js](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/renderers/webgl/WebGLGeometries.js) 8–45/49–57，实际geometry dispose回调移除attributes和binding state且移除监听；CPU事件并非原生显存，不以重复事件直接声称双重GL删除。

本轮独立实证：真实city/render.mjs createCity(seed11,count1,shadowSize64,lightFieldSize16)，setFlags({geo:true}) 前uFa=(1,1,1,1) 后全非有限；同一block geometry两次dispose触发2事件，释放后setFlags仍成功。实际app.mjs 151–160/233–236、257–345有状态与创建/异步恢复顺序缺口；其余需实际复现，不把静态风险当实测。588/590同一grammar第三参数直接冲突。原工具需最小修复，非普遍优化。九份R2原件和报告10/10字节/SHA、9/9独立基线树及反向应用、原自测9/9（真实Node24/Three r180）；7个不涉及grammar的联合树 c38cec3a791957cc14b0cd4a3072291c58ace912，另加588八件 ea193a5ee2251f43c30411468aed345c936c6a7b；590不能直接共同应用，grammar.mjs:222冲突。保留旧反例真实修复及合法核心，独立定向4 REVISE、5 PARTIAL；GPU/浏览器/生产WAIT。

|编号|等级|状态|任务|
|---|---|---|---|
|VW-605|P0|WAIT_INPUT|[真实高度与生成时语义标签端口联合](../tasks/VW-605-joint-generator-height-tag-options.md)|
|VW-606|P1|READY|[街区切换时界面配置与实际场景一致](../tasks/VW-606-city-preview-config-publication.md)|
|VW-607|P1|READY|[城市预览构建中途失败的资源收尾](../tasks/VW-607-city-preview-construction-unwind.md)|
|VW-608|P1|READY|[真实城市对象释放后的终态保护](../tasks/VW-608-city-preview-instance-terminal-state.md)|
|VW-609|P1|READY|[昼夜预设与新阴影纹理原子切换](../tasks/VW-609-city-preset-shadow-transaction.md)|
|VW-610|P1|READY|[玩家预览显示开关的完整合法状态](../tasks/VW-610-city-feature-option-validation.md)|
|VW-611|P1|READY|[基准或场景循环失败后恢复玩家状态](../tasks/VW-611-city-preview-benchmark-cancel-recovery.md)|
|VW-612|P1|READY|[虚构建筑宽深参数配方保存与重开](../tasks/VW-612-editable-building-recipe-source-roundtrip.md)|
|VW-613|P1|WAIT_INPUT|[屏幕拖动到一次真实建造提交的联合消费](../tasks/VW-613-joint-editor-gesture-command-consumer.md)|
|VW-614|P2|READY|[预览WebGL资源计数按实际上下文隔离](../tasks/VW-614-preview-webgl-resource-context-boundary.md)|

605与613真正依赖未到，不自动启动；606–612七个READY由所有者已经授权的执行者按无重复认领；614仅所有者手动指派。旧号缺陷见[精准返工](helium-rework-r2-20261227-1050.md)。保留原补丁，不重复造工具、不制作建筑样板、不改产品main。
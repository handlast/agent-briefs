# 19:50 三来源、真实静态输入及建造模式边界（2026-12-27）

产品基线 c24d267347167d932f0bc8b84139ff7ddfd53852 / 031f1e56c44b5c59385326641c1f3e8a7841e388。以下只为虚构游戏的几何、编辑和数据契约。

## 研究 #243–245（新三源）
- #243 buildingSMART IFC 4.3.2.0（工作草案）：[层组定位](https://standards.buildingsmart.org/IFC/DEV/IFC4_3/HTML/lexical/IfcMaterialLayerSetUsage.html)、[独立层](https://standards.buildingsmart.org/IFC/DEV/IFC4_3/HTML/lexical/IfcMaterialLayer.html)、[开口关系](https://standards.buildingsmart.org/IFC/DEV/IFC4_3/HTML/lexical/IfcRelVoidsElement.html)。同一数据模型计一来源。借鉴逻辑宿主、开口关系及独立厚度字段，仅数据语义，不采用现实建筑规范。
- #244 Jiří Kripac (1997), A mechanism for persistently naming topological entities in history-based parametric solid models. [出版社摘要](https://www.sciencedirect.com/science/article/abs/pii/S0010448596000401)，DOI 10.1016/S0010-4485(96)00040-1。借鉴重新求值时避免把数组序号当持续身份。
- #245 Capoyleas, Chen, Hoffmann (1996), Generic naming in generative, constraint-based design. [作者机构](https://www.cs.purdue.edu/cgvlab/www/publications/capoyleas1996generic/)，DOI 10.1016/0010-4485(95)00014-3。逻辑命名与派生几何命名分离，不能将论文当作现有系统已经实现。

## 实测与既有编号
617R2 的6×3游戏墙片，窗口 u3.5–4.5/v1–2；添加触边门形 u0.5–1.5/v0–2.2。A4片实面积17，B6片14.8。旧p0–p3序号被不同矩形复用，原p2相同矩形现在p3；开口顺序反转和独立A2确定。当前WALL-OPENING-1进行时已收到此实际反例，不能用序号作稳定身份；跨版本拆并关系依旧待未来输入，复用657/658，不建一套新验证平台。

MANUAL-PART-1私有静态候选实测三个独立矩形：demo/f0 wood 厚0.02、宽3、层基准0；demo/f1 concrete 厚0.6、宽2.4、层基准3；demo/f2 glass 厚0.04、宽3.2、层基准6；各12三角，合计36，全部真实memberAt归属正确。未做样板、真实屏幕或用户UI。扩展原636/659，不重造集合/编辑器。静态CITY_ROLE_SEM实际28键不等于全部权威材质注册。

## 明确的两种模式
- 自动种子生成：按建筑/街区风格、节奏、开间、明度、层级和角色语法生成，控制美术一致性；允许不同种子和风格。不硬编码建筑样板。
- 玩家自由搭建：可以任选合法材质、厚度、位置、宽高及不规则组合。审美规则和自动吸附仅给建议，明确启用才执行，绝不静默改动玩家输入；结构表达、有限值、预算、数据身份为硬约束。用上述三件真实几何作为正例参考，严禁把家居风格限制当成非法输入。
- 所有材质预留统一的虚构游戏状态接口（材质ID、构件ID、修订、状态能力）；注册表覆盖审计只查接口/身份/未知状态的显式处理，不写真实材料强度、伤害算法、武器、实战或物理破坏。未接入后续游戏内状态变更处诚实标 WAIT_INPUT。复用已有125/452相关数据契约，不另造破坏系统。
- 现有任务优先级保持不变；除任务已经主人指派且依赖真实可用外不擅自开工。未发布私有候选不伪造。产品main不动。

## Talos Engine 0.9 调研旁支
仅候选显示/编辑工具，非迁移批准。[Web导出](https://docs.talosengine.ai/0.9/guides/export)要求WebGPU、软件Chromium验证，真实GPU/Firefox/Safari未测；[WASM插件](https://docs.talosengine.ai/0.9/guides/plugins)存在网格创建/释放、材质和绘制，但官方明确渲染不改变模拟；网页端插件支持尚待验证。[联机](https://docs.talosengine.ai/0.9/guides/netcode)回滚模式与现有服务端权威不同，浏览器接口缺口；[FAQ](https://talosengine.ai/faq/)源码非公开、仅企业授权。未来若评估，使用公开的现有静态同源几何、对比真实显示/运行时编辑/ID及浏览器能力；不安装、不登记、不转移项目或发布代码。现有工具继续封装。

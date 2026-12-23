# VW-061｜参数化楼梯：真实形态与通行约束（资料、夹具）

**Helium / READY / P0。只做事前资料和独立几何夹具，不修改生产、不自行派代理、不 push。** 代码参考基线 `63747cda0f61cc52294bf1a43628106663b9da0d`；之后默认假光变化与本任务无关。

现有室内楼梯宽度、进深和步高被同一个 0.4m 立方格绑死；例如 QFRONT 游戏设计室内步高 0.4m、踏面 0.8m、9 步到 3.6m。这是当前游戏参数，不是实测建筑尺寸。调查如何用可独立设置的长宽高、局部方向及少量凸多面体表达楼梯，而非为了每个样式加特判或把全城格子缩小。

- 参考 [buildingSMART IfcStairFlight](https://standards.buildingsmart.org/IFC/RELEASE/IFC4/ADD1/HTML/schema/ifcsharedbldgelements/lexical/ifcstairflight.htm) 与 [Pset_StairFlightCommon](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/Pset_StairFlightCommon.htm)。找权威几何或计算机图形学方法，列原文链接、可复用的数学/参数、适用条件，明确尺寸只是游戏设计取值；不要声称符合各地建筑规范。
- 将直跑、L 形、U 形带平台、转角踏步/螺旋楼梯归一为楼层连接起终点 + 路径 + 净宽 + 均匀步高 + 踏面长度 + 平台/楼板开口 + 扶手/支撑角色。比较通用路径采样、分段梯段及扫掠方案。
- 给 3 个不同层高和方向、至少 4 类梯形的可复现参数 JSON 与期望台阶包围范围、平台高度、头部净空、地板开孔、连通关系；包含不能容纳楼梯的反例（明确拒绝，不把踏面压扁或穿楼板）。示例独立数学夹具不等于真实渲染通过。
- 明确绘制几何与碰撞/support 必须共享同一形状事实，楼梯每个踏步/平台可破坏时，后续需要稳定构件 ID、局部几何、质量/支撑及回访契约。上楼、下楼、转角、跳下、完好边墙及断裂后不得凭假坡面穿模。

交付：资料清单、统一参数 schema 草案、JSON 夹具及纯几何验算脚本、后续 Astra 的验收清单。当前生产路径只读，保留旧入口；不做生产实现，不将建筑资料或别人的模型直接复制进引擎。邮件 [VW-061]，附补丁或文本资料、准确基线、来源与 PASS/FAIL/UNTESTED。
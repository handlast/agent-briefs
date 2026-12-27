# 20:20 三份官方技术资料与真实厚度锚定联合消费
2026-12-27，北京时间。仅虚构游戏建造/显示工具，非真实建筑工程、物理或武器。

## 新来源 #246–248
- #246 Blender Foundation, Blender 5.0 Manual, Solidify Modifier，[官方](https://docs.blender.org/manual/en/5.0/modeling/modifiers/generate/solidify.html)。官方检索正文（直接打开失败，未宣称全文）：厚度与材质索引、局部坐标和偏移是不同参数；不均匀缩放可使实际厚度变化，其普通算法也不保证所有拓扑精确厚度。用作分离几何参数和表面角色的接口参照，不复制算法、模型或参数默认。
- #247 Godot Engine 4.5, Transform3D，[官方](https://docs.godotengine.org/en/4.5/classes/class_transform3d.html)。文档实读 scaled / scaled_local 与 translated / translated_local：分别从全局与局部坐标组合矩阵，结果不同。参考调用方明确编辑坐标域，不采用其引擎。
- #248 McNeel, RhinoCommon Transform.ChangeBasis，[官方](https://developer.rhino3d.com/api/rhinocommon/rhino.geometry.transform/changebasis)。官方实读：坐标表示的转换与移动/旋转真实对象不同，两个坐标基准表达同一个点。消除同一个墙片在两个工具之间的基准偏移。以上为官方技术文档，不是同行评议论文；此前三源 #243–245 不重复。

## 根实际工具联合试验
用私有已验 MANUAL-PART-1（tree ed96c4384e08ee049f480ff61d5dd29c7892e837）及 WALL-OPENING-1（tree 24667f1fb40b00c39b8a4f07d1c7302dca90c225），无需重写任何内核。Node24、仓内 Three r180，游戏矩形件宽4高3、基高2、世界origin [7,4]、yaw 0/.37/π/2/π/3π/2，厚度 .02/.4/.6。层角色 wood/concrete/glass 一起消费，洞 u1.5–2.5/v1–2，实际剩余面积11。
- 手动件真实深度范围从 part.z[0] 到 part.z[1]，墙洞工具以深度0起算。由现有 bake.mjs 的坐标映射可知：给墙洞接口的局部中心面原点取手动 origin + part.z[0]×[sin(yaw), cos(yaw)]，厚度取两端差；不是简单拷贝相同origin。只适用于当前未tilt的矩形件，不能外推非矩形。
- 15组实际烘焙世界位置反投影到同一局部框架，直接拷贝origin最大偏差0.30000019m；转换后最大 4.5094302e-7m。另30组通过实际 ManualParts.resize z +.2，min锚保留旧低面、center锚低面移动−.1；再次用真实分层开洞几何核对范围，30/30撤销原始手动数据精确恢复。此为本次实际 Float32 坐标边界对照，非正式共同事务入口、实际画面或所有洞口的完整验收。
- 用户选择不同层材料不应决定几何厚度，自动美术约束和玩家硬编辑规则分开。此验证只说明两包可以薄适配；真实拿到两份有权私有输入后，继续原 VW-657（统一宿主/局部锚点）、VW-659（同ID换材与厚度独立消费）与636的事务，而不是重新实现几何。仍 WAIT_INPUT，不直接派发缺私有原件权限的执行端。VW-658 静态联合已封，不重复。实际 UI、GPU、真实屏幕、任意曲面 WAIT。
- 根运行命令基于实际两候选，用各自现有模块及仓内 loader。测试输入为临时静态夹具。未移动产品main；不把结果当新的公共生产接口。

## 任务组织
原657保留 P1 WAIT_INPUT，追加实际选中源、低侧/中心锚定和两套局部坐标转换的测试要求；659同样保留，明确编辑后厚度参数来自 part.z 真实端点，不从材质推断。没有新编号：已有任务完全覆盖本次缺口。EYE-SOURCE-2 独立回件已到，另行复验；不把本次研究当其验收。

# GABLE-BUILD｜山墙与屋面独立材料、原生构件装配（1月1日22:20）
**已获批准派工，待真实回件与独验。2 P0 / 2 P1。** 规划假设上一轮树影、屋顶与材质方案达到目标；实际树影回件仍未接入。复用 VW-473/474/477–480、H12/VW-431/434/671 与 HOUSE-C1/C3/MAT-D1。禁止重复领全局编号、另开远端分支或改产品 main。

## 当前真实基线与诊断
`handlast/vector-world/main` commit `69bb2f3858416fada9c1abd674eff562de99257c` / tree `400067c09bc63720cd6ec0f1e33e95f6bfcc738f`。实际菜单 `/playtest` → `/previews/creative/`。真实 `tools/creative_corner/roof_generator.mjs` 的 `buildSingleWingPrisms` 为两个 gable 三角棱柱默认继承 roof parent.role/color；即使注释为墙匹配，实际两面是 tile/14442561，木墙13797961。现有 validateRoofConfig 只允许 gableInfill 布尔；现有 bakeCreativeParts(parts) 已拥有真实墙体记录、屋顶 wallIds、派生后统一烘焙路径。

隔离实际软件 Chromium WebGL2，同 seed11/晴日/相机/五源件。A原版→B两山墙独立继承真实相邻墙→A图像精确回退；另C在真实三角轮廓内裁32片竖板+2背衬，18mm板层替换原160mm棱柱的最外层，不扩展原山墙外包络，不改变原木墙及瓦面。A/B 237285渲染三角/5268房屋阴影三角，C 237653/5636（+368）；五源记录、相机、整体山墙局部轮廓外包络一致，0 GL/页面错误。相对于 A，B全屋/近景 2135/42352 像素 RGB 任通道差>5，C 2151/42512。仅真实画面诊断，未完成实际玩家编辑、撤销、保存、多户型、复杂宿主/真机验收。不要把最近中心的诊断启发式视为通用绑定；原木墙允许横圆木延续，不强迫玩家改竖板。

## 四项原号可执行任务
| 切片 / 关联 / 优先级 | 真实落地和最低验收 |
|---|---|
| GABLE-BUILD 1 / C、VW-473/474、HOUSE-C3 / **P0** | 从真实闭环 roof.wallIds，按局部投影、朝向和实际接触区间绑定每个端墙；显式唯一宿主或可见 WAIT，不允许最近中心猜测覆盖意图。**12正20反**：旋转、两端不同材质、L翼、重合/空隙、删除/过期宿主、移动/换材；独立屋顶保持原兼容默认。 |
| GABLE-BUILD 2 / H12、VW-431/434/671、MAT-D1 / **P0** | 山墙与瓦面独立材质、实际结构和可编辑源；继承实际墙或显式覆盖；复用既有木/砖/石家族及真实轮廓裁切。**12正20反**：瓦面不随山墙变材；实际砖/木构形不同；圆木延续/竖板/木框可选，不把原木强制加工成板；开口、坡度、尺度、极短碎片、预算、真局部米UV/端纹/seed；不许穿出斜边。 |
| GABLE-BUILD 3 / H1/H3、VW-477–480 / **P1** | 檐口、山墙装配：可选原木梁/封檐木/脊瓦，真实局部定位与上下左右接触。仅复用已支持的真实凸几何；任意斜向三维布尔仍标WAIT。**10正14反**：真实瓦、檐口连续、受控缝、斜坡、尺度旋转、屋顶转角、非法交叠明确拒绝；禁止假描边与固定样板特例。 |
| GABLE-BUILD 4 / HOUSE-C1/C3、VW-187/393/430 / **P1** | 同一共享账本，真实 UI 独立选山墙/屋面，父屋顶唯一真实源；随墙局部同步、搬移/复制、保存、撤销/重做原子一次提交。**10正14反**：失效宿主、旧存档缺字段、反序、回退、复制重映射、超过256子/1024总预算时真实回退不吞源。 |

**联合6正8反**；至少两种真实木屋/砖屋，当前真实菜单入口、适用旧回归、正逆再正树精确还原、同机位近远/昼暮图、实际移动/保存/撤销。源与材质必须真正被 renderer 和账本消费；不接受新增 helper 且实际图 0变化作为通过。真实硬件 GPU、手机与真人感受未验则标 WAIT_INPUT。返件分小包：每件可独立复现 forward/reverse、精确 BASE/TREE/SHA256、实测报告与原图，建议单封邮件1–2补丁附校验。
## 一手参考
- [PNNL gable end walls](https://basc.pnnl.gov/resource-guides/lateral-bracing-gable-end-walls)：山墙属于三角端墙，借真实结构语义而非现实结构工程认证。
- [Blender material assignment](https://docs.blender.org/manual/en/4.0/render/materials/assignment.html)：不同形体部分有独立材质身份；仅借原则。
- [CGAL polygon intersection](https://doc.cgal.org/latest/Boolean_set_operations_2/group__boolean__intersection.html)：真实多边形轮廓裁切；复用简单凸形裁切，不引入重引擎。

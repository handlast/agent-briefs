# 08:20 三源：真实三维接缝与局部修改边界
#312 David Eberly, Robust Computation of Distance Between Line Segments (2018，修订2023-09-21)，https://www.geometrictools.com/Documentation/DistanceLine3Line3.pdf#page=1 。在两个有限参数区间上求点间距，平行/近似平行与退化须分别处理。近距不是等边或同一语义边界；应区分端点对应、整段覆盖以及坐标变换。

#313 CGAL 5.5.3 Polygon Mesh Processing, Combinatorial Repairing, stitch_borders 官方固定版本文档 https://doc.cgal.org/5.5.3/Polygon_mesh_processing/group__PMP__repairing__grp.html 。自动寻找的合法相缝需三维端点反向对应；输出涉及拓扑合并。只借鉴匹配证据，不实际将独立构件、合法材质分层、窗洞或边界焊接。

#314 Marco Attene (2010), A lightweight approach to repairing digitized polygon meshes, The Visual Computer, DOI 10.1007/s00371-010-0416-3, https://iris.cnr.it/handle/20.500.14243/438275 机构摘要，原全文本轮不可读；作者实现说明 https://github.com/MarcoAttene/MeshFix-V2.1/blob/master/README.txt 明确单闭合扫描物体假设、多构件输入局限及授权条件。只取局部修改与不可收敛/不适用明确报告的思想；不得移植其代码、吞掉合法独立构件或声称任何全局修复。

## 真实根探针（本轮已实际运行）
E原件 SHA256 1fdaffeb514bd7ef19d820771ca4b8698cc49d3a3d4d3805dec225df29752e0e，旧 E 树 a52c3dfa1a7163814270286746a5d35be5eabc16。Node24 原580 8正12反通过；有限±1e308输入导致inf结果却ok；方形锁0、3后移1至0，返回两个重合竖边（零面积）却ok；固定目标微移1e-10时固定点未动但其他点被移动。未运行新候选，不把原自测当完整通过。
真实 planDistrict(seed,1)→generateBuilding(lot,seed)，读取front同局部origin/yaw及poly两端、z[1]，实际三seed如下（数值场景单位）：
|seed|lintel前缘|f1/spB前缘|同深f1/spT/f2/spB|
|---|---:|---:|---:|
|11|8.1212986409|8.1012986409|8.1012986409|
|17|8.1927814008|8.1727814008|8.1727814008|
|23|8.2740779568|8.2540779568|8.2540779568|
前两对象nw_01/gf/front/lintel、nw_01/main/f1/front/spB，轮廓投影二维边端点相同、三维前缘差0.02，不可直接匹配。第三组nw_01/main/f1/front/spT与nw_01/main/f2/front/spB，当前相同局部平面反向端点几何对应；仅3D几何边候选，不等于权威连接或真实渲染。所有对象使用真实生成器，不手工伪造楼；无修改生产或权威几何。
- [VW-580](../tasks/VW-580-shape-projection-locked-detail-alignment.md)：根复跑580原8正12反通过，旧NaN校验已修。新真实反例：有限±1e308位移溢出inf仍ok；方形锁0、3，把1移到0，两个点对塌缩仍ok；锁target索引0微移1e-10虽0保持，别的点被非法移动。必须明确精确锁/容许误差且全输出有限、闭合正面积、拓扑不塌缩；真正接缝需要当前两件真实边及端点对应。三seed真实front平面投影边完全吻合但lintel/spB前缘深度差0.02，不能宣称三维接缝。相对的spT/spB同深反向对应才可作几何边候选，而非权威连接。现有ORNAMENT-PLAN-1在途，580下一片待实际接口验收，不重复派。
- [VW-537](../tasks/VW-537-paper-example-graph-grammar-actual-example-graph.md)：AABB或2D投影相同均不是实际邻接。三seed真实源front lintel/上层spB投影边相同但前缘深度差0.02，正例为f1/spT与f2/spB在同局部框架下三维端点反向对应。以真实源两端坐标、world/lot/owner/member/LOD/current代、共享长度和语义区别候选/实证，不混淆同几何接触和权威拓扑；不存在/重复/层厚差不伪造图边。
- [VW-541](../tasks/VW-541-paper-example-graph-grammar-angle-graph-coordinate-fit.md)：真实布局/接缝拟合须同时检查正面积、非退化、闭合、真实边端点三维对应，而非用大容差压掉方向或残差。580的锁后移动导致四点塌缩到两点是跨工具反例；纵深0.02的投影重合不是真实几何闭合或同一条边。记录位移与两端残差/尺度；保留原轮廓、明确未解或拒绝，不通过全局合并/修复制造成功。

本轮3个既有号加强，652唯一任务、314来源、24套归档；无新返件，21页扫描无新增，cursor不变。08:17唯一ORNAMENT-PLAN-1（578/579/581）仍在途，580未领；等待真实独验后再决定，不起第二高模。不改产品main c24d267。
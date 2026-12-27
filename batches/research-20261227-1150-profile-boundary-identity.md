# 北京11:50 研究｜真实几何联合边界
三个一手技术文档（非三篇同行评议论文）；去重后为#195–197，选择继续修现有六编号，而非新造工具。
- #195 Martin Davis, JTS 1.20 PolygonTriangulator (2024 API): https://locationtech.github.io/jts/javadoc/org/locationtech/jts/triangulate/polygon/PolygonTriangulator.html 。三角形需覆盖原多边形，内部不相交；连接孔形成接触轮廓是实现细节，不能把不合法轮廓直接送stock fan。对615/616增加退化扇形、洞类型、面积与有限变换验证；不引入JTS依赖。
- #196 OpenUSD Sdf : Scene Description Foundations, release API: https://openusd.org/release/api/sdf_page_front.html 。层内路径与组合后stage的对象身份区别，完整对象只能从最终组合求值。借鉴给619/620：lot/member同一当前生成版本，拒ne_01冒认nw_01；588变高后不能重新从原seed推导旧spec。无需引入USD。
- #197 CGAL 6.2.1 Polygon Mesh Repair: https://doc.cgal.org/latest/PMP_Mesh_repair/ 。重复几何/拓扑与实际共面、自交需分别验证，尤其注意共享接口。给617/621增加有限三维输入、层内外共享面范围及实际bake缓冲检查；不自动合并角色或更改原材质。
实际本轮独验: [14项复验](profile-opening-rework-20261227-1154.md)，旧8项正反例复测通过，六新P1暴露上述可复现失效。继续现有615/616/617/619/620/621，不添加编号，不重派合格工具；618/622/623仍WAIT_INPUT。197个来源，616个唯一任务。候选387=66 PREP/234 PARTIAL/87 REVISE，含待封装及待返工，并非387个可立即用工具。保留既有任务处理队列。
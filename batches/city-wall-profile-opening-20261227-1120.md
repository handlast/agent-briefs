# 2026-12-27 11:20｜真实轮廓、可调门窗与墙体材料工具

#192 Susan Hert，[CGAL 6.2.1 2D Polygon Partitioning](https://doc.cgal.org/latest/Partition_2/index.html)，简单CCW多边形的内部不交、并集等于原域，凸分片；有洞须另外处理，非新依赖。#193 Three r180 [ShapeUtils.js](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/extras/ShapeUtils.js)，实际Earcut索引与孔序列、闭环去重复点会原地修改输入；只在真实仓库已有接口限定使用，三角化不自动保证源/合法性。#194 Angus Johnson [Clipper2 2.0.0 Overview](https://angusj.com/clipper2/Docs/Overview.htm)，2025-12-17，真实集合并/差、孔和外轮廓方向、整数范围与接触边界歧义，区别#153偏移文档；Vatti 1992 DOI10.1145/129902.129906为作者所引，原论文出版页未取得全文，不视为第4个研究。

实际产品main c24d267347167d932f0bc8b84139ff7ddfd53852 / tree031f1e56c44b5c59385326641c1f3e8a7841e388。根真实Node24/Three r180运行当前bakeSector（bake.mjs:face内从首顶点扇形）：人工受控U形poly面积10，stock单盖三角面积19，穿空处射线2命中；仓内ShapeUtils同控制面积10、6三角。该U是控制夹具，不伪称城市现有实际凹形。真实seed11/17 nw_01部门楼387/578构件，core/main局部宽13.8296/14.4392m、深15.2888/15.2366m、顶标高20.3817/29.1434m，门框/横档及plinth/lintel是独立真实几何且位置不同。现存core故意填满室内，单独删除玻璃/修改框不等于真实开口。

EDIT-INPUT-1已交有限宽深消费：候选tree 400ad98081aafa410427925793c37716356cdade；四私有文件字节SHA经根实物一致，根完整干净C24d267应用及逆向恢复、实际Node24/Three r180 30/30，真实seed11 nw_01宽16.125m与seed17 ne_01深14.5m屏幕/数字结果分别393/923构件、4716/11076三角一致。提交方另测无头Chromium真实canvas程序投影坐标，不等于原生鼠标、触屏或GPU。用户已知；原件私有保存，非main。613仍WAIT。

|编号|等级|状态|任务|
|---|---|---|---|
|VW-615|P1|READY|[真实城市烘焙器的轮廓适用域](../tasks/VW-615-city-bake-profile-convexity-gate.md)|
|VW-616|P1|READY|[凹形轮廓转换为现有凸棱柱接口](../tasks/VW-616-city-concave-profile-prism-consumer.md)|
|VW-617|P1|READY|[玩家任意尺寸矩形窗门的可调用墙面分区](../tasks/VW-617-city-wall-rect-opening-partition.md)|
|VW-618|P1|WAIT_INPUT|[门窗洞边的可编辑窗台/侧壁/上沿映射](../tasks/VW-618-city-opening-reveal-component-adapter.md)|
|VW-619|P1|READY|[实际门窗宿主与墙面局部坐标提取](../tasks/VW-619-city-aperture-real-host-local-frame.md)|
|VW-620|P1|READY|[都市实心core与显示用空心楼层壳体的转换接口](../tasks/VW-620-city-core-shell-preview-adapter.md)|
|VW-621|P1|READY|[墙体内外不同材质的实际显示分层](../tasks/VW-621-city-wall-inner-outer-finish-layers.md)|
|VW-622|P2|WAIT_INPUT|[凹形分片后原表面身份与跨片纹理复用](../tasks/VW-622-city-convex-pieces-surface-identity.md)|
|VW-623|P2|WAIT_INPUT|[实际墙面分区的几何资源成本对照](../tasks/VW-623-city-opening-partition-cost-baseline.md)|

仅针对虚构游戏离线静态建筑部件与显示，可逆通用工具；先做可复用部件而非单栋样板。6个独立P1就绪，618/622/623待输入，不重复已有177/183/313/149/537/538/FACADE-OPENINGS，不改真实游戏权威或生产main。已有编号和已回件不另派。
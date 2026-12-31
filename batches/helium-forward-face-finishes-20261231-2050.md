# FACEFINISH-01–08｜同一构件内外面独立饰面（前瞻，非已实现）

目标：一面木墙外侧保持原木、内侧刷暖白，柜台顶面清漆、侧面保留自然木；不叠假板、不拆同一个结构身份。现有 PAINT 是一刷多个整件、SWATCH 是手绘贴图资源、STYLE 是整个构件外观取样；本批仅解决同一实体的面级颜色/饰面，三者共用入口。暂限同一承重角色内的合法 finish/color；不把表面变成结构玻璃、假石材或跨角色透明层，不改碰撞/实体厚度，不开新分支、不动 main。规划假设上述前置已完成；实作按实际公开重建第14步 `ee9bf7321eac1730f894f1dbf511ef675c70a6ff（见 [REBUILD_PLAYER.md](../REBUILD_PLAYER.md)）` 和实际消费者接口，若后续 SHAPE/SWATCH 未到则只做实际矩形实体，不伪造非矩形支持。

实际创作候选源：`bakeSector` 以整 part.role/color 和 surfaceMode 生成 aCol/aSem，面函数区分 cap/horiz/vert 但 cap 前后共用标签；`buildManualPartFromSpec` 和 `previewCreativeMaterialChange` 不接受面饰面字段。真实 Board→bake 三个 yaw 0/.43/π/2 各24点12三角，整件改色全部24点变化，其余5缓冲精确，撤销6缓冲精确；面字段 create/edit 均3/3拒绝，原材质20/20。是缺能力，不是旧行为错误。真用户/GPU未验。

一手参考（借鉴原则、不引入外部代码/资产）：
- [Blender material assignment](https://docs.blender.org/manual/en/4.0/render/materials/assignment.html)：同对象多个面可分配独立材质槽。
- [Three BufferGeometry](https://threejs.org/docs/pages/BufferGeometry.html)：分组每组额外 draw call；优先复用真实 aCol/aSem 面级属性，不建立每面材质对象。
- [Esri CityEngine comp](https://doc.arcgis.com/en/cityengine/2026.0/cga/cga-comp.htm)：局部坐标内按前后/上下真实拓扑选面。

原号复用 VW431/434/659/671、187/393/430、635/636、569/612、PAINT/SWATCH（不重复实现），下列仅切片名：

|切片|优先|真实目标与验收|最低正/反|
|---|---|---|---|
|FACEFINISH-01|P0|单一权威源声明可选 faceOverrides，限本 role 的 color/finish；六面局部语义 ID 不用 faceIndex、世界朝向、渲染顺序；不填字段旧六缓冲逐字节保留；拒非法/重复/失效 ID、透明角色跨界、非有限、旧版本冲突。|12/20|
|FACEFINISH-02|P0|真实 bakeSector 通过面级 aCol、合法 aSem.w finish 位保留 seed/room/endgrain/子件位、局部米制 UV；只正面两三角4顶点变化，其他面和坐标/索引/法线/UV严格一致；不加 per-face material/draw call；玻璃按现有独立共享透排序，不当不透明结构。|12/20|
|FACEFINISH-03|P1|真实 Raycaster 路径选中可见前/后/上/下/边；使用 source+localFaceKey 映射两三角为同面，并保底最近遮挡；0/.43/π/2 yaw 与 tilt、俯视/第一人称切换一致，越界/过期、透过不透明面或假空角拒绝。|10/14|
|FACEFINISH-04|P1|接现有 PAINT 一个事务整笔刷同源不同面，跨整件/面选择清楚，预览零写、松手一次 commit、撤销完全部位颜色、对无关物不误删；中途版本变更或第二面非法整批拒绝。复用 PAINT 原子入口不重复开发。|12/18|
|FACEFINISH-05|P1|复制、移动、旋转、尺寸调整、倒角及存档恢复保面身份；先方板，分割/曲面/新开洞时用真实源映射，无法匹配则不继承并明确提示；不拿生成三角下标作为长期 ID，不将新裸切口错误刷上旧外墙颜色。真 SHAPE 宿主不满足为 WAIT。|12/20|
|FACEFINISH-06|P1|真实木墙的内外双色、清漆柜台顶面、同一砖墙内侧低对比哑色和外侧自然陶色（只合法 finish；不重标材质）；实际 default cel、SWATCH 有真实回件时才消费，近/中/远、晴日/暖暮同机位；不能靠整屋 LUT 或灯光充数。|10/14|
|FACEFINISH-07|P1|L02 实体倒角与真实派生砖/木条时确定边饰面继承规则（原局部 face ID + 相邻面混合有明确限制）；未能稳定映射就保旧面/WAIT；无假缝、材质颜色不渗到独立子件，禁重复 overlay/z-fighting。|12/18|
|FACEFINISH-08|P2|联测唯一玩家入口、同一 Board 及旧保存兼容、线条 UI 面/整件二态只用现有材质工具；明确三场景完成任务、A1/B/A2 图及真实预算(绘制数/材质数/顶点和实际渲染时间)；真实硬件/真人单列 WAIT。|12/18|

实际接入顺序 01→02→03/05/06（独立）→04、07→08，app/renderer 唯一负责人避免冲突；每切片独立正逆补丁、精确 BASE/TREE/SHA，真实依赖/消融，保持全部适用旧回归；联合至少12正18反且普通撤销一次、真实离线浏览器实际操作及同机位 A/B/A。旧材质20/20、整个累计回归613项不得退化。只有可见结果且真实入口验过才标完成；证据不足不合装。

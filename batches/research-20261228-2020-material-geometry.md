# 2026-12-28 20:20 | 系统学习 / 材质决定构件（研究 #390–392）

## 本批结论
不是模仿一个固定砖墙模型，而是把材质/构造规则、构件尺寸与源身份分离：同一真实构件按配方生成木杆、错缝砖、预制板、金属框与独立玻璃片。自由搭建仍允许玩家改变长宽厚与组合；规则仅提供推荐，不替玩家改造。统一输入、实际绘制与选中归属；碰撞/其他生产模块另验。

- #390 官方开发者 Tomasz Stachowiak，GPC 2024《Rendering Tiny Glades with Entirely Too Much Ray Marching》：[会议](https://graphicsprogrammingconference.com/archive/2024/)、[视频](https://www.youtube.com/watch?v=jusWW2pPnA0&t=295s)、[官方技术页](https://pouncelight.games/tiny-glade/info/)。公开演讲约 5:04–8:14 描述真实大量砖、板、瓦等，同材质显存图集/子范围，GPU 筛选、排序、LOD 与间接绘制；远处使用少三角的解析倒角盒。自动转录仅作辅助，不等同源码。官方[更新日志](https://steamcommunity.com/app/2198150/allnews)木材开发记录亦说明独立木板、开洞与屋顶裁切。我们 WebGL2 不直接冒称 Vulkan 实现；先证实实际几何和批量资源，再研究近远 LOD。
- #391 [Tiny Docs 社区文档](https://hbeau.github.io/tiny-docs/)与[网格知识](https://hbeau.github.io/tiny-docs/game-knowledge/meshes/)，由[官方模组说明](https://pouncelight.games/tiny-glade/info/modding/)链接。社区记录网格子集、位置/法线/颜色/UV及预制道具流程，不证明内部程序化建筑完整算法。[独立开发者比较](https://github.com/timoangerer/building-generator/blob/main/docs/townscaper-vs-tiny-glade.md)提出连续关系编辑，而非严格网格；仅属推断。
- #392 实际 AI 开发者 [improved-fortnight](https://github.com/padmashri23/improved-fortnight) 使用 Codex plugin 与 Three.js 的建筑模型；精确源码 d4bbfadf0d48db8d5b4bcf0e557b18f2bad04158 中 src/modernHouseModel.js 1–105 行：稳定 componentID/role，wood/concrete/stucco 使用不同噪声图，实际 roughness/metalness，独立 MeshPhysicalMaterial 玻璃。Math.random 未稳定种子化，实际浏览器运行未独验；只借原理，不复制许可证未核代码。补充官方 [InstancedMesh](https://threejs.org/docs/pages/InstancedMesh.html)、[BatchedMesh](https://threejs.org/docs/pages/BatchedMesh)、[WebGL2 instancing](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawElementsInstanced)。
 
## 已有实证与接续
- CREATIVE-PREVIEW-SIZE-TILT-1 tree 9fff17eee346d4f671d82edab9cf3527b3d6677b，归档 9f9400de7665f04ab6b0244e479e4de5a849681e（7/7）；用户实测已放置顶棚旋转与重叠问题，已独立修订，候选 tree 38c4db0e3d8158c7706306d7910c01a974d0bc2f、32/32 桌面模拟触屏。原生 Android 待体验，第三轴待真实合同。
- CREATIVE-MATERIAL-FAMILY-1 tree f6a50e4c91b6f959eb414496e367111cb13fc8f6，归档 ca26eaddd899cbd6a24ac546951d04d7e94b2561（10/10），6/6 几何真源测试和真实软件 WebGL2 对照：同外形木杆15/180三角、错缝砖80/960三角，源构件到子构件映射；实际用户确认方向改善。不是可玩入口已消费，三类其余材质正在补证。
- 复用既有 VW-431/434/671/640/659 与 563/565/582，不重复派相同编号。下一步以同外形五家族的真实几何与可见玻璃分层证明为门槛，再接同一编辑入口；只在有可见收益时批量/LOD 优化。保留父源及稳定子 ID、开口、编辑前后局部重算，防止伪纹理代替实构造。主线仍 c24d267，不合入。累计392源、674唯一任务（本批研究复用编号）。

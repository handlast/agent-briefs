# Tiny Glade 系统学习路线｜向量世界（2026-12-28 20:13）
用户明确要求系统学习、材质决定构件。目标是以真实向量原语做普通虚构建造游戏（不做其他玩法），不是复制具体美术资产或闭源算法。现有材料着色、关系规则、尺寸与倾斜等候选独立且可回退。
 
## 一、证据分级与参考材料
| 类别 | 来源 | 学什么／限制 |
|---|---|---|
| 官方基础与可扩展接口 | [Pounce Light 技术页](https://pouncelight.games/tiny-glade/info/)；[官方Mod文档](https://pouncelight.games/tiny-glade/info/modding/) | 自研Rust/Bevy ECS、材质/网格属性与资源格式、模块复用。不是完整生成算法源码；只研究公开信息，不取用原游戏资产。 |
| 官方材料构造 | [2026-07-11 木墙开发日志与2026-09-23更新](https://steamcommunity.com/app/2198150/allnews) | 木板不再只用贴图，而是各自排列，适配开口/屋顶；矩形/圆形可横竖板，自由曲墙纵向；木栏逐件排列。远景砖LOD改SDF。 |
| 原开发者图形技术讲座 | [GPC 2024 原视频](https://www.youtube.com/watch?v=jusWW2pPnA0)，[官方会议档案](https://graphicsprogrammingconference.com/archive/2024/)，[讲者自发PPT链接](https://1drv.ms/p/s!AqBt0HDa3ufriLseDF_reXAi3ck_7A) | 5:00–10:15逐件实例、同材质缓冲、遮挡剔除、LOD及间接绘制；11:29起阳光阴影；后续GI、水、景深。原视频来源和公开字幕索引已核，PPT未独立下载；不说看完了未看的段落。不直接迁移Vulkan实现到WebGL2。 |
| 作者早期程序化艺术 | [2017 Opara 规则叠加讲座](https://www.sidefx.com/learn/talks/believability-in-procedural-modelling/)、[2016湖畔小屋课程公开简介](https://www.sidefx.com/tutorials/procedural-lake-houses-volume-3/) | 局部关系、原型和细部、裁切；付费正文未读。 |
| 社区技术资料 | [官方Mod文档指向的 Tiny Docs](https://hbeau.github.io/tiny-docs/)、[Mesh Rendering](https://hbeau.github.io/tiny-docs/game-knowledge/meshes/) | 内置JSON顶点/法线/颜色/UV、按属性分组、旧资产与GLB资源工作流。社区观察而非生成源码，部分属性含义未知。 |
| 社区推测与实际复现 | [技术比较](https://github.com/timoangerer/building-generator/blob/main/docs/townscaper-vs-tiny-glade.md)、[Gavin真实拱墙复现](https://www.patreon.com/GavinDotJS/posts/blog-37-building-130831132)、[OrlaBlocks AI开发者日志](https://www.orla.games/en/posts/orlablocks-fast-level-design-with-ai-agents-support/) | 连续局部模型/几何关系、多阶段用例。WFC只是推测；OrlaBlocks为AGPL，学设计而不是复制代码。 |
| WebGL2可实施桥接 | [Three InstancedMesh](https://threejs.org/docs/pages/InstancedMesh.html)、[BatchedMesh](https://threejs.org/docs/pages/BatchedMesh)、[WebGL2实例绘制](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawElementsInstanced) | 小量/重复件优先现有bake和实例共享，再以真机数据决定批次/LOD。浏览器支持不等于Vulkan GPU-driven间接命令全支持。 |
 
## 二、六个连续工程章节
1. **统一源和基本手感（正在进行）**：真实part/尺寸/厚度/角度；虚影、确认、取消、一次undo。用户实际20:12反馈薄顶棚按钮重叠和已放件旋转不畅，独立原生修复。先通过真手机反馈，第三旋转轴源合同未表达先WAIT。
2. **材料驱动构件族（当前首要）**：`MaterialProfile+FormRecipe+HostDomain → PieceManifest`。一份木质原型可支持竖杆/横板；砖质的错缝相位与纵横尺寸、金属板件均复用排列、间隙、错缝、切边、共享边框原语。输入玩家自由尺寸/厚度、局部轴、合法间距，输出真实可烘染的子片ID、来源与本地坐标。**不以木等于护栏，不以任何材料强行限制尺寸或形态。** 当前原生独立准备同一矩形域木栅栏实际透空与砖墙真实错缝，UI无改；19:37原671/640/659/431-434继续。第一轮只真实有限矩形，非完整洞口/曲面、物理等。
3. **构件关系/建筑反应**：已有真实语义、局部边角建议；20:00已发6包18编号，墙续接/接头与可调屋顶优先，路径→开口、显式持久关系、仅局部重算。每个反应先返回可选、可撤销命令，不偷偷移动玩家构件。材料方案只改变衍生子片映射，不创建第二事实源。
4. **渲染效率**：真实子件源/ID与显示衍生分离，统一原型与实例矩阵，按材质/原型合并绘制；从现有bakeSector与真实Three属性出发测100/1000/10000件，不针对自研引擎承诺百万实例。记录确定性、冷/热CPU、上传字节、draw count、三角数、内存；软件与硬件GPU证据分列；若普通帧预算不足才选更低开销实例/裁剪。
5. **视觉身份与LOD**：近处可看见砖/杆体真实几何、缝隙与阴影；中远处可合并批次、简化几何或等效距离场表达。远处不得填满近处的透空宿主、不得改变源件选择/历史，近远A/B/A及真实同机位观察必须可复跑。先同反照率比较木、砖、水泥、金属真实材质层；材料粗糙度/纹理/几何分别测试，不能只换颜色宣称修复。
6. **可玩场景闭环**：用户以五类工具+材料构件族、自由尺度、一栋或一小街为目标；任何新增规则先能实际操作，不再大量发不可联合的草稿。由Helium完成可独立测试的原语与组合候选，Dot独立真实验收，Astra只在额度允许且前置就绪时做通用封装；Opus极有限，仅在真实工具成熟后做艺术层建议。 
## 三、第一阶段最小验收（材料原语）
- 相同3m长/不同高宽厚、同反照率：砖每行错相位、半砖截尾有真实子件；木栏透空射线命中/空白明确；调整宽度/间隔后实际数量变化且仍贴合边界；旋转时材料图案不漂移。
- 同一host的材料/装配族切换必须保留玩家明确尺寸与来源，不盲目增加孩子的历史记录；生成显示子件可重建/撤销，缺真实选择/关系/物理状态一律不冒充。
- 同机位等光照截图与CPU耗时、draw calls、上传记录；拒非法范围、重复ID、巨大/无穷值/超预算、空候选。漏三角/错LOD/覆盖/缝隙假证不得通过。
- 真实手机第一次可选可调可取消，确认结果与虚影六缓冲/实际生成子件一致；用户反馈为准。
 
## 四、执行顺序
目前两原生：Sol修20:12用户手机手柄/已放旋转，另一原生做材料原语独立真实实验。先不让Helium重复其UI/原语；现有材料17、关系18编号仍在途，674ID总量不变。完成实际实验后，把不合格具体反例送现有任务，合格才封装；原生GPU真实手机测不通过不能默默标绿。资料库后续按此顺序深挖，每半小时3源优先该系统路线。

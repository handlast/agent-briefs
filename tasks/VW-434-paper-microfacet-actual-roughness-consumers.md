# VW-434｜微表面材质反射：都市及实战粗糙度与高光真实调用链

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Eric Heitz (2014), *Understanding the Masking-Shadowing Function in Microfacet-Based BRDFs*, JCGT 3(2):48–107，[出版原文](https://jcgt.org/published/0003/02/03/)。借鉴微表面可见面积约束与Smith遮蔽的推导，区别几何真实支撑、场景光照/阴影和上一批表面梯度凹凸法线合成。只做独立原创研究，不复用原文、原图、示例代码或外部素材。当前已有 rough/spec/metal 与经验幂函数高光/环境反射，Neon负责独立都市美术、AGY独立主攻工具链；本批不抢它们的生产实现。固定当前main与[研发索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)，实际 city/finish shaders 与 tw_live_material_bridge；单一事实源、真实成员身份、全局LOD范围及全部属性，不以显示衍生法线反写几何或眼睛。

## 独立工作
只读核对 city/finish shaders.mjs 与 tw_live_material_bridge.js 的 rough/spec/metal 参数、角度指数高光、Fresnel近似及环境反射。现有 city localLights 与 direct/environment 三条路径有不同指数和系数；bridge 还叠加 baseLit。记录真实调用角色、位置、单位、色彩空间及夜景灯源，明确现有贴图/假光而非完整BRDF。

## 验收与反例
在真实Three bake 中选混凝土、木/漆、金属、玻璃、湿路等实际可找到角色，记录原 aSem、aCol、aUv、Ng、源哈希/成员与全局LOD范围；测试 role 不存在、重复身份、光源零强度、视线入背面、同名不同seed不混同；正式实战入口不可运行时标 WAIT_INPUT。

## 交付
- 只新增独立必要文件 `tools/vw_microfacet_434/`、`tests/test_vw_microfacet_434.*`、`docs/research/VW-434-MICROFACET.md`，不改原工具或生产、不推产品、不自行派代理，不依赖未回候选。
- 精确基线与候选tree、实际源路径/身份/输入输出SHA及字节、独立正反例、适用域与失败回退、CPU测量；原生GPU/实际像素与实战均按独立真实证据，否则WAIT_INPUT，不用合成性能冒充。
- 独立纯文本 `VW-434.patch` 附SHA256、字节及报告，4–10项合并一次所有者人工确认回执，不打ZIP，不合并、不交私人日志和配置。


## 2026-12-25 17:11 独立复验：REVISE
固定10a9fb36，原1/1与精确SHA/bytes/tree匹配。原1/1；实际3目标0正则命中、空目录仍ok/OFFLINE_PREP，漏city/finish shaders与vector_renderer真实消费者。真实三栋1802件21624面，aSem/role匹配，finish两栋及live64槽有55映射9旁路。需确实核对生产rough/spec/metal着色实际源码与调用/真实数据，源hash、无文件或假注释必须拒。 仅按该编号补实证、不改生产或推送，真实GPU与实战WAIT_INPUT，交原始独立文本patch。


## 2026-12-25 17:31 最新返工独立复核：REVISE
原固定基线10a9fb36；候选原件、字节、SHA与tree匹配。5/5。真实源码4套幂函数与bake读取改善，但请求5栋只烘首栋387件8sem代表，7/8具体role被semantic冒充，regex串函数把concrete/cladding metal0读.62、其他多材质读.35；伪source/ID/role/sem/tier/NaN UV/空aCol/缺aSem过。须按真实函数边界、所有被请求楼体与实际属性role/id/LOD绑定，源hash独立验，缺字段拒。 仅按上述具体失败条件继续返工，不重写已验证核心，不新增生产实现；GPU/实战WAIT_INPUT。提交独立纯文本patch与真实复现报告。


## 17:20｜三源与真实材质坐标反例补证
真实城市woodAccent固定rough/spec，cladding/tile/stone共享rough/spec；统一材质响应按实际面读取，仍只读查证和真实消费者合同，非新BRDF平台。 [三源及真实取数](../batches/research-20261228-1720-material-coordinate-and-wood-response.md)。原任务号/优先级/已验范围保留，已有在途不重复、无屏幕证据仍WAIT，不改main。


## 17:27｜实际增量补证
实测材质近远和光照，不以纯报告/作者自报性能代替我们实际输出；不同材质共用参数而非角色常量。 [外部案例](../batches/ai-game-developer-workflows-20261228-1727.md)。 原优先级、旧通过范围与既有在途保持，不重复认领，不改main。


## 17:41｜所有者定向发Helium真实开发者解析
按[六包任务清单](../batches/helium-external-ai-game-developer-decomposition-20261228-1741.md)工作包 C 执行原范围增量。保留原任务优先级/状态/原已验范围，已在途不重复领；无真实前置不擅自解除。既有工具复用、仅取证/有限候选，真显示待独验、不推产品main。


## 18:04｜A/B/C三包四件真实独验
shader真可见但方向sheen仍是UV标量近似，半物理光照不声称完整各向异性；底层sem与albedo必须按来源验证。 [89/89与真实隔离出图](../batches/helium-abc-material-real-consumer-independent-review-20261228-1804.md)。原范围与优先级保留，新增REVISE不冒充生产接入，不重复新增工具。


## 18:20｜三源与可玩Demo真实入口补证
[源码/真实输入与验收](../batches/research-20261228-1820-first-person-creative-feedback.md)，沿18:10原工作包，只增可区分的实际消费验收，不重领或重写原工具；原状态、依赖、优先级不变。缺实际浏览器时WAIT，Dot补测，不推产品main。


## 19:00｜用户试玩实际反馈任务
[Helium 无网格与真实材质七包](../batches/helium-gridless-and-material-quality-20261228-1900.md)。按本编号对应原范围，真实消费者、8正12反/联合6正8反；原优先级、已验范围、依赖保留，重复已领跳过。Sol当前虚影/无网格与另一显示绑定在途，不写现有品级app，不推main。


## 19:04｜虚影与真实渲染消费，继续玩家反馈
[精确联合与反例](../batches/creative-ghost-material-1-actual-review-20261228-1904.md)，限定真实材质/虚影试跑范围；用户需要更醒目、触屏、放置反馈。原已过范围及WAIT保留，Sol UI在途不重复，按19:00自身原号独立修质感，不推main。


## 2026-12-28 19:37｜新回执独验及精准调度
**最新增量 PARTIAL_VISUAL / 434原REVISE**：独立实际软件Chromium WebGL2同机位A/B/A，8程序、18 draw、37476城市三角均相同，GL 0，无网络/页面错误，A1/A2像素完全一致，B变化限街景顶部区域。场景旧手建仍平涂，未有四材料同反照率的实际消费者像素证据；新增反序smoothstep(.05,.018,...)在GLSL中边界顺序不合法，需改定义明确形式和真实近远比较。不能宣称改善效果或真GPU。 [验收记录](../batches/helium-gridless-material-independent-review-20261228-1937.md)。 [19:37 定向工作包](../batches/helium-player-building-priority-20261228-1937.md)。不改变旧有限验收范围和产品main，不修改现有UI，与Sol地板修复不重复。

## 2026-12-28 20:35｜Sol 独验返修调度
**最新增量 LIMITED_PREP**：A：此次反序smoothstep修复在软件WebGL2同机位A/B/A像素相同，GL0，有限正确性通过；不证明视觉优化，另一个反序line149留独立欠账。 [复验与返工合同](../batches/helium-material-gridless-rev3-real-consumer-20261228-2035.md)。原有限可用范围保留，不推main；未真消费的范围仍WAIT。


## 2026-12-29 10:00｜所有者指定材质主线优先
[实际材质专项12条验收与分工](../batches/helium-material-first-20261229-1000.md)。沿本编号尚未解决的真实范围，保留已证原件、旧反例、已领取与WAIT；Helium仅做前置定向返修/证据，Neon联合消费范围已给用户提示词，待真实启动确认，避免重复整合。无新VW号，不改产品main。

## 2026-12-29 10:20｜真实同色材质光照和独立饰面
[三源、六件真实软件WebGL2测量与接口反例](../batches/research-20261229-1020-creative-finish-response.md)。沿本号当前边界追加真实材质差异及饰面/基材/构法分离验收，旧范围和反例保持，未支持仍WAIT；Helium仅独立准备，Neon联合范围保留。无新VW号、无重复认领或状态升级，不改产品main。


## 2026-12-29 11:03｜Neon 材质联合独验精准返修
[独立实证及前置分工](../batches/creative-material-realism-1-independent-20261229-1103.md)：35真实合法组合通过保留；独立漆面恢复raw仍覆盖基色，保住单一真实基材源和可选饰层、真实工艺光感及层分离。保留旧有限通过、状态/优先级/认领；按本号对应边界，缺依赖WAIT，不重复启动整个Neon联合包，产品main不动。


## 2026-12-29 11:07｜玩家反馈必须过关
[两项真实复现和优先工作包](../batches/creative-player-feedback-20261229-1107-grain-and-draw.md)。现真实0.28×2.4m木柱横纹与金属过密条纹，明确加工轴、真实材理防周期及采样防闪。沿本号边界补正反例，原认领/状态保留，不新造工具、不推main。


## 2026-12-29 11:20｜回执真实消费返工与材料采样实证
[两批真实复验](../batches/helium-material-craft-opening-independent-20261229-1120.md)：5种真实自定义原色关饰层被重写；金属实际3组像素尺度诊断，未缩放的噪声采样需要真坐标滤波、保留低频纹理。沿原号现有负责范围及依赖，保持旧优先级/状态/认领；无重复领取，不把原型当已接入，不推产品main。

## 2026-12-29 11:50｜真实木柱端面仍错误
[真实三面WebGL2与一手木料研究](../batches/research-20261229-1150-wood-volume-faces.md)：显式y修复纵面方向，但顶面仍用规则条纹、solidPattern全部6面为true。依本号原范围完成M包同源材理、独立工艺与真实端面验收；原优先级/状态/认领保留，不另起工具或重复领，不推产品main。


## 2026-12-29 15:55｜构件联动与天然材质专项
按[用户方向、12项切片及真实补丁筛选](../batches/helium-contextual-composition-natural-material-20261229-1555.md)在本原号对应范围推进；[长期待办](../TODO.md)持续追踪。既有M/G/ABC/F负责人继续，不重复领取；已有有限验收保留、失败精准返工、优先级不变。不改产品main。


## 2026-12-29 16:00｜美术目标改为三渲二
[六项原号增量/真实验收](../batches/creative-cel-shading-direction-20261229-1600.md)；原M/F/美术负责人继续，本号范围按新手绘动画风格约束，不再把照片级光泽/密集微观纹理当默认目标。真实几何、材质身份、旧有限成果保留，G不依赖新视觉预设，不开新号或改main。


## 2026-12-29 16:03｜三渲二原号细切片
[六组20项具体任务与验收](../batches/helium-cel-shading-granular-20261229-1603.md)；按本编号对应的任务切片、真实依赖和原认领推进。20项是工作切片，不新编号/工具；不重复领初版、不改产品main。


## 2026-12-30 22:04 附：Tiny Glade 公开开发参考
[原作者参考文档包](../references/tiny-glade-developer-reference-pack-20261230.md)，本任务查阅：TG-02 / TG-06 / TG-07，独立光泽与实际光阶。仅参考公开证据与原创工程路线，沿本任务真实入口、原状态/领取及验收继续；不新增工具、分支或重复任务。


### 23:39｜用户同图对比：材质仍明显落后（原I06/I07、A2/A3/A4/A7/A8、H1–H8；P0视觉验收）
主人从实际截图判断材质仍有差距。结合此前参考中木板/瓦片的层次、自然边缘、体积和柔和接缝，以及现有截图中偏平整的木构件、规律纹理、色块和硬边：这是观察到的视觉差异，并非对参考游戏内部实现的断言。**不再以增加材质数量、色值或随机噪点当美术进展。** Sol当前只做线条UI，原Helium A美术owner独立先做有辨识度的真实材料/光影候选，保原领取及当前第13步精确重建源 b80d57a7c1c5455fb2b68a9362f6bf1199918f97，不抢共享玩家入口或另造渲染引擎，不复制参照图案、资产或色板。
- 木料优先：真实条/板/柱的长轴与端面分别正确、木节/纤维/刀痕少量自然变化，独立稳定ID、方向和低对比手绘笔触；可见微倒角/真实厚边、受控不同板端/缝隙暗部。拒重复横条、塑料感、贴图式假缝与每帧随机。不能因视觉小瑕疵改变真实接头尺寸、碰撞和门窗开口。
- 砖/瓦与水泥：真实错缝单元和瓦片重叠/轮廓，温和个体变色、微缺损、真实接缝投影；灰浆与水泥/漆面有粗糙度差异，边缘不过度洁净；已有薄边和真实开口不被填实。玻璃与金属保持独立光泽、清晰度和材料识别，未支持的实体形状标WAIT而非贴图冒充。
- 体积比纹理重要：同一真实几何分别旧光/新光、旧材/新材、已验证真实边缘/旧边缘做独立消融；太阳移动，暖顶斜光、冷侧阴、接触阴影与真实投影可辨，不能用恒定填色或全屏滤镜假装真实光。近景看木板/砖缝/厚度，远景不闪、不花；真实稳定来源及几何缓冲不反写。
- 最终用**同一现有场景与同机位**放一段木栏、一面砖墙、一块水泥、金属框/玻璃，旧版A和新候选B实拍对照、关闭新项生成独立A2，晴日/暖暮与第一人称近景/普通街景各验。再提供一个原木小结构的真实整体截图供用户判断，而不是只交材质格或报告。用户一眼看得出手绘体积、细节和材质差异才是验收结果；整体美术仍WAIT，至少8正12代表反例、联合6/8及真正源与适用回归，真实软件与硬件分开，无新VW号或产品main变更。

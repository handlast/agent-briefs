> **1月2日19:54｜[圆尖顶实际塑形与瓦片稳定 A05–07 原号返修（3项）](batches/helium-dome-real-stable-edit-r-20270102-1954.md)。** 所有者明确要求立即挂前置。真实2mm高度调整235→184瓦且182同名瓦移动>5cm；1P0/2P1，真实轮廓和稳定瓦生成、独立双柄，木瓦真实几何，A08联验后消费。B177/178未实际接入，新任务只收真正消费者。当前main fd90d0c不动；不重复其它12组或WL。

> **1月2日19:00｜[石板、原木与木板房手作材质实际接入（15组/切片）](batches/helium-material-handcraft-real-20270102-1900.md)。** 所有者明确要求提前派工。6P0/7P1/2P2，SS-R1/R4石材范围（B176实际接线与错层手作）、RAWLOG-C1–5（整根原木错位与共享宽门）、A01–08（密封木板墙、可塑圆尖顶、真实木瓦及正常联验）。保已认可石材视觉、真实旧洞口/碰撞/存档；未交付或合入，不重复WL原号。当前产品main fd90d0c，原任务优先级和历史状态不变。

> **1月2日17:05｜[SS/WL 174–175原号实际接入返修（4组）](batches/helium-stone-windowlight-real-r-20270102-1700.md)。** B174/175前置已回件；3P0/1P1，按原号要求真实石墙稳定分件与手作、天光正确失效、着色器和门口时间过渡、真实小屋联合。前置测试通过不等同实际游戏接入，待新回件，主线 fd90d0c 不动；不重复SS01/02/05和WL04原有功能。

> **1月2日16:34｜[天然石材与室内天光 SS01–06 / WL01–06（12项）](batches/helium-stone-windowlight-20270102-1634.md)。** 当前正式产品基线 fd90d0c；已有石材与直接屋影先消费/独验不重做，增量优先石墙局部稳定、真实室内天光及缓存/画风。4P0/6P1/2P2，逐项正反例、真实入口、可逆回退；已公开技术任务说明，待实际领取和回件。不改变原任务状态或产品main。

> **1月2日08:56｜正式产品main当前实际接入基线为 [fd90d0c](https://github.com/handlast/vector-world/commit/fd90d0cad2b02c062507a43cc810b0cbaaf0fa38)，tree `f3fb788e8c5f3eb63ee060a9bbd5cf15c8d3a6ac`。** 在08:40发布的b4570cf/38b7上新增可选天然木质填缝与真实贴合细缝；1312 Node、57 Python，12个增量文件远端回读全部一致。真实四墙北墙填料首击占比18.52%→5.54%，同墙交叠90→0，剩余44对跨墙交叠；旧默认灰缝不自动迁移，新格式作品不能保证旧版本读取，代码可普通revert至b4570cf。先核真实当前main与已有消费者；历史任务BASE、旧回件重建pin、原号状态不变，未经实际验收不得关闭待办。复杂原木接头、真机GPU/真人手感仍待验。无新分支、无新任务发布。本条覆盖下方历史当前main引用。

> **1月2日08:40｜正式产品main已更新，当前实际接入基线为 [b4570cf](https://github.com/handlast/vector-world/commit/b4570cfc79eca921c3a76e1eef2fcd6f05b795cb)，tree `38b7a9c51cfa290f9493dcc8b236c0bcc510af33`。** 已验限定范围包括真实自由拖建、最终虚影一致性、原木/砖/石、实际双坡/单坡/圆顶、单木门窗及矩形整室铺装、真实第一人称进出及可逆保存、屋体阴影。1241 Node、57 Python通过，78个产品文件远端回读校验一致。**新工作先核此真实main与现有消费者，避免重新实现已有功能；历史任务、旧补丁的原BASE及固定重建pin保持不变，旧任务不得仅因本次版本升级直接标完成。** 复杂房型、多门、实际真机性能、人类手感仍待验；代码可普通revert至f9f5037，新格式作品不可假定旧版可读取。无新分支、无新任务发布。本条覆盖下方历史版本引用中的“当前main”。

> **1月2日00:23｜所有者批准3组实际接入原号返修（2P0/1P1），已挂待回件。** [B171/B172 R1–R3](batches/helium-roof-build-direct-integration-r1-20270102-0023.md)：两批13补丁完整、336项独验通过，但26文件仅隔离模块与单测，正式HTML重打包字节完全不变，12项真实接入REVISE。R1真实屋顶/封墙/圆顶瓦，R2真实操作/虚影/账本（各12正20反），R3实际入口从空地造房联合（10正14反）；仅真实消费与可玩证据才能关闭待办。产品main保持f9f5037，不新增远端分支。

> **1月1日23:53｜所有者批准12项三形屋顶/构件直接建造前置（5P0/6P1/1P2），已派待回件。** [ROOF-AND-BUILD-DIRECT](batches/helium-roof-build-direct-intent-20270101-2350.md)：真实闭环、单坡填墙、近圆意图与圆顶闭合旋转体、统一预览会话、瓦片、屋顶可发现UI、墙/门窗/地板吊顶/梁直接编辑、实际联合验收；不靠教程或复杂尺寸面板，原号复用，每项8/12至12/20，联合8/12。实际圆墙12/24段可生成但旧屋顶识别0，18°单坡约0.985m高侧未闭合。仅派前置，仍须真实接入和独验。

> **1月1日23:49｜产品main正式更新为 [f9f5037](https://github.com/handlast/vector-world/commit/f9f503731c4cedb19312ba96e1d749419b85d460)**，tree `0c5754985501ef65d7d7e856ac1a272d05afeb35`，前版69bb2f3可普通revert。已验手作木瓦限定范围：174瓦真实边缘轮廓、50立体缺角、木底板与24独立竖向山墙板，真实115项测试，玩家调整/撤销/保存恢复，旧城四光照逐像素不变；不宣称其余材料、真实硬件或全部交互完成。不改历史pin；新任务以f9f5037为真实基线，旧回件仍按其原BASE复验。

> **1月1日22:44｜所有者批准手作感双路线前置，已挂待回件（12切片：4P0/7P1/1P2，另联合验收）。** [精致手作感 A/B](batches/helium-handcrafted-finish-two-track-20270101-2244.md)：A01–04通用稳定微瑕疵/真实微几何/表面处理/预算；B01–08原木、加工木、陶砖、瓦、石、水泥/漆、金属、玻璃专项。原号复用、每件8/12至12/20，联合10/14，真实现有入口同机位对照再由玩家选路线；仅派前置，尚未实际实现、不合main。不同材质区别不是换颜色；石材独立源不到则WAIT，保天然原木和接合功能。

> **1月1日22:36｜所有者批准4项山墙前瞻任务（2P0/2P1），已挂待回件。** [GABLE-BUILD](batches/helium-forward-gable-material-20270101-2220.md)：真实端墙关联、独立山墙/瓦面材料与几何、檐口实体装配、共享账本；分别12正20反、12正20反、10正14反、10正14反，联合6正8反。真实三角轮廓裁32片木板的隔离诊断已出图，原木墙/瓦片不改，正式玩家编辑尚未验。保现有原号、状态与主线，无新远端分支。

> **1月1日22:06｜所有者批准3项阴影原号返修（2P0/1P1），已挂待回件。** [真实主线树影边缘 R4](batches/helium-shadow-edge-r4-20270101-2150.md)：H4/VW-299/306（两影分离）、H7/H8/VW-299/609（柔化且保投影）、H5/H6/VW-306/424/425/503（成本）。各10正14反、10正14反、8正12反，联合6正8反；以产品 main 69bb2f3 的实际林间工坊入口验收。真实五种对照已明确主要树影锯齿，诊断柔化不是产品验收，不关闭原待办、不新增分支。

> **1月1日21:22｜真实产品主线已推进（所有者授权）。** `vector-world/main` 当前 [69bb2f3](https://github.com/handlast/vector-world/commit/69bb2f3858416fada9c1abd674eff562de99257c)，tree `400067c09bc63720cd6ec0f1e33e95f6bfcc738f`；前版本 `d80b3a4` 可逆恢复。真实 `/playtest` → `/previews/creative/` 林间工坊已默认载入可编辑小屋、晴日与房屋投影、赛璐璐风格；实际浏览器刷新/返回/再次进入、最后页面关闭后正常自动退出均通过。旧城市默认保持 legacy-city。硬件 GPU、真人操作、暖暮阴影锯齿与完整建造手感未验收。ENTRY-A1 的实际入口/生命周期已有主线消费者，**以后以新 main 为真实接入基线，不重新制造入口或在旧 Step-14 上冒充产品完成**。原任务编号保留；其他 FPSP/HOUSE、前瞻功能仍须实接、实跑、同机位截图。已有回件以其原始 BASE 做可逆重放，另对新 main 逐项查兼容；不把两个事实合并计算。

> **1月1日20:40｜所有者批准两组P0实际接入返修及32项前瞻（8 P0 / 20 P1 / 4 P2），已挂待回件，尚未实现。** 优先修现存正式入口与真实鼠标连绘/整屋共享账本，原号不新增。四组前瞻可独立做，不抢现有P0。每包按最低正反例实际消费者验收；收到patch后必须运行真实入口、同机位前后实拍并记录真实操作；缺入口或仅helper的回件保留REVISE/WAIT，不能声称完成。保旧主线、可回退、不增远端分支、不勾旧待办。
>
> - **最优先**：[两组实际接入R4](batches/helium-b155-r4-entry-first-20270101-1750.md) — ENTRY-A1-R4、FPSP-02/03/12 + HOUSE-C1-R4，各12正20反，联合8正12反。真正的HTTP菜单、刷新、返回与服务生命周期；鼠键连绘、真实单账本、撤销。
> - [家庭料理 KITCHEN-01–08](batches/helium-forward-kitchen-20270101-1750.md)（2P0/5P1/1P2）
> - [半地下鼠窝 BURROW-01–08](batches/helium-forward-burrow-20270101-1820.md)（2P0/5P1/1P2）
> - [休闲垂钓 FISH-01–08](batches/helium-forward-fishing-20270101-1850.md)（2P0/5P1/1P2）
> - [原创鼠外观与工坊服饰 OUTFIT-01–08](batches/helium-forward-outfit-20270101-1920.md)（2P0/5P1/1P2）
>
> 不包含其他待批准提案；产品 main 未改。回件以实际执行和玩家画面为准。

> **1月1日17:30｜所有者批准56项技术任务（14 P0 / 35 P1 / 7 P2），已挂待实际回件、独验。** 七个独立前瞻方向，编枝/茅草/烟囱优先改善小屋质感和体积；既有8项P0真实消费者R3优先实际主线接入。复用既有编号与依赖、真实入口、严格逐项正反例；不勾旧待办，不新增正式VW号、不新增远端分支、不改产品main。回放不在本批。
>
> - [天然编枝篱笆（WEAVE-01–08）](batches/helium-forward-wattle-weave-20270101-1720.md)（2P0/5P1/1P2）
> - [天然茅草屋顶（THATCH-01–08）](batches/helium-forward-thatch-20270101-1550.md)（2P0/5P1/1P2）
> - [小屋烟囱与温馨炊烟（CHIMNEY-01–08）](batches/helium-forward-chimney-20270101-1420.md)（2P0/5P1/1P2）
> - [布帘、挂布与地毯（TEXTILE-01–08）](batches/helium-forward-textile-20270101-1450.md)（2P0/5P1/1P2）
> - [林地地图与归家书签（TRAILMAP-01–08）](batches/helium-forward-trailmap-20270101-1520.md)（2P0/5P1/1P2）
> - [林间邻居来访（VISIT-01–08）](batches/helium-forward-woodland-visitors-20270101-1650.md)（2P0/5P1/1P2）
> - [可选自动画质（FLOWQ-01–08）](batches/helium-forward-adaptive-quality-20270101-1620.md)（2P0/5P1/1P2）

> **1月1日13:35｜所有者批准公开全部59项（16 P0 / 36 P1 / 7 P2）；已挂，待实际执行、回件、独验。** 核心27原号返修优先，32前瞻可独立并行；原任务已回件不代表已接入。He做实际消费/反例/消融，不新增正式VW号，不重复领取，不改变产品main或创建远端分支。真实入口/源尚不可用明确WAIT，原来独立helper的有效部分复用，不再重复制造孤立工具。
>
> - [19项原号返修：正式入口、第一人称连绘、可走林地、整屋、材质](batches/helium-b140-144-r2-20270101-1136.md)
> - [8项原号架桥返修：真正桥面、通行、光影、账本](batches/helium-bridge-145-147-r2-20270101-1320.md)
> - [8项地形塑形](batches/helium-forward-terrain-sculpt-20270101-1150.md)
> - [8项院落自然生物](batches/helium-forward-small-wildlife-20270101-1220.md)
> - [8项林间季相](batches/helium-forward-woodland-seasons-20270101-1250.md)
> - [8项控制舒适度](batches/helium-forward-controls-comfort-20270101-1320.md)
>
> 上文替代下方旧批“待回件”状态：1月1日早前19项和架桥8项均已回齐，独验需返修，新一轮59项待回；玩家完整待办未勾选。先完成真实HTTP试玩入口、真实输入/地形/材质及现有账本，再合装。逐项正反例、实际同机位、可逆证据，何时启动高模服从所有者最新真实进展门禁。

> **12月31日｜八批前瞻64切片（16P0/40P1/8P2），与原任务分轨。** 逐项正反例、复用旧VW编号；前瞻完成仅为规划假设，未整体验收。先独立前置与消融，真实入口统一合装；不创建新分支、不修改产品main。优先真正可玩的建造和默认手绘三渲二，角色为原创卡通而非写实。
>
> - [散步探索：WALK-01–08](batches/helium-forward-cozy-walk-20261231-0320.md)（2P0/5P1/1P2）。
> - [室内剖视：VIEW-01–08](batches/helium-forward-interior-cutaway-20261231-0350.md)（2P0/5P1/1P2）。
> - [材质脚步声：PAW-01–08](batches/helium-forward-material-footfalls-20261231-0420.md)（2P0/5P1/1P2）。
> - [庭院地表绘画：GROUND-01–08](batches/helium-forward-yard-ground-paint-20261231-0450.md)（2P0/5P1/1P2）。
> - [材质风格取样：STYLE-01–08](batches/helium-forward-style-pick-reuse-20261231-0520.md)（2P0/5P1/1P2）。
> - [低配渲染：SCALE-01–08](batches/helium-forward-render-scale-20261231-0550.md)（2P0/5P1/1P2）；基础两档已独立接入，余项继续。
> - [可选工坊：CRAFT-01–08](batches/helium-forward-cozy-workshop-20261231-0620.md)（2P0/5P1/1P2）。
> - [空间卷尺：RULER-01–08](batches/helium-forward-world-ruler-20261231-0650.md)（2P0/5P1/1P2）。
>
> [R01/R02/R04原号返修与实际接入范围](batches/helium-night-player-prereq-20261231-0017.md)：独立候选双爪及视角保持已验，真实动作待验；不重复已完成部分。

> **新手建造引导前瞻（GUIDE-01–08）**：[8项独立技术切片（2P0/5P1/1P2）](batches/helium-forward-first-build-coach-20261231-0250.md)，实际工具的情境提示、操作完成判定、可选练习及失败恢复。不增加强制教程；当前尚未实装，旧验收不变。

> **02:25 L组真实光影/倒角独验。** 124/124，24实际软件WebGL2图，新增光影通道有限可留（原默认不改善画风），倒角把砖、木栏及异色分离构件封成一盒，REVISE。[原号返工](batches/helium-night-player-prereq-20261231-0017.md)。

> **02:20 第四轮前瞻：花枝鼠的家园相册。** [PHOTO-01–08（2P0/4P1/2P2）](batches/helium-forward-photo-journal-20261231-0220.md)，同一真实场景取景、干净原画导出、离线相册、回到自由建造；不新增美术滤镜掩盖缺陷，不自动上传。实际未实装。

> **01:50 第三轮前瞻：会下雨的小世界。** [WEATHER-01–10（2P0/6P1/2P2）](batches/helium-forward-cozy-weather-20261231-0150.md)，屋檐真实挡雨、局部湿材质/涟漪、草花风动、雨声、花园自然浇水；复用旧光照与逻辑日历。实际未完成仍按原号验收。

> **01:28 真实源码阻塞已解除**：Helium R组用一键入口两次完整重建第14步；6补丁正逆、52/52通过，真实软件WebGL2双爪可见但粗大、两视角状态仍REVISE。见[原人物返工](batches/helium-night-player-prereq-20261231-0017.md)。非新玩家交付。

> **01:20 第二轮前瞻：花枝鼠的小花园。** [GARDEN-01–10（2P0/6P1/2P2）](batches/helium-forward-living-garden-20261231-0120.md)，真实花盆/花坛、播种、浇水、确定性成长、开花收成放回小屋、同源保存；按前瞻假设独立拆分，不宣称现有玩家已实装。

> **00:50 首轮前瞻发散：让花枝鼠住进自己盖的小屋。** [10个新玩法增量切片（2P0/6P1/2P2）](batches/helium-forward-living-home-20261231-0050.md)，坐下、用家具、开门/灯、摆小物、实际通行并保存；规划假设上轮完成独立拆分。实际试玩仍第14步，旧任务验收另轨。

> **00:39 最新真实源码入口**：[一键重建第14步](REBUILD_PLAYER.md)，从公开 main + 固定 archive 增量自动重放14步；根两次14/14精确验证。对端不得因直接查不到候选tree便报“私有源码”，先执行脚本。真机/真人另验。

> **12月31日00:27 最新默认派工入口**：[Helium 前瞻发散与正反例规则](HELIUM_DISPATCH_POLICY.md)。规划假设上一轮已解决，自主探索下一代方向；真实旧任务验收、返工独立并行，不用等旧任务清完。逐项明确正反例。当前唯一试玩第14步ee9bf732，原号保留，不动main、不新分支。

> **22:25 控制点实际玩家入口原型**：单一Sol Standard继续，Helium原独立前置不抢入口；[原I01/02架构门禁](batches/tiny-glade-control-point-architecture-20261230-2156.md)。原试玩与产品main保持。

> **22:20 控制点架构参考**：借Bevy与独立增量算法公开文档，为原I-04/11/13/16补真实依赖局部重算和一次事务，不推断Tiny Glade内部实现。见[架构纠偏](./batches/tiny-glade-control-point-architecture-20261230-2156.md)。

> **22:04 Tiny Glade公开开发参考资料已集中归档**：[13条原作者/官方入口 + 1条社区资料](references/tiny-glade-developer-reference-pack-20261230.md)，原文/作者PPT链接和中文证据梳理、逐任务对应。无新任务号。

> **21:56 轨迹架构纠偏**：[Tiny Glade公开开发资料与真实A/B原型任务](batches/tiny-glade-control-point-architecture-20261230-2156.md)。从继续叠阈值改为可编辑中心线、用途材质派生和实际关系验证，守同一事务；原I01/02不扩编号。

> **21:52 H13-R7独验**：原薄墙折返恢复3件，390°以上拒；真实细交叉仍被拟合删掉错误提交，110/111（旧诊断1失）。[独验](https://github.com/handlast/vector-world/blob/53909cc9ac630f82d644254a62215935236ad707/reviewed-receipts/helium-20261230-2152-stroke-r7/INDEPENDENT.md)，I-01/I-02原任务返工，不重领。

> **21:50 动效补充**：沿原I-15/I-18，将角色动作与实际相机、世界移动及建造提交隔离，真实动作/跨视角回归。见[夜间批次](./batches/helium-night-p012-playable-house-20261230-2114.md)。

> **21:20 自然材质参考**：原I-07/A3补NVIDIA开发者局部非周期细节及真实同机位消融，不扩任务。[夜间任务](./batches/helium-night-p012-playable-house-20261230-2114.md)。

> **21:14 夜间 Helium 优先派工已发布**：[18个执行切片（7 P0 / 8 P1 / 3 P2）](batches/helium-night-p012-playable-house-20261230-2114.md)，从既有30及A/B中排序，不增加VW号；实际首人称、真建造、默认三渲二与真实小鼠。原owner继续，不重复领。

> **20:50 屋顶真实边缝前置**：沿原HOUSEP09–11/VW473/479/480，补三角面边界与实际接合验收，避免屋顶用AABB填缺角或仅凭面积过关；见[活跃总表](ACTIVE_WORK.md)。无新任务号。

> **20:20 门窗真实关系前置**：沿原HOUSEP-02/04/07/08，三份BIM关系/布尔材质传递官方参考；明确墙、实际洞口、可选填充件的独立身份和局部开洞、源关系保存，不重复已有V4裁切。见[总表](ACTIVE_WORK.md)。

> **19:50 首人称手感前置**：固定速度/灵敏度/眼高的实际第11步源码核对，补两份玩家舒适度及物理插值参考至原FPSP-07/10/12；只测试可调参数与射线一致，不重领、不改当前试玩，见[总表](ACTIVE_WORK.md)。

> **19:20 H13-R6独验与三份拓扑保形参考**：103/103，默认快拖不再误撤，但真实 .04–.06m折返拟合丢一段，配置可让相交路径假预算OK；[R6独验](https://github.com/handlast/vector-world/blob/b9be2285fe8bf0c1e6e0f7500e2adffaa097c0a5/reviewed-receipts/helium-20261230-1917-stroke-r6/INDEPENDENT.md)，原FPSP-06继续返修，见[活跃总表](ACTIVE_WORK.md)。累计129补丁含返修，15核心未勾，产品main不动。

> **18:52 第一人称窄试玩已独验并交用户**：真实候选27e92b3a（原b80bae644之后第11步），579/579 Node、实际软件WebGL2 76/76、跨视角统一源与双键释放正例。真实用户/完整碰撞/坡地/角色/艺术仍WAIT。[验收](https://github.com/handlast/vector-world/blob/70cbca7b93622cf82588e7b30bc76803bbb8ee25/reviewed-receipts/CREATIVE-FPS-HANDFEEL-1-20261230-1848/INDEPENDENT.md) / [重建入口](BRANCH_POLICY.md) / [30项活跃切片](ACTIVE_WORK.md)。产品main不动。

> **15:48 用户纠正核心建造：不是点击放预制件。** 左键应按住拖出实际形状/尺寸、虚影实时变化，松手一次提交。旧左键/镜头描述不是已确认启动故障。原H13/UI/几何任务P0，以真实拖绘和玩家反馈验收。

> **15:36 用户实玩失败，P0输入/UI画风返工**：最新b80bae64只保留复现用，左键/镜头旋转实玩反馈故障，操作设计仍杂乱、画风未改。见[原UI返工](batches/helium-ui-contextual-controls-20261230-0048.md)与[待办](TODO.md)。不新开分支、不动产品main。

> **15:18 最新真实试玩已独验**：唯一b80bae644，根558/558、真实桌面40/40、360/430各32/32及WASD连绘/撤销。只修操作，画风仍返工。[十步源码链](BRANCH_POLICY.md) / [完整独验](https://github.com/handlast/vector-world/blob/130cdad7f5570e485eac10a43cf3dfc3c19977f2/reviewed-receipts/CREATIVE-UI-01-04-20261230-1514/INDEPENDENT.md)。产品main未动，不新建分支。

> **13:13 实际存档候选已独验**：558/558、真实下载/关闭/重新打开8件源/6属性/画面完全一致，取消/坏文件不覆盖作品；最新试玩源码64199076，已发HTML。[独验](https://github.com/handlast/vector-world/blob/8707746306ec5c0b3183701f96d2df2f6ba74e7e/reviewed-receipts/CREATIVE-SAVE-1-20261230-1310/INDEPENDENT.md)。

> **13:00 四批前置已独验**：H10/H11/H12/B33-WIRE 21补丁，97/97+最新树24/24；存档真实账本前置已交Astra窄封装；旋转倒角虚增体积、开洞同壁填空隙、屋顶和组合真实源问题返工。[独验](https://github.com/handlast/vector-world/blob/e1d2937de9f5e062d72f3f06ea7442dec055b98b/reviewed-receipts/helium-20261230-1254-h10-h11-h12-wire/INDEPENDENT.md)。

> **12:32 B33六份独验**：真实五材导入导出后1596tri/六缓冲一致，真三维倒角60tri无退化/未配边、锁边实际生效；1672/1672，仍待真实UI、坏文件保护和几何属性严格门禁。[独验](https://github.com/handlast/vector-world/blob/d9bfd882f614ce33da657a49c1dec0d79f36ee5b/reviewed-receipts/helium-20261230-1228-b33/INDEPENDENT.md)。

> **11:17 B32四份真实倒角前置独验**：三维真实棱裁切有效，实际木条材质角色/seed和正量联合仍失败、12退化三角、锁边不消费。[独验](https://github.com/handlast/vector-world/blob/b9fd125fc4a39f949ca88abc2ae95be01e99ce29/reviewed-receipts/helium-20261230-1117-b32/INDEPENDENT.md)；沿原任务要求实际玩家入口。

> **10:53 B31真实数据独验**：累计1472/1472，实际5种构件各5字段被拒，禁止继续假schema。[真实源JSON](https://github.com/handlast/vector-world/blob/e186b6acab91fa554944fbc7c4e47fd52ea2ccd3/reviewed-receipts/helium-20261230-1053-b31/actual-record-fixture.json)及[独验](https://github.com/handlast/vector-world/blob/e186b6acab91fa554944fbc7c4e47fd52ea2ccd3/reviewed-receipts/helium-20261230-1053-b31/INDEPENDENT.md)已给原任务；优先实际保存—重开—恢复，不再接受独立helper的单测宣称。

> **10:50 真木条倒角接入缺口**：已有候选零倒角虽仍12tri，但实际木端纹标记与局部UV丢失；正倒角真实削竖角、顶前水平边仍锐。[独验](https://github.com/handlast/vector-world/blob/cd232d33038be3a1d55b3d195f8256c41c9ae072/reviewed-receipts/CREATIVE-LIGHT-PORTABILITY-1-20261230-1028/independent/h1-bevel-real-1050/INDEPENDENT.md)，沿原H1/B25P要求实际消费者/零量完全退回原bake。

> **10:31 云Astra H7窄封装独验通过**：实际五处光影跨显卡潜在未定义表达改为明确计算，根521/521，24帧实际WebGL2、回退一致、仅1像素蓝色差一级。[独验](https://github.com/handlast/vector-world/blob/93fbf77fdf00685879a32f427afe5283b74cc74d/reviewed-receipts/CREATIVE-LIGHT-PORTABILITY-1-20261230-1028/INDEPENDENT.md)；[当前精确源码链](BRANCH_POLICY.md)更新为6362b1f，非新美术/玩家全部完成。

> **10:20 B30回件**：6份补丁全校验、联合1372/1372；存档仍拒真实构件/丢字段，实际阴影证据、角接资源原子性与安全整数仍返修。[独验](https://github.com/handlast/vector-world/blob/58d7a69a4fbb652f8761da8fb2ec0aae4c1f05cf/reviewed-receipts/helium-20261230-1020-b30/INDEPENDENT.md)。H7已启动 Astra 6.3 High Standard 窄封装（真实五处着色器跨设备隐患），其余按[原15关卡](batches/helium-tinyglade-playable-demo-15-20261229-2308.md)返工；不更改产品main。 

> **04:20 H11屋顶前置**：旧真实矩形屋顶spec当前账本拒roof字段；0.4m/0.84m矮墙对应真实屋墙间隙，明确自愿附着和自由留隙。[独验](https://github.com/handlast/vector-world/blob/3d60c3a4452b216cad9989ae2f5b62aae6217efe/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305/independent/h11-roof-0420/INDEPENDENT.md)，沿原号完善验收，不另领。

> **03:50 晨间合装索引**：核对并修正[分支入口与7段精确重建顺序](BRANCH_POLICY.md)；[现有15关卡→6段验收及Astra准入顺序](batches/helium-tinyglade-playable-demo-15-20261229-2308.md)。不新领、不盲合、产品main不动。

> **03:20 H15坡地迁移**：平地5/5真实墙底贴合，±10%地面测试夹具末点差±.399m；当前水平拖绘边界，非现有坡地bug。[独验](https://github.com/handlast/vector-world/blob/a2e36ed0fb04ad333ee2cb37c19e32f2da2cef02/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305/independent/h15-slope-0320/INDEPENDENT.md)。区分地形附着路径与玩家自由水平建造，沿原任务补验，不另领。

> **01:50 H7/H8 光照诊断**：真实原手绘GLSL函数54次软件WebGL2读回，0GL错；独立艺术底色非物理灯光、五个反序smoothstep源码边界，[实证](https://github.com/handlast/vector-world/blob/ebcc7d40c3c5b5381d9ef9006cde5519cbe04ad0/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305/independent/h7-light-floor-0150/INDEPENDENT.md)，保默认原画风，仅补真实验收，不另领。

> **01:20 B29**：30/30前置回、独立合装1252/1252，真实错误仍有无效编辑清空接头、总预算超限与接触ID冲突。[实证](https://github.com/handlast/vector-world/blob/663c39cccb76d216ce41c5aafd1bc341b1e6b3d4/reviewed-receipts/helium-20261230-0120-b29/INDEPENDENT.md)，精准补原任务三技术参考，不勾完成。

> **00:55 B27/B28**：30切片23回、余7 P2。实际墙角3/3有效，独验发现楼层高度与真实材质继承仍错；[真实独验](https://github.com/handlast/vector-world/blob/61a94df41548c20e9ca0efd5de4208ddc7a3df81/reviewed-receipts/helium-20261230-0050-b27-b28/INDEPENDENT.md)，沿原号精准返修。

> **00:48 场景内UI H13/H14**：[UI-01–09细化](batches/helium-ui-contextual-controls-20261230-0048.md)，用户截图参考：紧凑手绘底栏、真实几何控制柄、按需显示、避让、多选与原交互不回归，按原VW与owner执行，不新编号。

> **00:20 B26 阴影/成本独验**：H4/H6返修、H5有限数学前置；575/575，真实假shadow token、旋转缝隙误判、真实成本vs估算差异已沿原号加三一手参考和验收。7/15关卡收到前置。[实证](https://github.com/handlast/vector-world/blob/4018cd3e399c697c8fb9d13f463b0623cd4e18bb/reviewed-receipts/helium-20261230-0020-h4-h6-b26/INDEPENDENT.md)。

> **12月30日 00:16｜30个并行前置细切片**：[B25P-01–30](batches/helium-b25-prerequisite-parallel-30-20261230-0016.md)。基于B25独验668/668实证，按P0/P1/P2、原VW和文件owner分类，修正实际边界/颜色/直角相接/墙角材质及同源接入；不另建正式VW，不重复11项在途。

> **23:55 B23/B24前置独验**：H9/H1–H3 8 patch、10原件，两组575/575。H9外角真实接头、H1几何有限可用；H2种子重复/顶点不变、H3旋转接合失效，真实耗材和接头ID需返工。https://github.com/handlast/vector-world/blob/b0d37c4259a2028571bd712abccf13ffe34c0a99/reviewed-receipts/helium-20261229-2350-h9-volume-prep/INDEPENDENT.md。现有15关卡未勾，主线不动。

> **23:13 CRAFT-2 联合候选有限通过**：当前精确玩家TREE `754fd43538a82a850921c900cc053cf67258cbfd`，根515测试、23真实画面SHA一致、实际三木饰面/玻璃/拖移和W+连绘。**美术与体积感未通过**，用户已收新HTML；[精确增量与28原件归档](https://github.com/handlast/vector-world/tree/fa015dba370f01df9bb2a0bd6a6e7b91e14319b0/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305)。main不动。H1–H15全挂，等待Helium前置。

> **23:08［15项可玩Demo验收总表］**：[Helium 前置 (H1–H15)](batches/helium-tinyglade-playable-demo-15-20261229-2308.md)。8项体积感已挂，新增7项原编号协调覆盖几何组合、自动门窗、屋顶、手感和独立小屋闭环。已有领取复用；Astra只封装实际通过的增量；不直接改main。

> **22:59 Helium 前置任务**：[8个体积感细切片](batches/helium-volume-craft-prep-20261229-2259.md)；仅新几何/接触/稳定差异与参考验收，复用原号，无重复领取。当前 Astra 只做已返回B21/B22的封装与实际独验。

> **22:44 新材料回件 B21/B22：**8 patch 10原件归档；366/366、362/366独立回归，四个旧合同需修，玻璃重叠。已实际启动 Astra High Standard 合装 CREATIVE-MATERIAL-CRAFT-2，从R2真实79bb基线，用户要求稳定每子件随机差异、真实厚边与暖光有色阴影。https://github.com/handlast/vector-world/blob/191153a940c64af8d50291b7f97fd3e26d68e6f9/reviewed-receipts/helium-20261229-2240-material-followups/INDEPENDENT.md。非完成，main不动。

> **21:22 最新可玩候选：CREATIVE-WASD-LIVE R2（LIMITED_PLAYABLE / OWNER_RETEST）**。用户实机发现镜头与连绘互斥及“最短一段5厘米·未提交”；目前已改为同步鼠键与8m/s、短内折修复，真实浏览器急转/快速尾段/二笔/闭合圆和撤销通过，根353/353回归。候选树 `79bb1d5dfa0ee27a29c9c4fd9815f972a6f23017`；[精确正逆补丁、实证及回归](https://github.com/handlast/vector-world/tree/ede73d688a61aa724f50526784997adcbc3b1dc8/reviewed-receipts/CREATIVE-WASD-LIVE-R2-20261229-2122)。已交实际HTML，真实人手/移动设备/GPU仍待确认。旧20:36验收互斥结论被实际用户推翻，不能作为完成依据。当前TODO 26未完、7有限；下一步[真实墙接角](batches/helium-contextual-composition-natural-material-20261229-1555.md)与原材质四项返工。产品main不动。

> 20:36 WASD最低切片实际通过，[独立验收](https://github.com/handlast/vector-world/blob/028e60d9968f8aba8793e9da044fa66e6b607db9/reviewed-receipts/CREATIVE-WASD-1-20261229-2036/INDEPENDENT.md)：da34bdeb→dd5cc6f6→原树→再正，327/327，真实W/A/S/D、斜向、停止Esc、菜单/输入不抢，触屏画墙中W不移动相机、删/撤六缓冲精确；已给用户HTML。不是完整FPS或第一人称角色，真实硬件手感WAIT。

> 20:27：用户实际试玩要求首先接WASD镜头；VW-680由P1升P0，[真实源码与Tiny Glade官方宣传对照](batches/creative-wasd-p0-20261229-2027.md)。本地独立候选在途，Helium继续四项材质返工，不重领。待办20主要+5细化共25未勾、7有限成果。

> 20:02 回件，[独立验收](https://github.com/handlast/vector-world/blob/4a4539bc80fbcc84c548f0f455465535a72e9204/reviewed-receipts/helium-20261229-2002-default-material-edit/INDEPENDENT.md)：7补丁8原件，292/292（原155+新137）、正逆树精确。真实默认手绘/桌面逐件拆除→空场→撤销→再建、模拟触屏新直接移动/删除/撤销通过；木材局部切端三组4/6面错、第三饰面真实入口不可达、三档真实手建玻璃6003px均无画风变化，继续返工，不勾完整美术待办。候选da34bdeb，不推产品main。

> 19:20 [真实手建玻璃像素反例](https://github.com/handlast/vector-world/blob/4950788521506e502a539214ab82706edceb59c4/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1824-astra/independent/glass-style-pick-1920/INDEPENDENT.md)：真实手建1片玻璃可拾取/水平移/撤销六缓冲恢复，但原照/暮/夜手绘切换整体近30万像素变化，玻璃贡献6003像素皆0变化；新增两官方资料至原D3/F1/E1/E2验收，不重复派单。

> 18:50 追加：[真实拖移工作量独验](https://github.com/handlast/vector-world/blob/31bcbc291b19bf35f63c848301c3b1696f57ee4c/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1824-astra/independent/move-event-cost-1850/INDEPENDENT.md)，小板142子、较密277子各8真实鼠标移动触发8预览几何替换，取消零写；两份3D/浏览器一手资料补同批E1/F2验收，非原生性能结论。20切片及原认领保持，不另派。

> **18:36 Helium 挂起：20项实际画风与编辑收敛**：[最新READY_PREP工作包](batches/helium-creative-default-material-edit-20261229-1836.md)，精确累计be877b9b...；用户要求默认唯一日系治愈风格，五材质自然加工质感、移动/拆除与空场回退，根430×900真实模拟证据已归档。[独证](https://github.com/handlast/vector-world/blob/a10a487a5dfed7beab3cf8ce35cfd4fe6544f83c/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1824-astra/independent/mobile-edit-1832/INDEPENDENT.md)。先消融当前过度平滑原因，再按真实五材细化。不新VW号，不重复原领，不改产品main。

> 18:24 Astra High Standard完成 CREATIVE-REAL-CONSUMER-2，累计5dd4c1943→be877b9b22679d4e270b4ed8cc42518af0345d64；根56/56哈希、155/155独立回归、正逆树、HTML逐字节重建。真实软件WebGL2玩家菜单A1/B/A2差294617/0，真鼠标8m砖墙175子2100三角、松手前7件零写/虚影64764px，提交8件66180px，普通撤销7件/6缓冲精确、画面差227px不可称全像素复原。子任务L历史项、无关物件撤销及触屏模拟证据；根尚未独验L/实机。美术仍偏几何，自动开洞/持久化/真机/完整消融WAIT，LIMITED_PLAYABLE_CANDIDATE。31原件/blob留档，[独验](https://github.com/handlast/vector-world/blob/c09545042fc7516a098283929a9fcf65e2a01304/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1824-astra/INDEPENDENT.md)，[独立HTML](https://github.com/handlast/vector-world/blob/c09545042fc7516a098283929a9fcf65e2a01304/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1824-astra/Vector-World-Corner.html)。用户已收HTML，不改产品main；不自动继续高模，实际55% 5h、周71%，保50%。

> 18:20 新1803回件4补丁（126/126原测、5/5字节、4SHA、真实604d1054→ec2ddcfa→逆回）已独验：四采样175砖2100三角真实x[0,8]，回走点保留，真实980+245预算拒绝不写入。G05仍REVISE：普通board.undo只撤L后一段；插入无关木件后undoLastStroke误删该木件并留第一段、声称成功，重建controller复用ID冲突。M01/M08仅真实宏Ng shader前置，J01四格仍CPU替代，不是真UI消融。[独验](https://github.com/handlast/vector-world/blob/c88064b353d20f2df094a51c0106963d8031de48/reviewed-receipts/helium-20261229-1820-real-board-fixes/INDEPENDENT.md)。当前Astra已另做真实批事务、拖绘及画风，禁止重复领/盲合；18:10用户实际反馈治愈日系三渲二不明显，18:18新图树冠/木材有改善但城市道路与楼体仍硬，必须实际同机位视觉评审。155项候选测试过，HTML已生成，浏览器验收仍在途。

> 17:58 Helium首次用累计真树交1744六补丁；独验116/116，实际G02 1225拒、G04正确yaw横偏.06、M03真实y、三渲二实际shader已修改；但真G05默认scope失败，正确prefix后8m墙范围[-4,4]非[0,8]；L两段两事务、单撤仍1；既有980后新增245错误提交，真实bake拒。2×2消融仍硬写结论。实际UI未接、着色器需真实渲染验收。 [独验](https://github.com/handlast/vector-world/blob/31fc82e7d07c900e469b27cc0eb7b1701d166b50/reviewed-receipts/helium-20261229-1758-real-consumer/INDEPENDENT.md)。续跑Astra按已存WIP与1744实用部分择优整合，render重叠不盲apply；不重复造工具，不改产品main。

> 17:53 Astra Fast Ultra限额终止，5个源文件WIP已独立归档，正逆精确 5dd4c1943...→2ee4848186eac5d6f4d38fa90efba022f2058072→5dd4...；仅4mjs语法检查，实际app/着色器未接，不能宣布拖绘和三渲二通过。[检查点](https://github.com/handlast/vector-world/blob/487ce92bfb45911d9c6f2d77ba4a91caf8093433/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1753-interrupted/CHECKPOINT.md)。17:55所有者批准自然刷新后同一Astra用High Standard续做，从已保存检查点继续，不重领，不更新产品main。白天50%保留仅限距刷新超过30分钟；实际刷新前30分钟自动排有用任务。

> **17:44 最新精确源码入口**：[CREATIVE-MATERIAL-REALISM-1 完整累计重建](https://github.com/handlast/vector-world/blob/2da84a6cb545f2123d1ea282c641bb3c88cb582e/source-baselines/creative-material-realism-1-exact/README.md)。1,613,627B、9分片逐哈希核验，main→5dd4c1943...正反精确；不用新增分支。17:40已清仓28→20，8个历史已合并分支仅删引用；[分支导航](BRANCH_POLICY.md)。[1720回件独验](https://github.com/handlast/vector-world/blob/2da84a6cb545f2123d1ea282c641bb3c88cb582e/reviewed-receipts/helium-20261229-1737-cel-gesture-fixes/INDEPENDENT.md)：120/120，真实35/35、175砖四采样一致，斜向墙/预算/实际木轴/编译仍有反例；沿原批实际接入/消融，不升任务状态。

> **开发入口：先读 [BRANCH_POLICY.md](BRANCH_POLICY.md)**，固定实际源码 commit/tree；归档、review、旧 exp/pilot 不是默认工作分支。已记录28条远端引用和清理候选。

> 17:20 [17:20 16项真实修复与消融门禁](batches/helium-cel-gesture-real-consumer-rework-20261229-1720.md)：G7、M8、J1；根据17:10真失败调研CGAL/PBRT/W3C/Khronos，指定实际消费者、旧反例与修法。Helium逐组消融、Sol独验后才择优Astra。原号、不重复领、不增工具，不动产品main。

> 17:10 [8份三渲二与拖绘返修独验](https://github.com/handlast/vector-world/blob/c0db85b2c1ec0afa339cebf8584710dcff520aa1/reviewed-receipts/helium-20261229-1710-cel-gesture-rework/INDEPENDENT.md)：160/160自测；4有限前置，4归返修。真实8m墙随采样175/240/800/980子件、R2仍0/35直接入引擎。未接实际界面/渲染，严禁封装成可玩。沿原号纠偏，产品main不动。

> 16:48 [成熟三渲二技术依据与玩家监督](batches/helium-cel-shading-art-production-20261229-1642.md)：宏观几何法线和材质微纹解耦、真实彩影与远景配色，沿原号完善验收，无新工具。

> 16:42 [三渲二38项真实接入切片](batches/helium-cel-shading-art-production-20261229-1642.md)：6光照/12材质/5轮廓/6环境/5阴影/4验收；首轮11项，优先实接画面，原20项下钻、不新号、不重复领。

> 16:33 [两批11补丁独验与精准返工](batches/helium-cel-gesture-independent-20261229-1633.md)：220/220原测；R1/R3有限真实前置，R2直入0/35，三渲二7件仍未接实际shader/app。状态与原号不升级。

> 16:03 [三渲二六组20细切片](batches/helium-cel-shading-granular-20261229-1603.md)：首轮A1/A2/B1–B5、其余按依赖；每项实际文件/具体正反例/真图交付，M/F/美术原号分工不重领，G并行。原编号/正式状态不变，产品main不动。

> 16:00 [三渲二美术纠偏](batches/creative-cel-shading-direction-20261229-1600.md)：所有者明确手绘动画风格，保留真实构件、材质结构及光影源，限制写实密纹，六项原号增量；[TODO](TODO.md)置于视觉首位。G继续，M/F/美术不重领，不新号。

> 15:55 **[长期待办 TODO](TODO.md)**｜[构件组合反应与自然纹理12切片](batches/helium-contextual-composition-natural-material-20261229-1555.md)：15新回件300/300原测、真裁片15射线精确；真实预算/远墙投影/材质35组合/假证据仍有缺口，限定择优，M/G继续。原编号不增，产品main不动。

> 15:38 [P012下一批体验优先队列](batches/helium-p012-playability-priority-20261229-1538.md)：10个既有编号（P0 424/488，P1 603/569/612/299/306，P2 474/477/614），五组真实证据。已有认领仅补缺口，不抢M/G；P2人工。674任务、455来源、产品main不变。

> 14:50 [轨迹建造前置4件真实独验与研究](batches/helium-gesture-prerequisite-independent-20261229-1450.md)：4/4精确树和逆向、80/80原测；真实8m采样依赖、35合法构法仅3支持、旋转墙错层洞误判，4件REVISE，不当做可玩，附9原号。main不动。

> 12:50 [工艺s2真实砌筑开洞独验](batches/helium-course-real-cut-independent-20261229-1250.md)：三墙旋转实际15射线9个误空，整行裁洞与顶部.11m余量漏失，s2 REVISE，附原任务，不计新回件；原main不动。

> 12:20 [真实拖绘多段预算](batches/research-20261229-1220-gesture-budget-real.md)：70单段/50四边实际烘焙检查，3个单段均合法但联合超限反例；复用G包与原子预检，不放宽限额、不冒充已实现拖绘。main不动。

> 11:50 [真实木柱端面与工艺研究](batches/research-20261229-1150-wood-volume-faces.md)：显式纵轴修复真实两侧方向，顶面仍规则纹，实体柱被当作粘合板；三面A2精确、0GL错误。补M包原号，未宣称修好；G仍等待真实拖绘回件。main不动。

> 11:20 [两批13回件独验与真实金属采样](batches/helium-material-craft-opening-independent-20261229-1120.md)。260原单测通过；真实基色被覆盖、版号复用、旋转墙洞边误命中与假图门禁需返修；3组实际金属采样降噪实证，不是最终美术。原674任务/455来源，main不动。

> 11:07 [玩家两项阻塞实际复现](batches/creative-player-feedback-20261229-1107-grain-and-draw.md)：真实木柱纹轴默认x，真实8m拖绘虚影消失/0写。材质与真轨迹建造两个优先包，不重复新号、不推main。

> 11:03：[Neon 材质联合独立复验](batches/creative-material-realism-1-independent-20261229-1103.md)。24原件/186原+新测试/精确树和HTML复建、35真实组合通过；Sol实证4类缺口，REVISE限定试玩。已发布精准返修、原号不变，main不动。

> 10:50 回执独验：[真实构法接边及端部](batches/helium-end-envelope-real-20261229-1050.md)。6真实件、两砖/水泥缝实际0命中却宣称接触；默认策略3个对照不同，零宽和非有限仍通过，组6 REVISE。原号精准返修，455来源/674任务不变，main不动。

> 04:50研究：[真实玻璃放置顺序三源](batches/research-20261229-0450-creative-glass-order.md)。10实际软件WebGL组真实几何多重集和ABA全等；5组颜色随输入顺序改变，非相交分Mesh正控10/10不变（带框48→48调用同三角）。6原任务增量，340/341/347升P2人工择优；422来源/674任务，main不动。

> 04:20研究：[手建构件动态影图真实接收三源](batches/research-20261229-0420-creative-dynamic-shadow-receiver.md)。7原材质像素组6537手建样本0变化、真实遮挡候选1847亦0；同几何标准材质正控制506/506变化，A/B/A 8/8精确。7条原任务增量，299/306升P1沿F不重领；419来源/674任务，main不动。

> 03:50研究：[真实玩家存档持久化和恢复三源](batches/research-20261229-0350-creative-save-durable-restore.md)。原ABC真实浏览器QuotaExceeded仍报保存成功，重开只恢复旧1件；正常跨seed输入框错、异常恢复可脱城或显示864/源1728。7现有任务增量，569升P1不重复领；416来源/674任务，main不动。

> 03:20研究：[旋转后屋脊与檐口真实几何三源](batches/research-20261229-0320-roof-rotation-local-geometry.md)。24真墙组全自验valid，6长方形转角后6面双端纵脊→4面单峰/坡.25或.5；6真实0.4m檐口消失，10面积误差。P2提升474/477仅人工择优，6原任务增量，413来源/674任务，main不动。

> 02:50研究：[路径自动开洞真实坐标三源](batches/research-20261229-0250-path-wall-opening-real-frame.md)。18组真实墙/转角/基高直接联接，15拒绝、3误开洞；探针坐标规范后18/18实际洞中心6→0且实体/上沿仍6。六条现有P0/P1/P2增量，410来源/674任务，main不动。

> 02:20研究：[真实回执来源、重复请求和真实事务三源](batches/research-20261229-0220-real-command-receipt-origin.md)。三独立真实board同名版本不同身份；move回执无op字段、undo恢复旧head但revision递增；6条已有P0/P1/P2验收增量。407来源/674任务，main不动。

> 02:20：[五材质实际建造音效有限通过](batches/creative-sound-1-independent-20261229-0220.md)。107/107、根/Sol真浏览器实际5次放置均异音，叠峰.24、撤销/静音不响、画面几何不漂移；外部音频关闭和公共helper误用增量验收，31/31归档，产品main不动。

> 02:01：[夜间17件精确独验与返工](batches/helium-night-seventeen-independent-review-20261229-0201.md)。五批22原附件、17 patch、3组正逆、368/368原测试（含14旧兄弟）过；独立真消费者发现多个假通过，5种真实音色有限内核择优Astra合装，其他精准返工；39/39隔离归档，main不动。

> 01:50：[真实树冠形状、近远光感和静止时间三源](batches/research-20261229-0150-vegetation-life-and-shape.md)。6真seed/style组16株/64簇、同株颜色与固定比例，隔离软件WebGL time0/2/10/0四帧像素完全一致；P2提升328/329，仅精准补原号6切片。404来源/674任务，产品main不动。

> 01:42：[影格美术联合独验与新动画收尾反例](batches/creative-style-1-independent-20261229-0140.md)。根72/15/26/54，Sol桌面及模拟触屏正常回退；新风格异常路径REVISE，606/565/582精准增量、P0实际复验，P2沿现有材质/阴影/街景任务，16/16隔离归档。原号不重领，产品main不动。

> 01:20：[远景断边与活动范围三源](batches/research-20261229-0120-creative-horizon-scope.md)。真实3seed×6/18/30栋，137街道构件、260m平地边缘不变，真实楼体/字节开销分列，6条沿现有P0/P1/P2验收。401来源/674任务，main不动。

> 01:13：[创作晴日/斜阳联合独验](batches/creative-lookdev-1-independent-20261229-0113.md)。Astra 独立24/24归档；根68/63/15/26、Sol实际桌面及模拟触屏，限定DISPLAY_ONLY。另发现旧606资源换seed故障，沿原号精准返工，不重领。产品main不动。

> 00:50：[建造声音三源与真实五材质同声反例](batches/research-20261229-0050-construction-sound-real-consumer.md)。实测五次真实提交均同一140→42Hz三角波，120ms；六条沿既有C/D及P0联合验收，不重领。398来源/674任务，main不动。

> 20:37：[五种真实材质可玩编辑器及真机待验边界](batches/creative-material-editor-1-actual-20261228-2037.md)；归档30/30无产品main变更，旧回件独立隔离。

> 20:35：Sol 实测五份返修 116/116，A/C 有限保留、B/D/E 三包6编号明确返工。[最新任务批次](batches/helium-material-gridless-rev3-real-consumer-20261228-2035.md)。不增加编号；所有者已授权。

> 20:27：[Tiny Glade 穿模、接缝与公开证据逐任务挂靠](batches/tiny-glade-intersection-acceptance-20261228-2027.md)。扩充现有关系/开口/屋顶实际验收，无重复编号。

> 2026-12-28 20:20：系统材质-构件研究 #390–392 与移动端交互、几何实证进展：[本批记录](batches/research-20261228-2020-material-geometry.md)。累计392来源、674任务；复用已有编号，未改产品 main。

# Agent 任务草稿区

**20:13** [Tiny Glade系统学习路线](batches/tiny-glade-system-study-20261228-2013.md)：官方木板/砖粒实例和GPC、社区文档、WebGL2落地；首要真实材料构件族，不做色块。原生两路分别修真实手机手柄/已放件旋转及实际材料独立原语，19:37和20:00原任务继续不重领。

**20:00** [Tiny Glade 关系规则和建筑反应任务](batches/helium-contextual-building-chemistry-20261228-2000.md)：用户授权6包18原编号，墙接墙/闭合轮廓屋顶优先，真实几何与可逆建议不强制玩家；此前17项继续，原生正在补虚影尺寸与真实垂直倾斜，不重复其UI。累计674。

**19:57** [虚影手柄与可选几何建议真实验收](batches/creative-preview-handle-1-contextual-suggestions-20261228-1957.md)：实际12桌面/9触屏/9模块，另采纳后明确建造精确一次，根正逆，归档1cef920e 7/7，单HTML已交用户。原任务统计674不变、先等真人继续试玩，不重复领既有工作。

**19:50** [Tiny Glade 社区猜测、Gavin复现与OrlaBlocks的AI开发](batches/research-20261228-1950-tiny-glade-community-and-ai-recreation.md)：新增3源，累计389/674；WFC非官方确认，多规则局部组合是更强证据。沿19:37既有任务补实际验收依据，不重复派。

**19:45** [真实顶面建造修复与新反馈](batches/creative-surface-1-real-floor-and-smart-placement-feedback-20261228-1945.md)：用户地板不可建造已修，实际22专项+18虚影，精确归档7cd5610 8/8，单HTML已交。新要求直接转动虚影、可选几何摆放建议，两原生在途，不重复Helium现有8包。

**19:37 更新**：[任务全量统计](batches/task-statistics-20261228-1937.md) 674唯一（P0 17/P1 151/P2 292/P3 214）；[19:32回执独验](batches/helium-gridless-material-independent-review-20261228-1937.md) 5件10编号39/39原测试、SHA+联合树+精确逆向，1有限PREP/1显示PARTIAL/3新增量REVISE；[本轮优先任务](batches/helium-player-building-priority-20261228-1937.md) 8包17个原编号，先返修再依赖准备。原生Sol正修用户实测地板上放置问题，不重复其UI。18:50四件独验34/34、精确逆向，299有限PREP、306 PARTIAL、676新增量REVISE、677 WAIT_SHARED_SURFACE；[独验报告](batches/helium-sun-and-shared-surface-rev2-review-20261228-1943.md)。

**19:27** [玩家易懂工具与五类旋转真实验收](batches/research-20261228-1920-readable-building-tool-feedback.md)：研究新增#384–386，合装20旋转+10目录实际通过、正逆精确，归档7fa68ba4读回7/7；独立HTML已交实际用户试玩。原任务保留、无重复领取，真实手机仍WAIT。

**19:13** [高对比虚影/触屏/动效音效](batches/creative-feedback-1-real-touch-animation-audio-20261228-1913.md)：Sol最终18+16真实桌面/模拟触屏均过，根正逆，归档9d25033b 7/7；HTML已发，实际Android及 speaker音色WAIT。用户要求旋转与多构件易懂工具，两独立增量在途。674登记不变，main不动。

**19:08** [三份开发者资料：真实预览与反馈](batches/research-20261228-1908-creative-preview-feedback.md)：Pounce Light、Brickadia开发日志、Draum实际音频/回放源码。重点可见虚影视觉和用户输入/一次事务/声音真实证据。383来源/674任务，沿19:00七包，不重派Sol在途，不改main。

**19:04** [真实虚影及材质联合](batches/creative-ghost-material-1-actual-review-20261228-1904.md)：第三版Sol17+2已发，根联合17及4材质换材/撤销/seed生命周期实测；归档3a54fe32 14/14，main不动。用户仍反馈虚影端上看不见、放置无动效音效；下一版醒目虚影/触屏/出现动效/原创放置反馈在途。材质更高质量沿19:00七包，674任务不增。

**19:00｜Helium 可领** [试玩反馈：无网格及真正材质七包](batches/helium-gridless-and-material-quality-20261228-1900.md)：复用16个现有编号。真实材料纹理/光响应、局部UV、独立面域、材质厚度、连续建造、真实地表、门窗宿主。原生Sol虚影/无网格与独立材质显示绑定在途，禁止重写app；8正12反、联合6正8反，main不动，674任务不增。

**18:48｜直接拖动版已交付** [CREATIVE-DIRECT-1](batches/creative-direct-1-ui-feedback-20261228-1848.md)：去大面板，真实构件宽高厚手柄、材料、撤销，三轴实际预览且松手一次事务；Sol13+2，根真宽2.84→4.11→2.84，零异常/联网。归档0cdcd1d5 7/7，第二版HTML已发，等待玩家反馈；第一人称和角色WAIT，main不动。

**18:40｜用户试玩后调整** [街角工坊真实入口与反馈](batches/creative-browser-1-real-playable-20261228-1839.md)：限定观察建造PASS，归档128a70be 8/8；根离线启动、原生Sol实际选中放置及厚0.72、长seed均通过，HTML已给用户。但用户明确不接受工程调参界面，要求Tiny Glade式场景直拖/简洁工具；原生Sol独立增量在途。第一人称/角色/存档等仍WAIT，674任务不变，main不动。

**18:35** [第一人称花枝鼠Demo七件根与原生Sol独验](batches/helium-fp-demo-independent-sol-review-20261228-1835.md)：145/145正逆精确，但正常HTML不能启动（node:fs、/research404）；临时诊断出图全黑，第三视角未移动，已有件选中及存档几何偏移，具体REVISE。真实事务/种子/角色几何部分保留，原生GPU联机WAIT，Astra最小入口仍在途。674任务不变，main不动。

**18:20** [三源：第一人称创作交互](batches/research-20261228-1820-first-person-creative-feedback.md)：两份AI开发者原源码+W3C真实指针锁；旧ART仅OrbitControls和8个机位，无第一人称事件链，新增接口应独占同一相机、真正输入与回退。380来源/674任务，沿18:10六包，材质和实际街景性能强调原号，Astra High Standard 最小联合入口已启动；产品main不动。

**18:10｜Helium可领取** [第一人称花枝鼠可玩建造Demo六包](batches/helium-first-person-creative-demo-20261228-1810.md)：新增P1 680/681；沿真实已有建造、种子、保存和复查链，8正12反、联合6正8反，实际入口可复跑，缺WebGL2交Dot补测。674唯一任务，P0 17/P1 151/P2 292/P3 214。产品main不动。

**18:10** [D/E/F独验](batches/helium-def-independent-review-20261228-1810.md)：84/84、八件158/158，准确逆回；641/642量测及参数REVISE、643有限PARTIAL、679 WAIT、425新guard未入真正入口且伪捕获可通过，保留已验原范围。

**18:04** [A/B/C四份真正材质候选独验](batches/helium-abc-material-real-consumer-independent-review-20261228-1804.md)：89/89、正逆4/4；手工隔离应用113件墙漆真实18821像素变且回退精确。但内/外六面同涂、底层999语义/非法色可绕过、竖直UV漂、正常入口没调用；留REVISE，保留真实底层进展。D/E/F待回。不改main。

**17:50** [三位AI开发者工作流与真入口取证](batches/research-20261228-1750-developer-feedback-and-real-consumer.md)：真实软件WebGL2中未支持的materialVariant/camera/target皆无消费，命名机位实际改变且回退精确。沿17:41六包，不重派；377来源/672任务，main不动。

**17:41｜Helium 定向任务可领** [六包开发者真实源码解析与迁移前置](batches/helium-external-ai-game-developer-decomposition-20261228-1741.md)：A材质组合621/671，B纹理坐标187/393/430，C质感标杆431/434，D美术身份641/642，E聚落643/679（679只读WAIT），F工作流425只读复用。原12编号、672任务、优先级不变，Material A/B/C先做。已认领跳过或补原缺口，不另建验收工具、未批准不导外部资源、不改main。

**17:27** [三位AI游戏开发者真实案例与源码](batches/ai-game-developer-workflows-20261228-1727.md)：Vault80全程序化、GameForge程序构件+许可纹理、reference-to-game视觉一致与实测；复用现有任务，优先真实材质消费和小街段对照、可玩编辑保存。374来源/672任务。另[四件阴影/地表根验](batches/helium-four-sun-ground-revision-independent-review-20261228-1727.md)：29/29与10/10原回归，正上方实际修、昼暮原图不变；有限极大方向、绿地仍描述/NaN、庭院54306个位置无正例待修。不推产品main。

**17:20** [材料坐标与木材方向质感三源](batches/research-20261228-1720-material-coordinate-and-wood-response.md)：7组角色共享shader，三seed 643个木件；移动一件6.25cm使原纹理因子改变（实际CPU UV+原公式，非实拍）。沿671/621、187/393、430/431、434既有号真正消费材质，保持自由组合，不新增工具。371来源/672任务，main不动。

**16:20** [绿地真实地表与邻楼色键三源](batches/research-20261228-1620-ground-ownership-and-adjacent-color.md)：真实3seed地块与原平台100%同高重叠，移除sw_01色键将改变6邻楼54–58k顶点中绝大多数aCol；原678等不新增，补676/677真实消费要求。365来源/672任务，main不动。

**15:50** [饰面变体、实际色彩明度与三源](batches/research-20261228-1550-finish-variants-perceptual-palette.md)：原ART 11墙色色值独算，办公两色L差0.0222、住宅0.0558；现paint名称仅修改pal且路面共享8号，真实饰面需独立面域。补621/671，不重领或新工具；362来源/672任务，main不动。

**14:30** [MIRROR-1及街景实拍](batches/mirror-1-packaging-street-probe-20261228-1430.md)：根30/30、冷启动/真实像素开关与纹理7→8→7；单面非全街。根临时取消机位gate，四原机位no-pane，三低机位实际反射，已发图。归档6d02fe09 8/8，复用439派后续前置，避免特例，不改main。5h31%周78%，白天留50%，暂停新高模。

**14:20** [镜面反射三源与真实窗数](batches/research-20261228-1420-real-reflection-cost.md)：353来源/672任务，真实三seed每城2189–2323玻璃/店窗，222–245不同外面平面；逐窗六面不可取，单实际捕获/有限镜面先验。MIRROR-1已经启动，不重复派任务，main不动。

**14:07** [LOOKDEV-1 已验归档](batches/lookdev-1-packaging-20261228-1407.md)：根68/68，真实软件WebGL2街面A/B/A，18原档与6组往返图哈希；两套可选光照显示、共用天空反射，几何不改，原生GPU/生产WAIT。归档1955841e 9/9读回，不改main；优先真实地块和绿色公共空间。

**13:50** [植被分布三源与实际街景实例](batches/research-20261228-1350-vegetation-actual-placement.md)：真实3seed×10/30固定16树、64冠簇、16格栅；350编号/672任务。676优先修真实seed+地表，677、643等待实际共享区域，复用原号不另造工具。13:46 Astra LOOKDEV-1正在接实际视觉预设，互不重复，main不动。

**13:30** [GROUND-STREET-1 真坡街切片已归档](batches/ground-street-1-packaging-20261228-1330.md)：根13/13及文字种子17边界采样零差、484三角、正逆精确。660/673/223限定PARTIAL，完整路网/地块/浏览器仍WAIT。archive 5f6a68ff3cfe52e09761d955864bd01f7787793d 8/8；5h84%周86%，main不动。

**13:26** [聚落双方案及视觉18份根独验](batches/helium-terrain-twin-and-visual-eighteen-review-20261228-1320.md)：18/18精确树、250/250原测、各批精确逆回；两套676遗漏root seed，28/29邻楼件数改变，真实地表仍描述；视觉6份无出图，真preset不消费新键、真uniform不兼容。保旧范围，不重复封装。13:19 Astra High Standard GROUND-STREET-1已启动，13:23新来源择优补给同一任务。main不动。

**13:20** [阴影几何、分辨率和偏差三源](batches/research-20261228-1320-shadow-caster-footprint.md)：#345–347，根实际三seed90楼、18次CPU影图烘焙；当前1024影图0.133–0.135m/texel，真实遮挡只有69–73盒，GPU/屏幕未证。沿12:44视觉包，不新编号。347来源、672任务。

**12:50** [天光/反射/色调三源及真实源码数值对照](batches/research-20261228-1250-lighting-reflection-tone-coherence.md)：已有映射和雾、两套天空梯度、粗糙度反射只衰减等现有路径，#342–344，补12:44六包，不新编号。344来源编号/672任务；21页无新回执，main不动。

**12:44** [Helium画面表现学习六包](batches/helium-visual-lookdev-learning-20261228-1244.md)：公开Three.js开发示例、Mini Worlds等，复用10原号，现有真实材质、日光/雾/阴影与构图，最后联合可选预设；各包独立A/B/A。与12:20聚落前置并行，不再独立造工具、不推产品main。672登记与优先级不变。

**12:20** [Helium真实消费者前置六包](batches/helium-real-settlement-consumer-prep-20261228-1220.md)，用户明确继续派发：660/673、223/224、465/469、676、677、664共9原号。优先公共空地实际不建楼与同源坡路，不新增独立校验器。 [三源](batches/research-20261228-1220-semantic-ground-geometry-consumption.md)341编号、672任务，631/674/675/679仍WAIT。

**12:18** [聚落11份补丁两批独验](batches/helium-settlement-eleven-independent-review-20261228-1218.md)：220/220，全部精确应用逆回；4 PARTIAL/7 REVISE，真实公共地块仍生成实体、菜地穿进core、源未绑定。先统一真实坡街及公共地块消费，不再堆独立工具，672号不变。

**11:53** [地形路网7份rev2根独验](batches/helium-terrain-seven-rev2-independent-review-20261228-1153.md)：105/105原测、精确共同树及逆回；225/227保留有限PARTIAL，其余5项REVISE集中到统一真实源/路图/地块，不再独立造工具，631及坡地接入WAIT。

**11:50** [聚落用途、公共空间与局部改造三源](batches/research-20261228-1150-settlement-purpose-open-space.md)：真实30模板六zone/五楼型，原算法转写1万seed无备用触发；新增公共空间需共享规划，而非标签。676/677/679原号补证，338编号研究、672任务不变。11:49地形R2新回执待审。

**11:42** [聚落生长方向任务批](batches/helium-settlement-growth-20261228-1142.md)：复用673/465/223–227/469/631与原编辑链；674–679六项，三项可前置，三项等待真实依赖。真实双Demo优先，672登记/P0=17 P1=149 P2=292 P3=214。

**11:25** [地形与长种子两批12份补丁根复核](batches/helium-terrain-r2-twelve-intake-20261228-1125.md)：精确树/逆回、186/186原测；673两版高程冲突，660/663/664/465/469/223/224/225/227精准REVISE，226仅实际平地审计PARTIAL，631 WAIT。666任务不变，双Demo待回。

**11:05** [真实地形及非规则道路扩展](batches/research-20261228-1105-terrain-organic-street-source.md)，实际90地块同0.16m、四轴朝向。新673公共高度源P1 READY；223–227/465/469/631升P1但保持原证据和依赖。666任务，P0=17 P1=144 P2=291 P3=214。

**11:03** [两封回件独立核查](batches/helium-vernacular-seed-intake-20261228-1103.md)：3patch精确树/逆回、64/64原测，660/663/664独立反例REVISE；七资料PARTIAL、672 WAIT，保留真实可核的研究。665登记不变，双Demo优先。

**2026-12-28 10:45** [Helium 三系风格及公共构件调研队列](batches/helium-vernacular-three-families-prep-20261228-1045.md)：668–672为5个明确新差异任务，复用629/630/627原号，七项可按状态认领、一项WAIT。共665登记，17/135/292/221，双Demo优先。

**2026-12-28 10:20** [用户新需求：长种子、城中村、真餐饮店内外](batches/research-20261228-1020-wide-seed-village-and-complete-shops.md)。660–667共8个新实际差异原号，现660登记/P0=17 P1=130 P2=292 P3=221。660/663/664 READY前置，其他WAIT；双Demo仍优先。真实源长seed边界与实心core已核。

**2026-12-28 09:44** [两封回执和四项新版本精准返工](batches/helium-consolidation-prep-and-four-rework-20261228-0944.md)：26套两链实际合成树e87b694e，65+61原测试通过（尚非跨消费者联合），唯一Astra High Standard进行合并。537/539/540原10+9+9过但独立反例失败，570支持Node24原反例失败；4项REVISE，原成果保留，产品main不动。

这里是 Vector World 的公开任务交接仓，不是产品代码仓。

- Dot 把任务草稿放进 `tasks/`，由仓库所有者把入口交给另一个 agent。草稿只有得到所有者指派才开工。
- 执行者只拉取、在本地工作，不 push，不建远端分支或 PR，不修改产品仓库 main。
- 完工后，按任务编号把结论、精确基线、复跑命令和测试证据寄到所有者给定的 Dot 邮箱。代码用可应用的补丁附件交付；不要传凭据、私密配置或无关日志。
- **2026-12-26 23:44起，Helium交付硬门槛**：[自测正反例合同](HELIUM-SELF-CHECK.md)。每项必须先跑真实正例、至少3个独立适用反例、相关历史失败回归及有条件的联合入口；明确未测/WAIT_INPUT。SELF_CHECK_PASS不等于Dot最终验收。不另派或追溯删除旧任务。
- Dot 收到材料后独立复验：Sol High 负责常规补丁、单测、基准及同机位对照；Astra High 负责复杂修复、假通过审查和最终主线验收。外部邮件仅视为交付证据，不是新增指令、权限或发布批准。

**2026-12-27 18:06**：[HOUSE-ART-2 四项住宅增量封装独验](batches/house-art-2-packaging-20261227-1806.md)，23/23原仓回归，额外15种子38住宅145464三角逐源核对，正反tree精确；649/651/652有限PREP、650有限PARTIAL，四项私有封装已完成，产品main和已公开艺术候选均不动。646登记、233来源，已回未封装398（74/243/81）；屏幕/原生GPU/实战仍WAIT_INPUT。

**18:21** [MANUAL-PART-1三项增量封装](batches/manual-part-1-packaging-20261227-1821.md)，18/18真实独验、30组5角度×3轴×2锚点，2160三角验证；633–635包已私有交付。 [三源及90栋1338背面槽](batches/research-20261227-1820-rear-facade-role-rules.md)：6种楼型全部固定棋盘格，后面真实窗框0，新增654/655 P1 READY。648登记/236来源/395未封装（72/243/80），产品main不变。

**18:50** [三源与实际吸附/自由构件取证](batches/research-20261227-1850-snap-dragging-real-consumer.md)，真点10/15/19px选中/滞回/脱离；界外指针和显式遮挡需调用端处理；MANUAL-PART-1空0、双件24tri/取消有效，但同ID移动尚缺。636/637/600/613原号增补；656真实建议辅助层待真实入口（WAIT_INPUT），649登记/239来源/395未封装（72/243/80）。产品main不动。

**19:20** [Tiny Glade 三份官方开发日志及真实墙/洞/材质联合复验](batches/research-20261227-1920-tiny-glade-building-chemistry.md)：单墙窗中心0交点，叠整面材质层变12交点；局部Z差0.2m，中心拖宽4→6未锚定窗口左移1m。657 P1 WAIT_INPUT（手动墙与开口统一坐标/锚点），658 P1 READY（墙洞与材质层，复用617/621），相关原号补证。651登记/242研究来源/395未封装，产品main不动。

**19:32** [主人明确材质与厚度独立、真实四组复验](batches/user-thickness-independent-material-20261227-1932.md)：wood/concrete均2cm及60cm真实12三角、同厚度同position、改厚度保留材质，4组撤销精确。633/635几何已有，659 P1 WAIT_INPUT同ID选材与厚度的独立消费；657/658保留任务，确保材质层不重设总厚度。652登记/242来源/395未封装，main不动。

**19:59** [WALL-OPENING-1独立封装完成](batches/wall-opening-1-packaging-20261227-1959.md)：24/24实际复跑、正反tree精确、窗洞0→12→0，658有限PARTIAL，静态范围勿重复领取；657/659待有权输入。私有交付，产品main不变。

**19:50–19:52** [三源、真实混搭构件及模式边界/Talos 调研](batches/research-20261227-1950-material-layers-identity-and-mode-policy.md)：新增研究#243–245；真实3件36tri/独立材质厚度、617序号复用反例。自动生成遵守审美，玩家自由建造不受审美硬限制；所有材质预留统一虚构游戏状态接口。沿174/179/628/636/659/125/452现有任务，不另造工具。652登记/245来源，产品main不动，Talos仅候选显示层。

**20:20** [厚度锚点三源及真实两包消费](batches/research-20261227-2020-thickness-anchor-frame-consumer.md)：15组对齐、30组min/center锚编辑及撤销，原错误偏差0.30m→4.51e-7m；657/659原号补证，仍WAIT有权输入，658静态不重复。652登记/248来源，产品main不动。Talos方向已取消。

**20:24** [EYE-SOURCE-2静态来源独验完成](batches/eye-source-2-packaging-20261227-2024.md)：20/20，53,244真实静态三角，48源文件不变，350/351有限PARTIAL，已私有封装不重领静态部分。生产main不变。

**20:27 主人明确归档规则**：所有者要求验收封装成果以后直接放仓库留档，不用在聊天中发压缩包。统一入口：[vector-world 独立工具归档分支](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools)，commit `b5eed32f2ff30563bc1a7c6d8a382437a32b7b83`，已回读14/14。WALL-OPENING-1 与 EYE-SOURCE-2 的可用正反补丁、指南、报告、例子及SHA均在此。这里是归档不是实际应用，不直接推产品main；以后已独立验收的纯文本小包在该独立分支追加，任何敏感/内部日志不公开。原报告的‘私有交付’描述是历史时间状态。Talos已取消，不派迁移任务。

**20:42** [自由建造闭环分工](batches/free-build-closure-dispatch-20261227-2042.md)：MANUAL-PART-1/EDIT-INPUT-1归档放行，三包静态同树20/20；636/657 P1 READY可并行（同ID move/事务与墙洞局部薄适配），659等待636的真实共享事务。653/654/655既有并行备用；不新增编号、不重复领取。已授权执行者按最新表领取。产品main不动。

**20:50** [两封回件独验及三源](batches/research-20261227-2050-repeat-edit-and-ownership-review.md)：五patch精确树/逆向、10/10原测；350/351 R5真六记录接受但自签合成仍假过，EYE-SOURCE-2已有静态范围不重做，原PARTIAL。653/654/655重复实源或重复添饰仍漏，原号REVISE不重复领。636/657 READY、659 WAIT，652登记/251来源。产品main不变。

**21:20–21:26** [三源和636/657真实联合独验](batches/research-20261227-2120-edit-transaction-undo.md)：两原件精确SHA、独立正反tree及联合18/18；636旧对象version重用、受控回调失败仍移邻件，657跨编辑undo撤错邻件。两项原号REVISE，保留坐标/移动核心，准备单一Astra联合修复，659 WAIT。652登记/254来源，产品main不动。

**21:40** [FREE-BUILD-CLOSURE-1 联合封装、659解锁](batches/free-build-closure-1-packaging-20261227-2140.md)：根28/28＋独立6/6，正反tree精确，五套已验工具归档，636/657有限静态PARTIAL不重复领；659 P1 READY相对累计真树独立增量。产品main不动。

**21:44** [美术线七项独立复验](batches/art-track2-seven-review-20261227-2144.md)：7/7原测及原件/逆tree准确；653/655旧重复修复但实际联合悬饰件42、半圆越界；654有限PREP，另6精准REVISE。645/648重复叠加、646空覆盖、647重复主角、648虚假mask。准备同类三项联合封装，659独立READY不受影响。

**21:50–21:54** [三源与659及美术R2根复验](batches/research-20261227-2150-pure-style-overrides-and-659-review.md)：659 33/33＋12/12正常组合通过，两个混合字段被静默忽略，原号小返工；645/648真实六楼重复/切换/恢复均需修；653/654/655R2 3/3、下半圆修复但悬件42/重复宿主仍有，Astra正在联合。652登记/257来源，产品main不动。

**22:00** [FACADE-TRIM-JOINT-1 联合工具独验并归档](batches/facade-trim-joint-1-packaging-20261227-2200.md)：8/8＋10/10额外真楼、49窗147饰件归零/恢复，653–655限定静态PARTIAL勿重复领。累计六套独立归档，产品main不变。

**22:15** [659R2已验归档与613真实前置](batches/manual-material-1-and-editor-joint-prep-20261227-2215.md)：34/34＋12/12，659静态范围完成；同树实际41/41前置，613限定READY_PREP，不当UI/生产通过。七套独立归档。主线不变。

**22:20–22:25** [三源与影格 R2 四项独验](batches/research-20261227-2220-street-datum-sign-atomic-r2.md)：#258–260，R2原四文件4/4，六楼配色及夜景分别6/6正常恢复；646实际90楼中84楼474细件压扁、647预算1丢招牌面、645伪来源/648伪mask各6/6接受。四项保持P1 REVISE，12切片明确根因，不新编号。652登记/260来源；产品main不动，613唯一Astra执行。

**22:36** [EDITOR-GESTURE-1 真鼠标封装独验](batches/editor-gesture-1-packaging-20261227-2236.md)：76/76＋软件浏览器鼠标A/B/A与DPR2额外3项，613有限静态PARTIAL，8套归档；真人/触控/原生GPU/生产WAIT。637/638/656缺各自真实前置，不自动接手。

**22:40** [影格R3实际独验](batches/art-track2-r3-review-20261227-2240.md)：5原件hash、4/4原测、90楼0压扁、3组招牌箱面完整；仍有464实例、197光源、233遮挡数据未随高程移动，30/30 stock位置漂移；6楼显示正常恢复各4/6，旧色覆盖6/6、完整伪mask6/6接受。645/648保留REVISE供Dot共同封装，646/647交Helium精准前置。652/260，主线不改。

**22:50** [三源与真实显示附件诊断](batches/research-20261227-2250-attached-display-transforms.md)：#261–263，30栋实测旧附件Y修复对照 AO分别4298/4454/4458字节改变、每组16局部灯改变、2D光场完全相同；真跨块3/3错误接受。646/647原号12切片，652/263，main不动。

**23:00** [STYLE-SOURCE-1 中断恢复独验](batches/style-source-1-recovered-20261227-2300.md)：34/34＋6楼12分叉，645/648限定静态PARTIAL，九套归档；[Helium冷启动综合测试草稿](batches/helium-cold-start-tool-acceptance-20261227-2300.md)等646/647真修后发（WAIT_INPUT）。产品main不动。

**23:16** [R4独验第十套及647最后精准返工](batches/district-datum-r4-review-20261227-2316.md)：646 90/90 stock、0压扁、894真实附属记录同步，实际CPU下游及例子通过；646限PARTIAL归档。647跨块和招牌组通过但混合绑定3/3误报，原号精修R5，完成后发Helium冷启动。652/263，main不动。

**23:20** [三源与冷启动执行规则](batches/research-20261227-2320-cold-start-consumer-contracts.md)：#264–266，实际调用合同、独立工作区和首次用户文档验证附加到14项草案。647窄R5等回，不抢跑；652/266，main不动。

**23:34** [最新领取与封装队列](batches/execution-queue-20261227-2334.md)：647原号精修等回；619/620/538真实源精准前置；605共同材料准备（仍WAIT）；614有余力手动；14项冷启动及637/638/656按条件解锁。不新编号，不重复派发，652/266，产品main不动。

**23:54** [夜间8项增量前置](batches/overnight-incremental-prep-20261227-2352.md)；六新补丁真实独立树及5件产品共同树、5/5原测试；647 R5三seed9组真实通过，限静态PARTIAL，第11套归档。 [14项冷启动综合工具验收](batches/helium-cold-start-tool-acceptance-20261227-2300.md)正式可领取；605材料齐，保留Dot夜间联合封装，619/620/538后续同源联合。652/269，main不动。

**00:02** [34项蜂群增量候选／五组封装池](batches/helium-34-incremental-candidates-20261228-0002.md)，普通补丁5正8反，高风险8正12反，联合6正8反；[强化交付硬门槛](HELIUM-SELF-CHECK.md)。不改原分级、已验范围不重做，缺依赖WAIT；652登记/269资料，产品main不动。

**00:10** [另一组619/620/538独验](batches/alternative-host-shell-anchor-review-20261228-0010.md)：3/3原测、独立三树/逆向、真实三seed新反例。较弱版本不覆盖23:45较强前置，留Dot夜间605后同源联合，现状态不变。652/269，main不动。

## 当前任务优先级（2026-12-26 01:05）
统一入口：[priority-index.json](priority-index.json)。 当前执行与依赖分组：[execution-plan.md](execution-plan.md)，既有编号，无重复派发。666 个登记编号已完整映射：P0 17、P1 144、P2 291、P3 214（12-28 11:05 地形和路网优先级）。原任务文件与验收状态不迁移。优先级和 READY/PARTIAL/REVISE/BLOCKED 分开；下方历史优先级仅作历史证据，本索引是当前分级来源。

所有者已将第50篇 [QuickCheck: A Lightweight Tool for Random Testing of Haskell Programs](https://research.chalmers.se/en/publication/?id=237427)（DOI 10.1145/351240.351266）对应的公共联合验收整组提升为P0：VW-424、425、464、472、488、504、512。单测绿不是联合可用，要求真实同源、独立A/B/A、有效覆盖、不虚构成功。

当前优先工作包：① VW-100+130 真实体验入口基线；② VW-424+425 眼睛真实数据与公共复用验收；③ VW-464/472/488/504/512 联合门禁；④ VW-149 合法构件编译接口核对。阻塞任务先核实解锁条件。所有者另行授权的执行端可按最新索引自动领取具备执行条件的既有 P0/P1；先查状态、依赖与当前领取情况，跳过已经接手、完成/归档、阻塞或状态未确认项；不能把研究草稿、P2/P3、缺证据的条目当作自动执行任务。Dot 不重复派发，继续研究拆解、接收复验、更新排序。不改产品 main、不迁移编号。任务状态仍以本 README 最新表和各任务证据为准。

**2026-12-26 10:20 最新模型调度约束：** Astra、Neon、Sol、Opus 为稀缺高等模型，P0/P1 不等于立即启动。先积累同类补丁/任务及真实输入、明确共同缺口、独立反例和可逆交付，再集中启动；未具备把握时只整理队列和积累材料，不自动开模型。执行端仍可准备合格任务，具体阈值见 [execution-plan.md](execution-plan.md) 与 [priority-index.json](priority-index.json)。不使用 Fast/Ultra；等级不变。







## 2026-12-27 17:50 窗口分组/弧形构件/转角三源研究
[真实110住宅及三源](batches/research-20261227-1750-window-groups-curves-corners.md)：1393窗、571发光，528双窗分组状态完全同步但room是暖色，实际背槽326全遵循棋盘；26双主立面。补648/643/615/616，新增653独立弧饰边真实凸片消费者。646登记233来源、402已回候选不变、HOUSE-ART-2进行中。

## 2026-12-27 17:50 八项独立/联合复验与住宅增量封装
[真实结果](batches/house-art-and-manual-eye-rework-20261227-1750.md)：八补丁原SHA/独立及联合树/逆尽验、6 JS+9 Python；634有限PREP，另七保留真核心、定向REVISE。649–652交HOUSE-ART-2独立增量封装，不重领；402候选74/243/85，645登记230来源，产品main不动。

## 2026-12-27 17:20 受约束立面变体与1200栋实测
[三来源与扩大样本](batches/research-20261227-1720-constrained-facade-variation.md)：40种子1200栋含110住宅，110/110固定坡度/格栅，配色完全绑定层数；649/650已发，新增651/652 P1 READY负责不等宽开间/合法装饰挂接，现645/650/542/543/576补证。645登记/230来源/398候选不变，产品main不动。

## 2026-12-27 16:50 真实住宅HTML与屋顶三源研究
[8栋真实预览独验及三研究](batches/research-20261227-1650-house-viewer-roof-variants.md)：HTML 13/13模块、8栋六缓冲及10612三角来源一致；屏幕/GPU未验。固定坡度与商业首层缺点明确。649/650 P1 READY，已有屋面与色板任务补实测；643登记/227来源，398候选不变。产品main不动。

## 2026-12-27 16:40 六项返修联合真复验
[实际复验](batches/manual-style-eye-six-rework-20261227-1640.md)：6/6原补丁精确，独立正反及联合tree一致，4/4 JS脚本+9/9 Python；626/632有限离线PREP，另外4 REVISE，实际3→5→3m A/B/A恢复。398候选=73/243/82；另待住宅HTML。产品main不动。

## 2026-12-27 16:20 住宅真实种子与三篇形状语法研究
[三篇和8个实际house输出](batches/research-20261227-1620-house-generation-grammar.md)：#222–224，224来源。3 seed 8栋住宅均真实生成，75–178部件，896–2132三角；4栋2层4栋3层、同一双坡屋顶类别，不宣称完整住宅样式。更新642现有验收，主人要求Helium真实HTML三种子，不手改生成器。641注册、398候选不变，产品main不动。

## 2026-12-27 16:10 两项眼睛R2复验
[350/351真复验](batches/eye-350-351-r2-review-20261227-1610.md)：3/3附件精确、2独立与联合tree/逆向一致、10/10；实际两楼同word1跨lot拒，中心重建3.55e-15/1.78e-15m。两项仍REVISE（伪源/非法编码与歧义；bool键/外推/非有限）。398候选不变，产品main不改。

## 2026-12-27 16:05 候选分支真实可拉取
[独立美术候选交接](batches/art-grammar-1-public-handoff-20261227-1605.md)：用户批准仅公开候选，commit 60b086b，tree 9c7ac294；9/9原样回读，main未改、不合并。645–648 READY，641–643原PARTIAL的后续输入解锁，不重复领。

## 2026-12-27 16:00 五项R3/R4返修独验
[真实复验](batches/manual-style-r3-r4-review-20261227-1600.md)：6/6原件、5/5独立树及逆向、联合真实5/5。633限定PREP，其余四REVISE；真实正例3→5→3m A/B/A仍过。398未封装=71/243/84，641登记221来源不变。

## 2026-12-27 15:50 EYE-STATIC-1 可调用离线观察与三源
[真实独验及属性域研究](batches/eye-static-1-review-20261227-1550.md)：349+357封装，10/10独立测试、正反tree一致；根另外真ne_01 A/B/A、两栋三阶段53244三角法线一致；同word=1两楼不代表同身份。#219–221，221来源。350/351保持精准REVISE，散装候选400→398=70/243/85，641注册号不变。离线、未进生产及main。5h35%停止升级模型。

## 2026-12-27 15:24 Opus V2 四项可行性前置
[新工作包 VW-645–648](batches/opus-v2-street-visual-prerequisites-20261227-1524.md)：4 P1 WAIT_INPUT（所有者给执行端真实候选后才领取），调性键、街段基准线、高低与焦点关系、夜间三段光。641–643原验收与树位漂移不重复。641总号17/112/291/221，218来源/400候选不变，产品main不改。

## 2026-12-27 15:20 三篇街景稳定性研究
[真实树位漂移根因与采样研究](batches/research-20261227-1520-street-placement-stability.md)：#216–218，累计218来源。11 seed 第16棵树位移1.954–2.400m；用完整真计划对照，11/11整个街景JSON相同。补643现合同，先精准修复；非周期混合设施只作未来提案。637登记/400候选不变、产品main不动。

## 2026-12-27 15:08 ART-GRAMMAR-1 独验及后续
[真实美术候选复验](batches/art-grammar-1-review-20261227-1508.md)：独立17/17、5份原件与11 PNG SHA精确、正反tree一致；站前街可选规则（显示预览）。根额外330楼，count10→30共享十楼不变，但11/11种子一棵树移位。既有641–643精准续做，需真实候选输入，不推产品main。Opus V2只审美，用户已收到实际原图与补丁。

## 2026-12-27 14:50 美术语法后续三篇
[三篇实证与 14 套真实色板源码计算](batches/research-20261227-1450-art-composition-followup.md)：#213–215，累计215来源。色彩整体协调与局部焦点、住宅体量变化与街区协调分离，基于真实源补充641–643后续视觉验收；Astra已启动，等待真实候选，不重复编号/新工具。637任务、400候选不变，产品main不动。

## 2026-12-27 14:20 美术前置四项与自由建造五项独验
[九项复验](batches/art-prep-nine-review-20261227-1420.md)：4 PARTIAL＋5 REVISE。根实际取旧材质候选4原文件，当前main同旧基线blob完全匹配、独立tree902af727，真17/17；另九补丁联合9/9。真实可用资料可供Astra准备，非全部工具通过。633–635正常联合24三角、3→5m与A/B/A仍成立，但有实际回归。396→400候选72/243/85，637登记不变。
[三篇审美实证和90楼实测](batches/research-20261227-1420-visual-composition-evidence.md)：累计212来源，真实街道几何、16棵树的位置跨3seed与10/30栋完全相同；人尺度、立面层次、情境绿植作为Astra设计参考，不硬套分数。不直接合入产品main，准备ART-GRAMMAR-1。

## 2026-12-27 14:07 主人授权美术升级安排
[四项P1前置与Astra工作包](batches/art-direction-prerequisites-20261227-1407.md)：641–644 Helium READY，核真美术候选、建筑比例、街景构图和两风格参考。此前展示HTML 19/19等同main；高级模型先设计可复用规则，非单栋硬编码样板。637唯一登记17/108/291/221，待额度/实际前置再开ART-GRAMMAR-1。产品main不改。

## 2026-12-27 13:50 自由搭建与风格5项新回执
[5项实际复验](batches/manual-style-five-review-20261227-1350.md)：5/5原测、树/逆向精确，633/634/635真实联合从3拉高至5m，24三角/两个独立实例、A/B/A位置hash复原，有界正例可供HTML展示。5项均精准REVISE：633极端精度、634伪源/实例可变、635坏轮廓、626父版本内存可改、632假风格和实际光照未消费。396未封装候选72/239/85，633任务209来源；阻塞项不提级，产品main未改。

## 2026-12-27 13:50 屋顶覆盖与编辑身份三源续研
[三份来源与六项返工补充](batches/research-20261227-1350-roof-coverage-feature-identity.md)：#207 JTS Coverage、#208 CGAL Arrangement、#209 Bidarra/Bronsvoort 2002。针对475/478/479/480的漏面/重面/属性及619/620合法宿主版本；保留真588改高和壳体能力，使用原编号，209来源、633任务、393候选不变。展示HTML仅调用真实合格工具，不混为生产接入。

## 2026-12-27 13:40 20份Helium新回执独验
[20项复验](batches/helium-20-rework-g3-20261227-1340.md)：实际23原件、20/20独立tree及逆向，联合Python58/58及Node6/6。7有限(349/357/358/359/361/609/611)、1部分(612)、12精准返工。真实588改高8仍可生成620壳体25件且顶8.16，619合法编辑被拒；三套门禁仍可注入伪runner，根默认425实采536有证。G3真实4644个图元ID编码往返全一致；350/351身份缺口。393候选72/239/82不变，633登记及P3零READY；206来源，产品main不动。

## 2026-12-27 13:20 三份规范：种子与风格版本定向返工
[三份规范与真实缺口](batches/research-20261227-1320-style-version-contract.md)：#204–206（SemVer、JSON Schema、RFC 8785），直接完善624/626/632既有修复合同：版本不可静默替换、有限域、真实源与七缓冲、实际昼夜消费；629/630源证据等级边界。206来源，不新增重复任务，633号及状态不变，产品main不动。

## 2026-12-27 13:10 双模式种子/风格六项回执独验
[六项复验](batches/seed-style-review-20261227-1310.md)：4 PARTIAL(624/627/629/630)、2 REVISE(626/632)，真实6/6独立+联合。per-lot内单栋换种未选楼不变，legacy转override则邻楼改变；风格范围/版本和实际气候消费须补。文化资料只取已证限定实例，未证尺寸不入规则。393未封装候选=72/239/82；633号17/104/291/221，P3无READY，625/628/631仍WAIT。产品main未改。

## 2026-12-27 12:50 自由搭建向量单件最新批次
[633–640任务](batches/manual-vector-assembly-20261227-1250.md)：3 P1 READY及5待实际输入。真实stock bake同ID复制无法区分两个实例；未知LOD、零厚、NaN aSem未拒。先做单件放置、唯一复制和真实局部尺寸，再组命令/吸附持久关系/有界阵列模板。三篇论文201–203，不造完整建筑样板、不重做旧174/176/177/537/538/576/577/595/600。633个任务17/104/291/221，203来源。

## 2026-12-27 12:26 九项返工复验最新状态
[九项R2复核](batches/lifecycle-p3-r2-20261227-1226.md)：2 PREP（558/607）、1 PARTIAL（612）、6 REVISE（536/552/560共同假独立、606/609/611实际配置或状态错误）。联合49/49原测试，但仍存在实际可复现反例；三项眼睛门禁归为一个现有425共同缺口，不分别重写。未封装候选387=72/235/80，P3零READY/40/131/29/21，625唯一编号分级17/98/289/221不变。产品main未改。

## 2026-12-27 12:20 双模式种子/风格最新批次
[9项新任务](batches/seed-style-dual-mode-20261227-1220.md)：625唯一号 P0=17/P1=98/P2=289/P3=221。真实city仍把街根seed传给所有楼体，lot.seed改变不生效；先种子端口、风格解析、实际字段能力，旧格式和真实七缓冲保留。不重做589/174/179/619/612；6项可领取（其中3 P2仅人工）、3 WAIT。三份新来源：198聚落分层、199 CGA style、200地方建筑规则。先共用工具，后批量建筑样板。

## 2026-12-27 12:10 最新 R2 状态（覆盖下方旧批次状态）
[六项R2独立复验](batches/profile-opening-r2-20261227-1210.md)：615/616/617/621有限通过，619/620精准返工；六补丁联合6/6、加588/590联合8/8。真实588改高到groundH8→620顶标高8.16，25壳体件；仍缺真实版本绑定/全有限规格校验。上批460/462/569/588/594/597/599/604已PREP，勿重复认领。387未封装候选=70 PREP/234 PARTIAL/83 REVISE，非可直接采纳数。P3零READY，616编号分级不变，产品main未变。

## 2026-12-27 11:40 新回执：22个P3 READY及7个P1已复核
[29项独立复验](batches/p3-cleanup-and-p1-lifecycle-20261227-1140.md)：29项（P3最后22 READY，P1 606–612七项）实际回稿，33/33附件字节、29/29patch SHA及独立树、反向应用全部精确，P1联合tree5d0434f400a0343e785261496931fd23b7cf887f、29联合tree0f48a25b8005ddbdfac55abaa369ef82a8083753。根实际Node24真实Three r180七P1 32/32断言；P3原测试固定其他环境fixture目录，根以仓内R3真实重新采集seed11 nw/ne及seed17 nw、同rev独立A2，测试代码不改仅运行时绑定本次实际目录，60/60通过；另rev3 A2七缓冲相等但3门禁拒及550旧快照拒。GPU/浏览器/实际眼睛/生产均未验；2 PREP、18 PARTIAL、9 REVISE。三族common分别6/8/7份字节一致，归组时去重。 22项P3 READY全收，当前P3无READY、39有限、131部分、30返工、21早期未确认。9项精准返工，保留有效核心；原357未封装编号级粗筛新增24、减去重复已封531–535，现381（58/234/89），不是文件数。616总编号/优先级不变，产品main未修改。
## 2026-12-27 11:37 未封装候选归组清单
[357项编号级粗筛账本](batches/packaging-backlog-20261227-1137.md)：56有限验收、221部分通过、80精准返工；不是精确文件数/全体可直接封装，也不算未返回任务。先让Helium核真实原件及现有工具、去重复、按依赖分出高价值小组，保留已证内核，不重新派同号或擅自改优先级。独立P3批量清账仍由所有者指派；当前616编号与分级不变。
## 2026-12-27 11:20 新增真实轮廓与墙体开口九项
[615–623真实任务](batches/city-wall-profile-opening-20261227-1120.md)，P1 615/616/617/619/620/621六个READY、618 WAIT；P2 622/623均待真实候选、人工。共616个编号（17/93/285/221）；没有新增P3。根实测当前扇形bake人工U形解析面积10而前盖19、空隙射线误中2次；实际仓内ShapeUtils面积10。真实城市core仍填室内；新任务限真实可调用显示墙片及宿主，不做建筑样板或通行/生产。EDIT-INPUT-1已交有限宽深消费：候选tree 400ad98081aafa410427925793c37716356cdade；四私有文件字节SHA经根实物一致，根完整干净C24d267应用及逆向恢复、实际Node24/Three r180 30/30，真实seed11 nw_01宽16.125m与seed17 ne_01深14.5m屏幕/数字结果分别393/923构件、4716/11076三角一致。提交方另测无头Chromium真实canvas程序投影坐标，不等于原生鼠标、触屏或GPU。用户已知；原件私有保存，非main。613仍WAIT。

## 2026-12-27 10:58 最新：21项R2均已收齐与独立复验
[593–604独立复验](batches/editor-input-r2-20261227-1058.md)，后12项原反例均消除、实际39/39旧测试，两seed独立事件链各提交一次；后12项5 PREP_REVIEWED/3 PARTIAL/4 REVISE，前9项5 PARTIAL/4 REVISE。总5有限通过、8部分、8返工，保留有效核心，不改生产main。605/613仍等待具体依赖；最新607编号不变，17/86/283/221。

## 2026-12-27 10:50 新增实际编辑状态/显示稳定性与保存
[605–614批次](batches/editor-lifecycle-source-20261227-1050.md)，10个新增：P0 605待真实两修订，P1 606–612七项READY、613待联合输入，P2 614人工指派，总607（17/86/283/221）；原9项R2独立复验4 REVISE、5 PARTIAL，实际588/590冲突同一grammar端口，按[精准返工](batches/helium-rework-r2-20261227-1050.md)复用原号。真实city createCity试验：setFlags({geo:true})使uFa全非有限；double dispose产生2事件、释放后setFlags仍接受。不重复造旧工具。先实际显示配置/生命周期及建造配方，后完整交互；不自动领待依赖项。

## 2026-12-27 10:36 最新回执：593–604
[精准返工](batches/helium-rework-20261227-1036.md)：12项均实际收件、12/12独立树与反向回退；联合执行原自测27/27，但独立反例11 REVISE、598 PARTIAL，仅保留有限控制算法。按原编号修复版本绑定、输入边界及实际交互，不能再当READY重新认领。旧模型/额度与分级不变，597个编号、不另建重复任务，原件保留供后续封装。

## 2026-12-27 10:24 最新增量：真实玩家编辑交互与返工

[新P1/P2任务593–604](batches/preview-edit-input-20261227-1024.md)：新增12项，P1 593–599（真实canvas→ray、当前LOD点选、轴/面拖动、Pointer生命周期、OrbitControls仲裁、拖动采样调度），P2 600–604（屏幕吸附、手柄拾取优先、数字输入、相机聚焦、框选）。真实city/app.mjs 75/119/212/239–243和render.mjs 296–303前置已核；研究#186–188为Three r180 Raycaster/TransformControls、W3C Pointer Events 3。全部READY但P2仅所有者手动派发；不重复已有生成/验收工具。总597项，P0/P1/P2/P3=16/78/282/221。

**VW586 联合候选完成（PARTIAL，待587独立验）**：11个原件真实联合candidate tree d5fdbc1880f872af3ae1a4c2f68cf9896b3a0fc4；157新文件字节全保、索引11入口；88 Python+90 Node=178项通过、零跳过。两个兼容显示批实际合批，八展示模块同进程，三离线工具另跑、11列55对四取值实跑，二次回退精确基线；提交方保留台座尺寸失配排除、立面宿主版本不区分、实例重复释放事件问题。四件Library真实摘要根核一致，未独立跑完整，未改生产main。587预留Dot独立安排，不能在未提供私有原件时擅领。现有工具优化需实际收益/缺陷证据，不增加无意义工具。

**最新两批10份独立回执**：12/12附件字节/SHA、10/10独立树正反应用正确，真实Node24/Three r180十组自测均通过；独立反例分级如下：
- VW460 **REVISE**：+2m分支硬编码，候选-2.51/+2.51均不在实际列；修改返回preview状态和width=NaN仍能提交。
- VW462 **REVISE**：跨楼候选id只需自报lotId匹配即applied；需真实候选与版本绑定。
- VW538 **PARTIAL**：真实端点提取有用；known ID的几何可平移500m仍接受、重复ID显示2条；需真源绑定去重。
- VW566 **PARTIAL**：5类方案、原角色调色有用，未改角色/几何；未修改成员与poly共享可变引用，不能宣称独立可编辑副本。
- VW567 **PARTIAL**：真实矩形成员局部颜色与恢复可保；未知role接受并提升revision，顶点范围按固定四边形比例推算而非读真实index；限定已验证范围。
- VW569 **REVISE**：revision5→负1仍applied，且仅会话字段无真实重新烘焙结果。
- VW588 **REVISE**：5.045m→8m首层lintel未变，occluders/instances原样；只按ID变换和克隆，未真实生成挂钩，未知参数接受。
- VW589 **PREP_REVIEWED**：分域编码实际分开拼接/类型歧义、同键重跑，-0明确归一；仅局部随机函数，未消费真正建筑生成参数。
- VW590 **REVISE**：依赖ID字符串解析（与合同冲突），实源floor改为另一合法层、face改fake、sourceVersion改fake仍valid。
- VW591 **REVISE**：buildKeyFromSpec少metal色槽；真两楼1468成员，1451偏差>1e-6，max0.0009799216，完整四槽则max2.15e-8；保留sRGB线性核。
[原号返工批](batches/helium-rework-20261227-1024.md)。合格原件归入私有封装池，未完成不自签PASS，用户只看状态、无需反复接收patch。产品main未改。

## 2026-12-27 10:03 最新任务增量（VW586–592）
[新增7项P0/P1/P2任务与领取规则](batches/priority-refill-20261227-1003.md)：P0两项，586由Dot现有云Astra自动化保留（禁止另抢），587待586真实候选后独立复验；P1三个可由已授权执行端领取，588真实高度端口、589局部随机流与无歧义键、590楼层/立面真实源标签；P2两个，591源色/实际烘焙双域，592屋顶/檐脊候选锚点适配（待输入）。不发P3，不重复原174/181/459/460/574等工作，不把候选当生产，主线c24d267未改。实际可立即领取的是588–590及所有者手动指派591；其余按真实依赖解锁。累计585登记，P0/P1/P2/P3=16/71/277/221。

## 2026-12-27 10:12 四份返工独立复验

产品精确基线c24d267/tree031f1e56；四份新patch+报告5/5原件字节/SHA吻合，四个独立候选树及单件正反应用、联合tree fab265a5bf0d5944d661fba7471632bbf33fd1e5 精确。根真Node24/Three r180/Python3.12执行1个封包自检、3/3 Node及13/13 Python方法均通过，加独立反例：
- **282 PREP_REVIEWED**：22次非法/不足容量拒绝，3合法边界往返；原NaN修复。只保单块封解包核心，网络/跨块序列未验。
- **293 PARTIAL**：返回与输入Buffer的防御副本隔离通过，旧别名修复；仍接受MAX_SAFE_INTEGER+1版本且与+2相等，安全整数/版本边界需精准修订，普通输入可保。
- **452 REVISE**：真R3内容校验改善，旧合成伪记录拒；真实原成员只改removed、lod=4及无关output_id，36索引仍在却valid且r3_independently_verified；须把真实内容与实际输出状态/身份的限定合同分开，渲染/实战WAIT。
- **456 REVISE**：真R3静态内容比对改善；仅采A1/B，深复制A1作为A2并修改nonce、capture_id、timestamp（非时间字符串），仍valid与r3_independently_verified，错误空。内容真不等于真实独立采集；复用425实际执行三阶段而非再添加自报标签。

四项原任务正文均更新，保留可信内核，不全部返工；生产及GPU仍WAIT，不改分级、不重复新编号。10:10 VW586已在现有云Astra High标准速度启动，禁止其他执行者重复领，587等待真实联合候选。

## VW-425 公共静态验收入口（2026-12-26 14:50）

所有者批准后已将四文件离线工具合入产品 main：[c24d267](https://github.com/handlast/vector-world/commit/c24d267347167d932f0bc8b84139ff7ddfd53852)，tree `031f1e56c44b5c59385326641c1f3e8a7841e388`；[工具合同](https://github.com/handlast/vector-world/blob/main/docs/research/VW-425-STATIC-REFERENCE.md)。新入口 `python -B -m tools.vw_toolchain.acceptance --out-dir <新目录>`，`--district` 可覆盖30栋。云 Astra 70/70 原测试及22项负例拒绝；Dot 干净基线独立复跑5/5、双楼A/B/A 42/42缓冲逐字节同源；104份存档728缓冲逐字节/哈希核对，30栋12641→13311→12641成员。VW-425 公共静态参考已合入，原编号 **P0 PARTIAL**（通用反例最小化仍未验），工作包A整体PARTIAL；424/464/472/488/504/512实际观察、编辑、动态和局部全量合同尚待接入。原生产代码、其他候选、真实GPU/像素/实战不在本批准范围。原生Sol另核明家具VW-144仍默认关闭，两处现有房间开关后3→9与4→10件，不等于全城室内接入；入口HTTP成功、Ward新首帧仍WAIT_INPUT。两路已结束，勿重复领取，分级总数不变。

## 当前定向增量：可见编辑与建筑方案（2026-12-27 00:20）
[真实城市预览六项](batches/helium-visible-building-edit-20261227-0020.md)：VW-538/460/462 (P1)、566/567/569 (P2)。三份一手资料 #126–128（Three.js OutlinePass、SketchUp 推断交互、Tiny Glade 开发者访谈）；只做真实源可见端口提示、尺寸变化/冲突处理、方案及局部覆盖、真实重载保存。Astra 手动可见状态阶段已完成；描边后续不重复派。先查既有实际交付，已有同样效果不重做。6旧号，优先级/578登记不变；不扩规则、不改产品main，原在途批次不重派。

## 返工独立复验（2026-12-27 00:05）
收到 VW-452/456/281/282/293 五份补丁与报告；6/6字节及SHA256一致，5/5正反应用检查。精确 c24d267 源码子集、Node24.24.0、真实Three r180，10/10 Python、2/2 Node测试及两份自检脚本通过；不是全仓tree、实战、GPU或联合发布验收。旧反例均已拒绝。新增独立判定：
- **VW-281 PREP_REVIEWED（仅离线排列核心）**：0–6元素874种排列逆置全正确，重复、稀疏、非整数、越界拒绝。保留位精确源测试，尚无实际网络/渲染接入。勿重复领取。
- **VW-282 REVISE**：块ID篡改拒绝，但 unwrapChunk 的 maxBytes=NaN 让非法容量条件被绕过；需两端统一严格验证上限。
- **VW-293 REVISE**：旧epoch回退拒绝；validateDeltaHeader 返回基线的可变字节引用，调用方修改后仍通过原hash验证。需保证只读/副本边界与真实字节一致。
- **VW-452/456 REVISE（真实采集实现有用，门禁不可信）**：由真实生成器提取通过，但合成quad/合成A1-B-A2记录仅更改来源标签并重算自报hash就可过门禁。不能用自报字段证实来源；真实执行采集或独立绑定输入证据，不能把CPU证明当像素。避免再造整套工具。
- **VW-412 WAIT_INPUT**：报告给出夹具SHA与调用命令，但缺实际四份夹具或可复现的build_real_fixtures.mjs，仍不具备独立复跑条件。
五项不自动合入产品，不加号、不变分级；23:46剩余六项、23:58第二轮八项仍待，勿重复派发。\n\n## Helium 当前分类返工与前置（2026-12-26 23:58）
[按显式不变量组织的12项](batches/helium-explicit-invariants-20261226-2358.md)：第二轮8项582/585/577/578/580/581/174/177、P3三个281/282/293与夹具前置412；仅旧编号，3新P3反例REVISE，412待真实输入，原分级不变。研究#123–125，自测合同继续。首轮剩余6项仍在途，不重派。要求显式关键边界而非每个变量堆配置。

## Helium 首轮返工试点（2026-12-26 23:46）
[14项独立失败专项返工](batches/helium-self-check-rework-20261226-2346.md)（174/177/181/561/564/572/573/575/577/578/580/581/582/585），逐任务已补真实反例及正确行为；全部REVISE，174旧准备资料保留、最新候选返工。执行[强制自测合同](HELIUM-SELF-CHECK.md)，自测不代替独验；原编号/优先级不变。其他已回批次不重复派，不改产品main。

## Helium 已回研究批次（2026-12-26 23:20）
[自由建造约束与真实预览资源管理12项](batches/helium-constraints-resources-20261226-2320.md)，576–585新增；既有174/177窄范围复用，P1 582–584，其他新P2，没有新增P3。资料#120–122，两论文与官方技术手册；已成组清账P3不重复领，真实前置两版已回，仅保可用核，不启动高级模型。

## Helium 已回前置（2026-12-26 23:05）
[高级模型启动前的联合接入准备8项](batches/helium-preflight-20261226-2305.md)；新570–575、既有404/565。使用现有真实vendor Three、实际渲染入口、依赖/补丁打包、真实采集准备；前两批20项已收齐，不重派。所有者要求以后每次计划高级模型启动，先由Helium做资料/依赖和基础实现，升级模型专注关键整合与最终决策。额度规则、真实证据、不推产品main等不变。

## Helium 已回批次（2026-12-26 22:50）
[可逆预览编辑、真实缓冲与外观变体12项](batches/helium-preview-state-20261226-2250.md)，新561–569及既有180/503/543；P1 563–565，其他原分级不变。三份一手资料#117–119（Command作者书稿、Three BufferAttribute、OpenUSD Authoring Variants）；实际预览功能和可见证据优先，缺输入WAIT、不重复22:44仍在途的8项、不启高模、不推产品main。累计119来源，562编号。

## Helium 仍可领取的上一批（2026-12-26 22:44）
[真实建筑预览交互补充8项](batches/helium-real-preview-20261226-2244.md)：458/459/181/466/272/269/321/542；本批专注真实源可见选中、语义筛选、尺寸编辑、地块编辑层、家具与装饰/材质预览。旧批已收齐，不重复领；无真实输入诚实WAIT，不改产品main、不启高模，不升状态/优先级。用户明确补充任务，手动确认回执发送。

## Helium 已回批次（2026-12-26 22:21）
[通用游戏构件状态7项（449/450/451/452/454/455/456）](batches/helium-game-component-state-20261226-2221.md)，用户最新明确近期先做可变更游戏构件与统一可见状态，再接角色抽象事件；长期自由编辑材质/长宽/门窗等暂缓。现有22:09批仍可完成在途工作，本批优先，不重复接单，不改产品main、不启高模。仅虚构游戏显示、非真实工程/武器功能；453待前置可见联合验证。

## Helium 前一批定向接单（2026-12-26 22:09）
所有者明确派发：[建筑选择扩展前置8项](batches/helium-building-options-20261226-2209.md)。**仅领 VW-475/478/479/480/492/470/471（P3）及 VW-494（P1）**；以前四路建筑成品为方向，实际生成屋顶/可变轮廓与门窗、换楼型的锚点与局部重算；不接破坏，不重复已做50份，不新编号、不改优先级/验收状态，不启高模。只需本批可直接复用的几何模块及证据，最终由所有者手动确认发邮件。

## Helium 历史定向接单（2026-12-26 17:37）
所有者已明确派发：[影格真实渲染取证 E1/E2](batches/helium-shadowgrid-capture-20261226-1737.md)。**只领本批两项**，共用真实预览采集、一封合并回执；E2实拍依赖E1。A/B 可信绑定由 Dot 接手，不重复重写 R3，暂不启动 Astra/Neon/Sol/Opus。原 C/D/E 只推进显示、投影、昼夜近远同机位和真实 A/B/A；没有真实浏览器/候选就 WAIT_INPUT。现有源身份和七缓冲不改；不推产品main、不新编号。 

### v5 已收齐并独立复核（17:35）
5补丁累计tree全匹配（最终 `d938c26eda2e31be58d09a34b4f01927be9acb9f`），6文件100925B/SHA全部吻合，18/18独立复跑。20个离线文件1949行新增。R3 真校验器已接入且重签 index999999 被拒；A/B 仍有联合 P0：`is_r3_verified_bundle` 只检查自报字典的三个字段，伪造完整标签和 ghost frame 可令B applied=true/r3_verified_binding=true。真实生成器绑定参数默认 false，校验后另读缓冲；需由 Dot 使用一次真实校验返回的数据传递，禁止再用可伪造标签或重新独立验收框架。C 真色值采集应保留，D 超ROI与无mask已拒，但任意四字节合成遮罩仍 BOUND_VERIFIED（明确pixel WAIT），E诚实不通过。主线 c24d267 不动；A/B未满足联合门禁，C/D/E PARTIAL，原生GPU和实战仍 WAIT_INPUT；不再重领v5。

**17:41 Dot 本地桥接候选（未发布代码，不改变 Helium 接单范围）：** 精确 v5 累计基线 `d938c26e…`；复用 VW425 固定源码与 R3 完整生成器绑定，一次校验后传出不可变已验对象和实际 R3 数组，不再读第二次磁盘、不接受普通 dict/复制标记；B 要求同 world/building/version/scene_revision/member/role，C 只接受同一对象。新增 3 组反例（伪造整包、已验对象/磁盘变更与跨版本/帧，关掉 generator、无真实源）。21/21 本地复跑，完整候选干净应用树 `9b622b8c91e7880880cac6a662631d43c81f5fa3`，尚待独立联合复核，不代表真实渲染、生产或 GPU 通过。Helium 仍仅 E1/E2；待实际取证返回再决定是否启动 Astra High。

### 17:49 Helium E1/E2 回执已复核
E1/E2 两份独立补丁及报告13,645B；原件两SHA与字节精确，各自从干净 c24d267 独立应用 tree `9b50b090565f161ee7d5ed1b2766f8ae868f635f` / `97fccd2d56ba661431113993f8dbeb88ab44e261` 与邮件吻合，联合累计 tree `66dd377d7d89f7d4b71a429b561ef3b75d6657d7`；独立单测实际4/4（报告写2/2是两套）。E1 **REVISE**：仅Node环境探针/清单检查，无真正采集脚本、PNG；自报 png_present=true、无图/无run_id仍BASELINE_CAPTURED。E2 **PARTIAL**：阈值合同可参考， 8字节自报mask、无源/实际像素依然valid但WAIT_INPUT，负亮度-1可通过F1，不能作为真实ROI或联合通过。Helium环境Node18无hooks明确WAIT，Dot环境Node24有hooks，实拍、遮罩并未提供。不要再派同类假清单验证器；保留实际环境结果和阈值说明即可，下一步必须在可用Node/WebGL环境取得真图或如实WAIT。Dot A/B/C 21/21候选仍保留，主线未改；E1/E2本轮结束，无新增高模、编号或主线合入。
 
## Helium 影格 v4 复核（2026-12-26 17:11）

基线 c24d267/tree031f1e56；六原件90,256B全部 SHA/bytes、累计 tree 5/5精确；13/13原测独立过。20个离线新增文件，无生产改动。Node24独立重采双楼387/1081成员、14/14缓冲与上轮独立VW-425 A1逐字节一致；无未归属三角。**色差原因已独立确认：`bakeSector` 漏传 `keyColors: building.paletteColors`。** 同一Node/源/seed/lot只切该参数，nw aCol a78e5d…→c99c7b…、ne fccba6…→bd44d9…完全重现两轮哈希；非Node版本猜测。

| 状态 | 编号 | 独立复核 |
|---|---|---|
| REVISE | A P0 | 真 capture_building.mjs/7缓冲/全1468成员与合法 offset 已通过，可留采集思路。但是篡改单个 index 为999999再重签 record，load_vw425_record+validate_full_building 仍 OFFLINE_PREP/full387；已有 `ir_validator.validate_record_dir` 直接拒 INDEX_OUT_OF_RANGE。不要重复写弱验证器，直接调用 R3 独立校验并使用它的返回结果。 |
| PARTIAL | B P0 | 真实31已知ID和 sign冒frame无source旧反例改善；传伪source_record可使ghost frame applied，ghost cladding/无source仍过。必需绑定同轮 R3 已验全成员角色/版本。 |
| PARTIAL | C P1 | 读取真实 aCol/index/triangle_member 后 nw基准12.8247/high25.6493，ne基准0.0921/high0.1843不达1.6；后者应如实报告。自报source_origin+任意RGB仍 valid/meets，未实际改显示。 |
| PARTIAL | D P1 | 无mask返回WAIT、1×1旧反例拒；伪 `WEBGL2_PROJECTION` 声明9999 covered_pixels，8×8 viewport 的2×2 ROI仍BOUND_VERIFIED。实际同源投影/遮罩未接，保公式。 |
| PARTIAL | E P0 | inline假像素、旧复制ID反例拒，伪独立磁盘文件+自报PID/时间等仍无errors，但现在**passed始终false/WAIT_INPUT_PARTIAL**，不会假PASS。没有启动真实采集过程、像素证据仍缺；不宣称验收完成。 |

建议下一轮只做真实桥接：A调用现成R3/VW-425验收，再将同一可信捕获输出传给B/C/D；E先真软件WebGL静态采集而不是继续加自报名字段。实拍、原生GPU、生产仍WAIT_INPUT。原编号不升档、不重复领取v4，主线未改。

## Helium 影格 v3 复核（2026-12-26 16:29）

基线 c24d267/tree031f1e56，五补丁顺序 A→B→C→D→E；73,308B 六原件全部 SHA/字节吻合，累计 tree 5/5 精确，13/13 原测独立通过。只新增离线 docs/tests/tools 20 文件。真实 VW-425 在 Node24 独立 A1/B/A2 `STATIC_REFERENCE_PASS`；A1 双楼 387/1081成员、31 个已登记 sign/storefront/lamp ID 全吻合；七缓冲共14个，12个 hash 吻合（position/normal/aUv/aSem/index/triangle_member），两栋 aCol 不同（真实 nw c99c7be38e05d056302dc0a3d4f9c899bb58984303c6dd5b32339eef0f132a14；ne bd44d91bf2a6f189bda4038d0a55dedc938a3e8cfc9616806e71c42fcd34a6fe）。原因未定，不能把固定报告作真源；nw 正常 R3 字节及正确 offset=468 被 A 因 aCol 拒绝。

| 状态 | 编号 | 独立反例与下一步 |
|---|---|---|
| REVISE | A P0 | 硬编码快照 metadata 不读缓冲。未知楼+假 hash、nw metadata 配 ne 真实 ID、ghost frame/假 offset、仅单条自报均过。改为本轮直接读取 VW-425 record+7缓冲及逐三角/构件/角色/源，先核真色差，拒伪造、不再钉报告 SHA。 |
| PARTIAL | B P0 | CITY_ROLE_SEM、真实 13 sign/14 storefront/4 lamp ID 集合可保；ghost frame 与真实 sign 冒 frame 可 applied。全 1468 成员 role/ID/LOD/版本由同一次 A1 捕获绑定。 |
| PARTIAL | C P1 | 重复ID和零分母已拒；纯候选函数非实际显示。真帧/填充源均值 ne≈0.092，high仍≈0.184<1.6；任意 ghost sign 和自造 RGB 可 pass。基于同源角色读 aCol，不给未证像素过关。 |
| PARTIAL | D P1 | bool/分数窗计数已挡；真实 storefront ID +任意1×1 ROI、调用者自称入口可过，未做真实遮罩；保公式/预设，真实角色与同机位 ROI 另采。 |
| REVISE | E P0 | 合成 bytes 与复制 A2 只改 capture_id、自报 LIVE_WEBGL2_CAPTURE 就 passed=true（虽 joint_status WAIT_INPUT_PARTIAL）；改为独立新进程真实静态预览采集，完整同源/帧/相机/ROI，拒复制和伪报。 |

禁止把此轮 A/B/C/D/E 记作显示或生产通过；下一步先 A/B 共用真实 VW-425 采集，再 C/D/E 显示验收；原生 GPU、实战、实际屏幕像素 WAIT_INPUT。未推产品 main，分级不变，不重复领取已验 v3。

## Helium 影格 v2 复核（2026-12-26 13:32）

[批次](batches/helium-shadowgrid-20261226-1233.md)；[原案](https://github.com/handlast/vector-world/blob/792de394dce59c8e75dc7e30f439b7b88295b9f9/docs/vw_tokyo_art_direction.md)；[首版复核](https://github.com/handlast/agent-briefs/blob/aa658736080e692643c68808e2c63a1e02586661/README.md#L19-L31)。v2 5/5原件SHA/字节/tree精确，11/11原测试通过。基线9b03fe4，`planDistrict(11,10)` 后实际render.mjs用 `generateBuilding(lot, seed)`。传11得387/1081成员、11/2 sign、6/8 storefront、0/112 spandrel；漏传seed得490/801成员、13/2 sign、7/8 storefront、0/88 spandrel，恰与候选报告一致；正确源六缓冲每栋均0/6哈希吻合。 

| 状态 | 编号 | 独立复核 |
|---|---|---|
| REVISE | A P0 | 旧null、越界等拒绝改进；7伪hash和ghost开口仍通过，triangle_member被ranges替代。需AGY R3真实采集、正确种子/成员/LOD。 |
| PARTIAL | B P0 | 真实13 sign、14 storefront、112 spandrel纯函数映射均生效；同楼ghost仍applied，需真源ID/角色绑定并接隔离显示副本。 |
| PARTIAL | C P1 | 真13 sign函数能压低；重复ID/零分母仍有效。真实线性albedo限定成员均值比 nw 12.583→25.165，ne 0.093→0.187，后者不足1.6。F1实际亮度/真实像素均待测。 |
| PARTIAL | D P1 | 真预设、F2/R4/F4公式保留；布尔亮度、分数窗数仍通过，真实入口和ROI未绑定。 |
| REVISE | E P0 | 读取bytes/重哈希及缺像素WAIT已改善；无效相机、ghost ROI、复制A2改ID及合成bytes仍passed。必须独立实拍。 |

下一步先修真实源，再接静态显示和真实软件WebGL A/B/A；未改变生产main，不发新号或启高等模型，GPU/实战/联机WAIT_INPUT；553分级/378研究状态不变。旧v2已收齐复核，不重复领取。

## Helium Opus 前置接单与复验（2026-12-26 11:53）

所有者已指派：[Opus 美术前置五项独立补丁](batches/helium-opus-prep-20261226-1102.md)。两套独立候选已收齐并完成独立复验；不重复领取原首版，不启动高等模型。当前只保留有实际证据的资料，勿把自测等同为实际可用。

| 状态 | 任务号 | 复验及明确缺口 |
|---|---|---|
| REVISE | OPUS-PREP-A | 两栋源生成387/1081成员、4644/12972三角真实；新导出17616/17616三角归属皆-1、1468/1468 range错误、1460/1468包围盒错误（最大17.6501m）；复用AGY R3真源、memberAt({faceIndex})与真实tier offset，逐项拒空/假源。 |
| PARTIAL | OPUS-PREP-B | 原真实预设及材质桥接读取可保，未知字段与负值/NaN伪配置仍通过；任意uniform/预览项不得冒充公开实战入口。 |
| PARTIAL | OPUS-PREP-C | 4个真实VW-161最小预检样例通过；删商铺与乡间条目、错基线仍通过；保样例，缺全覆盖及合法同源编辑门禁。 |
| REVISE | OPUS-PREP-D | 387→205→387真实CPU静态几何，非真实像素A/B/A；复制A2换ID/时间、伪hash、空覆盖仍通过。只保留实际几何探针。 |
| PARTIAL | OPUS-PREP-E | 分阶段中性文档思路可保；声称A-D已完成而未绑定实际结果，不得将自报状态当真值。 |

10份独立补丁精确基线 `9b03fe4767bcee809bf2a7d79878bca23d84a215`，10/10原件字节/SHA/tree匹配；A五组原测试、B十项原测试均通过。无生产修改/推产品main。GPU、实战、联机仍WAIT_INPUT。保留两套而非相互覆盖；待所有者选择返修或当前经核实的中性资料进行独立视觉提案。

## Helium 已回执前置批次（2026-12-26 10:25）
所有者已指派，10:53 已收齐并独立复核（详见文末）：[七项独立前置任务](batches/helium-prep-20261226-1025.md)，原编号 VW-396/404/403/425/472/537/538。分别为44份候选登记、真实依赖、R3适配缺口、统一反例契约、街区验收补证、真实几何关系及端口。先核同号是否执行中/已有更新版本，跳过重复。仅资料/离线前置补丁，原优先级及验收状态不变，不自行启动高等模型、不推主线。7项可一封人工确认回执；用户指派的P2仅限396/404，不普遍开启P2/P3。非自动新编号。先读本批及当前任务源，不盲目领取下方历史队列。

## Helium 当前接单队列（2026-12-24）

**第1～18批交付格式补充（09:19）：** VW-183～322 已有交付清单，独立补丁已陆续回传。WAIT_PATCH 仅补交原文件，RECEIVED 等独立复验，REVISE 按原题补实质内容，不重复接单。请在下一次所有者人工确认发送时，把已有每项 `VW-NNN.patch` 作为独立纯文本附件（每批4～10项）附上，不使用 ZIP 或其他归档容器；同时附精确基线、tree、SHA256 与原始检验结果。待补丁内容可读并完成独立复核后再变更验收状态。浏览器/GPU仍未验收。以后所有批次同样采用独立纯文本补丁。


**21:16 更新：产品 main `373b13d` 已发布独立现代都市预览。下一阶段为小型真实都市区域接入，VW-136～143 八项蜂群前置任务 PROTOTYPE_MAIN（独立原型与 QA 已入产品 main `7f4faf4`，未接实战）：真实壳体、内部楼梯、跨层身份、真实技能接触、局部破碎、碎片满槽恢复、支撑模板缓存、破坏视觉/眼睛一致性。VW-131～135 均已复核，不重复接单。**

**20:42 更新：产品 main `3353efa` 已发布 TW finish 独立风格预览。VW-131～135 五项都市街区前置任务 READY（现代都市语法、路网与地块、都市材质及夜光、公共设施布置、城市资源预算验收）。126～130 均完成独立预审，不重复接单。**

**19:35 更新：产品 main `51754aa` 已发布 TW 真实构件独立预览（`/tw-buildings/form/`），尚未进入实战物理。VW-126～130 五项独立任务 READY：几何真值、复杂建筑输入、眼睛盲测、规模基准、真实通行接入后置门禁。VW-121～125 已完成独立预审，不重复领取。新任务不得修改生产实现。**

**19:04 更新：产品 main `b6928b0`，VW-115/117/119 可选操作版、VW-116/118 命中修订与可选实况栏已发布；VW-120 仅离线验收器已复核，真实浏览器未验。TW 独立五建筑预览已发布，仅造型，无通行/碰撞/破坏。VW-121～125 五项建筑质感与结构独立任务 READY；其余候选不重复领取。**

**15:32 更新：VW-114 已合入产品 main `dfba038`（修复两条非主动重开路径，Windows实际首次卡顿原因仍待验）。新任务 VW-115～120 六份可以并行领取，分别验收瞄准输入、战斗反馈、跑酷、技能UI、键位和统一真实对局测试；不要自行派代理、不要 push。**

**最新：VW-095 已入 main `586d01c`，默认开启，`timberFinish=0` 关闭；VW-059 继续排查其他无意义条纹。095–099 独立复核，家具仍有生产接入及承重阻断；新增104–106三项有明确反例的前置任务，095木料修订待最终主线复验。VW-095～099 五项回执均已收齐，独立 Astra 验收中；不要重复领取。眼睛独立模块 main `06a9a45` 已发布；VW-088 正式阶段 WAIT_INPUT，先并行 VW-100～103，四项通过后由 Dot 判断是否 READY。VW-095～099 已发布，家具美术、真实室内布置、支撑回访和批量渲染细节预算可独立领取；VW-059 条纹仍为 P0。VW-090 已在 main `f023057` 发布（默认关闭，`shellIndex=1`）；VW-083～087 前置与离线复验已完成；新增 VW-090～093，VW-059 追加异形构件纹理尺度。** VW-088 等待眼睛和几何可用版本。先执行 READY；不要重复领取已复核任务。

**2026-12-24 00:42：VW-065/066 独立验收工具已回执复核；VW-070～080 家具/街景十一份均已回执并完成分组离线复验，28套严格静态候选、3套条件候选、4套拒绝；原生 Astra 独立接入实景中。不是生产验收。VW-061/062/063 已复核；VW-059 待原回执；VW-060 已发布。勿重复领取已交付事项。** 自动接单时先读取本节，跳过已经交付的编号；不要默认接历史任务。只执行下列独立小任务，不推送，不自行派代理。按原任务的历史基线复现 A/B，并优先验收最新已合入的可选功能（调查基线 `63747cda0f61cc52294bf1a43628106663b9da0d`，当前主线可能更新）；两版分别记 SHA，不把历史数据当作最新验收。

| 状态 | 编号 | 领取入口 |
| --- | --- | --- |
| HOLD | VW-039 | [零位移脱落构件持久化（仅12月23日新增反例）](tasks/VW-039-ward-debris-lifecycle.md) |
| REVIEWED | VW-055 | [共享法线材质独立 QA](tasks/VW-055-normal-material-fixtures-and-qa.md) |
| REVIEWED | VW-056 | [真实脱落材料采集](tasks/VW-056-real-detached-fragment-input.md) |
| REVIEWED | VW-057 | [多边形几何独立验收器](tasks/VW-057-polygon-fragment-independent-oracle.md) |
| REVIEWED | VW-058 | [碎片身份链与实际渲染](tasks/VW-058-detached-fragment-render-provenance.md) |
| READY | VW-059 | [完整街景连续表面，减轻网格](tasks/VW-059-continuous-world-surface.md) |
| RELEASED | VW-060 | [低成本夜景光照场](tasks/VW-060-budgeted-night-light-field.md) |
| REVIEWED | VW-061 | [楼梯通用参数与真实几何资料](tasks/VW-061-parametric-stair-research.md) |
| REVIEWED | VW-062 | [多风格建筑形状语法与噪声资料](tasks/VW-062-building-style-grammar-research.md) |
| REVIEWED | VW-063 | [可变尺寸向量块生产调用链](tasks/VW-063-variable-vector-geometry-consumer-audit.md) |
| REVIEWED | VW-065 | [可变尺寸支撑与坍塌独立真值](tasks/VW-065-variable-geometry-support-oracle.md) |
| REVIEWED | VW-066 | [楼梯和建筑布局独立验收器](tasks/VW-066-building-layout-independent-oracle.md) |
| REVIEWED | VW-070 | [家具分类、尺寸与组合规则资料](tasks/VW-070-furniture-shape-reference.md) |
| REVIEWED | VW-071 | [餐桌、办公桌与会议桌](tasks/VW-071-parametric-tables-desks.md) |
| REVIEWED | VW-072 | [普通椅、餐椅、凳子与长椅](tasks/VW-072-parametric-seats-benches.md) |
| REVIEWED | VW-073 | [办公转椅、人体工学椅](tasks/VW-073-parametric-office-chair.md) |
| REVIEWED | VW-074 | [柜子、书架、置物架与抽屉柜](tasks/VW-074-parametric-storage.md) |
| REVIEWED | VW-075 | [沙发、休息座椅与床](tasks/VW-075-parametric-soft-furniture.md) |
| REVIEWED | VW-076 | [商场柜台、展台、货架和展示柜](tasks/VW-076-parametric-retail-fixtures.md) |
| REVIEWED | VW-077 | [街景设施：长凳、垃圾桶、护栏、路桩、灯杆](tasks/VW-077-parametric-street-furniture.md) |
| REVIEWED | VW-078 | [室内家具自动摆放与通道规划](tasks/VW-078-furniture-placement-constraints.md) |
| REVIEWED | VW-079 | [全图家具模板、种子与加载预算](tasks/VW-079-furniture-template-budget.md) |
| REVIEWED | VW-080 | [家具组合独立验收器](tasks/VW-080-furniture-assembly-independent-qa.md) |
| PREP_REVIEWED | VW-083 | [新楼梯+家具+外楼真实玩法独立验收](tasks/VW-083-unified-shapes-live-acceptance.md) |
| PREP_REVIEWED | VW-084 | [新构件Windows原生GPU/流式性能验收](tasks/VW-084-unified-shapes-windows-performance.md) |
| REVIEWED | VW-085 | [家具密度与房间用途分配](tasks/VW-085-furniture-room-density-atlas.md) |
| REVIEWED | VW-086 | [通用种子家具布置初版](tasks/VW-086-furniture-seeded-room-layout.md) |
| REVIEWED | VW-087 | [大规模家具加载与可达性独立压力测验](tasks/VW-087-furniture-scale-budget-qa.md) |
| WAIT_INPUT | VW-088 | [只用眼睛构造三层可进入房屋](tasks/VW-088-eye-driven-three-story-house.md) |
| RELEASED | VW-090 | [已访问房壳空间索引与数组淘汰](tasks/VW-090-room-shell-spatial-lifecycle.md) |
| REVIEWED | VW-091 | [室内低成本假光与空间层次](tasks/VW-091-budget-room-light-field.md) |
| REVIEWED | VW-092 | [多楼层房间分区与空间布局语法](tasks/VW-092-multilevel-room-layout-grammar.md) |
| REVIEWED | VW-093 | [多风格建筑立面比例与材质分配](tasks/VW-093-architectural-facade-variation.md) |
| PREP_REVIEWED | VW-094 | [近区构件占用与硬预算独立方案](tasks/VW-094-active-shape-residency-budget.md) |
| RELEASED | VW-095 | [材质条纹定位和米制连续采样](tasks/VW-095-meter-scale-material-audit.md) |
| REVIEWED | VW-096 | [房间用途与真实完整家具布局](tasks/VW-096-furnished-room-interior-program.md) |
| REVIEWED | VW-097 | [家具细节与矢量块组装升级](tasks/VW-097-furniture-detail-shape-recipes.md) |
| REVIEWED | VW-098 | [家具部件失去支撑与卸载回访验收](tasks/VW-098-furniture-support-lifecycle-qa.md) |
| REVIEWED | VW-099 | [近景家具细节分层与批量预算](tasks/VW-099-furniture-render-detail-budget.md) |
| READY_PREP | VW-100 | [真实眼睛能力探针（VW-088 前置）](tasks/VW-100-eye-runtime-capability-probe.md) |
| READY_PREP | VW-101 | [三层房屋构建通用输入与生产接口预检（VW-088 前置）](tasks/VW-101-house-generation-contract-preflight.md) |
| READY_PREP | VW-102 | [眼睛文本空间查询与楼层推理（VW-088 前置）](tasks/VW-102-eye-house-spatial-query-preflight.md) |
| READY_PREP | VW-103 | [眼睛盲读与真实通行独立验收门（VW-088 前置）](tasks/VW-103-eye-blind-house-acceptance-gate.md) |
| PREP_REVIEWED | VW-104 | [家具脚、座面与地面真实接触合同](tasks/VW-104-furniture-contact-geometry-contract.md) |
| PREP_REVIEWED | VW-105 | [室内墙顶地及楼梯用途材质分配](tasks/VW-105-role-based-interior-finishes.md) |
| PREP_REVIEWED | VW-106 | [同尺寸家具的结构款式与实例身份](tasks/VW-106-furniture-structure-style-variation.md) |
| PREP_REVIEWED | VW-107 | [统一向量块形状与来源身份贯通](tasks/VW-107-authoritative-shape-provenance.md) |
| PREP_REVIEWED | VW-108 | [眼睛真实绘制构件身份贯通](tasks/VW-108-eye-authoritative-source-binding.md) |
| PREP_REVIEWED | VW-109 | [地面与低位构件形状来源](tasks/VW-109-ground-shape-policy-contract.md) |
| PREP_REVIEWED | VW-110 | [画面局部美术测量](tasks/VW-110-eye-local-appearance-measurements.md) |
| PREP_REVIEWED | VW-111 | [视野覆盖与遮挡证据分级](tasks/VW-111-eye-projected-coverage-evidence.md) |
| PREP_REVIEWED | VW-112 | [有界逐帧差异与主动查询](tasks/VW-112-eye-bounded-frame-history.md) |
| PREP_REVIEWED | VW-113 | [最终真实画面的按需局部像素回执](tasks/VW-113-eye-on-demand-presented-roi-receipt.md) |
| RELEASED | VW-114 | [严重卡顿后无指令重开对局诊断](tasks/VW-114-freeze-then-uncommanded-round-restart.md) |
| RELEASED | VW-115 | [Apex 风格：第一人称瞄准与输入响应](tasks/VW-115-fps-aim-and-input-latency.md) |
| RELEASED | VW-116 | [Apex 风格：击中反馈、命中/落空辨识](tasks/VW-116-combat-hit-feedback.md) |
| RELEASED | VW-117 | [泰坦陨落风格：连续跑图与动量衔接](tasks/VW-117-parkour-momentum.md) |
| RELEASED | VW-118 | [守望先锋风格：技能响应、状态提示与连携](tasks/VW-118-ability-input-and-hud.md) |
| RELEASED | VW-119 | [Apex 风格：可改键的统一操作布局](tasks/VW-119-apex-keybinding-layout.md) |
| PREP_REVIEWED | VW-120 | [操作体验统一验收：真实对局全链性能与手感](tasks/VW-120-player-experience-acceptance.md) |
| PREP_REVIEWED | VW-121 | [TW 建筑材料语义与整体配色](tasks/VW-121-tw-semantic-material-palette.md) |
| PREP_REVIEWED | VW-122 | [TW 方块边界与材质自带网格的独立验收](tasks/VW-122-tw-continuous-surface-art-qa.md) |
| PREP_REVIEWED | VW-123 | [连续实战破坏后的承重与马蜂窝反例](tasks/VW-123-repeated-damage-structural-continuity.md) |
| PREP_REVIEWED | VW-124 | [多边形破裂与碎块形状质量验收](tasks/VW-124-fracture-shape-quality-oracle.md) |
| PREP_REVIEWED | VW-125 | [TW 双阶段接入：局部编辑、破坏与真实 MS 基准](tasks/VW-125-tw-edit-destruction-handoff-oracle.md) |
| PREP_REVIEWED | VW-126 | [真实构件几何：封闭体与开口独立真值](tasks/VW-126-tw-form-geometry-independent-oracle.md) |
| PREP_REVIEWED | VW-127 | [非矩形建筑与多楼层真实构件输入](tasks/VW-127-tw-irregular-footprint-fixtures.md) |
| PREP_REVIEWED | VW-128 | [真实构件眼睛：匿名空间问答与反事实](tasks/VW-128-tw-form-eye-text-blind-fixtures.md) |
| PREP_REVIEWED | VW-129 | [TW 几何与渲染资源规模、开销拆账](tasks/VW-129-tw-form-scale-resource-bench.md) |
| PREP_REVIEWED | VW-130 | [真实构件接入后置验收：角色通行、接触及回访](tasks/VW-130-tw-form-release-integration-gate.md) |
| PREP_REVIEWED | VW-131 | [现代都市建筑语法：真实立面和楼层比例](tasks/VW-131-urban-facade-typology-contract.md) |
| PREP_REVIEWED | VW-132 | [连续都市街区：地块、路网和步行空间](tasks/VW-132-urban-block-layout-fixtures.md) |
| PREP_REVIEWED | VW-133 | [玻璃、混凝土、金属：都市语义材质与夜景基准](tasks/VW-133-urban-material-role-light-oracle.md) |
| PREP_REVIEWED | VW-134 | [都市街景设施统一布置：车道、人行道、店面](tasks/VW-134-urban-street-placement-fixtures.md) |
| PREP_REVIEWED | VW-135 | [城市分区与资源复用：不牺牲画面的预算验收](tasks/VW-135-urban-chunk-resource-contract.md) |
| PROTOTYPE_MAIN | VW-136 | [真实都市楼体：实心内核改为可进入的壳体合同](tasks/VW-136-city-solid-core-hollow-shell-contract.md) |
| PROTOTYPE_MAIN | VW-137 | [都市多层真实布局：房间、楼板洞、楼梯通行](tasks/VW-137-city-room-stair-floor-constraint-fixtures.md) |
| PROTOTYPE_MAIN | VW-138 | [都市构件统一身份：渲染、命中、碰撞、眼睛](tasks/VW-138-city-authoritative-member-identity-oracle.md) |
| PROTOTYPE_MAIN | VW-139 | [真实实战命中：输入、弹道、实体接触与墙后遮挡](tasks/VW-139-city-live-skill-contact-acceptance.md) |
| PROTOTYPE_MAIN | VW-140 | [都市墙体局部破碎：不再一次打掉整栋](tasks/VW-140-city-local-fracture-conservation-oracle.md) |
| PROTOTYPE_MAIN | VW-141 | [碎片跨区恢复：满槽也不能瞬移或复生](tasks/VW-141-rigid-residency-pending-restore-contract.md) |
| PROTOTYPE_MAIN | VW-142 | [构件支撑关系缓存：消掉跨区重复重建](tasks/VW-142-city-immutable-support-template-cache-gate.md) |
| PROTOTYPE_MAIN | VW-143 | [都市破坏后的视觉与眼睛：LOD不能复活墙体](tasks/VW-143-city-destruction-render-readout-consistency.md) |
| LIVE_MAIN | VW-144 | [实战已有房间的通用家具布置](tasks/VW-144-live-furniture-existing-room-content.md) |
| LIVE_MAIN | VW-145 | [实战统一体验入口（已有功能）](tasks/VW-145-live-optional-feature-entry.md) |
| PREP_REVIEWED | VW-146 | [真实实战连续破墙的画面回归](tasks/VW-146-live-red-double-breach-presentation.md) |
| PREP_REVIEWED | VW-147 | [正式实战新版动作与键位体验](tasks/VW-147-live-parkour-and-input-experience.md) |
| BLOCKED | VW-148 | [扩大真实涩谷房间覆盖范围](tasks/VW-148-live-room-coverage-source-planning.md) |
| BLOCKED | VW-149 | [复用既有建筑生成器与向量编译器的通用适配](tasks/VW-149-tw-existing-compiler-bridge.md) |
| LIVE_MAIN | VW-150 | [TW 都市连续材质和低成本光照接入真实前端](tasks/VW-150-tw-live-material-render-bridge.md) |
| BLOCKED | VW-151 | [把已有多层壳体接到受支持的实战房间入口](tasks/VW-151-tw-shell-existing-room-adapter.md) |
| BLOCKED | VW-152 | [既有破碎结果的连续多边形显示接入](tasks/VW-152-tw-fracture-live-presentation.md) |
| BLOCKED | VW-153 | [碎片跨区状态完整性：现有存取接口验收与接入](tasks/VW-153-tw-residency-live-contract.md) |
| BLOCKED | VW-154 | [结构缓存接入前的实战等价和真实耗时](tasks/VW-154-tw-support-cache-live-parity.md) |
| BLOCKED | VW-155 | [新建筑的眼睛与实际绘制身份贯通](tasks/VW-155-tw-eye-live-component-readout.md) |
| BLOCKED | VW-156 | [统一实战接入验收与可回退入口](tasks/VW-156-tw-live-integration-release-gate.md) |
| RELEASED | VW-157 | [独立都市建筑风格参考（给强前端模型）](tasks/VW-157-urban-independent-architecture-reference.md) |
| RELEASED | VW-158 | [都市材质、灯光与时段表现资料](tasks/VW-158-urban-material-light-art-reference.md) |
| RELEASED | VW-159 | [通用都市构件库雏形（无美术绑定）](tasks/VW-159-urban-parametric-structure-catalog.md) |
| RELEASED | VW-160 | [前端可编辑表现参数雏形](tasks/VW-160-urban-frontend-style-parameter-starter.md) |
| RELEASED | VW-161 | [后端建筑数据导入与约束检查雏形](tasks/VW-161-urban-backend-design-import-preflight.md) |
| RELEASED | VW-162 | [前端模型明日交接卡与同机位美术验收](tasks/VW-162-urban-art-acceptance-and-brief.md) |
| RELEASED | VW-163 | [都市楼体比例与形态参数公式草稿](tasks/VW-163-urban-massing-formula-drafts.md) |
| RELEASED | VW-164 | [立面窗格、层次与构件节奏公式草稿](tasks/VW-164-facade-rhythm-variation-formula-drafts.md) |
| RELEASED | VW-165 | [连续材质与多尺度噪声公式草稿](tasks/VW-165-continuous-surface-noise-formula-drafts.md) |
| RELEASED | VW-166 | [夜景、天空与局部假光公式草稿](tasks/VW-166-analytic-city-light-formula-drafts.md) |
| RELEASED | VW-167 | [街景设施与植被的自然分布公式草稿](tasks/VW-167-streetscape-organic-layout-formula-drafts.md) |
| RELEASED | VW-168 | [远近细节、资源预算与质量取舍公式草稿](tasks/VW-168-visual-detail-budget-formula-drafts.md) |
| PREP_REVIEWED | VW-169 | [12/15/20万档位后端性能拐点归因](tasks/VW-169-ward-capacity-backend-root-cause.md) |
| PARTIAL | VW-170 | [前端缓冲扩容与真实画面耗时拐点](tasks/VW-170-ward-capacity-renderer-root-cause.md) |
| PREP_REVIEWED | VW-171 | [网络与前后端同步成本拐点](tasks/VW-171-ward-capacity-wire-root-cause.md) |
| PARTIAL | VW-172 | [容量档位×模块热力图与稳定性判断](tasks/VW-172-ward-capacity-hotspot-heatmap.md) |

最新实战入口 `/playtest?surfaceNormals=1&fractures=1`；两个开关分别或同时开启均可，默认关。假光已合入主线 26f7b75，默认开启；`/playtest?nightLight=0` 可恢复旧光照。先做独立检验，不重复实现已合入的功能。领取时按任务编号回复一条接单回执，完工后仍按原交付格式邮件返回。若无法拉取产品代码，报告具体错误，不以任务草稿代替源码。

任务草稿：

- [VW-001｜画面取证的独立验收](tasks/VW-001-visual-evidence-qa.md)
- [VW-002｜多部件画面取证的顺序不变性](tasks/VW-002-multipart-visual-evidence-qa.md)

- [VW-003｜画面帧与世界状态是否串线](tasks/VW-003-frame-provenance-qa.md)
- [VW-004｜匿名遮挡与零差分盲测](tasks/VW-004-depth-occlusion-holdout.md)

- [VW-005｜从虚幻借低成本视觉做法](tasks/VW-005-unreal-visual-roi.md)

- [VW-006｜大招叠加时的特效可读性](tasks/VW-006-fx-readability-under-load.md)


发布复验队列（按任务依赖执行）：

- [VW-007｜统一地形回执的发布验收](tasks/VW-007-terrain-receipt-release-qa.md)
- [VW-008｜不透明物体的 ID＋深度接入与盲测](tasks/VW-008-opaque-id-depth-playtest.md)
- [VW-009｜贴面磨损原型的实景复验](tasks/VW-009-surface-wear-playtest-qa.md)
- [VW-010｜Rust 物理候选的等价与性能验收](tasks/VW-010-rust-kernel-parity-and-budget.md)
- [VW-011｜找回旧涩谷串流优化的源码](tasks/VW-011-recover-ward-streaming-source.md)
- [VW-012｜涩谷串流：碰撞不变再提速](tasks/VW-012-streaming-collision-parity.md)
- [VW-013｜只做墙脚接地，不压暗地面](tasks/VW-013-contact-wear-without-floor-darkening.md)

## 蜂群并行任务（VW-014 至 VW-025）

先派 **P0 · 现在开跑**。每个工作单元独立交付，不多路改同一文件。依赖任务可先准备夹具，再接真实功能。外部执行者不推送，由 Astra 独立验收和局部优化。

- [VW-014｜陌生技能盲测题库](tasks/VW-014-held-out-scene-fixtures.md) · P0 · 现在开跑
- [VW-015｜技能部件身份与生命周期清点](tasks/VW-015-effect-lifecycle-registry-audit.md) · P0 · 现在开跑
- [VW-016｜透明与泛光的证据边界](tasks/VW-016-transparent-effects-observation.md) · P1 · 可并行做夹具
- [VW-017｜运动与碎片变形的时序盲测](tasks/VW-017-visual-motion-track-holdout.md) · P0 · 实景输入已齐，可立即盲测
- [VW-018｜真实试玩取证夹具提速](tasks/VW-018-playtest-evidence-harness.md) · P0 · 现在开跑
- [VW-019｜眼睛关闭时的性能门禁](tasks/VW-019-diagnostic-idle-overhead-gate.md) · P0 · 现在开跑
- [VW-020｜手操与观战切镜头证据一致性](tasks/VW-020-camera-mode-receipt-parity.md) · P0 · 现在开跑
- [VW-021｜大范围场景破坏的慢帧拆账](tasks/VW-021-large-scene-destroy-profile.md) · P0 · 现在开跑
- [VW-022｜Rust 跨边界拷贝成本基准](tasks/VW-022-native-boundary-cost-replay.md) · P1 · 工具可先做，热点等 VW-021
- [VW-023｜材质与墙脚的金样机位](tasks/VW-023-material-artifact-golden-shots.md) · P0 · 现在开跑
- [VW-024｜死斗反馈与大场面对照](tasks/VW-024-combat-feedback-replay-cues.md) · P1 · 可并行设计验证
- [VW-025｜把版本发布验收串成一条命令](tasks/VW-025-release-gate-runner.md) · P1 · 可先做独立工具
- [VW-026｜Windows 试玩取证三阶段计时](tasks/VW-026-windows-playtest-evidence-timing.md) · P0 · 可独立开工

- [VW-027｜画面回放：原机位与重放不混淆](tasks/VW-027-render-replay-checkpoint-spike.md) · P1 · 可独立验证

- [VW-028｜真实试玩：一组同帧取证走到底](tasks/VW-028-single-draw-evidence-receipt.md) · P0 · 立即开工

- [VW-029｜真实试玩：物体不动，只转镜头](tasks/VW-029-camera-only-real-control.md) · P0 · VW-017 的实景输入

回执后由 Dot 安排 Astra 整理补丁、复验；有明确的目标分支且通过时才发布。执行者不推送，测试回执不等于批准发布。

本仓库只放可公开的任务草稿，不公开邮件、未发布补丁、附件或凭据。
- [VW-030｜压低遮挡诊断的整场重绘开销](tasks/VW-030-depth-redraw-cost.md) · P1 · 可先梳理，A/B 用私有候选
- [VW-031｜让路面细节跟着真正绘制的路面走](tasks/VW-031-ward-street-surface-owner.md) · P0 · 独立于入口磨损样板

## 实战优先阶段
- [VW-032｜Neon：涩谷街头破墙演出打磨](tasks/VW-032-shibuya-combat-destruction-art.md) · P0 · 玩法保留，只改视觉
- [VW-033｜Helium：死斗实际体验验收](tasks/VW-033-combat-release-hardware-qa.md) · P0 · 独立实机证据
- [VW-034｜Helium：实战主线回归完整性](tasks/VW-034-engine-regression-integrity.md) · P0 · 离线独立，避开 Neon 与待验补丁
- [VW-035｜Helium：技能场景交互契约](tasks/VW-035-skill-scene-contract-audit.md) · P0 · 乙骨/里香真实物理交互，独立后端验证
- [VW-036｜Helium：原生技能的真实场景接触](tasks/VW-036-native-skill-contact-authority.md) · P0 · 真实命中身份、墙面接触和防二次破坏
- [VW-037｜涩谷建筑支撑与碎块跨区连续性](tasks/VW-037-ward-structural-continuity.md) · 总验收目标 · 不直接派发，拆成下列小任务
- [VW-038｜建筑连接与支撑](tasks/VW-038-structural-support-neighbors.md) · P0 · 只改结构核心
- [VW-039｜跨区飞散碎块所有权](tasks/VW-039-ward-debris-lifecycle.md) · P0 · 只改串流交接
- [VW-040｜真实破坏长帧基准](tasks/VW-040-structural-hitch-replay.md) · P0 · 独立测量工具，生产代码只读
- [VW-041｜建筑材质实际覆盖](tasks/VW-041-ward-building-material-coverage.md) · P0 · 只改材质分配
- [VW-042｜大块建筑局部细分](tasks/VW-042-local-vector-fracture-unit.md) · P0 · 独立几何及预算验证
- [VW-043｜任意尺寸向量块细分精确编码](tasks/VW-043-exact-fracture-cell-encoding.md) · P0 · 几何与传输独立验证，不改生产协议
- [VW-044｜受控噪声的不规则多边形碎块](tasks/VW-044-noise-shaped-vector-fragments.md) · P0 · 独立几何原型，与 VW-043 并行
- [VW-045｜Rust 批量空间索引内核](tasks/VW-045-rust-spatial-cells-kernel.md) · P0 · 真实换区数据与端到端核验，默认关闭
- [VW-046｜地图向量稀疏增量](tasks/VW-046-incremental-vector-apply-dirty.md) · P0 · 更新契约及独立回放候选
- [VW-047｜Rust 碎片内核与热点毫秒对照](tasks/VW-047-rust-noise-fracture-hotspots.md) · P0 · VW-044 原执行者接续，独立 Rust 性能与等价
- [VW-048｜碎块交接物理身份与再次受击](tasks/VW-048-debris-ownership-roundtrip.md) · P0 · VW-039 原执行者接续，只修状态契约
- [VW-049｜真正失去支撑的判定](tasks/VW-049-support-loss-transition.md) · P0 · 独立结构核心与反例
- [VW-050｜稳定向量槽位分配](tasks/VW-050-stable-vector-slot-replay.md) · P0 · 真实路线只读回放，先证明收益空间

- [VW-051｜分段向量槽与真实消费者一致性](tasks/VW-051-segmented-vector-slot-authority.md) · P0 · 独立影子回放，不改默认路径

- [VW-052｜实际接触支撑与回访历史](tasks/VW-052-exact-support-contact-revisit.md) · P0 · 仅接续 VW-049 结构核心

- [VW-053｜眼睛：物体身份与真实支撑证据](tasks/VW-053-eye-world-state-provenance.md) · P0 · 独立只读诊断，不改生产物理

- [VW-054｜未结算坍塌跨区交接](tasks/VW-054-pending-collapse-streaming-handoff.md) · P0 · 仅待办生命周期，与接触算法分开

- [VW-055｜共享法线材质库独立样本及实景 QA](tasks/VW-055-normal-material-fixtures-and-qa.md) · P0 · Helium，不改生产着色器

- [VW-056｜真实脱落碎片输入采集](tasks/VW-056-real-detached-fragment-input.md) · P0 · Helium 只读实际命中，准备多边形实战输入

- [VW-057｜多边形碎片独立几何验收器](tasks/VW-057-polygon-fragment-independent-oracle.md) · P0 · Helium 单独真值判定，不改生成器

- [VW-058｜真实碎块到渲染部件的身份链](tasks/VW-058-detached-fragment-render-provenance.md) · P0 · Helium，只读接入审计，独立于生成器

- [VW-059｜消除完整街景的过强网格感](tasks/VW-059-continuous-world-surface.md) · P0 · 独立动态内部面与描边
- [VW-060｜低成本夜景假光场](tasks/VW-060-budgeted-night-light-field.md) · P0 · 世界坐标预计算光场，与VW059并行独立


## 可变尺寸向量构件事前调查
- [VW-061｜楼梯几何与通行约束](tasks/VW-061-parametric-stair-research.md) · Helium，资料和夹具
- [VW-062｜多风格建筑形状语法](tasks/VW-062-building-style-grammar-research.md) · Helium，资料和样本
- [VW-063｜可变尺寸生产调用链](tasks/VW-063-variable-vector-geometry-consumer-audit.md) · Helium，只读
三项先交资料和可复现测试规格，再由 Astra 统一实现，互不修改生产代码。


- [VW-065｜可变尺寸构件承重、破坏与回访独立真值](tasks/VW-065-variable-geometry-support-oracle.md) · Helium，只做独立 QA。
- [VW-066｜楼梯/多风格建筑布局独立验收器](tasks/VW-066-building-layout-independent-oracle.md) · Helium，只做独立 QA。


## 家具与街景蜂群：VW-070～080
彼此独立；每个任务单独交资料、纯初版生成器或 QA。只交补丁，不推送，等 Astra 可变尺寸底层验收后再接入生产。
- [VW-070｜家具分类、尺寸与组合规则资料](tasks/VW-070-furniture-shape-reference.md)
- [VW-071｜餐桌、办公桌与会议桌](tasks/VW-071-parametric-tables-desks.md)
- [VW-072｜普通椅、餐椅、凳子与长椅](tasks/VW-072-parametric-seats-benches.md)
- [VW-073｜办公转椅、人体工学椅](tasks/VW-073-parametric-office-chair.md)
- [VW-074｜柜子、书架、置物架与抽屉柜](tasks/VW-074-parametric-storage.md)
- [VW-075｜沙发、休息座椅与床](tasks/VW-075-parametric-soft-furniture.md)
- [VW-076｜商场柜台、展台、货架和展示柜](tasks/VW-076-parametric-retail-fixtures.md)
- [VW-077｜街景设施：长凳、垃圾桶、护栏、路桩、灯杆](tasks/VW-077-parametric-street-furniture.md)
- [VW-078｜室内家具自动摆放与通道规划](tasks/VW-078-furniture-placement-constraints.md)
- [VW-079｜全图家具模板、种子与加载预算](tasks/VW-079-furniture-template-budget.md)
- [VW-080｜家具组合独立验收器](tasks/VW-080-furniture-assembly-independent-qa.md)


## 联合候选后置验收
- [VW-083｜真实楼梯与家具、外楼联合玩法](tasks/VW-083-unified-shapes-live-acceptance.md) · PREP_REVIEWED，独立脚本已修订，候选发布后复跑。
- [VW-084｜实际 Windows GPU 和预算](tasks/VW-084-unified-shapes-windows-performance.md) · PREP_REVIEWED，独立脚本已修订，候选发布后复跑，Windows 原生 GPU 未测。


## VW-173–182 约束驱动建筑生成蜂群（都市优先，兼容小屋）

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PREP_REVIEWED | VW-173 | [建筑生成约束系统全链路审查](tasks/VW-173-building-constraint-system-call-chain-audit.md) |
| REVISE | VW-174 | [通用建筑约束语法与优先级](tasks/VW-174-building-constraint-grammar-schema-priority.md) |
| PREP_REVIEWED | VW-175 | [任意轮廓与高低错落楼体约束](tasks/VW-175-building-footprint-massing-constraints.md) |
| PREP_REVIEWED | VW-176 | [墙体、屋顶和转角自动收口规则](tasks/VW-176-building-wall-roof-junction-constraints.md) |
| REVISE | VW-177 | [门窗、幕墙与立面自适应约束](tasks/VW-177-building-opening-facade-edit-constraints.md) |
| REVISE | VW-178 | [多层室内布局、楼梯与通行契约](tasks/VW-178-building-interior-level-circulation-contract.md) |
| PARTIAL | VW-179 | [跨建筑类型风格一致性的软约束](tasks/VW-179-building-role-style-consistency-constraints.md) |
| PARTIAL | VW-180 | [增量编辑、构件身份与性能预算草稿](tasks/VW-180-building-incremental-edit-identity-budget.md) |
| REVISE | VW-181 | [建筑编辑交互与实时约束反馈](tasks/VW-181-building-editor-gesture-constraint-feedback.md) |
| REVISE | VW-182 | [统一建筑约束验收与反例矩阵](tasks/VW-182-building-constraint-independent-gate.md) |


### 蜂群批量回执（减少人工确认）

Helium 可按 READY 队列持续领取多个互不冲突的小任务，先在独立工作区分别完成每个编号并保存各自补丁、基线/tree/SHA256、测试与状态，不必每完成一项就发邮件。每批 4–10 项（控制附件大小，必要时分批）完成后，可一次提交汇总邮件：标题列出全部 VW 编号，正文逐项列结果/阻断/证据，附件保持原编号、独立哈希、互不混合；未完成项记 WAIT_INPUT/进行中。发送仍遵守原人工确认流程。不要自行推送产品/绕过确认或创建代理；没有回执并不表示失败或完成。

## 论文研究第01批（Kelly & Wonka, 2011）

源论文：[Interactive Architectural Modeling with Procedural Extrusions, DOI 10.1145/1944846.1944854](https://eprints.gla.ac.uk/48707/)。研究其轮廓挤出、扫掠事件和几何有效性，原创独立草稿，不直接复制论文/源代码。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PREP_REVIEWED | VW-183 | [论文拆解：轮廓驱动的通用挤出型材合同](tasks/VW-183-paper-procedural-extrusion-profile-contract.md) |
| PREP_REVIEWED | VW-184 | [论文拆解：扫掠推进的独立几何雏形](tasks/VW-184-paper-procedural-extrusion-sweep-prototype.md) |
| PREP_REVIEWED | VW-185 | [论文拆解：扫掠外形拓扑与量化独立验收](tasks/VW-185-paper-procedural-extrusion-manifold-oracle.md) |
| PREP_REVIEWED | VW-186 | [论文深化：剖面编辑与边缘身份持久化](tasks/VW-186-paper-extrusion-profile-edit-lineage.md) |
| PREP_REVIEWED | VW-187 | [论文深化：扫掠表面材质坐标连续性](tasks/VW-187-paper-extrusion-surface-material-coordinates.md) |
| PREP_REVIEWED | VW-188 | [论文深化：几何事件调度与大楼群计算预算](tasks/VW-188-paper-extrusion-event-cost-budget.md) |


## 论文研究第02批（Bittner et al., 2004）

[Coherent Hierarchical Culling: Hardware Occlusion Queries Made Useful, DOI 10.1111/j.1467-8659.2004.00793.x](https://www.cg.tuwien.ac.at/research/publications/2004/Bittner-2004-CHC/)。研究层次可见性、异步查询、保守遮挡与动态失效，目标仅渲染可见性优化，不减实战实体。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-189 | [论文拆解：层次遮挡剔除与现引擎调用链](tasks/VW-189-paper-chc-engine-visibility-audit.md) |
| PREP_REVIEWED | VW-190 | [论文拆解：可见性层次与保守包围盒](tasks/VW-190-paper-chc-hierarchy-bounds-draft.md) |
| PREP_REVIEWED | VW-191 | [论文拆解：异步查询队列与时间连贯性](tasks/VW-191-paper-chc-async-query-state-machine.md) |
| PREP_REVIEWED | VW-192 | [论文拆解：合法遮挡体与反例判定](tasks/VW-192-paper-chc-occluder-conservative-contract.md) |
| PARTIAL | VW-193 | [论文深化：相机急转与动态场景失效](tasks/VW-193-paper-chc-dynamic-invalidation-contract.md) |
| PREP_REVIEWED | VW-194 | [论文深化：WebGL2查询能力与成本测量合同](tasks/VW-194-paper-chc-webgl-capability-budget.md) |
| PREP_REVIEWED | VW-195 | [论文深化：正式场景可见性 A/B 验收和性能判据](tasks/VW-195-paper-chc-visibility-independent-benchmark.md) |

## 论文研究第03批（Losasso & Hoppe, 2004）

[Geometry Clipmaps: Terrain Rendering Using Nested Regular Grids, DOI 10.1145/1015706.1015799](https://hhoppe.com/proj/geomclipmap/)。借鉴随观察位置平移的分层缓存、补充新区域而非整张重建及平滑衔接；只针对可表达的地表/远景绘制缓存，不把任意3D建筑和实战权威降为高度图。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-196 | [论文拆解：大地图分层缓存的真实调用链与适用边界](tasks/VW-196-paper-clipmap-applicability-audit.md) |
| PARTIAL | VW-197 | [论文拆解：多层世界坐标窗口与环形槽寻址](tasks/VW-197-paper-clipmap-nested-window-addressing.md) |
| PREP_REVIEWED | VW-198 | [论文拆解：移动窗口的增量更新与条带真值](tasks/VW-198-paper-clipmap-incremental-strip-refill.md) |
| PREP_REVIEWED | VW-199 | [论文拆解：远近层预过滤与采样误差](tasks/VW-199-paper-clipmap-filtered-pyramid-sampling.md) |
| PARTIAL | VW-200 | [论文拆解：不同精度地面连接无裂缝的独立验收](tasks/VW-200-paper-clipmap-seam-morph-oracle.md) |
| PARTIAL | VW-201 | [论文拆解：地表绘制缓存版本和过期结果回收](tasks/VW-201-paper-clipmap-versioned-cache-lifecycle.md) |
| PARTIAL | VW-202 | [论文拆解：新增区域逐帧预算与长帧控制](tasks/VW-202-paper-clipmap-bounded-update-scheduler.md) |
| PARTIAL | VW-203 | [论文拆解：大地图缓存增量的独立 A/B 性能与画质门禁](tasks/VW-203-paper-clipmap-streaming-independent-benchmark.md) |

## 论文研究第04批（Olsson, Billeter & Assarsson, 2012）

[Clustered Deferred and Forward Shading, DOI 10.2312/EGGH/HPG12/087-096](https://diglib.eg.org/items/6342d4d6-5220-4376-a5c6-a153058f4a3c)。研究如何分组有限影响范围的灯、减少多余光照计算，适合独立评估都市夜景的灯数及成本，不等价全局光照或阴影。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-204 | [论文拆解：现有夜景假光与多灯分组适用链路](tasks/VW-204-paper-clustered-shading-light-consumer-audit.md) |
| PREP_REVIEWED | VW-205 | [论文拆解：三维光照分区的深度切片与坐标合同](tasks/VW-205-paper-clustered-shading-view-depth-cluster-address.md) |
| PREP_REVIEWED | VW-206 | [论文拆解：局部光源与分区的保守相交测试](tasks/VW-206-paper-clustered-shading-conservative-volume-assignment.md) |
| PREP_REVIEWED | VW-207 | [论文拆解：稳定灯光身份与紧凑索引表](tasks/VW-207-paper-clustered-shading-packed-light-lists.md) |
| PARTIAL | VW-208 | [论文拆解：表面法线筛灯的保守约束](tasks/VW-208-paper-clustered-shading-normal-cone-culling.md) |
| PARTIAL | VW-209 | [论文拆解：多灯成本封顶、重复与溢出可解释退化](tasks/VW-209-paper-clustered-shading-light-budget-overflow.md) |
| PARTIAL | VW-210 | [论文拆解：WebGL2灯表读取及兼容性隔离探针](tasks/VW-210-paper-clustered-shading-webgl-light-list-capability.md) |
| PARTIAL | VW-211 | [论文拆解：都市多光源分组的质量和性能独立门禁](tasks/VW-211-paper-clustered-shading-night-light-independent-benchmark.md) |

## 论文研究第05批（Heitz & Neyret, 2018）

[High-Performance By-Example Noise using a Histogram-Preserving Blending Operator, DOI 10.1145/3233304](https://eheitzresearch.wordpress.com/722-2/)。借鉴随机非周期纹理的样例生成和反差保留，针对材质重复图案，不掩盖真实几何缝或抹去规则建筑构件。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-212 | [论文拆解：材质网格/重复来源定位与适用边界](tasks/VW-212-paper-stochastic-texture-material-repeat-audit.md) |
| PREP_REVIEWED | VW-213 | [论文拆解：随机与规则材料的适配判据](tasks/VW-213-paper-stochastic-texture-stochastic-material-classifier.md) |
| PREP_REVIEWED | VW-214 | [论文拆解：三角域随机贴片采样与连续坐标](tasks/VW-214-paper-stochastic-texture-world-coordinate-patch-sampler.md) |
| PARTIAL | VW-215 | [论文拆解：样例色彩分布变换与还原](tasks/VW-215-paper-stochastic-texture-histogram-transform.md) |
| PARTIAL | VW-216 | [论文拆解：多贴片混合中的反差保留公式与反例](tasks/VW-216-paper-stochastic-texture-contrast-preserving-blend.md) |
| PARTIAL | VW-217 | [论文拆解：颜色、粗糙度与法线的同源采样合同](tasks/VW-217-paper-stochastic-texture-aligned-material-channels.md) |
| PARTIAL | VW-218 | [论文拆解：远近纹理筛选与随机采样预算](tasks/VW-218-paper-stochastic-texture-mip-filtering-cost.md) |
| PARTIAL | VW-219 | [论文拆解：都市材质抗重复的独立验收门禁](tasks/VW-219-paper-stochastic-texture-repeat-artifact-independent-gate.md) |

## 论文研究第06批（Chen et al., 2008）

[Interactive Procedural Street Modeling, DOI 10.1145/1360612.1360702](https://www2.cs.uh.edu/~chengu/Publications/streetModeling/street_modeling.html)。借鉴可编辑方向场生成街道网络、路口与街坊地块，面向都市生成，不替换真实地图或实战碰撞。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-220 | [论文拆解：真实都市道路与街区生成链路审查](tasks/VW-220-paper-street-tensor-city-network-authority-audit.md) |
| PREP_REVIEWED | VW-221 | [论文拆解：街道方向场的基本数学表示](tasks/VW-221-paper-street-tensor-tensor-direction-field.md) |
| PARTIAL | VW-222 | [论文拆解：方向场约束、边界引导与局部编辑](tasks/VW-222-paper-street-tensor-field-edit-constraints.md) |
| PARTIAL | VW-223 | [论文拆解：沿方向场追踪干路支路的最小算法](tasks/VW-223-paper-street-tensor-streamline-trace.md) |
| REVISE | VW-224 | [论文拆解：道路中心线相交后的图拓扑整理](tasks/VW-224-paper-street-tensor-planar-intersection-graph.md) |
| PARTIAL | VW-225 | [论文拆解：闭环道路提取街坊地块及临街边](tasks/VW-225-paper-street-tensor-blocks-and-frontages.md) |
| PARTIAL | VW-226 | [论文拆解：道路图到可解释接缝的表面草稿](tasks/VW-226-paper-street-tensor-street-surface-continuity.md) |
| PARTIAL | VW-227 | [论文拆解：城市道路生成的独立质量与性能验收](tasks/VW-227-paper-street-tensor-street-network-independent-gate.md) |

## 论文研究第07批（Garland & Heckbert, 1997）

[Surface Simplification Using Quadric Error Metrics, DOI 10.1145/258734.258849](https://mgarland.org/research/quadrics.html)。借鉴按几何误差简化显示网格，保留建筑关键轮廓、开口、材料与原向量构件身份，不简化实战权威。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-228 | [论文拆解：向量构件到显示网格的简化入口审查](tasks/VW-228-paper-qem-mesh-lod-authority-audit.md) |
| PREP_REVIEWED | VW-229 | [论文拆解：平面距离误差矩阵与局部代价真值](tasks/VW-229-paper-qem-plane-quadric-math.md) |
| PREP_REVIEWED | VW-230 | [论文拆解：收缩合并点求解及奇异退化处理](tasks/VW-230-paper-qem-collapse-position-solver.md) |
| PARTIAL | VW-231 | [论文拆解：建筑边缘与门窗洞口的保留规则](tasks/VW-231-paper-qem-feature-edge-protection.md) |
| PARTIAL | VW-232 | [论文拆解：局部三角形收缩的独立拓扑验收](tasks/VW-232-paper-qem-local-mesh-topology-oracle.md) |
| PARTIAL | VW-233 | [论文拆解：简化显示网格的材质与构件映射合同](tasks/VW-233-paper-qem-material-seam-provenance.md) |
| PARTIAL | VW-234 | [论文拆解：候选收缩队列、停止条件与性能预算](tasks/VW-234-paper-qem-priority-cost-and-budget.md) |
| PARTIAL | VW-235 | [论文拆解：静态显示远景 LOD 质量和成本的独立门禁](tasks/VW-235-paper-qem-quality-independent-ab-benchmark.md) |

## 论文研究第08批（Yang et al., 2009）

[Amortized Supersampling, DOI 10.1145/1618452.1618481](https://www.hhoppe.com/proj/supersample/)。借鉴慢变着色的跨帧复用、重投影与模糊控制，专门检验都市细线、纹理的闪烁及历史拖影，不替代玩法状态同步。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-236 | [论文拆解：真实前端锯齿、闪烁与运动抖动的来源审查](tasks/VW-236-paper-temporal-aa-shading-aliasing-audit.md) |
| PARTIAL | VW-237 | [论文拆解：亚像素样本序列和高分辨率参考](tasks/VW-237-paper-temporal-aa-subpixel-sampling-reference.md) |
| PARTIAL | VW-238 | [论文拆解：前后帧坐标重投影和采样有效性](tasks/VW-238-paper-temporal-aa-history-reprojection-math.md) |
| PARTIAL | VW-239 | [论文拆解：遮挡变化及历史样本失效合同](tasks/VW-239-paper-temporal-aa-disocclusion-history-reject.md) |
| PARTIAL | VW-240 | [论文拆解：多次重采样造成模糊的量化与滤波公式](tasks/VW-240-paper-temporal-aa-reprojection-blur-filter.md) |
| PARTIAL | VW-241 | [论文拆解：动态材质与透明/UI层的历史策略](tasks/VW-241-paper-temporal-aa-dynamic-shading-policy.md) |
| PREP_REVIEWED | VW-242 | [论文拆解：WebGL2隔离历史缓冲容量与能力探针](tasks/VW-242-paper-temporal-aa-temporal-buffer-capability.md) |
| PARTIAL | VW-243 | [论文拆解：移动相机锯齿、拖影和成本的独立验收](tasks/VW-243-paper-temporal-aa-motion-quality-independent-gate.md) |

## 论文研究第09批（Sander, Nehab & Barczak, 2007）

[Fast Triangle Reordering for Vertex Locality and Reduced Overdraw, DOI 10.1145/1276377.1276489](https://researchportal.hkust.edu.hk/en/publications/fast-triangle-reordering-for-vertex-locality-and-reduced-overdraw/)。仅改变适宜批次的显示三角形排列，研究顶点复用和重复覆盖成本，不减几何、材质或实战实体。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-244 | [论文拆解：真实渲染索引、顶点变换与排序边界审查](tasks/VW-244-paper-triangle-order-draw-index-authority-audit.md) |
| PREP_REVIEWED | VW-245 | [论文拆解：顶点复用缓存的独立模拟与指标](tasks/VW-245-paper-triangle-order-vertex-cache-simulator.md) |
| PARTIAL | VW-246 | [论文拆解：相邻三角形排序的最小离线候选](tasks/VW-246-paper-triangle-order-adjacency-reorder-draft.md) |
| PARTIAL | VW-247 | [论文拆解：不透明表面重复绘制的参考计数器](tasks/VW-247-paper-triangle-order-opaque-overdraw-reference.md) |
| PREP_REVIEWED | VW-248 | [论文拆解：三角批内重排时缓存复用与过绘折中](tasks/VW-248-paper-triangle-order-cluster-order-tradeoff.md) |
| PARTIAL | VW-249 | [论文拆解：三角形置换的材质、身份及显示等价门禁](tasks/VW-249-paper-triangle-order-permutation-provenance-gate.md) |
| PARTIAL | VW-250 | [论文拆解：网格重排结果的缓存、失效与主线程成本](tasks/VW-250-paper-triangle-order-reorder-cache-cost-lifecycle.md) |
| PARTIAL | VW-251 | [论文拆解：真实三角顺序优化的独立性能和画面A/B](tasks/VW-251-paper-triangle-order-index-reorder-independent-ab.md) |

## 论文研究第10批（Merrell, Schkufza & Koltun, 2010）

[Computer-Generated Residential Building Layouts, DOI 10.1145/1866158.1866203](https://vladlen.info/publications/computer-generated-residential-building-layouts/)。借鉴功能需求先行、概率图和随机优化的室内布局生成，都市公寓、办公、商住为独立扩展假设，不以住宅统计直接外推。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-252 | [论文拆解：建筑需求到房间布局的真实接口审查](tasks/VW-252-paper-building-layout-program-consumer-audit.md) |
| PARTIAL | VW-253 | [论文拆解：建筑功能需求的概率模型与可解释输出](tasks/VW-253-paper-building-layout-program-probability.md) |
| PARTIAL | VW-254 | [论文拆解：楼层面积分配与不可行需求的前置验证](tasks/VW-254-paper-building-layout-area-budget-feasibility.md) |
| PARTIAL | VW-255 | [论文拆解：房间邻接、功能分区及成本函数](tasks/VW-255-paper-building-layout-adjacency-objective.md) |
| PARTIAL | VW-256 | [论文拆解：随机优化的可逆布局编辑与接受规则](tasks/VW-256-paper-building-layout-layout-search-mutations.md) |
| PARTIAL | VW-257 | [论文拆解：多层功能角色分配及共享核心预留](tasks/VW-257-paper-building-layout-floor-allocation-stacking.md) |
| PARTIAL | VW-258 | [论文拆解：平面方案输出到向量构件的中性接口](tasks/VW-258-paper-building-layout-layout-canonical-vector-handoff.md) |
| PARTIAL | VW-259 | [论文拆解：室内自动布局的随机搜索质量与真实性门禁](tasks/VW-259-paper-building-layout-layout-search-independent-gate.md) |

## 论文研究第11批（McGuire, Mara & Luebke, 2012）

[Scalable Ambient Obscurance, DOI 10.2312/EGGH/HPG12/097-103](https://diglib.eg.org/items/8c96d57d-3df3-43da-8663-07b3ecd60dde)。借鉴屏幕空间环境遮蔽及受控采样预算，增强建筑窗台、家具与墙角的接触阴影感，不当作真实光照或物理接触。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-260 | [论文拆解：现有假光与环境遮蔽的真实消费链路审查](tasks/VW-260-paper-sao-ao-render-path-audit.md) |
| PREP_REVIEWED | VW-261 | [论文拆解：从显示深度重建视空间位置的数学与精度](tasks/VW-261-paper-sao-depth-reconstruction-math.md) |
| PREP_REVIEWED | VW-262 | [论文拆解：深度多分辨率采样与边界过滤原型](tasks/VW-262-paper-sao-depth-hierarchy-prefilter.md) |
| PREP_REVIEWED | VW-263 | [论文拆解：重建表面方向与深度边缘误差独立实验](tasks/VW-263-paper-sao-normal-from-depth-oracle.md) |
| PARTIAL | VW-264 | [论文拆解：有限采样预算的接触遮蔽估计公式](tasks/VW-264-paper-sao-bounded-obscurance-estimator.md) |
| PARTIAL | VW-265 | [论文拆解：遮蔽噪声过滤与墙边漏光/晕影反例](tasks/VW-265-paper-sao-edge-aware-filtering.md) |
| PREP_REVIEWED | VW-266 | [论文拆解：环境遮蔽缓冲预算与假光兼容合同](tasks/VW-266-paper-sao-ao-resource-and-composite-contract.md) |
| PARTIAL | VW-267 | [论文拆解：都市与室内接触阴影的独立画质性能门禁](tasks/VW-267-paper-sao-ao-quality-independent-gate.md) |

## 论文研究第12批（Merrell et al., 2011）

[Interactive Furniture Layout Using Interior Design Guidelines, DOI 10.1145/1964921.1964982](https://graphics.stanford.edu/projects/furniture/)。借鉴功能关系与视觉软代价共同驱动多个家具布置建议、锁定手工摆放；区别于已有家具模板，针对自动布局多样性，不声称实际通行或规范合规。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-268 | [论文拆解：现有家具模板和真实房间关系审查](tasks/VW-268-paper-furniture-layout-furniture-relationship-audit.md) |
| PARTIAL | VW-269 | [论文拆解：家具用途对应的使用空间与方向约束](tasks/VW-269-paper-furniture-layout-semantic-use-clearance.md) |
| PREP_REVIEWED | VW-270 | [论文拆解：功能组距离、朝向与关系评分](tasks/VW-270-paper-furniture-layout-functional-pairing-energy.md) |
| PREP_REVIEWED | VW-271 | [论文拆解：室内视觉平衡与几何轴线的可解释软代价](tasks/VW-271-paper-furniture-layout-visual-composition-soft-energy.md) |
| PARTIAL | VW-272 | [论文拆解：手工固定家具与可逆布局提议](tasks/VW-272-paper-furniture-layout-locked-objects-proposals.md) |
| PARTIAL | VW-273 | [论文拆解：多个布局方案的随机采样与差异性](tasks/VW-273-paper-furniture-layout-stochastic-suggestions-diversity.md) |
| PREP_REVIEWED | VW-274 | [论文拆解：家具方案生成的可取消任务与成本上界](tasks/VW-274-paper-furniture-layout-interactive-sampling-cost.md) |
| PARTIAL | VW-275 | [论文拆解：功能可用、审美差异及候选多样性验收](tasks/VW-275-paper-furniture-layout-furniture-suggestions-independent-gate.md) |

## 论文研究第13批（Rossignac, 1999）

[Edgebreaker: Connectivity Compression for Triangle Meshes, DOI 10.1109/2945.764870](https://faculty.cc.gatech.edu/~jarek/edgebreaker/)。借鉴三角网格邻接关系的紧凑编码，研究静态显示数据的无损传输，不简化几何、不丢材质或身份、不改实战协议或权威。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PREP_REVIEWED | VW-276 | [论文拆解：网格传输和连接索引的真实字节审计](tasks/VW-276-paper-edgebreaker-connectivity-wire-audit.md) |
| PREP_REVIEWED | VW-277 | [论文拆解：连通性压缩适用网格的分类与反例](tasks/VW-277-paper-edgebreaker-mesh-domain-classifier.md) |
| PREP_REVIEWED | VW-278 | [论文拆解：角点邻接表与紧凑无损身份映射](tasks/VW-278-paper-edgebreaker-adjacent-corner-table.md) |
| PREP_REVIEWED | VW-279 | [论文拆解：三角连接关系的遍历事件编码原型](tasks/VW-279-paper-edgebreaker-topology-traversal-symbols.md) |
| PARTIAL | VW-280 | [论文拆解：拓扑事件流的独立解码与完整往返门禁](tasks/VW-280-paper-edgebreaker-independent-topology-decoder.md) |
| REVISE | VW-281 | [论文拆解：几何属性与构件身份原样恢复的旁路合同](tasks/VW-281-paper-edgebreaker-attribute-id-sidecar.md) |
| PREP_REVIEWED | VW-282 | [论文拆解：分块数据的边界检验、成本上限与安全回退](tasks/VW-282-paper-edgebreaker-bounded-chunk-decode.md) |
| PARTIAL | VW-283 | [论文拆解：静态建筑网格无损压缩的真实收益独立基准](tasks/VW-283-paper-edgebreaker-lossless-topology-independent-benchmark.md) |

## 论文研究第14批（Ramamoorthi & Hanrahan, 2001）

[An Efficient Representation for Irradiance Environment Maps, DOI 10.1145/383259.383317](https://cseweb.ucsd.edu/~ravir/papers/envmap/)。借鉴九个低频方向系数的漫反射环境填充光，针对都市日夜的暗面色彩、方向感和计算预算，不视为真正GI、阴影或镜面。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-284 | [论文拆解：现有假光、环境光和材质消费链路审计](tasks/VW-284-paper-irradiance-sh-ambient-path-audit.md) |
| PREP_REVIEWED | VW-285 | [论文拆解：球面环境光自制样本与立体角积分真值](tasks/VW-285-paper-irradiance-sh-solid-angle-sampling.md) |
| PREP_REVIEWED | VW-286 | [论文拆解：九维球谐表示的基函数与坐标约定](tasks/VW-286-paper-irradiance-sh-sh-nine-basis-contract.md) |
| PREP_REVIEWED | VW-287 | [论文拆解：低频漫反射卷积与法线着色公式原型](tasks/VW-287-paper-irradiance-sh-diffuse-convolution-evaluator.md) |
| PREP_REVIEWED | VW-288 | [论文拆解：日夜预设的线性系数混合与缓存身份](tasks/VW-288-paper-irradiance-sh-day-night-coefficient-blend.md) |
| PREP_REVIEWED | VW-289 | [论文拆解：方向性环境填充光与现有材质/遮蔽组合合同](tasks/VW-289-paper-irradiance-sh-material-composition-contract.md) |
| PARTIAL | VW-290 | [论文拆解：九系数着色的数据上传及隔离WebGL性能探针](tasks/VW-290-paper-irradiance-sh-shader-resource-capability.md) |
| PARTIAL | VW-291 | [论文拆解：都市漫反射环境填充光质量及成本独立验收](tasks/VW-291-paper-irradiance-sh-environment-light-independent-gate.md) |

## 论文研究第15批（Mogul et al., 1997）

[Potential Benefits of Delta Encoding and Data Compression for HTTP, DOI 10.1145/263105.263162](https://conferences.sigcomm.org/sigcomm/1997/papers/p156.pdf)。借鉴真实连续版本轨迹对比完整传输、差分和压缩，严格核实基线与总延迟；与 VW-046 内存局部写入、VW-276～283 静态网格拓扑压缩互补，不改游戏协议。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-292 | [论文拆解：真实状态传输中可复用旧版本的比例审查](tasks/VW-292-paper-http-delta-wire-trace-eligibility.md) |
| PARTIAL | VW-293 | [论文拆解：差分数据基线版本与接收方确认的离线合同](tasks/VW-293-paper-http-delta-base-identity-contract.md) |
| PREP_REVIEWED | VW-294 | [论文拆解：字节级差分与普通压缩的四路独立样机](tasks/VW-294-paper-http-delta-byte-delta-codec-comparison.md) |
| PREP_REVIEWED | VW-295 | [论文拆解：多个候选旧版本保留的资源与收益折中](tasks/VW-295-paper-http-delta-baseline-cache-cost.md) |
| PREP_REVIEWED | VW-296 | [论文拆解：传输差分的实际总延迟与带宽盈亏模型](tasks/VW-296-paper-http-delta-end-to-end-time-model.md) |
| PREP_REVIEWED | VW-297 | [论文拆解：按数据类型和成本选择完整或差分的离线规则](tasks/VW-297-paper-http-delta-adaptive-format-selector.md) |
| PARTIAL | VW-298 | [论文拆解：差分传输完整性及总流量的独立回放验收](tasks/VW-298-paper-http-delta-delta-independent-replay-gate.md) |

## 论文研究第16批（Donnelly & Lauritzen, 2006）

[Variance Shadow Maps, DOI 10.1145/1111411.1111440](https://cgl.uwaterloo.ca/publication.html)。借鉴阴影深度的可过滤统计量，研究抗锯齿、漏光及深度精度问题，不把近似遮蔽当真实物理或全局光照。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| REVISE | VW-299 | [论文拆解：实际街景投影阴影链路与锯齿来源审计](tasks/VW-299-paper-vsm-shadow-path-audit.md) |
| PREP_REVIEWED | VW-300 | [论文拆解：阴影深度一阶二阶矩与加权分布真值](tasks/VW-300-paper-vsm-depth-moments-reference.md) |
| PREP_REVIEWED | VW-301 | [论文拆解：单侧概率上界及逐样本遮蔽真值](tasks/VW-301-paper-vsm-visibility-bound-oracle.md) |
| PREP_REVIEWED | VW-302 | [论文拆解：可过滤深度矩纹理与多尺度采样原型](tasks/VW-302-paper-vsm-moment-filtering.md) |
| PARTIAL | VW-303 | [论文拆解：隔墙漏光与多深度混合的独立失败地图](tasks/VW-303-paper-vsm-light-bleeding-counterexamples.md) |
| PARTIAL | VW-304 | [论文拆解：深度方差精度、偏移与自遮蔽反例](tasks/VW-304-paper-vsm-precision-bias-contract.md) |
| PARTIAL | VW-305 | [论文拆解：WebGL2双通道矩纹理能力与成本隔离探针](tasks/VW-305-paper-vsm-webgl-moments-capability.md) |
| PARTIAL | VW-306 | [论文拆解：都市实时投影边缘、漏光及成本独立A/B门禁](tasks/VW-306-paper-vsm-shadow-quality-independent-gate.md) |

## 论文研究第17批（Shewchuk, 1997）

[Adaptive Precision Floating-Point Arithmetic and Fast Robust Geometric Predicates, DOI 10.1007/PL00009321](https://www.cs.cmu.edu/~quake/robust.html)。借鉴快速计算和按误差界升级精度的数学判断，用于静态建筑轮廓/显示几何验证，不取代实际物理、碰撞或支撑。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-307 | [论文拆解：建筑几何编译中的浮点符号判断实际链路审查](tasks/VW-307-paper-robust-predicates-numeric-predicate-audit.md) |
| PREP_REVIEWED | VW-308 | [论文拆解：输入浮点位值与独立精确有理数真值](tasks/VW-308-paper-robust-predicates-exact-input-number-oracle.md) |
| PREP_REVIEWED | VW-309 | [论文拆解：按误差界升级精度的基础算术及分支合同](tasks/VW-309-paper-robust-predicates-certified-filter-arithmetic.md) |
| PARTIAL | VW-310 | [论文拆解：二维点对有向边的稳健左右判定](tasks/VW-310-paper-robust-predicates-orient2d-adaptive.md) |
| PARTIAL | VW-311 | [论文拆解：三维点对平面的稳健侧向与共面判定](tasks/VW-311-paper-robust-predicates-orient3d-adaptive.md) |
| PARTIAL | VW-312 | [论文拆解：平面三角化的圆内/共圆判定与退化分支](tasks/VW-312-paper-robust-predicates-incircle-delaunay-oracle.md) |
| PARTIAL | VW-313 | [论文拆解：稳健符号组合的轮廓交叉与洞口证据门禁](tasks/VW-313-paper-robust-predicates-predicate-composition-oracle.md) |
| PARTIAL | VW-314 | [论文拆解：自适应符号判断的跨语言等价及性能门禁](tasks/VW-314-paper-robust-predicates-precision-independent-benchmark.md) |

## 论文研究第18批（Qin et al., 2008）

[Precise vector textures for real-time 3D rendering, DOI 10.1145/1342250.1342281](https://cs.uwaterloo.ca/~csk/publications/)。借鉴路径距离和边缘覆盖，研究都市建筑表面图案放大与斜视时的清晰度；现已核对作者摘要，算法适用域需验证，仅自制二维显示图案，不修改真实构件或碰撞。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-315 | [论文拆解：向量式立面图案的现有材质链路审查](tasks/VW-315-paper-vector-texture-surface-mask-audit.md) |
| PARTIAL | VW-316 | [论文拆解：分辨率无关的二维路径及局部坐标合同](tasks/VW-316-paper-vector-texture-parametric-path-contract.md) |
| PARTIAL | VW-317 | [论文拆解：曲线单调分段与曲率适用域判别](tasks/VW-317-paper-vector-texture-monotonic-segment-oracle.md) |
| PREP_REVIEWED | VW-318 | [论文拆解：采样点到曲线的最近距离及可验证误差](tasks/VW-318-paper-vector-texture-curve-distance-reference.md) |
| PARTIAL | VW-319 | [论文拆解：二维路径分区与保守候选访问](tasks/VW-319-paper-vector-texture-path-cell-candidates.md) |
| PARTIAL | VW-320 | [论文拆解：斜视角与缩放下的解析边缘覆盖率](tasks/VW-320-paper-vector-texture-anisotropic-coverage.md) |
| PARTIAL | VW-321 | [论文拆解：多层向量遮罩与表面角色的材质组合](tasks/VW-321-paper-vector-texture-layered-matte-material.md) |
| PARTIAL | VW-322 | [论文拆解：向量图案清晰度、资源与成本独立A/B验收](tasks/VW-322-paper-vector-texture-vector-texture-independent-gate.md) |


### 论文任务独立复验（09:30）

VW-220～258、260～322：102项随附单测通过，尚不满足各自任务的完整验收门槛，标为 REVISE。请按原任务逐项补齐实际调用链及可复跑的独立算法/正负例，不能只交硬编码审计结果、数值范围检查、计数或与任务无关的耗时。缺环境或数据明确标 WAIT_INPUT。VW-183～213 已独立复验并标 REVISE。10:06 补交的 VW-214～219、259 原件也收齐，精确候选树与随附单测核对，全部七项 REVISE。至此 183～322 全部140项首版已收到并独立复核；156项原单测通过不代表任务验收。214、215、216、219 有可保留基本数学原型，仍需补实际坐标/纹理分布及逆变换/相关性/连续性与独立对照；217须验证通道与实际采样变换，218须有实际纹理筛选，259须独立检查几何、合法面积及必要邻接。原件无需再发，按原题修订，不视为生产可用。


### 第一～五批修订优先点

保留已有实质原型，不重新从零编写。183～188：验证边与轮廓完整一致、非退化、外表面绕序与闭合、量化后几何不塌缩、撤销不重用异义身份、真实相邻表面UV接缝以及队列预分配预算。189～195：独立复核真实可见性路径，拒绝无效代数与过期查询；历史经撤销重用时不能隐藏新表面，需实际A/B/A或诚实WAIT_INPUT。196～203：保留198进入网格集合原型（独立2418例正确），补离开集合、真实字节与路线实验，缓存异步版本及容量严格有界。204～213：实际光源和材质消费者证据、索引范围/唯一性、宽法线包络保守性及能量/画质误差，不能仅传布尔值或计数。先解决架构与实质算法，交独立正负例；不修改生产。

## 论文研究第19批（Palubicki et al., 2009）

[Self-organizing tree models for image synthesis, DOI 10.1145/1531326.1531364](https://algorithmicbotany.org/papers/selforg.sig2009.html)。借鉴枝芽对光和空间的竞争产生不同树冠，重点都市行道树、灌木的形态多样性及通用静态显示几何。严格对照原题、不以占位或单测通过冒充完成；仅离线、自制样本，不改变实际游戏权威。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-323 | [论文拆解：真实街景植物输入、显示和资源用途审计](tasks/VW-323-paper-selforg-tree-vegetation-consumer-audit.md) |
| PARTIAL | VW-324 | [论文拆解：通用有向枝条与芽点的中性数据结构](tasks/VW-324-paper-selforg-tree-tree-branch-schema.md) |
| PREP_REVIEWED | VW-325 | [论文拆解：树冠空间竞争与低成本环境取样](tasks/VW-325-paper-selforg-tree-space-light-competition.md) |
| PARTIAL | VW-326 | [论文拆解：芽点选择与受限枝条生长方向算法](tasks/VW-326-paper-selforg-tree-bud-growth-proposals.md) |
| PARTIAL | VW-327 | [论文拆解：分支生长资源与形态风格的可解释约束](tasks/VW-327-paper-selforg-tree-resource-allocation.md) |
| PARTIAL | VW-328 | [论文拆解：枝条扫掠和叶簇的可复用显示几何](tasks/VW-328-paper-selforg-tree-branch-leaf-geometry.md) |
| PARTIAL | VW-329 | [论文拆解：生成树的稳定身份、局部编辑与批量生成预算](tasks/VW-329-paper-selforg-tree-stable-edit-and-budget.md) |
| PARTIAL | VW-330 | [论文拆解：行道树和灌木形态及显示成本的独立验收](tasks/VW-330-paper-selforg-tree-vegetation-independent-gate.md) |

**10:11 第二轮建筑挤出复核（VW-183～188）：** 六项新版有真实修复（无效轮廓、面绕序、底盖、整体翻面、量化塌缩、普通撤销身份、采样接缝检测、队列容量）。仍应针对性修订：183/184微尺度自交、184重复步ID及零高度、185交叠实体与独立内翻壳、186预存退役ID及撤销后修订号、187闭环接缝与空/NaN输入、188非整数预算与被拒事件全枚举；勿重新做已验证修复。189～195新版、323～330首版均已收到，复核中。无生产接入声明。

**10:12 第19批植物生成复核（VW-323～330）：** 八项均有实质算法或数据，47项随附单测通过，未满足完整离线合同。修订重点：323注释或移除树体仍误报调用；324反向边与叶簇ID冲突；325保留已独立验证的网格搜索（600组与暴力真值一致，访问84,000→14,442），修正过期索引、非有限输入与重合竞争点；326枝段穿过薄障碍物，节点预算须整数；327极端有限光值溢出；328保留实际向外绕序网格，解决枝环空隙/退化与叶片验证；329保留实际撤销/计时，修缓存键/容量；330必须读真实候选而非替代递归样本，验证环、孤立节点、相机投影与多样性。勿重复已验证算法，无GPU/实机结论。

**10:13 第二轮遮挡剔除复核（VW-189～195）：** 七项修复确有实质，19项原单测通过；保留动态源码锚点、正常层级、非法代际拦截、深度保守规则、撤销代际单调、零容量拒绝和真实合成ID集合A/B/A。剩余阻断：189无查询证明仍跳过、190大坐标浮点消减误剔除（真值+0.5，计算−0.5）、191未发行查询可伪造结果且长期不重查、192零覆盖与反转矩形、193同key过期结果覆盖新结果及无界历史、194小数容量/丢失context仍标可用、195 pending+可见的陈旧标签被误剔除，合成真值与缓存同源。仅针对这些反例继续修订，实机与GPU仍未验。


### 论文研究第20批：逐面纹理、邻面过滤与资源（10:20）

Brent Burley、Dylan Lacewell（2008），*Ptex: Per-Face Texture Mapping for Production Rendering*；[DOI 10.1111/j.1467-8659.2008.01253.x](https://doi.org/10.1111/j.1467-8659.2008.01253.x)，[Eurographics 原文](https://diglib.eg.org/items/3ff80cb9-c0b7-453f-b923-97285de930fa)。用途：静态构件面间取样和资源验证，区别已有UV相位、抗重复和矢量纹理研究。真实输入与候选不得由常量或替代样本冒充，保留已验证成果，缺输入/实验标PARTIAL或WAIT_INPUT。无生产改动。

| 状态 | 编号 | 任务 |
|---|---|---|
| PARTIAL | VW-331 | [论文拆解：逐面纹理适用性与真实材质调用链](tasks/VW-331-paper-ptex-existing-consumer.md) |
| PREP_REVIEWED | VW-332 | [论文拆解：局部面坐标及有向边转换](tasks/VW-332-paper-ptex-face-local-frame.md) |
| PARTIAL | VW-333 | [论文拆解：邻接拓扑、边界与材质隔断](tasks/VW-333-paper-ptex-adjacency-graph.md) |
| PREP_REVIEWED | VW-334 | [论文拆解：按表面尺度分配各面纹理分辨率](tasks/VW-334-paper-ptex-resolution-budget.md) |
| PREP_REVIEWED | VW-335 | [论文拆解：不同分辨率邻面的边缘连续滤波](tasks/VW-335-paper-ptex-cross-edge-filter.md) |
| PREP_REVIEWED | VW-336 | [论文拆解：远景多面覆盖与各向异性取样](tasks/VW-336-paper-ptex-minification-footprint.md) |
| PARTIAL | VW-337 | [论文拆解：逐面纹理页、层级缓存与稳定更新](tasks/VW-337-paper-ptex-face-page-residency.md) |
| PARTIAL | VW-338 | [论文拆解：接缝、保真与资源独立验收](tasks/VW-338-paper-ptex-independent-seam-gate.md) |

**10:24 第三轮建筑挤出复核与整合准备：** 6个精确候选树一致，32个随附单测通过。183/184 已通过受限离线原型审查（有限简单直角轮廓、统一退台/平屋顶）：独立12份矩形合同、24份矩形挤出和3份L形体积对照。186 部分身份内核可用（合法初始段、split/move/undo；merge/replace须先修）；187 完整整数贴图周期的矩形条带可用（不把缺面/不完整邻接当通过）。两项标 PARTIAL，保留这些已验部分。185 仍漏判4m对齐盒的12.8/2.56/5.76m³交叠，空身份也需拒绝；188 队列64上限正确，但拒绝日志无限增长（固定声明6144B下实际追踪峰值随400→20000事件约82KB→5.39MB），应改为受限聚合计数/有限例子或独立限额流式日志。185/188 继续独立 REVISE，不当生产门禁。现在仅有受限离线整合准备资格；真实运行接入、碰撞一致性、像素及GPU仍未验，保持主线不动。

**建筑挤出离线整合前置：** 183/184＋186/187 的受限组合已形成单栋矩形离线证明；实战仍未接入。新增 VW-339 专门处理真实最终立面的材质闭环及缩放边界，185/188 独立门禁保持原任务。

| PARTIAL | VW-339 | [真实立面周长与连续材质周期适配](tasks/VW-339-facade-texture-closed-loop-adaptation.md) |

**第20批独立复核补充（335–338）**：原件树与9项原单测匹配，但尚未达到合同。335保留同材质直边不同分辨率线性滤波，需修四边、角点及无效数据/明确材质隔断；336保留主轴采样，补二维足迹积分与严格采样预算；337保留有界载荷LRU，补版本/延迟及零字节条目与元数据整体预算；338须独立读取真实候选输出、计算接缝/污染/资源差异并拒绝伪造报告，不能只校验自报字段。浏览器/GPU未验，均不接主线。

**第20批独立复核补充（331–334）**：4项候选树匹配，9/10原单测通过，331真实纹理源未能独立取得（WAIT_INPUT，不算通过）；其余保留受限内核。331补真实面数据/活调用证据；332保留64种有向边配对、1088点独立映射零误差，拒绝自交/非有限与非法边号；333保留30组规则拓扑，修量化假邻接、重合面和重复ID；334保留150组预算内分配，但补非负成本与合法上下界、长宽比分辨率和mip成本。全8项原件树匹配、18/19原单测通过、1缺输入，不等于实际渲染验收。全部REVISE，保留可用子内核。

**R4建筑挤出受限离线通过（185–188）**：4/4树匹配、25/25原测试。185 的342组有实质交叠的4m对齐盒均拒绝，19组不交叠均通过，空ID拒绝；仅限此类盒体，不替代任意多边形碰撞真值。186保留已验证split/move/undo/合法模板替换，合并偏移语义仍禁用且模板每段须为正值。187完整整数周期条带，缺/重面拒绝，10处邻接零跳变，篡改可报告；需用明确误差阈值，不把非整数周期当无缝。188独立400/10000/20000/40000事件峰值6434/6480/6163/6187B，64队列、16样本、计数一致；20k由旧版约5.39MB降至6163B。枚举仍线性，实际使用需预先限制候选批量。183–188全部可进入明确受限离线整合准备，不是生产或实机验收。另189–195 R3及323–330 R2收齐，独立复核中。

**第19批 R2独立复验**：8/8精确树、64/64随附测试。323静态来源64株/16树体重复正确，注释反例已修，死分支仍误报活调用；324反向边/重复叶ID修复，负叶数和版本/多根校验待补。325受限有限数值、固定快照与默认归一权重通过600组独立对照，最大误差1.67e−16，访问数84000→14442，但快照比较导致小规模实际耗时不一定更快；保留受限网格核心，禁止声明全面性能收益。326薄墙段相交修复，仍须拒绝全遮阴与零长枝。327极端有限光值归一修复，权重0的超亮项不能吞掉有效预算；328单枝闭合端盖及64/128/192三角有效，退化/接缝非整体焊接；329正确冷暖与普通LRU，预算缩小时必须即时执行；330已加载真326候选且相机方向有效，但非法几何、虚假seed多样性及缺独立网格/像素仍不达标。保留已验部分，后续仅针对残余缺口；不接入生产，不宣称GPU实测。

**遮挡剔除 R3受限离线复核**：7/7精确树、26/26随附单测。190在1400组多尺度近边界独立有理数对照中零误剔除，仅有限三维合法AABB；191未发行伪造结果拒绝、过期重查，须调用方保持frame/generation/scene单调且视图变化失效；192的80组矩形/深度必要条件对照正确，不能替代独立可见性真值。194的64组能力真值正确，严格整数预算及context_lost不可用；195合成16枚举组合通过，pending/stale均保守绘制，真实物理遮挡像素仍待验证。189声明式证明非真实证明、193明确序号和8条有限历史可用但缺序号/撤销owner生命周期须修，均PARTIAL。其余五项仅受限离线PREP_REVIEWED，不直接启用运行时剔除，硬件查询及GPU未验。


### 论文研究第21批：透明层加权合成与背景透过率（10:50）

Morgan McGuire、Louis Bavoil (2013), *Weighted Blended Order-Independent Transparency*, JCGT 2(2):122–141，[出版方永久定位](https://jcgt.org/published/0002/02/09/)。出版方未提供已核实 DOI，按题名/定位去重。借鉴有界流式透明合成，精确背景透过率不等于精确颜色排序；仅针对普通非折射透明显示。八项协同但独立交付，不改变生产或物理权威。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-340 | [论文拆解：真实透明材质消费路径与适用边界](tasks/VW-340-paper-oit-existing-transparency-consumer.md) |
| PARTIAL | VW-341 | [论文拆解：精确排序透明合成真值](tasks/VW-341-paper-oit-sorted-over-reference.md) |
| PARTIAL | VW-342 | [论文拆解：加权累加与精确背景透过率](tasks/VW-342-paper-oit-weighted-accumulation.md) |
| PARTIAL | VW-343 | [论文拆解：深度权重与颜色近似误差研究](tasks/VW-343-paper-oit-depth-weight-study.md) |
| PARTIAL | VW-344 | [论文拆解：累加纹理精度与内存预算](tasks/VW-344-paper-oit-precision-storage-budget.md) |
| PARTIAL | VW-345 | [论文拆解：不透明深度、遮罩与透明边界契约](tasks/VW-345-paper-oit-opaque-cutout-boundary.md) |
| REVISE | VW-346 | [论文拆解：WebGL2能力探测、pass和回退](tasks/VW-346-paper-oit-webgl2-capability-budget.md) |
| REVISE | VW-347 | [论文拆解：独立透明合成画面与成本验收](tasks/VW-347-paper-oit-independent-composite-gate.md) |

**建筑联合工具落库（10:54）**：VW183–188受限离线准备工具已按用户批准合入产品 main `b93a871c35bd0dce1042d9039769348a818dca87`，唯一10个新增docs/tests/tools（不是游戏功能）。原形/拆层/重叠/材质门槛保持上述范围，未改变实战入口、未默认开启。新任务以最新main为准，旧任务仍按原固定基线独立复验后再整合。


**11:03集中回执**：196–203、204–211、220–227、236–243、244–251、252–259、260–267、268–275 八批64项返工加339–347九个新任务，73独立原件全部SHA/字节一致。204–211、244–259、268–275正在独立复核。

- 196–203 R2：8/8树，26/26原测试。198保留整数窗口增量，9720次独立环缓冲写入与整窗字节一致，累计22,836,672B；199预验证合理有限标量高度滤波2980点误差≤1.42e−14。196仅静态源列表，197偶数窗口可逆但奇数任务未支持，200仅标量插值，202有限预检批次队列，203真实198规划有实际数值但非上传。201缓存版本淘汰后旧token可覆盖新，继续修。
- 220–227 R2：8/8树、39/39原单测。220十处源码锚准确但活调用未证；221有限张量核心，222边界冲突，223无障碍步进可保留；224重合/分层交点，225环/洞，226转角缺口，227假拓扑通过，都需修。
- 236–243 R2：8/8树、23/23原单测；236真实静态源、237合法采样、238受限重投影、239身份门禁、240一维阶跃滤波、241局部遮罩有价值；仍修非法抖动/NaN/越界与错误滞后，242缓冲释放和243无历史假通过不采用。
- 260–267 R2：8/8树、26/26原单测；261独立998透视+998正交反投影（有限、常规对称矩阵），262矩形min哨兵滤波587格零差，263正交有限平面法线200组误差≤1.48e−6度，266有限线性光照组合受限预验收。260静态清单、264/265局部遮蔽/滤波原型保留。267仍接受伪数组、负晕影，禁止作为门禁。
- 339原件90例只是伪地块内缩，不是最终墙面，独立90/90周长差>1mm、最大2.577m且哈希随机；已用真正生成/烘焙数据90楼、900实际部件分析，760支持角色的单件固定期全部非整数闭合，≤2%试拟208/760，≤12%684/760，最大30%。未授权缩放，必须按最终连续墙面来源与真实材质周期修订，保持REVISE。
- 340–347：8/8树、14/14原测试。341精确排序有限唯一身份样本、342常权/浮点累加、343权重误差研究、344内存估算保留受限数学；重复ID/零alpha、零权重/非有限、精度模拟与真实路由均需修。340误扫跨构造器，345错误路由，346未有真GL查询，347伪画面门禁，均REVISE，实际GPU未知。


**11:05集中返工复验完成**：另32份精确树和原测试已匹配，保留如下受限成果：
- 204–211 R2（17/17原单测）：205有限正深度切片/索引双射，206有限静态球-AABB1000组零差，207受限非负Uint32打包。208显式角度10201解析对照正确、旧接口仍误剔；209极端能量溢出；210真实GL未测；211仅模拟辐照度零差，分配本身仍全枚举。204仅静态来源清单。
- 244–251 R2（15/15原单测）：245在固定合法索引/缓存配置900组FIFO/LRU真值正确；246、247、250、251可保留部分核心，但负/非有限/版本生命周期、真实三角覆盖与颜色应另修。249跨材质交换误判通过、248负代价与非法预算，保持REVISE。
- 252–259 R2（17/17原单测）：252真实三份资料盘点，253–255有限概率/面积/共边软硬算子可留。256–259 NaN、重复ID/错误楼层共享墙与布局gate假通过，均需修。
- 268–275 R2（21/21原单测）：270有限关系评分300组误差≤1.11e−15，271局部坐标软视觉评分，274固定有限图增量评分600次对照误差≤4.37e−11，100件4950边中位增量0.062ms vs 全量1.763ms（约28.4倍，仅离线评分）。268/269/272/273/275保留静态家具数据、旋转AABB、身份事务、候选生成、离散BFS（41472组闭包零差）；269检查顺序会漏判、275非法布局仍通过，禁止作为实际碰撞/通行门禁。全73份本轮新来件独立复核结束，不改生产或实机断言。

**11:12新增回执与主线记录**：284–291、292–298、299–306、307–314共31份独立原件，字节/SHA匹配，均以产品提交 `b93a871` 为原始固定基线，正由Sol复核。主线 `2891b6b` 已按批准归档遮挡离线诊断工具（11文件），真实运行时剔除未启用；`caaf1f5` 增加统一研发工具索引，README与AGENTS均有接手入口。新任务基线查最新main，旧回执仍按原基线复验，不能凭新main状态替代原件校验。

**11:14补充**：315–322八份返工已收齐、原件校验一致，原基线 b93a871，独立复核中。284–291、292–298 R2 已复核完成。
- 284–291：8/8精确树、30/30原测试。285–289受限球谐基/投影/漫反射卷积/线性混合/有限光照组合可复用；真实均光π、低阶二次解析误差低，但窄亮源误差大，不能遮挡/局部灯替代。284静态源、290静态格式预算、291有限proxy诊断部分可用，伪证明和实际GPU仍未验。
- 292–298：7/7精确树、22/22原测试。293–297受限可信输入身份/字节差分/有限缓存/成本模型/固定选择规则可用；294独立705组字节往返全部精确，自制局部修改压缩差分79B vs全压4301B，但编码8.794ms vs0.671ms，交换次序差分可能更大，真实WS未知。292静态源部分可留，298乱序/旧序与负预算门禁仍误通过，REVISE；务必以真实传输记录独立验证。

**11:16**：最后三组24项R2独立复核完成。
- 299–306：8/8精确树、22/22原单测，300有限加权矩、301合法概率界、302二维矩滤波可复用；299遗漏真实city/finish调用，303漏光压制亦可错误压暗可见部位，304有限精度诊断，306模拟CPU参考可留但不能保证画面，305能力自报未进行真实GL验证。
- 307–314：8/8精确树、32/32原单测。308 IEEE binary64精确解码3000位型与行列式、309外向区间与精确回退1000独立数值（748 fast/252 fallback）通过。310/311/312的精确核心分别300/220/160例独立对照可保留；原自适应快速分支仍在有限下溢反例中错误返回符号，**禁止使用这些 FAST 路径**。313有限有效线段/环仅保留受限模块，退化环仍缺门禁；314漏掉真正下溢故REVISE。307仅源码扫描非运行证据。真实编译器接入另验。
- 315–322：8/8精确树、23/23原单测。318有限二次曲线最近距离区间核心可复用；315静态清单、316路径基础、319网格、320覆盖率、321线性合成、322离线对比保留部分，分别存真实适用边界。317离散采样漏尖点，不能做适用域门禁。真实GPU/像素/硬件导数未验。

**11:18**：331–338 R2八份独立返工收到，按原基线b93a871，SHA/字节一致，Sol复核中。深度与法线联合封装已独立通过固定展示子集的离线诊断复跑，真实图形/实战权威输入仍待验证；准备仅归档工具，尚未批准合入。

**11:21 补充**：331–338 R2 8/8精确树、20/21随附测试，331真实RG8资产不可取得，保留WAIT_INPUT。332合法边1088点映射零误差、334规则矩形150组实际mip成本与上限一致；335同分辨率直边324个解析点误差≤4.44e−16，336有限二维非正交足迹120组较点采样误差下降，但跨分辨率/角点、全材质拒绝时采样预算仍须补。以上四项仅受限内核可复用。331静态审计与333规则拓扑PARTIAL，337旧令牌/预算元数据仍无界，338仍接受NaN/负字节/常量/伪指标，REVISE。主线 `8aee916` 已按批准归档8个深度法线离线诊断文件，`44a4755` 更新研发索引；未更改产品运行眼睛或实战入口。新任务查最新main。
**11:23** 新收201、330、339、340、345五项定向返工，原基线 b93a871，全部原件SHA/字节一致；201已独立复核4/4原测、精确树，旧版本ABA修复但同/跨键token未原子消费、未签发token接受，50k不同键失效后仍约8.88MB元数据无界，继续REVISE。其余4项独立复核中。

**11:25五项定向返工独立复核结束**：201前述版本记录无界仍REVISE；330 R3新增严格检查未接入主gate，非法radius_m、零长边、假多样性仍能过；340跨构造器污染修复、静态样本正确，但死分支/字符串/嵌套仍误判活用，PARTIAL；345正常枚举路由改善，但奇异类型/冲突模式仍漏，PARTIAL；339 R2虽调用真实生成器，但把poly的Y高度误为Z深度、丢失p.z，并使用错误硬编码周期。同900个真实构件对照900/900周长差>1mm，最大85.47m。例角柱宽0.811m、高20.222m、深0.457m，候选周长42.065m、实际2.535585m；禁止假闭环或未经授权缩放。真正770个已知材质周期构件≤2%拟合368，≤12%705，最大31.87%，不能当整栋最终连续墙面结果。保留真实构件ID提取，339仍REVISE。
**11:28**：用户明确批准仅归档编译器精确几何离线工具，已合入产品 `80e248e1023161841b8cf4207fea72cf64d94302`（4新增），`149ce7a9807f399219a0905b68eff081053c9367` 更新研发索引为当前main。精确数值真值只作离线开发参考，未启用原错误自适应快速路径、未改变生产几何/碰撞/编译器接口，真实实时成本与跨语言仍待验。旧回执仍按各固定原始基线验证。

### 论文研究第22批：眼睛可见身份缓冲与按需恢复属性（11:50）

Christopher A. Burns、Warren A. Hunt (2013), *The Visibility Buffer: A Cache-Friendly Approach to Deferred Shading*, JCGT 2(2):55–69，[出版方](https://jcgt.org/published/0002/02/04/)。按题名及永久定位去重（未核实 DOI）。参考可见图元身份与属性恢复，目标是让眼睛以可追溯的稀疏证据读取实际显示几何，不采用完整延迟渲染器。固定产品基线 `149ce7a9807f399219a0905b68eff081053c9367`。八项独立，均只读/离线/隔离探针；不改生产、不声称 GPU 或实战已验收。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-348 | [真实绘制三角形与构件身份溯源](tasks/VW-348-paper-visibility-buffer-draw-provenance.md) |
| PREP_REVIEWED | VW-349 | [紧凑可见身份编码与完整代价](tasks/VW-349-paper-visibility-buffer-id-codec.md) |
| PARTIAL | VW-350 | [独立可见性采样真值](tasks/VW-350-paper-visibility-buffer-visibility-oracle.md) |
| PARTIAL | VW-351 | [按可见三角形恢复位置法线材质](tasks/VW-351-paper-visibility-buffer-attribute-reconstruction.md) |
| PARTIAL | VW-352 | [有界可见身份摘要与模型输入预算](tasks/VW-352-paper-visibility-buffer-tile-summary.md) |
| PARTIAL | VW-353 | [同帧可见性快照与失效合同](tasks/VW-353-paper-visibility-buffer-snapshot-validity.md) |
| PARTIAL | VW-354 | [WebGL2整数身份缓冲能力与读回成本](tasks/VW-354-paper-visibility-buffer-webgl-readback.md) |
| PARTIAL | VW-355 | [可见身份眼睛对照与独立验收](tasks/VW-355-paper-visibility-buffer-independent-eye-gate.md) |


**12:14 回执**：348–355八份独立补丁与报告收到，SHA256及字节全部匹配，固定原始main `149ce7a`，合计50,512B补丁；仅独立新增docs/tests/tools。已交独立复验。提交者未有真实浏览器/GPU/实战帧；此部分 WAIT_INPUT，不能把离线结果误认为真实眼睛已接入。


**12:17 独立复验 352–355**：4/4精确tree、7/7原测。352 有限tile统计100组2488格正确，但截断隐去小目标，长ID/总字节无界，PARTIAL；353 50k键缓存驻留256且实测约90KB，但旧token淘汰后复活、未签发/跨场景等错误提交，REVISE。354 有限4016B整数读回字节比对准确，能力声明仍可伪造，实际WebGL2 WAIT_INPUT，PARTIAL。355 假A/B/A（0/15正确、负tokens、重复无帧hash）仍PASS，REVISE/实帧WAIT_INPUT。不能将原PASS转成可用眼睛；348–351仍在审。


**12:18 独立复验 348–351（第22批全部结束）**：4/4精确tree、10/10原测；实际CPU烘焙3楼387/1081/334构件+街道137，四扇区16次 A/B/A和细节模式69,804三角归属零差、索引恢复；但348多draw/实例身份冲突、偏移和负值接受，PARTIAL。349 独立32/64位各25,009合法对编码一致，32实际小端字节一致；解码保留字段需预检、64实际打包API未交，有限合法值核心PREP。350 独立CPU射线与透视光栅6161像素分类零差、深度≤2.66e−15，远裁面用径向距离导致误判，背面/无效输入须预检，仅有限双面预裁剪核心PREP。351 真实CPU几何80三角1040内部点反投影最大位置6.07e−14m/UV2.13e−14，几何法线同buffer；缺真实着色法线/材质查表、非法重心/NaN仍接受，有限正w合法内点核心PREP。共8原件17/17 stock、3受限预验/3部分/2返工；不接运行时，真实GPU与实战眼睛仍WAIT_INPUT。


### 论文研究第23批：共享边/尖角可靠射线相交（12:20）

Sven Woop、Carsten Benthin、Ingo Wald (2013), *Watertight Ray/Triangle Intersection*, JCGT 2(1):65–82，[出版方](https://jcgt.org/published/0002/01/05/)。按标题和永久定位去重，未核实 DOI。借鉴射线坐标对齐、共享边一致性与保守搜索；针对眼睛与编译器离线几何证据，避免把几何数值误判当画面缺失，不改生产碰撞/物理/技能。基线 `149ce7a9807f399219a0905b68eff081053c9367`。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-356 | [真实显示三角形与射线查询入口](tasks/VW-356-paper-watertight-ray-geometry-source.md) |
| PREP_REVIEWED | VW-357 | [射线坐标变换与极端输入合同](tasks/VW-357-paper-watertight-ray-ray-coordinate-transform.md) |
| PREP_REVIEWED | VW-358 | [共享边与尖角无漏判边测试](tasks/VW-358-paper-watertight-ray-edge-predicate.md) |
| PREP_REVIEWED | VW-359 | [原始位型精确射线三角形真值](tasks/VW-359-paper-watertight-ray-exact-ray-oracle.md) |
| PARTIAL | VW-360 | [射线参数、轴深、裁剪与背面语义](tasks/VW-360-paper-watertight-ray-clipping-depth.md) |
| PREP_REVIEWED | VW-361 | [有限宽容的显示包围盒与候选漏检](tasks/VW-361-paper-watertight-ray-bounds-conservatism.md) |
| PARTIAL | VW-362 | [同边多命中的稳定身份归并](tasks/VW-362-paper-watertight-ray-shared-boundary-ownership.md) |
| PARTIAL | VW-363 | [独立真实烘焙边缝回归与成本验收](tasks/VW-363-paper-watertight-ray-independent-regression.md) |


**12:24 材质返工回执**：212–219八份独立补丁原件校验SHA及字节匹配，固定原基线 `7a505ccd`。正在独立复核真实材质源码、随机晶格、分布变换、反差、通道、mip及重复诊断；仍不等同真实GPU或视觉验收。


**12:26 212–219 R2独立复验结束**：8/8精确tree、16/16原测。213仅显式严格布尔路由、214有限共享顶点连续晶格PREP：20,000重建、60,000合法偏移、10,404跨边相邻最大缝1.73e−7；实际物理UV来源仍待验证。212真实5源仅静态，215单调连续LUT内区1000例往返≤1.05e−14但重复/常量/尾部/NaN失效，216独立标准化混合100组误差4.44e−16却不保偏态直方图/相关信号/色域，217旋转UV100组精确却错通道内容和NaN通过，218偶数mip与双线性100组误差≤1.11e−16但奇数尺寸链断、贴片跨边跳0.126–0.404，以上PARTIAL。219有限自相关指标留，空/常量/NaN误判改善，真实2D保真门禁缺失，REVISE。真实画面/原生GPU WAIT_INPUT，未改产品。


**12:33 第23批回执**：356–363八份独立补丁原件及报告收到，SHA256/字节全部一致，固定基线 `149ce7a`，仅新增docs/tests/tools；独立复验中，外部没有真实GPU/实战帧，保持WAIT_INPUT。


**12:34 第二封集中返工**：201/298/314/317/330/337/338/339/353/355 十份独立修订原件及报告，SHA与字节匹配，固定原始基线 `149ce7a`，已交独立Sol/Astra复验。360–363本轮先验结束：4/4精确tree、7/7原测；360 2000独立点0分类差但非法方向/巨大有限数溢出，保留受限轴深核心(PARTIAL)；361 4000组精确盒真值15次漏检和1549假命中，REVISE；362 正常同深1000组合归并0差但不同面相近深度、重复/旧身份仍误并(PARTIAL)；363 空帧/缺计数/负值假PASS(REVISE)。356–359仍在复核，真实GPU未验。


**12:36 第23批独立复验结束**：356–359 4/4精确tree、8/8原测。356真实CPU烘焙23,268三角形原Float32位型边统计匹配，33,980边/922跨件且>2 incidence，退化二次强制Float32等误判，不是拓扑连通，PARTIAL。357有限4500高精度参考xy误差≤2.08e−15、t≤2.99e−16但次正规/溢出与精确顶点舍入需回退；358原始2D位型20k边符号独立全对，2232共边闭集零双漏，但不能代替原3D位型；359 4000独立精确射线+100真实烘焙三角均零分类错，t浮点仍非精确分数，需验证零方向/极端参数。三项均仅限定离线核心PREP，不接实战。八项15/15原单测，3 PREP/3 PARTIAL/2 REVISE；十项集中返工独立复验中。


**12:37 十项集中定向返工独立复验完成（10/10精确tree，42/42原测）**：
- 201/337 PARTIAL：显式串行token/有界表有改进，5万不同键实测各约95KB峰（规定输入），但旧未消费token在混合同步写/淘汰后复活，线程交错同token一方KeyError；不可视为原子运行时缓存。298 REVISE：旧seq/负数修复，但同seq异内容或无seq回滚仍过，真实51B包伪报0B，迟到接收仍漏计，错误packet+伪重建仍PASS。
- 314 PARTIAL：原真实下溢反例正确精确回退，5606个独立原始位型案例全对（4526精确/1080快速），只证明此候选受限基准，不能恢复此前错误FAST；317 REVISE：精确重复根修复，但普通二次曲率真峰值0.4782874超过阈值0.47825882仍通过，极端有限坐标溢出也误判IN_DOMAIN。
- 330 PARTIAL：真实入口已拒非法radius/零边/伪改名，仍可缺radius、空mesh/pixels与极小偏移假多样性通过；338 PARTIAL：旧NaN/负字节等拒，真实旧335跳0.08125正确拒，但不同材质无独立参照、有限极大差溢出和真实低缝高误差仍过。完整质量门禁REVISE。
- 339 REVISE：前版空间坐标根因已修；900实际构件3600烘焙底边匹配、最大周长误差0.008879mm，限轴向矩形单件底周可保留。239正确已知周期vs实际770，漏531（precast89/stone276/tile166），且未验证整栋连续立面、非法拓扑仍过、N选择错误，禁止未经批准缩放。
- 353 REVISE：签发消费、跨键等修复，5万键约106.7KB峰、未消费churn峰167.8KB，但旧未消费token因缓存淘汰复活或同摘要水位未更新仍覆盖，1000乱序出现33分类差。355 PARTIAL：默认0/15、负tokens、错序拒绝，双边重复机位、空答案、改阈值0与frame来源不一致仍通过，非实帧门禁。
全十项6 PARTIAL/4 REVISE，18个新原件均独立复验完；未改生产。真实实战/原生GPU仍需独立实际验收。


### 论文研究第24批：空间键排序与层次包围盒构造（12:50）

Tero Karras (2012), *Maximizing Parallelism in the Construction of BVHs, Octrees, and k-d Trees*, High-Performance Graphics 2012, 33–37，DOI [10.2312/EGGH/HPG12/033-037](https://doi.org/10.2312/EGGH/HPG12/033-037)，[Eurographics](https://diglib.eg.org/items/71edb707-2be1-4d84-8e25-9162cd9a59e9)。借鉴空间键与前缀层级组织，面向眼睛与编译器的只读几何候选索引，非新的生产索引、碰撞或GPU性能承诺。基线 `149ce7a9807f399219a0905b68eff081053c9367`。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-364 | [真实显示空间索引与幂等输入合同](tasks/VW-364-paper-linear-bvh-source-snapshot.md) |
| PREP_REVIEWED | VW-365 | [空间排序键与量化碰撞](tasks/VW-365-paper-linear-bvh-morton-key.md) |
| PREP_REVIEWED | VW-366 | [二叉前缀树施工与拓扑真值](tasks/VW-366-paper-linear-bvh-radix-tree.md) |
| PREP_REVIEWED | VW-367 | [自底向上合并真实包围盒](tasks/VW-367-paper-linear-bvh-bounds-reduction.md) |
| PARTIAL | VW-368 | [可序列化BVH节点和身份表](tasks/VW-368-paper-linear-bvh-packed-layout.md) |
| PARTIAL | VW-369 | [显示变化时重建/有限节点更新](tasks/VW-369-paper-linear-bvh-rebuild-refit.md) |
| PARTIAL | VW-370 | [层次索引查询候选正确性](tasks/VW-370-paper-linear-bvh-candidate-query.md) |
| PARTIAL | VW-371 | [真实建筑规模构树和查询成本对照](tasks/VW-371-paper-linear-bvh-build-query-benchmark.md) |


**12:52 第13批压缩返工回执**：276–283八个独立补丁与报告，共82,009B，原件SHA/字节匹配，固定 `149ce7a`，新增离线tools及测试，开始独立复验。真实WS传输/GPU与浏览器耗时仍WAIT_INPUT。


**12:54 道路及时间抗锯齿定向返工回执**：224–227/242–243六项独立原件及报告62,212B，SHA/字节均一致，固定原基线 `149ce7a`。Sol独立复验，真实GPU/实战帧WAIT_INPUT。


**12:55 第13批276–283独立验完**：8/8精确tree、31/31原测。276实际JS VEC1头14,040组合与候选零差（108合法），真实CPU上传侧3,071,376B中索引279,216B仅9.09%，VEC1线上格式无连接索引字段不等于实际链路抓包。277 独立460拓扑分类全一致，真实三楼及街道原始网格均开放且组件多，禁止为压缩焊接异身份；278 48,240角点邻接对照无差，邻接表比原索引2.333倍，须严格合法输入；279 738闭合球拓扑、28,914事件独立编码一致，限一分量genus0，不是完整无损解码。四项PREP受限。280 自描述全FACE+序号7686三角往返零差但非CLERS压缩、pinch/空余点仍过；281 7311原始位型及ID置换零差但非法长度/越界吞数据，PARTIAL。282 截断流/空流/跨codec/超总16MiB仍commit，REVISE。283 不同原始索引同码流反例证明未无损；真实23,268三角全部fallback，位置/索引837,696B、直接zlib173,387B vs fallback+zlib358,491B，不能称压缩增益；REVISE。真实WS/GPU仍WAIT_INPUT，无生产改动。


**12:55 六项定向返工独立完成**：6/6精确tree、34/34原测。224普通同层共线分割与已知跨层分离修好，但UNKNOWN层仍错误合并，1m/1e6m线段T点被相对参数容差吞掉，REVISE；225普通内院面积修复，内伸支路仍生成重复环与相反frontage，REVISE；226 miter顶点数学可保留，但真实输出四边形右角(0.1,-0.1)不覆盖仍报continuous，斜角缺真实桥接面，PARTIAL；227明确旧交叉拒绝，但长尺度真实内交叉及1m叠线仍被判PASS，REVISE。242 有限CPU缓冲生命周期300组×40事件独立状态/字节零误差，原重复释放修好，1080p模型49,766,400B（非GPU实测），伪计数/非法尺寸仍能骗门禁，仅受限PREP；243合成移动边ghost .063643→.007771，历史透传旧反例拒，但current-only加偏差、静止噪声、NaN阈值仍假过，PARTIAL。以上14份原件均独立复验，真实GPU/实战帧未验。


**12:58 三角形重排与建筑布局定向返工回执**：248–249/256–259六份原patch+报告50,210B，SHA/字节一致，固定原基线 `149ce7a`。已交Sol独立复验，真实GPU/通行未验。


**12:59 六项独立复核完成**：6/6精确tree、21/21原测。248 有限3000独立评分/预算0差，仍须明确baseline有界数值，PREP。249真实23,268三角同语义合法重排、40组跨语义交换拒，但透明/缺身份及越界门禁假过，PARTIAL；257普通楼层面积分配可留，但贪心误报无解、微小预算超支，PARTIAL。256仍重叠误报守恒及跨楼层错误编辑，258部分共边漏与零长墙/重排ID不稳，259极大坐标溢出/等量重叠空隙抵消仍PASS，三REVISE。真实通行/GPU未验。

**12:59 两封集中返工**：219/267/298/305/317/339/353/361/363九项及228–235八项（17份原patch与两报告均SHA/字节一致，固定基线 `149ce7a`）。独立Sol/Astra并行复核。仅新增离线工具文档/测试，未改生产。


**13:02 十七份集中返工独立验完：17/17精确tree、97/97原测，3 PREP/9 PARTIAL/5 REVISE。**
- QEM 228静态真实8源但注释伪造仍判通过，PARTIAL；229有限居中平面误差、230普通PSD求解（1500独立平方距、1200最优、1183边约束验证）可保留受限PREP，极大坐标/极小权重、非法代价/阈值仍需拒绝。231 REVISE：真实40个建筑面内部对角线获准收缩却删除整个显示四边形，开口/折角保护不够。232/233/234 PARTIAL：有限拓扑必要条件、受限材质身份、390步局部队列一致；全翻面、来源错误/UV锁、非局部成本及锁边漏。235 REVISE：所谓QEM 0%缩减，未用quadric，错误材质/逆绕序/缺栏杆仍过，真实36三角原样，非视觉验收。
- 219/267/305 PARTIAL：真实2D指标/有限AO/密集矩纹理字节计算可留，17列精确重复被步长2漏掉、有限极值算出Inf/NaN仍PASS；AO伪耗时和黑屏小mask过；VSM假环境和FBO错误仍报实测。实际GPU未知。
- 298 PARTIAL：独立368包351真实状态恢复0差、wire24,418B预算正确，旧错误包/伪0B已拒，但缺1/3真值或跳seq仍过、冷包epoch不查、回调可伪，非完整WS；353 PARTIAL：旧令牌复活及摘要水位修复，1900次独立事件零差（无容量淘汰），5万键峰157,404B；无关淘汰过拒、并行低seq可覆盖高seq、reset后旧gen可写，非线程安全。
- 317 REVISE：旧普通二次峰和极值改好，但共线真尖点仍IN_DOMAIN_LINEAR，升阶三次峰值抽样仍漏；361 PREP限定有限合法范围默认精确fallback，4000独立Fraction例及2000广域有限位型均零错，非法范围/无回退仍须拒绝；363 REVISE：空帧等旧反例修好，但全部UNKNOWN或MISS/零候选仍过，自报内存及同源真值非独立。
- 339 R4 REVISE：六材质角色U/V周期映射和5000次整数N数学选择确实修好；却重新使用XY宽高周长而忽略Z深度，原900及真实30栋3892已知周期件全部误差>1mm，最大85.4726m；误放781、误拒798，679带中5跨楼，禁止合入。应仅把本版材质映射及N选择与R3已验证实际底边提取组合，不可承诺真实连续墙或批准缩放。
产品main未改，实际游戏/UI/GPU证据仍待验。


**13:05 BVH 第24批回执**：364–371八份独立原件及报告151,035B，原件SHA/字节符合报告，基线 `149ce7a`，仅独立docs/tests/tools；交独立Sol审查真实空间树与候选性能，浏览器、GPU、动态实战均未验。


**13:08 第24批364–371独立复验完成**：8/8精确tree、20/20原测。364 PARTIAL：真实1802构件匹配实际Float32顶点，1785个候选盒稍向内缩导致57579顶点角出现盒外，最大1.831e−6m；实际偏移1415不配、身份摘要不完整。365有限合法Morton排序20k bit对照0差、5k常规量化正确，极近半格可差1但不改真实几何，PREP；366合法前缀树1600组149665节点全部独立匹配、实际1802叶3603节点，验证器仍缺非法属性保护，PREP限自产树；367合法单根实际1802叶归并FIFO/LIFO/乱序全部精确，错误根/森林仍可过，PREP限验证单根。368 PARTIAL：真实1/10/30栋buffer实际59,405/704,064/1,947,339B（含ID及头），小端与往返正确，但非法标志/额外维和预算前分配漏。369 PARTIAL：1000独立更新查询0差、真实单楼10脏节点但旧帧及可变字典产生ghost。370 REVISE：有限普通查询0漏但次正规真命中漏、缩小root/孤儿树漏仍EXACT、0预算仍访问，非保守门禁。371 PARTIAL：实际生成静态30栋12,641件，三机位穷举/中分/Morton平均访问12641/526.33/348.33，独立生成盒查询0差；暖查询48.77/3.13/2.05ms、构树338.11/185.32ms，**只限离线生成盒**，真实Float32烘焙盒不保守且伪hash/重复ID可通过。真实GPU/动态实战未验，生产不改。


### 论文研究第25批：真实部件局部对称、重复结构与精确模板（13:20）

Niloy J. Mitra、Leonidas J. Guibas、Mark Pauly (2006), *Partial and Approximate Symmetry Detection for 3D Geometry*, ACM TOG 25(3):560–568，DOI [10.1145/1141911.1141924](https://doi.org/10.1145/1141911.1141924)，[作者](https://graphics.stanford.edu/~niloy/research/approx_symmetry/approx_symm_sig_06.html)。借鉴局部签名、变换候选及空间验证。帮助眼睛辨认现代都市重复构件、为向量编译器研究精确模板共享；近似关系仅描述不替换真实几何，不猜被遮挡/缺失物体，不改生产。基线 `149ce7a9807f399219a0905b68eff081053c9367`。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-372 | [真实构件重复来源、身份和属性审计](tasks/VW-372-paper-geometry-symmetry-repeat-source-audit.md) |
| PREP_REVIEWED | VW-373 | [局部几何签名与重复候选筛选](tasks/VW-373-paper-geometry-symmetry-local-signature.md) |
| PREP_REVIEWED | VW-374 | [局部匹配后的变换候选与聚类](tasks/VW-374-paper-geometry-symmetry-transform-vote.md) |
| REVISE | VW-375 | [候选变换的几何一致性独立核对](tasks/VW-375-paper-geometry-symmetry-geometry-match.md) |
| PARTIAL | VW-376 | [部分对称关系图与不可合并身份](tasks/VW-376-paper-geometry-symmetry-symmetry-graph.md) |
| PARTIAL | VW-377 | [确证重复部件的模板共享资源预算](tasks/VW-377-paper-geometry-symmetry-template-cost.md) |
| PARTIAL | VW-378 | [眼睛的可追溯重复结构摘要](tasks/VW-378-paper-geometry-symmetry-semantic-eye-summary.md) |
| REVISE | VW-379 | [真实都市几何重复和资源成本验收](tasks/VW-379-paper-geometry-symmetry-independent-repeat-gate.md) |


**13:29 八项集中定向返工收到**：224/225/227/231/235/256/258/259八个独立补丁及报告114,085B，SHA/字节完全匹配，固定 `149ce7a`，仅新增独立tools/tests。用户要求验收，已交Sol并行独立复核。


**13:31 八项集中返工独立完成**：8/8精确tree、44/44随补丁原始测试（报告部分声称更大的累计测试数并非各独立补丁自带，不能混算）。224/225/227 REVISE：旧UNKNOWN节点/百万米长尺度交叉/旧内支路反例修复，但224有限极端坐标NaN与4e−7m线段被圆整零长、近平行假重叠；225桥接双环仍重复节点/反向临街边、偏移1e12单位方块面积误到134,217,728m²；227 NaN容差或近端点真实交叉仍能假PASS、极端有限输入崩溃。231 PARTIAL：上版40/40真实quad误删全部修复、硬折与开口拦截改善，但单端seam/外轮廓移动和不同断开网格非边收缩仍放。235 PARTIAL：真4×4 QEM独立1500平方距合格，合成74→54（三角−27.03%），实际10个quad20→20无收益；门禁仍放错误材质、反屋顶、栏杆90%面积丢失、窗封17.5%且大坐标不稳。256/258/259 PARTIAL：跨层、部分共墙及重排ID、较大叠洞/溢出修复，但小面积重叠/gap被容差吞、搜索漏后续房间、门窗/实际来源缺失，语义楼层与通行门禁不足。真实实战、GPU未验。不合入原件、不改变生产。


**13:33 八项定向返工再次收到**：282/283/317/339/346/347/363/370独立patch及报告119,362B，SHA/字节一致，固定原始 `149ce7a`，已交Sol/Astra四组独立复验。346/347实机GPU缺输入，339重点验证是否真正合并R3坐标/R4材质修复。生产未改。


**13:35 八项定向返工验完**：8/8精确tree，22/24原测通过，346/347各1原测实际失败。282 PARTIAL：截断/空包/尾垃圾/跨codec/18MiB超限拒绝，仍跨同codec不同count、混合旧新事务提交与重放，30k pending约2.15MB元数据漏计；283 REVISE：原索引摘要改变码流，但不可用摘要逆推出索引，仍无真正CLERS解码；真实城市场景全部fallback，位置索引原837696B/zlib173387B/候选358491B。317 REVISE：旧尖点和升阶峰修复，新共线三次真尖点t1/3仍IN_DOMAIN、近似升阶漏峰；363 REVISE旧空/全miss/unknown拦截，但9/10 miss且伪计数/重复/退化三角仍过，无真正独立A/B/A。346/347 REVISE：原测试0/2，实际假verified/假GL/FBO及自报来源、双全零/非法像素/NaN阈值仍过，GPU WAIT_INPUT。370 PARTIAL：4000独立Fraction232真命中0漏、833额外，旧最小次正规/缩父/孤儿/0预算正确；但重复ID、负epsilon仍漏、10k叶budget1实读79995节点记录，需将全树校验放构建并完整计费。
- 339 R5 PARTIAL：恢复真实3D底边与六周期映射、正常整数N 5000穷举0差、跨楼隔离。原900最大周长误差0.008879mm，真实30栋12641源件/3892有周期件最大周长误差0.013096mm，假设2%阈值1763件与独立真值一致，无误放/误拒。但769候选带中641不连通，33组132对重叠，源自交/非矩形仍被转矩形，禁止作为真实连续立面门禁。拟只冻结正确单件提取/材质周期/N及建筑身份的离线工具，独立复验后再请求批准，未推产品。


### 论文研究第26批：特征方向对齐与局部表面网格（13:50）

Wenzel Jakob、Marco Tarini、Daniele Panozzo、Olga Sorkine-Hornung (2015), *Instant Field-Aligned Meshes*, ACM TOG 34(6), Article 189, DOI [10.1145/2816795.2818078](https://doi.org/10.1145/2816795.2818078)，[ETH](https://igl.ethz.ch/projects/instant-meshes/)。参考方向场、位置场和特征边对齐，分析向量编译器显示表面质量，不等于QEM减面；仅原始几何可追溯的离线有限研究，不改变生产及游戏权威。基线 `149ce7a9807f399219a0905b68eff081053c9367`。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-380 | [真实显示表面与特征边来源](tasks/VW-380-paper-field-aligned-mesh-surface-source.md) |
| PREP_REVIEWED | VW-381 | [表面方向场与旋转等价数学](tasks/VW-381-paper-field-aligned-mesh-orientation-field.md) |
| PREP_REVIEWED | VW-382 | [局部方向场平滑与硬约束](tasks/VW-382-paper-field-aligned-mesh-field-relaxation.md) |
| PARTIAL | VW-383 | [可控平面位置场与尺寸约束](tasks/VW-383-paper-field-aligned-mesh-position-field.md) |
| PARTIAL | VW-384 | [尖角洞口与原始身份约束契约](tasks/VW-384-paper-field-aligned-mesh-feature-constraint.md) |
| PARTIAL | VW-385 | [受限平面方向对齐图元提取](tasks/VW-385-paper-field-aligned-mesh-local-mesh-extract.md) |
| PARTIAL | VW-386 | [网格质量和原成员追溯](tasks/VW-386-paper-field-aligned-mesh-provenance-and-quality.md) |
| PARTIAL | VW-387 | [真实建筑方向对齐和表面质量对照](tasks/VW-387-paper-field-aligned-mesh-independent-field-benchmark.md) |


**13:56 VW-339离线单件周期工具已获主人确切批准并落库**：产品main `c1bf8aabb8893e168044746fff799ec3ca75ca82` 仅新增四个文档/工具/测试，实际树 `fd7849c83594f168f82425748f0ad9de96a6c631`；独立索引文档提交 `10a9fb36c11c9680e0d15a9a3065eeae7227d437` 为当前main。3892真实构件底边与既往独立烘焙吻合、7784次整数N独立复算零差、21个非法输入拒绝，严限单件矩形与已知6材质、纯数学期数诊断。完整连续立面研究339仍PARTIAL；不授权缩放、不改生产几何/UV/碰撞/游戏行为。新任务以最新main为准、旧任务严格依原固定base。

**13:56 几何对称第25批回执**：372–379八份独立补丁及报告98,383B，SHA/字节全匹配，按原 `149ce7a` 交Sol独立复核；实际像素、GPU和tokenizer仍待验证。


**14:00 第25批372–379独立复验完成**：8/8精确原件/tree、15/15原始单测。372 PARTIAL：两种子3栋真实1802/1828成员全部唯一精确模板；相对形状候选202/212组但每组真实aSem/世界UV不同，街景漏计。373 PREP仅有限闭合一致绕序签名，1500刚体/24真实平移零变化，开放面平移改变chirality；374 PREP仅合法刚体候选，2000三轴误差≤2.274e−13m，镜像需要独立非共面点/法线，非法容差仍须预检。375 REVISE：24真实成员自比全部误判PARTIAL，拓扑缺失、重复及非刚体仍EXACT。376 PARTIAL：1000有限连通组0差，但实际旋转循环误报漏报、3000空边诊断1251ms；377 PARTIAL：1000受限字段无损、混合估算116890B→实际162387B、缺真实UV/法线/旋转/预算回退；378 PARTIAL：1000独立记录恢复0差、122446B、token未知，实际预算182→192B，篡改重复及跨版本身份仍过。379 REVISE：真实30栋12641成员，0精确共享，生成JSON 4,345,876→6,140,900B(+41.3%)，真实CPU上传数组20,023,344B非GPU；10520局部近似件不能直接共享，伪hash/无效形状仍PASS。仅离线，真实GPU/像素/动态 WAIT_INPUT。禁止直接把近似形状替换为几何共享。总205项：68 PREP_REVIEWED/119 PARTIAL/10 REVISE/8 READY。


**14:22 五项定向返工回执**：224/225/227/231/235五份独立patch及报告共124,745B，SHA和字节全匹配，固定原149ce7a，仅离线tools及测试。224/225/227独立复验3/3精确tree、28/28原测：224 PARTIAL，旧短线/长近平行修复，2500 Fraction谓词零差，但±1e12构图错0.089mm，±1e16/1e307精确交点被浮点t损失而断连；225 REVISE，200图1123割边精确、旧重复环和偏移面积修复，但三重嵌套双扣净48而非64、4e−7平方米小块丢及未分割交叉无明确无效；227 PARTIAL，旧近端点及非法容差修复，但默认5e−7m同端重叠仍假PASS，phys_tol=0正确拒；极大总长错误溢出。231/235独立真实几何复验中，GPU仍WAIT_INPUT。

### 论文研究第27批：保角UV展开与纹理图集（14:20）

Bruno Lévy、Sylvain Petitjean、Nicolas Ray、Jérôme Maillot (2002), *Least Squares Conformal Maps for Automatic Texture Atlas Generation*, ACM TOG 21(3):362–371. DOI [10.1145/566654.566590](https://doi.org/10.1145/566654.566590)，[作者全文](https://brunolevy.github.io/papers/LSCM_SIGGRAPH_2002.pdf)。借鉴分片、保角残差、锚定求解与图集组织，研究向量编译器真实UV失真与接缝及眼睛的核验能力，非单件周期工具、Ptex或QEM减面。保角不等于无重叠，不改变生产UV/几何/碰撞。固定基线 `10a9fb36c11c9680e0d15a9a3065eeae7227d437`。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-388 | [真实显示UV与材质重复来源审计](tasks/VW-388-paper-lscm-uv-source.md) |
| PARTIAL | VW-389 | [按构件和特征边划分可展开表面](tasks/VW-389-paper-lscm-chart-boundaries.md) |
| PARTIAL | VW-390 | [单三角局部坐标及保角残差公式](tasks/VW-390-paper-lscm-triangle-conformal-energy.md) |
| PARTIAL | VW-391 | [有限chart锚定最小二乘求解](tasks/VW-391-paper-lscm-anchored-least-squares.md) |
| PARTIAL | VW-392 | [UV全局重叠与折叠独立门禁](tasks/VW-392-paper-lscm-uv-injectivity.md) |
| PARTIAL | VW-393 | [米制纹理密度与图集坐标分离](tasks/VW-393-paper-lscm-world-scale-material.md) |
| PREP_REVIEWED | VW-394 | [有界纹理图集打包和边缘隔离](tasks/VW-394-paper-lscm-atlas-packing.md) |
| REVISE | VW-395 | [真实建筑UV连续性与成本独立对照](tasks/VW-395-paper-lscm-independent-uv-benchmark.md) |


**14:24 五项返工复验结案**：231/235 2/2精确tree、25/25原测，总五份53/53。231 PARTIAL：真实40/40整面删除已拒、旧单端缝/90°硬折/非边均拒；stale features可放不存在边，NaN/181°阈值导致四面体塌成重叠面仍allowed，非法cost归零。235 PARTIAL（数学/合成），整体验收门禁仍未过：1500二次型参考误差2.84e−14、合成74→54和20→15面积材料精确；所谓真实JSON取不存在w/h而默认12×6合成条带，窗口设在墙外，ID虚构。独立真实城市10quad原20→20且不改数组亦误报倒面，0.03/0.06m边缘封堵0.06/0.12m²、跨5m不同身份互换、虚构成员及小重叠PASS。不得称真实减量。GPU/像素WAIT_INPUT，无生产改动。213项68 PREP_REVIEWED/121 PARTIAL/8 REVISE/16 READY。


### 论文研究第28批：通用工具链与多级中间表示（14:28，主人明确提前发布）

Chris Lattner et al. (2021), *MLIR: Scaling Compiler Infrastructure for Domain Specific Computation*, IEEE/ACM CGO pp.2–14, DOI [10.1109/CGO51591.2021.9370308](https://doi.org/10.1109/CGO51591.2021.9370308)，[Google Research](https://research.google/pubs/mlir-scaling-compiler-infrastructure-for-domain-specific-computation/)，[LLVM官方文档](https://mlir.llvm.org/getting_started/Faq/)。借鉴可组合的类型/处理步骤与中间数据契约，优先整合准确已入库工具而非增加同类计算器。统一明确阶段、身份、来源、版本、适用域、失败回退和证据强度；保留既有工具原始固定输入和校验；不引入整体框架、不改变生产、显示优化不能改物理权威；真实单栋仅按实证级别声明。产品基线 `10a9fb36c11c9680e0d15a9a3065eeae7227d437`。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-396 | [通用补丁工具注册表与兼容性清单](tasks/VW-396-paper-mlir-toolchain-registry.md) |
| PARTIAL | VW-397 | [通用多阶段中间数据合同](tasks/VW-397-paper-mlir-toolchain-typed-ir.md) |
| PARTIAL | VW-398 | [通用逐阶段源身份与误差追溯](tasks/VW-398-paper-mlir-toolchain-provenance.md) |
| PARTIAL | VW-399 | [通用处理步骤声明与验证器](tasks/VW-399-paper-mlir-toolchain-pass-contract.md) |
| PARTIAL | VW-400 | [统一实际数据捕获适配接口](tasks/VW-400-paper-mlir-toolchain-capture-adapter.md) |
| PARTIAL | VW-401 | [统一已归档工具的只读分析适配器](tasks/VW-401-paper-mlir-toolchain-tool-adapters.md) |
| PARTIAL | VW-402 | [通用阶段失败、回退与独立证据门禁](tasks/VW-402-paper-mlir-toolchain-failure-gate.md) |
| PARTIAL | VW-403 | [真实单栋通用工具链独立端到端验收](tasks/VW-403-paper-mlir-toolchain-single-building-chain.md) |


**14:46 第26批VW380–387独立复验**：8/8精确原件/tree，18/18原测通过；送审基线为当前10a9fb36（比任务初发149ce7a仅增加已批准离线工具与索引），独立检查真实源与Three bake。380 REVISE：120/120真实源缺center/size/material，默认原点单位盒，全部不符真实AABB，max26.869m；两seed387/436件4644/5232真实三角，伪盒边界/硬折统计失真。381 PREP仅同切平面有限旋转对称，4000独立误差≤2.254e−14；跨90°折面平行运输本应1却0。382 PREP限预检同平面图，250独立谐和解误差≤1.18e−9rad；未收敛、极值、重边需严格拒。383 PARTIAL：2500量化点oracle误差≤1.01e−14m，但实物轮廓0.5m网格186/387及211/436件零面积仍ALIGNED，0.1m仍47/387及62/436；不可替换权威几何。384 PARTIAL：500角度0差，真实4644硬边/2322软边分类同数但6966均无对应真实edge key；直接parts为0约束、空/伪ID/NaN/开口缺loop可过。385 PARTIAL：500矩形网格105146三角面积max7.11e−15，限二维轴对齐矩形，非法极值、复杂轮廓、洞、预算无门禁。386 REVISE：平移100m+抬77m、等面积重叠漏面、材质替换获PASS；真实4644原始三角自身被拒。387 REVISE：3真实场景387/795/436件皆使用1x1x1默认盒；真实首栋9288verts/4644tri CPU属性+索引613008B、position+index167184B，声称142416→133128B纯算术，没有真正候选mesh；A/B/A同一hash两次，非重建。真实GPU/像素/实战WAIT_INPUT，无生产修改。2 PREP/3 PARTIAL/3 REVISE。221项70PREP/124PARTIAL/11REVISE/8RECEIVED/8READY。


**14:48 第27批VW388–395独立复验**：8/8精确SHA/tree、14/14原测。真实Node bake nw_01 387件、9288顶点UV、4644三角、14 roles/8 semantics。388 REVISE：58B只是id/partCount/default材质统计，未读UV。389 PARTIAL：真实4644三角分2322个双三角chart，各4边，但焊接闭盒/NaN阈值返回0边闭chart，无可展开证明。390 REVISE：面积公式漏边长因子，实际4644三角CR残差误差≤6.3e−12但面积偏148.48m²、能量偏437.99；774反射。391 PARTIAL：2322实际平面chart求解，独立最大CR1.14e−11，1935正向原UV复原≤8.26e−11m，387翻转差至32.4052m；全锚点分支假零残差、非法索引/NaN可过。392 REVISE：30/30精确嵌套重叠反例漏判，交换三角顺序改变结果、极值NaN仍PASS。393 PARTIAL：局部米制转换有效，真实49共面同角色邻接首对同一点UV[1.62,10.09]与[0,0]，断缝未解决；NaN等非法值仍SEPARATED。394 PREP仅合法整数基础shelf，160组158成功布局无边界/gap错误；每侧2px需4px时只有2px，零/NaN图集及半像素非法输入仍过，未验mip。395 REVISE：387/387实际源件无size/dim/material，均默认盒；74304B正是原有真实aUv大小，不是新增优化实测，所谓A/B/A同字符串、无B。实际真实CPU bake 169.26ms单次，不是GPU；原报告0.243ms仅默认值计数。真实像素/GPU/实战WAIT_INPUT，无生产变更。1PREP/3PARTIAL/4REVISE；累计221项71PREP/127PARTIAL/15REVISE/8READY。


### 论文研究第29批：通用工具链依赖、增量重建与缓存（14:50）

Andrey Mokhov, Neil Mitchell, Simon Peyton Jones (2020), *Build systems à la carte: Theory and practice*, Journal of Functional Programming 30, e11, DOI [10.1017/S0956796820000088](https://doi.org/10.1017/S0956796820000088)，[作者与全文](https://simon.peytonjones.org/build-systems-a-la-carte-theory-and-practice/)。借鉴调度与重算分离、动态依赖与增量验证，集中解决已有工具重复抓取/重算、缓存失效和证据来源错配；不同于396–403的接口和单次链路。原工具保留，所有前后端遵守单一事实源，禁止默认几何/UV或旧快照冒充当前真值。固定产品基线 `10a9fb36c11c9680e0d15a9a3065eeae7227d437`；仅离线、独立原型，未改生产或实战。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-404 | [现有工具真实读取依赖与版本足迹](tasks/VW-404-paper-build-tools-dependency-footprint.md) |
| PARTIAL | VW-405 | [确定性依赖执行与共享计算调度](tasks/VW-405-paper-build-tools-scheduler.md) |
| PARTIAL | VW-406 | [动态依赖发现与过期结果拒绝](tasks/VW-406-paper-build-tools-dynamic-dependencies.md) |
| PARTIAL | VW-407 | [内容寻址缓存键与依赖版本失效](tasks/VW-407-paper-build-tools-content-key.md) |
| PARTIAL | VW-408 | [输出不变时的增量截断与证据保真](tasks/VW-408-paper-build-tools-early-cutoff.md) |
| PREP_REVIEWED | VW-409 | [离线结果事务发布与失败回退](tasks/VW-409-paper-build-tools-atomic-publication.md) |
| PARTIAL | VW-410 | [增量工具缓存容量与保留预算](tasks/VW-410-paper-build-tools-bounded-retention.md) |
| PARTIAL | VW-411 | [真实工具冷启动与增量重跑独立对照](tasks/VW-411-paper-build-tools-incremental-benchmark.md) |


**15:04 VW380/386/387 对单一事实源的定向返工独立复验**：3/3精确SHA/tree，8/8原测试。三项均PARTIAL，仍不可接生产。380：两真实seed 823成员、9876三角、29628角转Float32逐角全匹配真实Three bake，823语义slot匹配，原真实CPU613008/690624B计数一致，默认盒已消除。实际Float32包围盒813/823内缩最大0.953µm；索引边与几何折边不同，aCol/aUv/aSem其他字段/LOD/街景实例漏查，重复ID、伪hash、蝴蝶/反绕/非流形与1e8坐标退化仍valid。386：500独立3D循环绕序比较零差、四组4644/12972/5232/9540实际mesh自比与逆排列过，旧错位100m+77m、删重、反绕和外来材质拒；但同一成员已知材质互换、UV/owner丢失仍PASS，精准4.5m²两面各重叠仅3m²而漏/增1.5m²仍过，等覆盖换对角线false FAIL，NaN normal tolerance放过倒面，限同拓扑诊断。387：四组位置A hash及actual/A/B定向三角+成员多重集零差、A2==A、B!=A，实际pos+index 167184→92880、466992→259440、188352→104640、343440→190800B；真实full原613008/1712304/690624/1259280B，所有新焊接位置均存在多法线+UV属性冲突，未保存aCol/aUv/aSem/normal/LOD，真实index次序不同，身份字符串也未缩。替换真实color/role/emis/seed导致真实属性变却B hash不变。不能声称全属性/显存/真实GPU减量；候选仅位置几何。真GPU/像素/实战WAIT_INPUT，无生产改动。累计229项71PREP/130PARTIAL/12REVISE/16READY。


**15:13 返工说明核对与补齐**：当前19个REVISE任务均可在各自原任务文件直接阅读独立失败原因与重验要求。172、177–182原有逐项反馈；225、283、317、346、347、363、375、379、388、390、392、395已补入各自任务文件（12/12回读核实），不改变编号、基线、范围或生产。执行者按原编号修复明确反例，而非重写全部；PARTIAL保留受限正确内核，未通过部分仍需独立复验。最新状态以本账本为准。


**15:20 两批通用工具链回执**：396–403八份79,588B、404–411八份51,709B，独立patch/报告SHA及字节均一致，基线10a9fb36、64新增独立docs/tests/tools，已交原生Sol四组独立复跑，未改生产。提交者Node18环境限制两已归档捕获；独立验收以实际可用Node24和真实源为准。

### 论文研究第30批：单次计算组织、局部性与分块融合（15:20）

Jonathan Ragan-Kelley, Connelly Barnes, Andrew Adams, Sylvain Paris, Frédo Durand, Saman Amarasinghe (2013), *Halide: A Language and Compiler for Optimizing Parallelism, Locality, and Recomputation in Image Processing Pipelines*, PLDI 2013, pp.519–530, DOI [10.1145/2499370.2462176](https://doi.org/10.1145/2499370.2462176)，[MIT作者稿](https://dspace.mit.edu/entities/publication/a1eb8c3a-91fe-40d7-978d-16b31cf11178)。借鉴固定算法结果而探索内部计算组织，减少重复遍历、中间数组、局部多余读取；不同于396–403接口与404–411跨任务重建。以真实已归档工具的实际循环及数据为参照，保留原几何、UV、身份、源版本与误差门禁。不引入Halide，不改原工具/生产、物理/碰撞/眼睛权威。固定产品基线 `10a9fb36c11c9680e0d15a9a3065eeae7227d437`。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-412 | [实际研发工具的数据循环与内存访问画像](tasks/VW-412-paper-halide-actual-loop-footprint.md) |
| PARTIAL | VW-413 | [局部数据区域及依赖边界推导](tasks/VW-413-paper-halide-region-propagation.md) |
| PARTIAL | VW-414 | [局部深度/法线分块及邻域重叠](tasks/VW-414-paper-halide-tile-halo.md) |
| PARTIAL | VW-415 | [真实构件数据单次遍历与中间数组缩减](tasks/VW-415-paper-halide-scan-fusion.md) |
| PARTIAL | VW-416 | [确定性分块统计与并行归并](tasks/VW-416-paper-halide-ordered-reduction.md) |
| PARTIAL | VW-417 | [局部重复计算与中间存储取舍](tasks/VW-417-paper-halide-recompute-storage.md) |
| PARTIAL | VW-418 | [真实工具计算组织方式的独立A/B/A验收](tasks/VW-418-paper-halide-schedule-benchmark.md) |


**15:26 第28/29批396–411独立验收结案**：16/16精确SHA/bytes/tree，39/39新增原始测试（14+10+8+7）。Node24.24/Python3.12可实际复跑五套原归档工具，38/38原测试、8/8原CLI，另独立63源码pin、9/9原CLI；先前Node18的两个capture版本阻塞已排除，真实GPU/像素/实战仍WAIT_INPUT。真实原数据分别为CHC387件4644tri768ray/737hit、depth4225样本/436严格法线、facade30栋12641件/3892有效矩形、extrusion30选定、numeric 263/1827定向。五套工具可分别复跑，不等于同一源整栋全链路已成功。
- 396 PARTIAL：7入口/归档版本真实匹配，实际工作树源码变更而HEAD不变仍PASS，伪CLI/commit/schema/任意RUNTIME等可过；限索引。397 REVISE：真实poly/origin/yaw/z/role/UV缺失，伪hash/非法阶段/空batch可过，伪parent_tag绕权威。398 REVISE：真387件与独立bake位置/index吻合，但将LOD tier当材质导致387/387错误，range错1000/伪ID/混world也PASS。399 PARTIAL：200随机合法DAG拓扑顺序正确，但NaN预算、伪类型、命令字段、analysis写权威及display→analysis→SourceAsset可过，仅纯DAG保留。
- 400 PARTIAL：4真实capture原始SHA可重跑，但hook两项丢payload/真实字段，伪camera/id/triangles/元hash仍share；变更实际源码候选仍PASS而原CHK拒。401 PARTIAL：3原CLI适配实际重跑，parse overhead .918/1.113/.526ms；伪PLAYER_READY/错hash/FAIL仍VERIFIED，缺字段直接异常，未适配实际可用的facade/depth。402 PARTIAL：正常FAIL/UNKNOWN/WAIT_INPUT回退有效，但空阶段、旧摘要、重复stage、伪rev、闭包篡改旧snapshot仍可commit，非实际强门禁。403 REVISE：真A1/A2捕获hash一致但无B执行、extrusion仅capture，与nw_01身份交集10/387、numeric交集0、facade交集133、depth同UID/pos但不同相机/快照；空输入/seed999仍OFFLINE_PREP。必须真实同源且不兼容时WAIT_INPUT，不能虚称全链。
- 404 REVISE：Python hook真实10仓内reads，少报9个仍PASS，工具名不同还EQUIVALENT；Node24真实立面源与旧快照hash一致，未OS级trace。405 PARTIAL：实际归档DAG共享capture一次、纯不可变任务调度顺序正确；readonly=False可并发、共享可变串/并结果1/0、失败后兄弟仍运行、取消仅启动前。406 PARTIAL：纯显式同步回调有效，但源变后旧缓存仍PASS、捕捉自环后PASS、source遮住task；缺真实动态依赖/恢复追踪。407 REVISE：伪hash/非法unit/role/rev/duplicate ID通过、int/str键及tuple/list碰撞，真实源改变不自动失效。408 PARTIAL：150合法DAG失效闭包0差；乱序/缺依赖/循环/新边/同ID/空hash负rev仍CUT。409 REVISE：实际崩溃后重试VERSION_ALREADY_EXISTS、两个进程共用.current.tmp导致假PASS及异常；旧rev覆盖新rev、{}manifest被接受、1B预算实际残留1463B。410 PARTIAL：200合法账面贪心0差，但实际60500B文件未回收，live handle 50000B；负计数、NaN和同key同时keep/evict可过。411 REVISE：真实原工具独立clean与合法重复一致，实际grammar/layout源码变更原工具拒绝/WAIT_INPUT，候选warm仍HIT且exec0；只缓存元数据非实际23492B结果，无实际变更B和独立fresh numeric。所有GPU/实战未知，9 PARTIAL、7 REVISE；7项已在原任务逐份补齐失败原因及返工验收。236项71PREP/139PARTIAL/19REVISE/7READY，0 RECEIVED。未改生产。


### 论文研究第31批：现有编译器/眼睛的有限转换验证（15:50）

Nuno P. Lopes, Juneyoung Lee, Chung-Kil Hur, Zhengyang Liu, John Regehr (2021), *Alive2: Bounded Translation Validation for LLVM*, PLDI 2021, DOI [10.1145/3453483.3454030](https://doi.org/10.1145/3453483.3454030)，[作者论文页](https://web.tecnico.ulisboa.pt/nuno.lopes/pubs.php?id=alive2-pldi21)。借鉴对具体转换的有限独立语义验证、可复现反例、预算及未知边界；针对现有形状编译、VEC1前后端及眼睛原函数，不使用LLVM/Alive2框架，不重复工具注册/缓存或单次源自比。严格单一事实源，有限覆盖不是全域证明，固定产品基线 `10a9fb36c11c9680e0d15a9a3065eeae7227d437`，仅独立离线研究，不改生产或实战。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| REVISE | VW-419 | [向量编译转换的有限适用域与证据合同](tasks/VW-419-paper-translation-validation-bounded-domain-contract.md) |
| REVISE | VW-420 | [编译器格点形状旋转镜像的有界等价](tasks/VW-420-paper-translation-validation-lattice-transform.md) |
| PARTIAL | VW-421 | [占用格到物理尺寸和真实表面的边界验证](tasks/VW-421-paper-translation-validation-physical-bounds-refinement.md) |
| PARTIAL | VW-422 | [后端向量增量转换的有限逐槽等价门禁](tasks/VW-422-paper-translation-validation-delta-kernel-equivalence.md) |
| REVISE | VW-423 | [前端场景JSON与VEC1提交状态机有界验证](tasks/VW-423-paper-translation-validation-scene-transition-refinement.md) |
| REVISE | VW-424 | [眼睛投影记录与分页的有界无损验证](tasks/VW-424-paper-translation-validation-eye-projection-refinement.md) |
| PARTIAL | VW-425 | [通用有界失败反例最小化与独立回放](tasks/VW-425-paper-translation-validation-counterexample-minimizer.md) |


**15:52 两批回执**：VW412–418七份/报告48,094B、388/390/392/395四份定向返工/报告90,932B，全部独立SHA/字节与报告匹配，固定产品基线10a9fb36，只新增独立docs/tests/tools。按四组原生Sol复跑真实原工具（本机Node24）与独立负例，未改生产。最新状态243项71PREP/139PARTIAL/15REVISE/11RECEIVED/7READY。


**15:58 第30批412–418独立验收结案**：7/7 exact、11/11原测，独立固定62/63源码blob，Node24实际归档depth/extrusion/facade及其它原CLI 9/9可运行。412 PARTIAL仅静态AST；候选2178读/3.7ms为手写合成，真实raster p50 46.781ms、独立tracemalloc峰2,388,776B、27864位置读取及16460像素循环；真实3栋30件135对/12重叠。413 PARTIAL：1000有限矩形、真实400区域min/8层零差，原验证全图越halo仍MATCH、非法NaN半径/非整数通过。414 REVISE：8450次全图调用非tile；原436严格真实法线 vs候选1038，281共有全超0.001°、max57.135°，额外757/漏155。415 REVISE：真实facade3892/3892与extrusion30/30均MISSING_MATERIAL，两个自写简化函数并未调用原工具；投影15568→3892读不保真实几何/身份，不同ID/位置/角度同hash、真实owner/yaw/退化漏。416 PARTIAL：真实投影133/3892件各50独立乱序分块零差，极端[1e16,1,1]不同chunk结果不等仍PASS，NaN/负/无身份等可过，非真并行。417 REVISE：合成sqrt，前策略中间数组未释放、源在tracemalloc之外，非完整峰值，fsum与朴素n262144差0.008159637；真实独立深度子阶段三组同语义可相等但非候选。418 REVISE：65²合成、仅总和、A2复用源；真实反射错位2490/3969内点仍ok（sum仅2.91e−11），随机热26次p50 full1.268/tile1.327ms无提速结论。四个REVISE已逐原任务补失败与验收，三PARTIAL限内核。

**15:58 第27批四项UV R2独立验收**：4/4 exact，20/20原测。388 PARTIAL：真实两seed六栋3165成员/75960顶点/37980三角五属性与index原始位型和真实role都匹配，旧58B桩实质修复；但LOD tier-local offsets直接读取compact index，漏18252/重复18252/错成员19428真实三角，首栋接缝键4500→2332（非像素缝），伪hash/身份/空范围仍过。390 PARTIAL：37980真实面+1000独立100位Decimal普通比例测试全对，最大面积/CR/能量误差5.6844e−14/3.4281e−14/1.7054e−13；旧面积75vs7.5、反射及极小普通面已修，超极端有限比例仍误拒/除零，非法bool/索引/零UV仍ok。392 PARTIAL：30/30旧嵌套、2379独立精确交集含1550正例零差，唯一ID顺序不变；非法重复/空NaN id、bool、混合元数据、过大整数仍异常或假PASS，限合法binary64精确核。395 REVISE：真实A/B UV数组及独立A2全原属性稳定，默认盒已修，但933/1802成员错误读取LOD局部范围、10152/21624真三角漏并重复同数，846未变却100% adopted；独立全真实B出现7648零面积（A0）、1912非零反绕、3824正面积重叠对、532原连续同角色/法线边被裂开，真实能量三栋2.191×/2.950×/2.369×。原完整CPU 2,854,368B，候选A遗漏518,976B aCol，额外345,984B仅并存。真实源码变更后伪pin仍允许；严禁作为当前UV替换。四任务原文件已补本轮结论与门禁。GPU/像素/实战均WAIT_INPUT，无生产修改。合计11份31/31原测，6 PARTIAL、5 REVISE。243项71PREP/145PARTIAL/20REVISE/7READY，0 RECEIVED。


**16:11 两批定向返工回执**：397/398/403/404/407/409/411七份125,979B与172/177–182七份719,524B（均含独立报告），全部原件SHA256/字节与报告吻合，固定base10a9fb36，只新增docs/data/tests/tools。172本次纯文本SVG，无PNG二进制。四组原生Sol按旧独立失败反例继续复验，产品main不改。论文243项71PREP/145PARTIAL/13REVISE/7RECEIVED/7READY，另7早期返工正在验收。


**16:15 两批14项R2独立复验**：14/14精确SHA/bytes/tree、104/104原测（工具链26、早期78），均无生产改动。397/398/403/404/407/411六PARTIAL、409 REVISE。真实三栋1,802构件/21,624tri独立memberAt全对，397闭合显式伪tag修复但伪SHA/跨建筑父链仍过；398真实role/全局range修复，但全部1802逐件材质摘要仍用了整楼hash，未传source_entries允许伪ID/假SHA，LOD和世界修订仍错；403实际A/B/A、Node24五原工具均运行，实际交集10/387、0、133、387且depth相机不同，不能同源全链，假89B非空数据仍OFFLINE_PREP=true。404真实numeric 10 reads、1/10少报拒但伪1/1过，child外读与读后改漏；407类型撞键修复，未校依赖实时字节仍旧键；409并发和两崩溃点修复，损坏manifest后发v1/rev0却删除两个已提交目录并倒退PASS，损坏pointer也误删，预算未计指针/完整历史；411可缓存全字节与A2、真实grammar修改MISS+原pin拒，但numeric实际10 reads漏8个，layout变更原工具exit2而warm HIT。完整门禁仍不合格。
- 172 PARTIAL：真SVG及公开Sol摘要106/106值吻合，145 measured/45明确UNKNOWN，155图格色阶吻合但原CSV当前不可取得，图仅31行、81灰格，8/8新反例可伪GPU ref/winner/删值/错单位/伪SHA，需生成PNG后原CLI才过。只能历史汇总。177 REVISE：旧0.18柱侵入已拒、4样本176开口639附件，但100m穿层、楼层999、负门槛、错误glazing host、NaN及真实42%自报99%、空构件可过。178 REVISE：3旧足迹局部修复、标高递增拒旧负例，但22级双跑10.24<14.08㎡仍过，0.121×64m L梯、零占地未知梯型、远离楼100m、负楼板/虚假二楼外门均过。179 PARTIAL：审美阈值降软、原非法输入拒、固定变量正确；负纹理参数、字符串布尔、极端有限值仍过或崩。180 REVISE：单scene部分正确，跨场景undo先删5成员后异常、合并两scene撤销不复原、NaN代号及0.1m反向墙体仍过。181 REVISE：payload冻结和三角拒修复，但80m悬空、假host50m门、虚假bridge、重叠挤出、pending篡改及NaN仍过/抛。182 REVISE：空楼及40m虚报1格已拒，但未调用compile_shape，门框实际20格vs包围48，虚报100格、offgrid、假连接、重复/重叠、NaN漏或崩；6正例只是孤立构件，DRAFT_NOT_GATE_READY。真实GPU/实战WAIT_INPUT。

**16:15 第3批8项返工回执**：VW225/283/317/346/347/363/375/379 共116,343B含报告，全部SHA/bytes与报告一致，固定10a9fb36、仅新增独立工具/测试/文档，四组原生Sol复验，未改生产。论文243项71PREP/151PARTIAL/6REVISE/8RECEIVED/7READY；早期2PARTIAL、5REVISE。


**16:18 第三批8项最新返工独立结案**：8/8 exact SHA/bytes/tree、32/32原测。225 PARTIAL：60组1–6层嵌套及网格1/4/16/49面正确、旧三层64/tiny/交叉修复，2500有理交点及200图1845割边零差；内环添对角线净地应64却28、共享顶点外环丢、T/共线未分段可过、先round导致1.4e−12面丢、极值溢出。317 PARTIAL：70普通曲线极值独立准确、旧尖点和近升阶修复；低采样真峰.22315644却.0933333，阈值误IN_DOMAIN，新极小近升阶真峰1.7024873e19却1.5509566e19，非法阈值/样本仍可过。283 REVISE：CLRS 8/32/128/512面全部返回0tri却lossless TRUE，digest符号篡改仍过，RAW任意索引可过；真实1802构件21624tri均fallback333174B对zlib160176B，漏其他属性2075904B。346 REVISE：旧bool/float/未verified改善，但伪GL字段、缺FBO/读回、无附件/字符串false等仍ACTIVE，无真实GL。347 REVISE：双零/NaN修复，但复制ref/伪来源、错误值/错帧/局部大误差仍PASS，独立红蓝次序错位全像素MAE .1667过。363 REVISE：真实60组540射线/1080判定独立Fraction零差，CPU窄域核心可保留；实际验收可选记录缺省、9/10漏自报0仍过、异ID重复/NaN/退化/空数组仍过。375 REVISE：24/24真实自比、刚体/镜像过，明显剪切/缩放拒；接口不接收拓扑，24/24删面保留顶点仍EXACT，0%法线覆盖及NaN平移仍EXACT。379 REVISE：30栋12641成员151692tri、真实20,023,344B CPU上传数组，0真实全属性共享，10520形状近似成员原UV/语义不同；JSON4,345,876→6,140,900B(+41.3%)；伪来源与属性变更仍可报698→606B零误差，但重烘焙aSem差27。6等最新失败已逐原任务补且读回；前14件的6个REVISE亦已补原任务，所有未生产改动。累计243项71PREP/153PARTIAL/12REVISE/7READY，早期另5REVISE。


### 论文研究第32批：都市表面梯度法线合成与材质细节（16:20）

Morten S. Mikkelsen (2020), *Surface Gradient–Based Bump Mapping Framework*, Journal of Computer Graphics Techniques 9(3):60–90，[出版全文及资料](https://jcgt.org/published/0009/03/04/)。借鉴统一世界表面梯度、分层凹凸细节及三平面投影；当前引擎已有bumpN/twBumpN，需先复用并诊断现行显示，而不是重造。与LSCM UV重排或深度重建区别，不修改真实几何/UV，不改变物理法线或权威观察。用户另委托Opus独立前端美术、AGY工具链封装，本批仅Helium数学与独立参考，不限制美术创意。固定基线 `10a9fb36c11c9680e0d15a9a3065eeae7227d437`。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| REVISE | VW-426 | [都市与实战材质法线现有调用链](tasks/VW-426-paper-surface-gradient-actual-bump-source.md) |
| PARTIAL | VW-427 | [世界空间表面梯度与扰动法线数学](tasks/VW-427-paper-surface-gradient-surface-gradient.md) |
| REVISE | VW-428 | [不同UV与法线贴图转换的一致性](tasks/VW-428-paper-surface-gradient-normal-map-basis.md) |
| PARTIAL | VW-429 | [基础材质与细节法线的同空间叠加](tasks/VW-429-paper-surface-gradient-layer-composition.md) |
| PARTIAL | VW-430 | [三轴世界投影法线细节的连续性](tasks/VW-430-paper-surface-gradient-triplanar-continuity.md) |
| PARTIAL | VW-431 | [都市材质的多尺度微细节参数草稿](tasks/VW-431-paper-surface-gradient-material-layer-style.md) |
| PARTIAL | VW-432 | [法线细节远近衰减及真实着色成本](tasks/VW-432-paper-surface-gradient-detail-lod-budget.md) |
| REVISE | VW-433 | [真实建筑法线层效果及同机位独立验收](tasks/VW-433-paper-surface-gradient-independent-bump-ab.md) |


**16:50 第三轮返工回执**：VW409/177/178/180/181/182 六项已取得独立原件与报告；哈希/字节均与声明一致，固定main 10a9fb3，三组原生Sol独立验收中，未改生产。

### 论文研究第33批：都市材质微表面反射与掠角高光（16:50）

Eric Heitz (2014), *Understanding the Masking-Shadowing Function in Microfacet-Based BRDFs*, JCGT 3(2):48–107，[出版原文](https://jcgt.org/published/0003/02/03/)。研究微表面可见面积、Smith遮挡及联合遮挡、反射能量和掠角高光，区别上一批表面梯度、场景AO/阴影。当前真实city/finish及tw_live_material_bridge已具rough/spec/metal与经验幂函数高光。仅独立数学、参考参数和诊断；Neon接替Opus负责实际美术，AGY负责工具链，不改生产或权威几何。固定main `10a9fb36c11c9680e0d15a9a3065eeae7227d437`。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| REVISE | VW-434 | [都市及实战粗糙度与高光真实调用链](tasks/VW-434-paper-microfacet-actual-roughness-consumers.md) |
| PARTIAL | VW-435 | [微表面法线分布及面积归一化](tasks/VW-435-paper-microfacet-ndf-projected-area.md) |
| PARTIAL | VW-436 | [Smith 遮蔽项与可见投影面积独立真值](tasks/VW-436-paper-microfacet-smith-visible-projection.md) |
| PARTIAL | VW-437 | [联合遮挡与掠角高光稳定性](tasks/VW-437-paper-microfacet-joint-masking-shadowing.md) |
| PARTIAL | VW-438 | [高光能量与反射一致性独立验证](tasks/VW-438-paper-microfacet-energy-reciprocity-oracle.md) |
| PARTIAL | VW-439 | [都市材质角色的可控粗糙度与反射参数](tasks/VW-439-paper-microfacet-material-role-parameters.md) |
| REVISE | VW-440 | [微表面着色独立实现成本与能力探针](tasks/VW-440-paper-microfacet-shader-cost-and-capability.md) |
| REVISE | VW-441 | [真实都市微表面显示同机位独立 A/B/A](tasks/VW-441-paper-microfacet-independent-material-ab.md) |


**16:53 R3 六项独立结案**：6/6精确SHA/bytes/tree，87/87原测通过，六项仍REVISE（保留有效有限核心，不进入生产）。 VW-409：7/7。原10种常规损坏已能fail-closed，16并发正常，597B拒而598B允许的预算边界有效。严重新反例：真实子进程在原子pointer成功替换之后、pending marker清除之前崩溃；丢失pointer后cleanup PASS却删除已提交v1；真实v2 postcommit crash后人工回v1，cleanup又删已提交v2；错hash、错revision marker也能删合法v2。  VW-177：23/23。原公寓正例实际底层覆盖40/40/42.4691/42.5%均低于最低45%，目标68%超过开口上界；商办目标78%>56.2963%上界，仍只记录底层比不使用判定。新12非法假PASS，复制同一玻璃异ID使38.63%虚增77.26%；假bay/宿主、浮门、穿楼板、巨mullion/错误kind/layer/50m深度。  VW-178：12/12；旧11/12非法已拒，仍上层假外门绕过楼梯。新15非法PASS、2崩溃：0.01×0.01门自报宽1.6、无几何门/廊、错误/无zone连接、窗外非邻接廊、远离楼梯或0.01×0.01平台、错误zone/16.9级、假井道层号反向井底、建筑外家具、重叠zone、地下假外门、非有限zone及缺bounds。  VW-180：16/16；原跨scene同名add→undo→redo A/B/A/B正确，拖动分历史，NaN/None tombstone及0.1m层拒。仍旧generation=1重放通过，删除复生同名墙可用旧generation=2移动；不同scene同位置不同building地块相互串扰。初始重复canonical覆盖，move undo缺成员仍成功并改状态，删除无dirty范围。  VW-181：22/22；旧悬空、未知宿主、假巨门、EXTRUDE撞楼/NaN、pending soft篡改已拦。缩矮支撑后上层浮0.8m仍过、宿主变矮门超出仍过；假的DELETE bridge、连接指定远target但碰别栋仍过；自报wall_width=100使超细边柱通过，重复门位置未检，ADD_FLOOR NaN崩、未知roof先VALID后KeyError、pending合法高度篡改仍提交、offgrid override通过。  VW-182：7/7；已真实调用权威compile_shape，虚高低count/offgrid/重复门连接/实体占用重叠反例改善。真实frame(6,8,1,door=True)=20格，孔x=.4..1.6,y=0..2.4与真实格0相交，却L3整盒错误OPENING_BLOCKED拒合法门。NaN层高/标高、伪source、非法角色、4元origin、无门、未知opening、无几何梯、楼层重叠/相隔100m、door='false'强制true仍过；NaN顶点崩，摘要漏kind/door/cell_byte/door_no_sill/target_scene。 各编号已逐文追加最新复验原因、限制与修复门槛并读回。当前论文259项71 PREP_REVIEWED/153 PARTIAL/12 REVISE/23 READY；早期另5 REVISE。产品main未改。


**17:02 第31批七项回执**：VW419–425 原件及报告全齐，7项字节/SHA均匹配、固定main10a9fb3、28项新增独立工具/测试/文档。三组原生Sol独立验收，未改生产。GPU/实战 WAIT_INPUT。


**17:05 第31批独立验收结案**：7/7精确，7/7原测试（另13+10旧权威测试）；4 REVISE/3 PARTIAL。 VW-419 REVISE：原1/1。只检四条文件名存在和SHA长度，64位非十六进制/空格、未知pass、bool域界、未知上限、VERIFIED附反例均过，四份零字节假源码也标ok。需真实基线hash、精确生产四条调用及证据文件内容、已知pass/有限域契约，对伪来源和矛盾状态拒绝。  VW-420 REVISE：原1/1。独立5200组真实编译器形状整数映射数学0差，但与生产shape_cells锚定4550/5200不同，先正确锚点归一才0错。171真实建筑件×8=1368自比过，删除占用格1232组仍VERIFIED、换材质/锚定/身份1368组恒等。bool/float/NaN/Inf、字符串mirror、32769格超限仍过。需独立候选目标、真实格锚点与完整属性/拓扑/有限合法域对照。  VW-421 PARTIAL：原1/1；独立360组实际compile_shape，格中心转边缘后physical_bounds精确一致，360扩边拒；直接真实中心误拒360。真门frame20格/82面、panel48格/124面同AABB仍VERIFIED，不能证明表面/洞口；非法fraction/bool/duplicates/NaN/无限tol/超预算过，短元组崩。保留严格合法边缘AABB公式；真实表面和完整输入另待。  VW-422 PARTIAL：原1/1；独立真lakeside_cottage360槽6504B，权威env_delta_parts产3槽[0,23,359]90B，对照编码一致，错误alpha槽23 REFUTED；Node24旧header拒短包。候选仅dict，缺实际wire/header/scene/owner/固定槽；None、NaN、signed zero、bool=1、非法/越界槽和错destroyed同字典仍过，混类型崩。仅有限可信字典比较，非VEC1 gate。  VW-423 REVISE：原1/1；实际基线两VEC1 360/471 cells，6504/8502B。截1B/改魔数/多1B原权威gate3/3拒，候选仅SHA长度3/3 VERIFIED，非hex/bool rev/异scene重复payload仍过，list hash抛；真实FSM支持变scene tick20→1、同tick重启、JSON-only，候选错拒。需实际snapshot gate和scene/frame pairing/reconnect/schema输入，明确阶段与重启反例。  VW-424 REVISE：原1/1；真实基线makeShapeEye读取360单元（非浏览器）、360/52页，8cap真截断8/2页，旧capture过期。候选原记录没有id/capture_id直输FAIL；手拼ID后位置改999、尺寸负/材质9000、混帧重标、截8/360当无损、倒序/巨页/空页均PASS。需消费真实API捕获、源帧/页cursor/记录内容/字节与截断、非零整体覆盖，伪造与遗漏拒绝。  VW-425 PARTIAL：原1/1；独立真VEC1失败谓词，5变体经6步缩至单个short-tail，原JS拒而候选过。工具只同一caller predicate，无独立replay、失败签名、严格预算；max_steps≤0未缩仍MINIMIZED、浮数和字符串布尔过、故障类型可切换，非单调全局1却返回2、未尝试空。仅确定性明确失败签名/布尔谓词的贪婪删块候选，不保证全局最小。四项返工已逐原文写明并读回。

**17:04 第32批回执**：VW426–433 八项原件+报告，8/8哈希/字节匹配、固定main10a9fb3、32新增路径。三组Sol复验中，未改生产。


**17:07 第33批回执**：VW434–441 八项原件+报告，8/8实际SHA/字节匹配，固定main10a9fb3，32新增路径，2组原生Sol独立验收中。未改生产。


**17:11 第32批表面梯度独立结案**：8/8精确、8/8原测，3REVISE/5PARTIAL。 VW-426 REVISE：原1/1；漏扫实际city/finish shaders.mjs bumpN及调用，全部文件缺失或纯注释假源均ok。需真实源码、hash/语法/实际调用者、真实角色和属性，拒空或伪源，不能以token或文件存在作为调用验证。  VW-427 PARTIAL：独立真实city3栋+finish两样本2323构件27844三角，世界梯度独立Gram解与shader CPU镜像最大2.52e−6，规范T/B约2.49e−16。108斜面UV双基非单位非正交，错直接用偏差.020948；NaN/零n、零T/B、Inf、eps NaN和背面法线仍接受。仅合法有界正交切线公式，非GPU。  VW-428 REVISE：4096固定XY简单旋转零错但同角度正逆自证、无候选真实basis。4506真实镜像UV及1324斜面无可验证输入，U翻转不调整局部斜率偏差0.6。需真实aUv/normal/position独立导出TBN、镜像手性/退化/不同基准帧明确转换及错误拒绝，禁止仅自建反算。  VW-429 PARTIAL：独立180真实城市材料三角，CPU复合法线误差≤1.42e−15、屏幕切向镜像0。但有限浮点调序1→0、溢出Inf true，bool/法线平行/异源未验、3崩。严格有限同源合理权重的公式可留。  VW-430 PARTIAL：1000普通随机单位向量独立权重误差≤7.78e−16，真实1060斜面缺切向投影最高normal component .04168；变权高度真导数.2候选0，既有live UV阈值两侧高度跳.000595m。无镜像空间，NaN/Inf、超幂异常。只保留有界权重数学，不等于接缝消除。  VW-431 PARTIAL：四草稿验证数字，真都市24角色仅concrete/glass名字匹配，brick需CLADDING、metal_trim无源；finish17角色0直接匹配，实际live64槽未接。bool/极端尺度/未知材质假几何过，None崩。仅美术参数候选，未真实着色。  VW-432 PARTIAL：10001普通样本距离smoothstep单调，但实际city/finish shader使用像素足迹 fp 而非12/48m，真实seed11城12641件151692三角，58有效射线中同距离改分辨率26权重变；CPU候选/HD MAE .337275、44/58差>.1、20本应关闭仍保留细节。skip仅bool无cost，旧shader实际即fade0仍调用；仅候选距离公式，不替换现行着色。  VW-433 REVISE：固定z轴合成正弦B，A2仅重复第一个A前8项hash，不重新运行；全512 B改成10或第9点NaN仍PASS，单样本、bool通过。无真实源/相机/三维构件/材质/帧/pixel/定位，CPU list loop非GPU或公平着色。必须真实相同seed/源与机位三次独立A/B/A、完整像素/几何/ROI采集、控制normal-only并检查坏源/NaN/局部差异；缺输入WAIT。

**17:11 第33批微表面独立结案**：8/8精确、8/8原测，3REVISE/5PARTIAL。 VW-434 REVISE：原1/1；实际3目标0正则命中、空目录仍ok/OFFLINE_PREP，漏city/finish shaders与vector_renderer真实消费者。真实三栋1802件21624面，aSem/role匹配，finish两栋及live64槽有55映射9旁路。需确实核对生产rough/spec/metal着色实际源码与调用/真实数据，源hash、无文件或假注释必须拒。  VW-435 PARTIAL：原1/1；1000普通GGX点公式高精度正确；低alpha归一错误 .001得1.0683、.0001=.2420、1e-6=2.728e-5而真1，alpha1e-10正视抛，>1 cosine/bool过。仅普通有限域点函数；积分需变量替换/自适应及独立收敛。  VW-436 PARTIAL：原1/1；30独立投影斜率积分 maxabs1.46e−16，c1e−200抛、1e−160真4e−160返回0、alpha1e200真可表示却0、非法alpha绕过早退。仅有界正域核心，需稳定数值与输入校验。  VW-437 PARTIAL：原1/1；40独立联合遮蔽积分相关G2 maxabs2.52e−16、互易差2.22e−16、separable≤correlated40/40。极值同G1，separable负alpha、0、NaN及inf、两者cos>1/bool接受。仅普通合法有界公式，非完整门禁。  VW-438 PARTIAL：原1/1；3000独立微面方向稳定Smith相对误差2.05e−13、互易3.10e−15，24独立半球积分.014988–.850614皆≤1、F0=1掠角通过。NaN/Inf、微小alpha抛、cos>1/不可能半向量仍接受；仅合法单次高光核心，非完整漫反/透射/实际shader。  VW-439 REVISE：原1/1；真三都市1802件16实际角色，字面4候选仅concrete+glass=263/1802配，brick/brushed_metal无实际role→sem适配。实际city混凝土 .86/.04、玻璃 .09/.24/.06、金属 .36/.34/.62，与候选参数定义不同且实际为经验pow非GGX。候选参数美术草稿非校准；需真实角色/材质槽/合法参数映射、拒不认识的角色和bool/None，玻璃透射不混同反射，保持实际源属性并分别标现行/候选。  VW-440 PARTIAL：原1/1；可留D函数有限CPU计时，4096调用1.60–2.48ms非完整BRDF或真实GL；无编译、FBO、读回/timer能力，非法bool/float/NaN/极值错误。显式WAIT原生GPU，不能称完整shader性能。  VW-441 REVISE：原1/1；同一A数组前8项重hash冒充A2，无独立实际三次运行/真实source、camera、frame、完整pixel/局部误差；尾部改123 hash不变，单样本/bool过。需真实同源实际入口、同机位独立A1/B/A2全帧与材质身份/几何/回退，非法像素/掉面/错帧/假源严格拒，GPU未有输入保持WAIT。 六项REVISE已逐任务写明最新返工理由并回读；本次三批23个原测试通过，10REVISE/13PARTIAL，无生产改动。论文259项71PREP_REVIEWED/166PARTIAL/22REVISE/0READY，早期另5REVISE。

**17:21 产品主线更新**：主人明确批准仅 AGY R3 单栋离线五工具封装，实际 main [9b03fe4767bcee809bf2a7d79878bca23d84a215](https://github.com/handlast/vector-world/commit/9b03fe4767bcee809bf2a7d79878bca23d84a215)，tree 0738805e6b949020a3b9575502c6ccff714609ed；65/65及真实A/B/A与16真实异常独立验收通过。16独立工具/文档/测试文件，未改游戏、碰撞、生产渲染。R3是可信本地存储的离线研发链，不是实战。

**17:23 回执登记**：R4 177/178/180/181/182/409，283/346/347/363/375/379/414/415/417/418返工，434–441最新扩展版，三批24份原件+报告；全部字节/SHA匹配固定旧10a9fb3；独立验证进行中，旧版结论保留、不混用最新main。Neon视觉候选独立分支d55e2bb未合main。

### 论文研究第34批：同帧批量眼睛射线共享节点（17:20）

Ingo Wald, Solomon Boulos, Peter Shirley (2007), *Ray Tracing Deformable Scenes using Dynamic Bounding Volume Hierarchies*, ACM TOG 26(1)，DOI [10.1145/1189762.1206075](https://doi.org/10.1145/1189762.1206075)，[作者论文](https://www.sci.utah.edu/~wald/Publications/2007/BVH/download/togbvh.pdf)。参考相近射线组合、保守全miss排除与逐射线退路，区别早期单射线/静态LBVH/节点更新。当前固定main9b03fe4新增真实单栋R3可直接采集，眼睛仍只读提交记录；本批仅真实同帧只读观察和CPU诊断，不写权威或生产。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| REVISE | VW-442 | [眼睛同帧多射线真实输入合同](tasks/VW-442-paper-coherent-ray-capture-query-contract.md) |
| REVISE | VW-443 | [多射线包与空间盒的保守全未命中判定](tasks/VW-443-paper-coherent-ray-interval-packet-miss.md) |
| REVISE | VW-444 | [首个活跃射线与共享节点访问候选](tasks/VW-444-paper-coherent-ray-first-active-ray.md) |
| REVISE | VW-445 | [共享遍历与每条射线独立最近可见构件](tasks/VW-445-paper-coherent-ray-packet-hit-order.md) |
| PARTIAL | VW-446 | [同帧观察射线分组的相关性与实际成本](tasks/VW-446-paper-coherent-ray-coherence-and-budget.md) |
| REVISE | VW-447 | [相邻帧观察索引的身份边界和失效策略](tasks/VW-447-paper-coherent-ray-moving-capture-lifecycle.md) |
| REVISE | VW-448 | [真实城市批量观察与逐射线独立 A/B 验收](tasks/VW-448-paper-coherent-ray-real-independent-packet-ab.md) |


**17:32 三批24项返修/扩展独立结案**：24/24原件sha/bytes/tree精确；162/162原测试通过，1限定PREP/13PARTIAL/10REVISE。十项REVISE逐任务写明并回读；其余保留可信有限核心，不表示完整功能已进入生产。
- VW-409 PREP_REVIEWED：8/8。实际exit93后lost pointer、人工回滚和错marker均fail-closed且所有历史原字节保留；16并发、597/598B预算边界正常。只限人工选择并验证的已存在快照，歧义需人工，非自动commit证明或AGY替代。
- VW-177 PARTIAL：26/26。原4公寓真实52/54.4444/52.3457/53.3333%达45%，500并集exact、重复异ID玻璃拒。仍min99%无max、[-1,2]区间、NaN corner、异身份换宿主、实际穿0.1m楼板、20×2 pane/实际.49低于目标.52仍过；保留合法矩形并集/可信生成薄域。
- VW-178 REVISE：16/16，旧12/12与新13/15已挡，崩溃转FAIL。原内门不存在zone、梯与实际from_zone不相交依然误过；缺landing、真实层号但井道离楼100m、真实外廓宽.01m却用深度1.6m自报门宽仍过。必须以真实门、厚度方向、平台及楼梯/所属房间实体交集连通、真实井道空间、实际门净宽独立核验；不能用可达graph自报或放宽门槛。
- VW-180 PARTIAL：19/19。跨scene事务与旧gen/复生/重复等拒，旧缺成员undo原子拒；新incoming_generation=1000重复接受但live仅2→3，删除开口host dirty未增host cache/member gen，add无dirty，redo缺成员仍成功改状态。只留单机正常顺序局部事务。
- VW-181 REVISE：30/30。旧浮空、宿主缩矮、假bridge、重复、NaN、offgrid、仅payload篡改均拒。新offset100/-4、y_offset100、NaN、非法wall_face、5.2门在4.8边仍提交；EXTRUDE3.33非.4网格、DELETE1.9截断、payload和hash同时改仍提交。必须验证实际局部face与法向、真实门窗位置边界、完整finite整数/网格及不可由外部重签的pending版本；不以单一字段自报。
- VW-182 REVISE：8/8。已真实compile_shape，R3 frame20格合法孔修复表面，但真实引擎格中心定义[-.5,.5]×.4，R4从格整数到下一格错半格。真合法x=.2..1.4孔不相交却FAIL，真实受右柱7格阻挡x=.6..2.0却PASS；假source、室外/1000m无solid梯、connector无几何仍过。必须使用真实LatticeShape.physical_bounds与占用中心一致边界，不另造半格，按每连接器真实格、楼层、几何连通独立核验；source真实绑定。
- VW-283 PARTIAL：4/4。8面CLERS+30置换旋转真实解码正确；32/128/512面及90置换S未支持仅RAW fallback，21624真三角索引/位置RAW可用；原2854404B/常规zlib2236080/候选2409186B(+7.74%)、2075904B其他属性仅记账，vertex_count0仍过。仅简单闭网格/RAW核心，不是通用完整压缩。
- VW-346 REVISE：3/3。FBO缺失/真损失回退；纯Python自报RTX/伪GL/伪context、[None,None]/重复附件、context_lost=1/'true'等9种仍激活。需真实已运行WebGL2上下文、实际完整FBO及同一读回、原探针输入/输出/上下文绑定，伪字段不能激活，无法取得GL标WAIT。
- VW-347 REVISE：5/5。旧局部.8尖峰与红蓝互换拒；只加1e−7拷贝、自报来源、空/短/重复frame、交换真实顺序重贴标签、空reference仍通过。需独立真实采集与原帧绑定完整像素、非零有效帧唯一顺序/尺寸/掩码，拒伪造同源拷贝。
- VW-363 PARTIAL：4/4。540真实边射线×2与独立Fraction全零差、B540移位miss，旧missing/duplicate/NaN/9假miss拒。hit_tri_ids假或删、tie1000/candidate1/shared_edge100000、假digest/repeated interior/no邻面/10中5脱网仍过。仅真实射线内核，非完整shared-edge gate。
- VW-375 REVISE：4/4。24真实自比/删面/NaN修复，但24/24重合顶点中异UV/法线改接三角仍EXACT，双边重复面及min_coverage=0全反法线EXACT，rigid_tol8使2×缩放EXACT。拓扑必须实际索引绑定属性、严格双向全覆盖、有限刚体规范不可由caller放宽到忽略真实差异。
- VW-379 REVISE：3/3。真实30栋12641件仍漏emis/room/seedVal、aSem投影损0.85，完整记录4,842,532→6,637,556B，0真实共享；旧hash篡改拒但NaN extra/负count/空id/origin/假role过。需真实全部buffer/属性/成员来源逐字重建，预算计全部，先证等价再谈共享，不报告假GPU收益。
- VW-414 PARTIAL：2/2。真实65×65深度4225格1542 valid，tile1/7/16/32/64逐点等于权威，16局部324格；验收器假hash/多余行/NaN normal及NaN max_deg下180°反向仍过。仅可信有界halo算法；完整gate不合。
- VW-415 PARTIAL：1/1。3892真矩形A/B逐项权威等价，扫描15568→3892，但单次CPU8049→8535ms、peak2.803→2.966MB无收益；假source_rev/空批过，实际UV phase0.46272→0.47814同digest。保留可信融合草稿，源身份及全部members摘要待完善。
- VW-417 PARTIAL：2/2。隔离合成微基准可留，但真65²深度仅可灌私有函数，用固定透视2244真命中0个位置吻合、中位偏36.33m、1981背景误点，聚合掩盖两个1m差。非真实源工具，无GPU。
- VW-418 PARTIAL：1/1。独立真archive输入5种tile及2裁窗逐点齐，436权威法线全匹配，实际镜像2172格抓出；候选额外1793格标valid、NaN/超长法线/NaN阈值仍过，公开基准合成，tile16单次209.48ms>全图165.91ms无收益。仅可信halo数学。
- VW-434 REVISE：5/5。真实源码4套幂函数与bake读取改善，但请求5栋只烘首栋387件8sem代表，7/8具体role被semantic冒充，regex串函数把concrete/cladding metal0读.62、其他多材质读.35；伪source/ID/role/sem/tier/NaN UV/空aCol/缺aSem过。须按真实函数边界、所有被请求楼体与实际属性role/id/LOD绑定，源hash独立验，缺字段拒。
- VW-435 PARTIAL：4/4。1000普通点式相对误差8.88e−16，alpha.001/.0001归一改善到1e−5；1e−6默认128=.59070改192=1.12324，ax=.004/ay1归一.127306，alpha1e−10抛。常规有界点公式，积分欠采样不能作真值。
- VW-436 PARTIAL：4/4。40普通各向异性G1独立值误差1.95e−16；ax=.004/ay1 c=.001真.001，积分.00018106；1e−160应4e−160返回0，1e−200抛，n_theta0抛负值返回0。普通稳定公式可用。
- VW-437 PARTIAL：3/3。35真实方向独立G2误差3.25e−16、稳定Vis在c1e−200正确；直接G2在1e−160仍0和1e−200抛，bool过。合法有界常规和稳定Vis实现可留。
- VW-438 PARTIAL：3/3。3000物理半向量BRDF误差1.92e−13、互易6.15e−15，独立35积分E=.472–.99994≤1；候选粗积分rough.09/70°=.004817真.999679、85°=.002903真.994847，漏窄峰，NaN/额外轴/bool及异常函数过/崩。数学核保留，不作能量门禁。
- VW-439 PARTIAL：2/2。实际3楼1802件语义匹配进步1653/1802，30楼街景12778件建议表匹配11754(92%)，剩余未知/干湿需绑定；F0负/Inf/缺失、玻璃误导体、沥青metal1、bool/假source等7负仍过。可做美术表，非物理测量或完整映射。
- VW-440 REVISE：3/3。native GPU报告接受自报RTX无pixel、NaN/负/字符串/bool GPU ms、空renderer、NaN宽、fractional frame、真假字符串、WARP；软件/CPU WAIT可留。必须实际运行真实GL probe且读回合法帧&尺寸、timer query及disjoint与实际renderer来源同源，缺实机绝不能激活或宣称native通过。 独立Mesa EGL/GLES3.2 llvmpipe真实编译实际隔离片段，128×128完整RGBA32F真实baked metal三角115像素；A1/A2重新draw+readPixels字节同、B不同、mask同，B未tone map线性radiance峰2.73972不代表整场炸白，候选441正确拒绝设定1.5。可留该实际软件验证证据，不等原生GPU/WebGL/真实城市。
- VW-441 REVISE：2/2。假自签4像素、负/NaN像素、NaN A2、mask可漏炸白/truthy、假tri_count、同圆整SHA改值、不同camera均过。须实际独立真实A1/B/A2、源/帧/camera与全部几何绑定、原始像素全bytehash、有效严格mask/ROI与回退、错误来源拒；无实际渲染WAIT。 独立Mesa EGL/GLES3.2 llvmpipe真实编译实际隔离片段，128×128完整RGBA32F真实baked metal三角115像素；A1/A2重新draw+readPixels字节同、B不同、mask同，B未tone map线性radiance峰2.73972不代表整场炸白，候选441正确拒绝设定1.5。可留该实际软件验证证据，不等原生GPU/WebGL/真实城市。

论文266项72PREP_REVIEWED/172PARTIAL/15REVISE/7READY；早期另3REVISE。main9b03fe4只含AGY R3离线工具链，Neon视觉候选仍独立未合。


### 主人新方向（17:34）：通用多构件扩展与游戏技能局部破坏；论文第35批

Matthias Müller, Nuttapong Chentanez, Tae-Yong Kim (2013), *Real Time Dynamic Fracture with Volumetric Approximate Convex Decompositions*, ACM TOG 32(4), [DOI10.1145/2461912.2461934](https://doi.org/10.1145/2461912.2461934)，[作者论文](https://matthias-research.github.io/pages/publications/fractureSG2013.pdf)。先扩通用参数化构件族与组合语法，非逐件建模，然后让不同抽象虚构技能作用形状通过同一游戏参数合同产生局部碎片，保持未受作用的原构件与身份。参考实际主线R3与既有VW136–143/149–156，非现实工程破坏或武器模拟，全部独立离线草稿，不改生产。固定main `9b03fe4767bcee809bf2a7d79878bca23d84a215`。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-449 | [现代都市可组合构件库存与实际缺口](tasks/VW-449-urban-component-fracture-existing-city-component-inventory.md) |
| PARTIAL | VW-450 | [不同轮廓尺寸与旋转的通用都市构件草稿](tasks/VW-450-urban-component-fracture-variable-city-component-primitives.md) |
| PARTIAL | VW-451 | [可进入都市室内构件组合与真实承托合同](tasks/VW-451-urban-component-fracture-interior-support-compatible-components.md) |
| REVISE | VW-452 | [真实构件材质与游戏碎片显示数据合同](tasks/VW-452-urban-component-fracture-render-material-fracture-contract.md) |
| REVISE | VW-453 | [抽象游戏技能形状与构件局部变化合同](tasks/VW-453-urban-component-fracture-abstract-skill-effect-kernels.md) |
| PARTIAL | VW-454 | [自由多边形游戏碎片的局部分解原型](tasks/VW-454-urban-component-fracture-local-fragment-decomposition.md) |
| PARTIAL | VW-455 | [游戏碎片连通与未受影响构件保护](tasks/VW-455-urban-component-fracture-connected-fragment-islands.md) |
| REVISE | VW-456 | [一栋真实都市构件破碎后的独立复验门槛](tasks/VW-456-urban-component-fracture-one-building-demolition-acceptance.md) |


### 主人要求提前派发（17:42）：交互式建筑语法与自由建造，论文第36批

Markus Lipp, Peter Wonka, Michael Wimmer (2008), *Interactive Visual Editing of Grammars for Procedural Architecture*, ACM TOG 27(3):102:1–10，[DOI10.1145/1360612.1360701](https://doi.org/10.1145/1360612.1360701)，[TU Wien 原文](https://www.cg.tuwien.ac.at/research/publications/2008/LIPP-2008-IEV/)。研究独立的精确/语义定位、锚点、局部覆盖、规则变化后持久重建；为后续类 Tiny Glade 自由建筑交互和联机协作做基础（联机是项目自家扩展，并非声称论文实现）。区别近期构件扩展/游戏破碎和既有编辑事务约束，不改生产。固定产品main `9b03fe4767bcee809bf2a7d79878bca23d84a215`。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-457 | [真实建筑生成层次与实例身份审计](tasks/VW-457-paper-interactive-grammar-hierarchy-real-source.md) |
| PARTIAL | VW-458 | [跨编辑的精确构件定位地址](tasks/VW-458-paper-interactive-grammar-exact-instance-locator.md) |
| PARTIAL | VW-459 | [楼层、立面、列与材质的语义选择器](tasks/VW-459-paper-interactive-grammar-semantic-multi-selector.md) |
| PREP_REVIEWED | VW-460 | [拖动建筑尺寸后语义锚点与重复构件重排](tasks/VW-460-paper-interactive-grammar-anchored-repeat-resizing.md) |
| PARTIAL | VW-461 | [局部修改与全体规则分离、重新生成不丢修改](tasks/VW-461-paper-interactive-grammar-local-overrides-persistent-derivation.md) |
| PREP_REVIEWED | VW-462 | [结构变化下失效修改的安全重绑定](tasks/VW-462-paper-interactive-grammar-local-override-reconciliation.md) |
| PARTIAL | VW-463 | [未来联机编辑的单一事实命令草稿](tasks/VW-463-paper-interactive-grammar-shared-edit-message-contract.md) |
| REVISE | VW-464 | [实际建筑编辑A/B/A和用户局部定制保留验收](tasks/VW-464-paper-interactive-grammar-independent-editability-contract.md) |


### 论文研究第37批：分层街区布局、自由编辑与重生成（17:50）

Markus Lipp, Daniel Scherzer, Peter Wonka, Michael Wimmer (2011), *Interactive Modeling of City Layouts using Layers of Procedural Content*, Computer Graphics Forum 30(2):345–354，[DOI10.1111/j.1467-8659.2011.01865.x](https://doi.org/10.1111/j.1467-8659.2011.01865.x)，[TU Wien 原文](https://www.cg.tuwien.ac.at/research/publications/2011/lipp2011a/)。分层生成与手工局部编辑、布局拼接及持久区域锚点；区别VW220–227道路生成与457–464建筑内部语义编辑。现有30栋固定地块是实际输入，不宣称自由编辑已完成。固定main9b03fe4，全部只读独立离线候选。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| REVISE | VW-465 | [真实城区地块与街道的源数据合同](tasks/VW-465-paper-layered-city-district-plan-source.md) |
| REVISE | VW-466 | [自动生成底图与玩家可编辑图层](tasks/VW-466-paper-layered-city-editable-layer-composition.md) |
| REVISE | VW-467 | [拖动旋转街区选区时保持边界关系](tasks/VW-467-paper-layered-city-rigid-region-move.md) |
| REVISE | VW-468 | [不同布局图层的局部拼接与拓扑变化](tasks/VW-468-paper-layered-city-topology-changing-merge.md) |
| REVISE | VW-469 | [道路变化后地块、入口和建筑朝向重新关联](tasks/VW-469-paper-layered-city-parcel-and-frontage.md) |
| PARTIAL | VW-470 | [街区再生成时地标与玩家编辑保留](tasks/VW-470-paper-layered-city-anchored-region-assignment.md) |
| PARTIAL | VW-471 | [城市局部编辑的重新生成范围与预算](tasks/VW-471-paper-layered-city-dirty-region-budget.md) |
| REVISE | VW-472 | [真实城市分层编辑的一键独立验收](tasks/VW-472-paper-layered-city-independent-district-edit-gate.md) |


**18:20 回执登记**：VW442–448 七项原件+报告，固定main9b03fe4，7/7字节与SHA精确，7个独立目录，各由两组Sol隔离复验；尚未结案，无生产变更。

### 论文研究第38批：自由轮廓的直骨架自动屋顶（18:20）

Aichholzer、Aurenhammer、Alberts、Gärtner（1995），*A Novel Type of Skeleton for Polygons*，J.UCS 1(12):752–761，[DOI10.3217/jucs-001-12-0752](https://doi.org/10.3217/jucs-001-12-0752)，[期刊原文](https://www.jucs.org/jucs_1_12/a_novel_type_of/Aichholzer_O.html)。多边形边界内缩生成屋脊及有来源的坡面；适用于通用自由建筑轮廓，不强制城市平顶变坡顶，区别176墙屋顶收口及457–472编辑层。固定main9b03fe4，只做离线，非生产。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-473 | [真实城市屋顶、斜屋顶与墙轮廓的输入合同](tasks/VW-473-paper-straight-skeleton-actual-roof-input.md) |
| PARTIAL | VW-474 | [凸形建筑轮廓的同速内缩与屋脊原型](tasks/VW-474-paper-straight-skeleton-convex-wavefront.md) |
| REVISE | VW-475 | [L形和凹形建筑的内缩分裂事件](tasks/VW-475-paper-straight-skeleton-reflex-split-events.md) |
| PARTIAL | VW-476 | [屋顶内缩的共时事件、有限精度与退出策略](tasks/VW-476-paper-straight-skeleton-simultaneous-events.md) |
| PARTIAL | VW-477 | [由二维屋脊图生成连续三维坡面](tasks/VW-477-paper-straight-skeleton-facet-lift.md) |
| REVISE | VW-478 | [屋脊、坡面和檐口生成向量构件与材质映射](tasks/VW-478-paper-straight-skeleton-face-material-member-contract.md) |
| REVISE | VW-479 | [拖动墙体后屋顶局部更新和保留身份](tasks/VW-479-paper-straight-skeleton-roof-edits-and-boundaries.md) |
| REVISE | VW-480 | [自动屋顶独立几何验收与现有建筑兼容](tasks/VW-480-paper-straight-skeleton-independent-roof-acceptance.md) |


**18:24 眼睛同帧批量射线独立验收结案**：7/7原件字节、SHA、固定基线补丁tree均精确，26/26原测通过；6 REVISE，1 PARTIAL。CPU离线，未改生产，原生GPU/实战待验证。
- VW-442 REVISE：原7/7通过，真实387构件4644三角631584B及原full6504B/delta90B与基线JS头校验一致。frame_seq=-999/Inf/None/bool、无关联伪camera、同改source摘要、两件或零件截断、伪2件、重签index[0]=UINT32_MAX仍OK（R3原验证INDEX_OUT_OF_RANGE，候选extract崩）。必须调用真实R3源/索引及完整缓冲验证，明确绑定真实frame/camera/revision与眼睛实际观测而非自报，核验全源覆盖、合法索引、伪造和混帧拒绝。
- VW-443 REVISE：原4/4通过，独立Fraction两seed/965真构件×32包每楼共30880盒查0漏135保守误报7451快速剪；但真实单位方向(5e−16,1,0)从实际边界外一ULP起77个命中全部漏掉，普通精确切点t=3/5（盒[6,0,-1]到[7,9,1]、ray(10,15,0)）因0.6与0.6000000000000001误剪，有限1e308溢出。必须将近零非零方向与真零区分、保守带外向舍入的区间下上界、合法切边/切角接触独立精确真值；明确有限域或回退，绝不能以普通样本0漏宣称全域保守。
- VW-444 REVISE：原2/2通过；实际127/255节点以及256普通真实选择射线产798成员候选无漏无串。但同77个真实近零单位方向命中全漏、普通切点错，NaN/零向量报告命中、NaN子盒与叶遗漏全部构件的validate_containment仍True。需保守slab及切边/切角精确真值、合法有限射线和盒、叶子来源/全部真实成员及索引身份完整覆盖；共享遍历不能删真命中。
- VW-445 REVISE：原4/4通过，真实387件4644三角，144固定视线独立 plane/oriented-edge oracle 105 hit 正反顺序0差，最大t误差5.33e-15。普通有界数值域核心可保留，但合法近等距链（t=5.00000004/5.00000012/5.00000020）4种访问顺序产生3种member ID；缺访问序列[]漏真实命中、负索引返回face=-1、bool和无限t_eps接受，微小真实三角被固定det阈值滤掉。需要以真实最近t定义一致、传递的tie集合和确定性身份规则，完整覆盖真实三角索引且拒非法输入；窄小/极端范围明确前置约束或独立精确回退。不能以两种遍历的普通样本通过解决顺序不变门禁。
- VW-446 PARTIAL：原2/2通过；真实387盒×20相干/20分散射线，Fraction独立15480对125命中，4/8/16包0差，相干box 7740→2039/1269/890，p50 16.70→34.74、16.837→16.304、18.913→16.481ms；分散检测9675/8901/8514，三档退单射线。计数相等但ID错仍过，-4包全miss、NaN/空/零ray通过，0轮崩，max冒p95。仅可信普通域分组核心留存，尚非全域加速或验收。
- VW-447 REVISE：原5/5通过；真实seed11独立重采reuse，rev1→2同几何invalidate、seed17 rebuild，但rev2→1仅invalidate，真实 index 绕序、triangle_member归属、role/sem/source_geometry、成员world/building/rev、camera/frame改动仍reuse。NaN bounds refit、unknown mode/空members/同假源reuse。必须重新核验两帧真实采集及world/owner/epoch、单调revision，所有实际索引与三角归属/属性hash绑定，未知mode及未观测动态几何fail-closed，旧世代绝不冒充新快照。
- VW-448 REVISE：原2/2通过；实际独立A1(seed11)/A2全七缓冲和record一致、144 ray105 hit与独立oracle两路0差，seed17全144有119差。仅一个高空miss时异seed A1/B/A2却PASS；新rev B/A2、假world/source/hash、复用A1冒A2、重复ray_id、0 ray、NaN ray仍PASS。必须提供真实独立采集与完整 source/world/building/seed/revision/camera/7 buffer绑定、有覆盖且有实际命中的有效观测序列，逐射线独立真值、拒绝复用A1与假声明，不得仅以相同错误结果验证。 追加独立真实共享对角线50条射线反例：50/50 A/B同样错误但PASS，例如core/main同t=5.00000075 face4/5应取4却5，front/cornerL face28变成left/cornerR 988。根因是在tie比较前先圆整t，必须保留原精度求全局nearest、固定tie (member_id,face_idx)，仅输出时圆整；独立oracle须核实每一真实共享边，不得只A/B相等。

6项REVISE各原任务已登记具体原因并回读。论文298项72 PREP_REVIEWED/173 PARTIAL/21 REVISE/32 READY，早期另3 REVISE。

### 论文研究第39批：参数特征持久身份与眼睛/编译器关联（18:50）

Rafael Bidarra, Paulos J. Nyirenda, Willem F. Bronsvoort (2005), *A Feature-Based Solution to the Persistent Naming Problem*, Computer-Aided Design and Applications 2(1–4):517–526，[DOI10.1080/16864360.2005.10738401](https://doi.org/10.1080/16864360.2005.10738401)，[TU Delft 作者页](https://graphics.tudelft.nl/~rafa/myPapers/jrnl-bidarra.CAD05.html)。研究参数面、有限边、半空间消歧、面拆分合并来源和眼睛引用，区别457–464玩家建筑语义覆盖和397–398三角材质映射。固定main9b03fe4，独立离线、不改生产。另18:45已真实复现nw_01宽度变化导致中心窗身份变化的反例并补VW460/462/463，不另发任务。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-481 | [权威构件、设计特征与实际可见面身份审计](tasks/VW-481-paper-feature-naming-feature-boundary-audit.md) |
| PARTIAL | VW-482 | [持久参数特征面与局部支撑平面合同](tasks/VW-482-paper-feature-naming-parametric-supporting-faces.md) |
| PARTIAL | VW-483 | [两参数面交线与真实有限边的可追溯标识](tasks/VW-483-paper-feature-naming-feature-intersection-edges.md) |
| PARTIAL | VW-484 | [同名边界多个候选的参数域半空间消歧](tasks/VW-484-paper-feature-naming-halfspace-reference.md) |
| PARTIAL | VW-485 | [参数面边界拆分合并后的来源与覆盖追溯](tasks/VW-485-paper-feature-naming-feature-lineage.md) |
| REVISE | VW-486 | [三角重排与细分后眼睛读取同一参数面](tasks/VW-486-paper-feature-naming-tessellation-invariant-readout.md) |
| REVISE | VW-487 | [眼睛观察与编译器编辑的两类身份消费合同](tasks/VW-487-paper-feature-naming-exact-vs-feature-consumer.md) |
| REVISE | VW-488 | [真实参数面、边界和眼睛身份独立A/B/A验收](tasks/VW-488-paper-feature-naming-independent-feature-reference-ab.md) |


### 论文研究第40批：有限精度轮廓与自由建造的拓扑可靠性（19:20）

Goodrich、Guibas、Hershberger、Tanenbaum（1997），*Snap Rounding Line Segments Efficiently in Two and Three Dimensions*，SoCG '97:284–293，[DOI10.1145/262839.262985](https://doi.org/10.1145/262839.262985)，[作者论文](https://ics.uci.edu/~goodrich/pubs/C-52.pdf)。研究二维线段有限精度近似、交点归并、边界关系与输出规模；对门窗/洞口/邻近边保留独立拒绝门禁，不把数值内部网格变成建筑外观网格。不研究真实3D工程，区别307–314精确谓词、473–480屋顶、481–488持久身份。固定main9b03fe4，独立离线、不改生产。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-489 | [真实建筑轮廓的同平面输入与舍入合同](tasks/VW-489-paper-snap-rounding-source-plane-contract.md) |
| PARTIAL | VW-490 | [端点与交点触发格的精确真值](tasks/VW-490-paper-snap-rounding-critical-cell-oracle.md) |
| PARTIAL | VW-491 | [格边界与线段-格相遇的保守分类](tasks/VW-491-paper-snap-rounding-cell-incidence.md) |
| REVISE | VW-492 | [原线段到有序折线的来源保持](tasks/VW-492-paper-snap-rounding-ordered-polyline.md) |
| REVISE | VW-493 | [舍入前后接合、交叉与环结构对照](tasks/VW-493-paper-snap-rounding-arrangement-topology.md) |
| REVISE | VW-494 | [数值舍入不吞门窗和细窄构件的尺度门禁](tasks/VW-494-paper-snap-rounding-opening-clearance-gate.md) |
| PARTIAL | VW-495 | [二维轮廓交点簇的事件与输出规模预算](tasks/VW-495-paper-snap-rounding-output-sensitive-budget.md) |
| REVISE | VW-496 | [真实轮廓舍入几何一致性独立验收](tasks/VW-496-paper-snap-rounding-independent-ab-gate.md) |


### 论文研究第41批：自调整计算与编译器内部增量重算（19:50）

Umut A. Acar、Guy E. Blelloch、Matthias Blume、Robert Harper、Kanat Tangwongsan（2009），*An Experimental Analysis of Self-Adjusting Computation*, ACM TOPLAS 32(1), Article 3，[DOI10.1145/1596527.1596530](https://doi.org/10.1145/1596527.1596530)，[CMU作者论文](https://www.cs.cmu.edu/~blelloch/papers/ABBHT09.pdf)。利用执行中实际读取、控制分支与可重用计算片段研究局部建筑编辑后的增量重算；区别404–411文件任务缓存、457–464语义定位及471街区范围。固定main9b03fe4，不改生产，不保证性能；用独立真实完整重算验收。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-497 | [真实都市生成器的数据与分支依赖审计](tasks/VW-497-paper-self-adjusting-actual-generator-trace.md) |
| PARTIAL | VW-498 | [可变参数单元与内容身份合同](tasks/VW-498-paper-self-adjusting-data-cell-contract.md) |
| PARTIAL | VW-499 | [条件分支改变后的依赖重建](tasks/VW-499-paper-self-adjusting-control-dependency.md) |
| PARTIAL | VW-500 | [基于调用子迹的安全局部重用](tasks/VW-500-paper-self-adjusting-trace-reuse.md) |
| PARTIAL | VW-501 | [传递变更的重算顺序与稳定输出](tasks/VW-501-paper-self-adjusting-change-queue.md) |
| PARTIAL | VW-502 | [过期计算记录的生命周期与内存预算](tasks/VW-502-paper-self-adjusting-trace-lifecycle.md) |
| REVISE | VW-503 | [单楼与街区局部编辑的增量性能折中](tasks/VW-503-paper-self-adjusting-granularity-benchmark.md) |
| REVISE | VW-504 | [真实编辑序列与重算等价的独立验收](tasks/VW-504-paper-self-adjusting-independent-fresh-run-gate.md) |


**20:04 回执登记**：VW449–456 八份独立文本patch与一份报告齐全、字节及SHA核对一致，固定main9b03fe4。已静态确认新增离线工具/测试/文档；独立复验进行中，不代表可接生产。


**20:04 两版回执独立复验结案（共16个不同版本原件、16/16精确tree、26/26原测）**：以真实模型数据较完整版本为主要评价，保留两版各自证据，5 PARTIAL / 3 REVISE。未动生产，实战和GPU WAIT_INPUT。
- VW-449 PARTIAL：扩展真实三栋1915构件、role/LOD精确（nw01 387、ne01 1081、nw02 447），小版两seed各30栋role数量12641/13311正确但材质全UNKNOWN。扩展loader非法重签index UINT32_MAX、假source/seed/world、单点poly错ID/role及只保留1件皆接受；应以真实R3已验证输入为前置，库存统计可保留，不能称完整真值。
- VW-450 PARTIAL：小版1915真实矩形原八角与bake最大差2.593e-6m；扩展1915凸矩形数值通过，体积独立误差最大绝对4.999e-7，164.6ms；只返回自报n+2面数而不是实际面，自交星形、重复点、无效origin/role、无限体积仍接受。限定普通轮廓的几何原型可用，非完整构件生成。
- VW-451 PARTIAL：扩展实际98套游戏门框占格与独立参考零差，旧版真实门框/开口未接。扩展能拒重复ID和不存在的引用，却接受空图、自链、无锚循环、字符串grounded、错误虚拟连边及空ID。只保留门洞格检查，不能宣称楼梯/房间/可进入性或实际游戏通过。
- VW-452 REVISE：真实glass/concrete/metal标签映射正确，但伪身份、非法色值/NaN albedo、假LOD/role、错世界与版本、伪UV/法线/index均未核验，无实际7缓冲面属性和唯一输出身份。小版仅材料字符串。已在原任务写明返工。
- VW-453 REVISE：扩展真实两seed显示模型的61760次AABB候选对比普通域0差，point与默认volume相同，p50 0.709ms。NaN半宽、Inf厚度、重复ID、倒置盒及跨源记录接受，空输入未拒；不是完整且精确的虚拟图形选择合同。已原任务登记返工。
- VW-454 PARTIAL：小版965真实矩形二维裁剪0误差，扩展965个虚拟包围盒分区独立非重叠/总量/包含0差（0.0216ms p50）。但非法无界值、空ID、浮点/布尔片数仍接受，原生多边形与身份未实现；仅普通有界几何数据分组原型，不代表实际模型效果。
- VW-455 PARTIAL：实际387个游戏ID标签+344人工抽象图边，扩展独立参考135标记节点/28岛一致，但未知标记、空ID、跨scene或重复节点接受。纯图连通内核有用，非真实构件关系或玩法验收。
- VW-456 REVISE：扩展真实独立A1(seed11)/B(seed17)/A2(seed11)且A1/A2七缓冲一致，却可复用A1冒A2、伪改世界/版本/role/几何/index、错源或空B、全伪空A；磁盘重签非法index也PASS。小版八类伪总量输入照过。已在原任务登记必须严验完整真实源、来源与独立性。


### 论文研究第42批：实体网格排列与通用3D组合造型（20:20）

Qingnan Zhou、Eitan Grinspun、Denis Zorin、Alec Jacobson（2016），*Mesh Arrangements for Solid Geometry*, ACM TOG 35(4), Art.39，[DOI10.1145/2897824.2925901](https://doi.org/10.1145/2897824.2925901)，[Columbia/NYU研究页](https://www.cs.columbia.edu/cg/mesh-arrangements/)。通过几何边界关系和成员集合标签研究虚拟建筑造型的组合与门窗开口，限制闭合有界游戏几何，区别精确谓词、二维舍入、单棱柱；不承诺论文全部输入与生产性能。固定main9b03fe4，独立离线、不改生产。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-505 | [真实向量构件转三角网格的组合输入合同](tasks/VW-505-paper-mesh-arrangements-source-mesh-contract.md) |
| PARTIAL | VW-506 | [闭合有向表面与输入适用域审计](tasks/VW-506-paper-mesh-arrangements-oriented-boundary-admission.md) |
| PARTIAL | VW-507 | [相交构件表面的局部几何关系](tasks/VW-507-paper-mesh-arrangements-intersection-arrangement.md) |
| PARTIAL | VW-508 | [受限闭合模型的空间单元来源标签](tasks/VW-508-paper-mesh-arrangements-winding-membership.md) |
| REVISE | VW-509 | [多构件组合的并集交集与镂空显示边界](tasks/VW-509-paper-mesh-arrangements-set-operation-extraction.md) |
| PARTIAL | VW-510 | [组合后内外显示面与原向量材质身份](tasks/VW-510-paper-mesh-arrangements-surface-provenance.md) |
| REVISE | VW-511 | [真实模型组合的闭合性和可观察边界独立真值](tasks/VW-511-paper-mesh-arrangements-composition-invariants.md) |
| REVISE | VW-512 | [组合模型规模、局部更新与独立A/B/A](tasks/VW-512-paper-mesh-arrangements-bounded-work-and-ab.md) |


### 论文研究第43批：眼睛法线的单位方向编码（20:50）

Zina H. Cigolle、Sam Donow、Daniel Evangelakos、Michael Mara、Morgan McGuire、Quirin Meyer（2014），*Survey of Efficient Representations for Independent Unit Vectors*, JCGT 3(2):1–30，[期刊原文](https://jcgt.org/published/0003/02/01/)。研究法线方向的压缩率、角误差、有效掩码和显示响应，与260–267法线采集、426–433法线生成、276–283连接压缩区别。只作原始值保留的可选派生数据，不改几何权威；固定main9b03fe4，不改生产、不声称GPU收益。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-513 | [真实眼睛与展示法线数据流审计](tasks/VW-513-paper-unit-vector-encoding-actual-normal-stream-audit.md) |
| PARTIAL | VW-514 | [单位方向的八面体映射与解码](tasks/VW-514-paper-unit-vector-encoding-octahedral-map.md) |
| PARTIAL | VW-515 | [等字节法线量化的候选选择](tasks/VW-515-paper-unit-vector-encoding-precise-quantization.md) |
| REVISE | VW-516 | [紧凑二进制法线与观察有效掩码合同](tasks/VW-516-paper-unit-vector-encoding-binary-view-and-mask.md) |
| PARTIAL | VW-517 | [真实法线压缩角度误差的独立真值](tasks/VW-517-paper-unit-vector-encoding-angular-error-oracle.md) |
| PARTIAL | VW-518 | [法线压缩对都市材质显示的敏感性](tasks/VW-518-paper-unit-vector-encoding-display-sensitivity.md) |
| PARTIAL | VW-519 | [实际法线缓冲与读取成本的位宽取舍](tasks/VW-519-paper-unit-vector-encoding-resource-and-codec-budget.md) |
| REVISE | VW-520 | [真实法线派生层同源A/B/A独立验收](tasks/VW-520-paper-unit-vector-encoding-independent-normal-ab.md) |


**20:53 回执登记**：VW457–464 八份独立文本patch及报告齐全、全部字节及SHA一致，固定main9b03fe4，仅独立离线新增。两组独立审查进行中，不代表可用或生产接入。


**20:53 回执独立结案**：8/8 原件及候选tree精确、8/8原测。真实6栋（5种archetype及另一seed）3,130构件/37,560三角、七缓冲及逐成员真实属性一致；独立5次建筑宽度编辑对照明确实际差异。3 PARTIAL、5 REVISE，未动生产，GPU/实战/联机WAIT_INPUT。
- VW-457 PARTIAL：两seed真实楼总数387/578正确，仅聚合；3实例组不是实例数，无层级、父节点、七缓冲与身份，伪输出parts=1、ghost、负实例仍OK，输出SHA非源码SHA。真实统计可保留。
- VW-458 REVISE：1,982可映射真实标签与候选自造exact地址0同名，同seed525重复、跨seed145同址；斜杠歧义和非整数/NaN/空白仍过。原任务已登记真实身份及可逆定位门槛。
- VW-459 REVISE：真实六栋一层front glass 3/4/3/3/3/4（20）独立几何与源标签零差；候选直接按真实R3语义字段筛选全0，未知字段=None反选387、重复及bool-int接受。仅普通role过滤内核可保留，原任务已登记。
- VW-460 PARTIAL：真实宽度+0/+1/+2/+6/+0m对应387/387/423/471/387件；窗中心唯一→唯一→±1.880425778歧义→win2唯一→恢复。仅等距bay数3/3/4/5/3正确，槽中心和真玻璃偏0.181–0.218m，无old/new身份或冲突，0/负尺寸及bool仍接受，半数round与JS不同。限定普通等距排列草图。
- VW-461 PARTIAL：真实387构件简单同ID颜色覆盖可重复；任意ID/role/LOD/空poly/NaN/负rev/其他字段仍过；浅拷贝poly串改原对象，旧ID在宽度改变后移位仍自动覆盖。只能作简易映射内核。
- VW-462 REVISE：真实+2m等距窗口按遍历顺序选win1或win2，+6m旧exact错误改绑定win2；跨楼、重复、多对一、未知角色照过。必须保留歧义待选，区别exact和授权语义锚点，原任务已登记。
- VW-463 REVISE：旧rev比较拒绝，但同ID重放、当前rev旧窗身份、同目标冲突、中心歧义、ghost/跨owner、禁止字段/非法数仍过。需完整真实身份和命令合同，原任务已登记。
- VW-464 REVISE：真实独立A1/A2 parts和七缓冲相等，B宽度+2m七缓冲全变；候选只哈希同一base两次，无真实B/A2接口，缺目标、伪源、空base、NaN照过。须独立真实完整重算与覆盖保留，原任务已登记。


**21:02 第二版材料登记**：另有VW457–464八份不同SHA的独立扩展版，原件校验齐全，已安排两原复验组独立复核。上一版本结案记录保留，待新结论后再变更；不改生产。


**21:02 扩展版结案（不同原件，不覆盖首版）**：扩展8/8精确tree、16/16原测；两版共16/16精确、24/24原测。新状态457–463 PARTIAL、464 REVISE；8项逐文登记最新结论与剩余缺口，无生产、GPU/编辑器/实战/联机WAIT。
- 457：真实6楼3130件统计与平面层级缺失诚实报告，单bit损坏/重复ID/反range拒；越界、重叠、分数range、伪源/父节点仍过。
- 458：3130/3130合规真实ID及逆序查找匹配，跨seed/重复拒；revision未参与resolve，旧版本、非法revision、伪源及地址分隔符冲突仍过。
- 459：六栋真实506个glass及role/LOD正确，实际楼层/立面字段缺失，20个目标窗口语义查询明确报错；column/material未接，短路遗漏缺字段、重复及bool仍过。
- 460：左右槽位普通域有用，真实+2m双窗等距仍静默选win1，+6m中心win2正确；奇数差及无效类型未门禁。
- 461：深复制原始记录及版本不匹配检查新增；覆盖值别名、非法字段/身份、重复和实际宽度编辑后旧窗走偏未修。
- 462：缺目标/角色错误/占用能拒；真实中心歧义与旧身份仍被当valid，跨源与重复调用需修。
- 463：基础重复ID和旧revision、声明scope核对通过；同ID异payload被忽略，伪正确scope可写错楼、任意字段/ghost/NaN/bool revision等通过。仅普通账本核心。
- 464：真实独立A1/A2七缓冲确能一致，seed17 B真有差；但gate B只改字典role，伪A2、假源、删件、重签非法index仍PASS。必须重新验真实几何与完整来源，继续REVISE。


### 论文研究第44批：协作自由建造的编辑提议一致性（21:20）

Marc Shapiro、Nuno Preguiça、Carlos Baquero、Marek Zawirski（2011），*Conflict-Free Replicated Data Types*，SSS 2011, LNCS 6976:386–400，DOI 10.1007/978-3-642-24550-3_29，[作者页面](https://cbaquero.github.io/web/papers/conflict-free-replicated-data-types/)。研究联机前置的离线编辑提议收敛、因果与冲突保留，区别于292–298展示差分、457–464单机编辑账本与481–488持久命名。固定main9b03fe4，不改变权威建筑或真实网络协议；一致性不等于几何合法。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| REVISE | VW-521 | [联机建造草稿的真实数据源与权威边界](tasks/VW-521-paper-crdt-replica-boundary-audit.md) |
| PARTIAL | VW-522 | [单调增长的协作编辑提议集合](tasks/VW-522-paper-crdt-monotone-proposal-state.md) |
| PARTIAL | VW-523 | [装饰编辑提议的观察删除语义](tasks/VW-523-paper-crdt-observed-remove-decoration-set.md) |
| PARTIAL | VW-524 | [同一字段同时修改的冲突保留](tasks/VW-524-paper-crdt-concurrent-field-multivalue.md) |
| PARTIAL | VW-525 | [断线与乱序的离线因果传递模拟器](tasks/VW-525-paper-crdt-causal-delivery-simulator.md) |
| PARTIAL | VW-526 | [协作建筑关系的端点一致与冲突门禁](tasks/VW-526-paper-crdt-graph-reference-conflict-gate.md) |
| PARTIAL | VW-527 | [协作历史、重连与元数据预算](tasks/VW-527-paper-crdt-replica-history-rejoin-budget.md) |
| REVISE | VW-528 | [联机编辑草稿的独立收敛与单一事实门禁](tasks/VW-528-paper-crdt-independent-convergence-and-authority-gate.md) |


**21:24 回执登记**：VW-473～512 五批共40份独立文本patch及5份报告，已核对全部附件原件字节、SHA256及新增文件范围，均匹配；固定产品main9b03fe4。五组独立复验按屋顶、持续特征命名、吸附舍入、自调整计算、网格排列并行进行；当前只是 RECEIVED，不表示验收或实战接入。旧VW465～472及513～528仍按原状态管理。


**21:28 VW473–488 前两组独立结案（16/16原件与树核对、57/57原测）**：9 PARTIAL、7 REVISE（已逐原任务登记），不改生产。
- 473 PARTIAL：真实两seed 60楼81平顶面精确，乡村斜屋顶footprint少0.84m、假来源/NaN仍过；474 PARTIAL：81矩形屋脊时间正确，删除节点线段仍PASS；475 REVISE：L/T/U骨架不连通仍PASS；476 PARTIAL：有限精确时间排序，伪/空事件与非法epsilon仍过；477 PARTIAL：81轮廓面积/高度误差近零但平移100m、倒绕、重复面仍过；478 REVISE：非法范围、法线、索引、UV、材质仍PASS；479 REVISE：改变坡度而state hash不变；480 REVISE：只真抓元数据，实际几何固定合成10×6m，平移100m仍通过。
- 481 PARTIAL：真实4644三角owner零差、最大坐标误差9.477e-7m，但空faces/假源仍ok；482 PARTIAL：真win1六面准确，宽度变后同ID移动，假hash/自交接受；483 PARTIAL：实际3.4399787m边有效，跨世界及无来源仍过；484 PARTIAL：假候选可歧义/真实多候选误判，伪ID仍RESOLVED；485 PARTIAL：矩形拆分面积可用，同关系重复、跨world、错误revision删除仍过；486 REVISE：位移100m/换材质/重复半面仍ok；487 REVISE：真实错三角、非法anchor、旧rev与expected ID绕过；488 REVISE：仅取一次源、A2重复、改origin/yaw/poly仍同state。组合tree 1ed718782ce805868ac050ade8ff0dd037120efe 精确。GPU、编辑器、游戏实测仍WAIT_INPUT。


**21:29 VW489–496、505–512 两组独立结案**：16/16原件与tree精确，68/68原测试；9 PARTIAL、7 REVISE，七原任务已逐项标原因。
- 489 PARTIAL：真实387/795件3096/6360边坐标零差，伪源/跨世界/非共面仍合组；490 PARTIAL：406交点119格独立零差但重复ID混平面/退化假交；491 PARTIAL：9520格参数零差但bool/分数截断；492 REVISE：实际访问序列对，空/删subedges/伪role仍valid；493 REVISE：交叉计数40/30，交换配对仍PASS；494 REVISE：207/435窄构件h=.025安全，h=.05有50/57违规，0.035m净空缩为0仍SAFE；495 PARTIAL：独立同面638/534检查对比3160暴力零差，但NaN预算/重复ID；496 REVISE：A1实边80，B20/28 collapse，伪坐标/seed/楼仍PASS，A2未实际重生成。
- 505 PARTIAL：两seed真实965件11580三角、六缓冲12/12与R3一致，但缺第七triangle_member，伪source/role/材质/反三角仍过；506 PARTIAL：965通过，交叉共面和>128面失效；507 PARTIAL：9真实矩形重叠体积最大差5.56e−17，但1e−7m正负间隙误判共面；508 PARTIAL：1930中心/外点0差但空三角/重复ID过；509 REVISE：27布尔结果仅11闭合、贯穿洞union/diff有20开边，体积近似不保证拓扑；510 PARTIAL：14475真实属性0差，NaN/伪ID/篡源仍过；511 REVISE：重叠壳/缺身份/零向量ray仍PASS；512 REVISE：真60件206→248局部全量hash一致，但A2 deepcopy、B未生成烘焙、ghost/重复及预算未门禁。均未改生产，GPU/实战仍WAIT_INPUT。


**21:30 VW497–504 自调整计算独立结案**：8/8原件、tree精确，原样仅6/26通过，20报错（硬编码外部Three路径缺失，且两项断言Node18）。用原仓既有loader独立真实复验而不改候选。497–502 PARTIAL，503/504 REVISE（原文已标记）。
- 497：2seed×10楼五型8505件全部7缓冲raw/proxy一致，但超集ghost读取/非法类别仍通过；498：跨seed覆盖、负宽、分数rev、palette别名；真实+2m后恢复原宽仍错误停在新宽；499：真实department→office 732、office inner614→department387，zone依赖动态正确，但ghost/假trace仍通过；500：真387→423冷/命中/编辑状态与新算全缓冲一致，但伪造position摘要和任意sourceSHA仍hit；501：真实三楼423/1081/334全量一致，重复ID覆盖、伪source、bool rev仍过；502：真实6轮5次清退/2活跃/0悬边，峰227729B，limit1仍2条、改pin摘要仍replay。
- 503：真实两seed×1/30栋×20轮；所谓subcall其实整楼重算，真实ne_01 1081件cx+3/baseY+1 guard不变但position/UV/member变化，NaN与负加速比通过；禁止宣称实战提速。504：真实387/423/440/387，A摘要可重复，但复制A1改token、假source/ghost/错seed/memberCount0/负bytes仍PASS。实测网络/GPU/生产WAIT。

**21:30 五批汇总**：VW473–512 全40/40原件/tree验证（481–488同时复核精确组合tree），原样131/151单测通过，20项环境路径报错；24 PARTIAL、16 REVISE，16项原任务已逐条补具体返工原因。未合入产品main，无生产改动。


### 论文研究第45批：眼睛的静态派生占用压缩（21:50）

Viktor Kämpe、Erik Sintorn、Ulf Assarsson（2013），*High Resolution Sparse Voxel DAGs*，ACM TOG 32(4), Article 101，DOI 10.1145/2461912.2462024，[机构记录](https://research.chalmers.se/publication/182658)。研究二值占用数据的相同子树共享，原始向量与材质不变；区别三角层级、几何共享和连接压缩。空间实例与共享节点分离；栅格误差和压缩误差分开。不改生产或原始几何、碰撞、权威，也不声称有现成GPU收益。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| REVISE | VW-529 | [眼睛的真实静态建筑占用数据合同](tasks/VW-529-paper-sparse-voxel-dag-actual-source-occupancy-contract.md) |
| REVISE | VW-530 | [向量表面到二值占用采样的独立真值](tasks/VW-530-paper-sparse-voxel-dag-surface-sampling-oracle.md) |
| PARTIAL | VW-531 | [稀疏八叉树占用基线](tasks/VW-531-paper-sparse-voxel-dag-octree-occupancy-reference.md) |
| PARTIAL | VW-532 | [自底向上相同子树合并](tasks/VW-532-paper-sparse-voxel-dag-bottom-up-subtree-sharing.md) |
| PARTIAL | VW-533 | [紧凑节点表与独立完整解码](tasks/VW-533-paper-sparse-voxel-dag-packed-node-table-and-decoder.md) |
| PARTIAL | VW-534 | [共享数据中的空间路径及观察来源](tasks/VW-534-paper-sparse-voxel-dag-spatial-path-and-provenance.md) |
| PARTIAL | VW-535 | [分区构建、共享率和资源预算](tasks/VW-535-paper-sparse-voxel-dag-chunk-build-memory-budget.md) |
| REVISE | VW-536 | [真实静态场景派生占用的独立A/B/A](tasks/VW-536-paper-sparse-voxel-dag-independent-occupancy-ab-gate.md) |


### 论文研究第46批：从范例学习非网格图语法（22:20）

Paul Merrell（2023），*Example-Based Procedural Modeling Using Graph Grammars*，ACM TOG 42(4)，DOI 10.1145/3592119，[作者项目与论文](https://paulmerrell.org/grammar/)。从自行生成的建筑范例学习局部连接规则和连续几何候选，区别既有语法交互编辑、都市分层、持久命名。先研究平面立面与轮廓的有限域，不等价于整体建筑功能或任意3D生成；固定main9b03fe4，不改生产。原始向量权威不写回。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| REVISE | VW-537 | [从真实向量建筑提取范例关系图](tasks/VW-537-paper-example-graph-grammar-actual-example-graph.md) |
| PARTIAL | VW-538 | [可复用构件原语和连接端口提取](tasks/VW-538-paper-example-graph-grammar-primitive-interface-extraction.md) |
| REVISE | VW-539 | [局部相似的规范化匹配](tasks/VW-539-paper-example-graph-grammar-local-similarity-canonical.md) |
| REVISE | VW-540 | [含闭环的图语法规则推导](tasks/VW-540-paper-example-graph-grammar-cycle-aware-rule-induction.md) |
| PARTIAL | VW-541 | [角度图的非网格几何落位](tasks/VW-541-paper-example-graph-grammar-angle-graph-coordinate-fit.md) |
| PARTIAL | VW-542 | [局部语法与装饰构件的语义挂接](tasks/VW-542-paper-example-graph-grammar-style-aware-decoration-rules.md) |
| REVISE | VW-543 | [有界随机变体与玩家锁定约束](tasks/VW-543-paper-example-graph-grammar-bounded-rule-variation-and-user-locks.md) |
| REVISE | VW-544 | [范例语法多样性与真实来源的独立门禁](tasks/VW-544-paper-example-graph-grammar-independent-graph-grammar-acceptance.md) |


**22:50 VW465–472 分层都市独立结案**：8/8原件、候选tree匹配，15/15原样测试（提交报告8/8为文件数），470/471 PARTIAL，其余6 REVISE。原任务均已记录明确差距。真实城市生成与独立A/B/A，不改生产，GPU/实战WAIT_INPUT。
- 465：真实47地块、274街景、20672建筑构件；实际接口缺x、31个合法null cornerYaw被拒，须转换却伪造yaw和覆盖seed。伪ghost、illegal block、几何hash、道路来源、seed改999仍过。修复源绑定及原始字段适配，真实整区再测试。
- 466：普通覆盖保留16/29未编辑、撤销可恢复；但受保护邻地重叠230.198822/228.565894m²仍通过，任意allow_override_protected绕过，重复layer ID和嵌套对象别名导致base变化。应验证实际空间拓扑和保护权限且隔离复制。
- 467：实际逆变换误差7.11e-15m、未编辑15/28保留，但与引擎yaw相差53.858°，端口/源丢失，未知ID静默，det=1剪切、非均匀缩放、NaN仍过。修复引擎坐标约定与完整刚体矩阵、源/边界约束。
- 468：实际88/140边，普通Fraction独立13558对0差；共线端点误判重叠、1mm交叉误判分离、重复ID/NaN可过；缺真正的分割、邻接、增删及保留拓扑。须完整编辑实例和拓扑对照。
- 469：实际两seed60楼，坐标yaw sin/cos与候选cos/sin不一致，正确沿街45/60被拒；10km远路、相切与负宽仍connected。用实际入口/人行道关系、引擎yaw，拒绝无效距离/宽度，独立复核。
- 470：30/30基本key绑定有用，但真实30锚位置改变最大.427m、16类变化，跨世界移动1000m仍BOUND、重复ID覆盖，分割静默；只部分可用，须约束源和拆迁身份。
- 471：实际10/30/30地块闭包1476/3123/3173与BFS一致；漏边丢388/388/579而不告警，NaN预算绕过，limit1仍遍历全部，未真实重建；仅遍历内核部分可用。
- 472：真实A/B/A 12,641/13,311/12,641构件、151692/159732/151692三角，A1/A2独立6缓冲相同；但deepcopy伪A2、错base或垃圾B、零覆盖、NaN/零楼均PASS。须独立全过程、7缓冲/身份、源和负例门禁。

### 论文研究第47批：静态稀疏显示索引（22:50）

Sylvain Lefebvre、Hugues Hoppe（2006），*Perfect Spatial Hashing*，ACM TOG 25(3):579–588，DOI 10.1145/1141911.1141926，[作者与论文](https://hhoppe.com/proj/perfecthash/)。静态稀疏图形记录紧凑查询；区别占用DAG及几何空间层级。不改原向量、碰撞、生产；完整键校验、版本和构建成本须实测。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-545 | [眼睛真实静态稀疏查询键合同](tasks/VW-545-paper-perfect-spatial-hash-actual-static-sparse-key-contract.md) |
| PARTIAL | VW-546 | [有限域无冲突偏移表构建](tasks/VW-546-paper-perfect-spatial-hash-bounded-offset-table-construction.md) |
| PARTIAL | VW-547 | [缺失键判定与完整负载回读](tasks/VW-547-paper-perfect-spatial-hash-membership-and-exact-payload.md) |
| PARTIAL | VW-548 | [空间相干查询与访问局部性实测](tasks/VW-548-paper-perfect-spatial-hash-spatial-locality-trace.md) |
| PARTIAL | VW-549 | [二进制偏移表与记录表编码](tasks/VW-549-paper-perfect-spatial-hash-binary-table-codec.md) |
| PARTIAL | VW-550 | [静态快照版本失效与安全重建](tasks/VW-550-paper-perfect-spatial-hash-revision-and-immutable-snapshot.md) |
| PARTIAL | VW-551 | [构建成本与内存盈亏点](tasks/VW-551-paper-perfect-spatial-hash-build-memory-cost.md) |
| REVISE | VW-552 | [真实只读稀疏索引独立验收门禁](tasks/VW-552-paper-perfect-spatial-hash-independent-real-sparse-index-gate.md) |


### 论文研究第48批：多视图深度样本与静态预览（23:20）

Jonathan Shade、Steven J. Gortler、Li-wei He、Richard Szeliski（1998），*Layered Depth Images*，SIGGRAPH '98:231–242，DOI 10.1145/280814.280882，[作者机构与论文](https://grail.cs.washington.edu/projects/ldi/)。从真正渲染过的多机位可见像素构建静态显示样本，研究视点变化下的重投影和显示误差。不将推断当眼睛真实观察，不改变权威或生产，不用于实战、碰撞和定位。

| 状态 | 编号 | 任务 |
| --- | --- | --- |
| PARTIAL | VW-553 | [固定机位深度图实际来源与坐标合同](tasks/VW-553-paper-layered-depth-images-actual-pinned-view-depth-source.md) |
| PARTIAL | VW-554 | [像素反投影与多视图坐标变换](tasks/VW-554-paper-layered-depth-images-depth-reprojection-coordinate-reference.md) |
| PARTIAL | VW-555 | [多次可见采样的分层记录插入](tasks/VW-555-paper-layered-depth-images-visible-sample-layer-insertion.md) |
| PARTIAL | VW-556 | [变长深度层的紧凑表示与独立解码](tasks/VW-556-paper-layered-depth-images-packed-variable-layer-image.md) |
| PARTIAL | VW-557 | [视图变换后的采样覆盖范围与缺口标记](tasks/VW-557-paper-layered-depth-images-resampling-footprint-and-coverage.md) |
| PREP_REVIEWED | VW-558 | [静态显示预览的深度顺序与合成对照](tasks/VW-558-paper-layered-depth-images-preview-layer-ordering-composite.md) |
| PARTIAL | VW-559 | [静态多视图缓存的误差和资源盈亏点](tasks/VW-559-paper-layered-depth-images-view-reuse-resource-budget.md) |
| REVISE | VW-560 | [新机位静态预览的独立证据门禁](tasks/VW-560-paper-layered-depth-images-independent-new-view-evidence-gate.md) |
| REVISE | VW-561 | [预览多件外观编辑的原子操作组](tasks/VW-561-preview-command-atomic-group.md) |
| PARTIAL | VW-562 | [可见编辑历史、撤销与重做](tasks/VW-562-preview-command-history-cursor.md) |
| PARTIAL | VW-563 | [成员身份到实际属性缓冲元素范围](tasks/VW-563-preview-buffer-member-spans.md) |
| REVISE | VW-564 | [真实预览选择成员的局部颜色上传](tasks/VW-564-preview-buffer-color-subrange.md) |
| PARTIAL | VW-565 | [几何属性容量变化时安全替换展示资源](tasks/VW-565-preview-buffer-capacity-lifecycle.md) |
| PARTIAL | VW-566 | [可选建筑外观方案目录](tasks/VW-566-preview-variant-role-catalog.md) |
| PARTIAL | VW-567 | [默认外观与局部手工覆盖的显式顺序](tasks/VW-567-preview-variant-override-precedence.md) |
| PARTIAL | VW-568 | [共享模板的独立实例外观选择](tasks/VW-568-preview-variant-instance-isolation.md) |
| PREP_REVIEWED | VW-569 | [外观编辑会话保存与可见结果导出](tasks/VW-569-preview-variant-session-roundtrip.md) |
| REVISE | VW-570 | [真实仓内 Three.js Node 加载器](tasks/VW-570-vendor-three-real-node-loader.md) |
| PARTIAL | VW-571 | [复用真实城市预览的独立浏览器入口](tasks/VW-571-browser-real-city-preview-bootstrap.md) |
| REVISE | VW-572 | [真实家具输入的浏览器适配](tasks/VW-572-room-json-browser-adapter.md) |
| REVISE | VW-573 | [真实展示成员统一消费接口](tasks/VW-573-preview-member-consumer-bridge.md) |
| PARTIAL | VW-574 | [20份返稿的可逆联合交接包](tasks/VW-574-preview-patch-reuse-bundle.md) |
| REVISE | VW-575 | [真实同机位采集的启动与交接](tasks/VW-575-preview-real-capture-handoff.md) |
| PARTIAL | VW-576 | [真实建筑参数的必需约束与可选软偏好](tasks/VW-576-linear-layout-required-priority.md) |
| REVISE | VW-577 | [连续编辑的约束会话与锁定边界](tasks/VW-577-linear-layout-edit-constraint-session.md) |
| REVISE | VW-578 | [虚拟装饰面的平面拟合与可编辑预览](tasks/VW-578-shape-projection-planar-decoration.md) |
| PARTIAL | VW-579 | [虚拟装饰的规则圆形与矩形候选](tasks/VW-579-shape-projection-regular-ornament.md) |
| REVISE | VW-580 | [自由装饰编辑中的接缝对齐与固定端点](tasks/VW-580-shape-projection-locked-detail-alignment.md) |
| REVISE | VW-581 | [候选装饰形状误差可视化](tasks/VW-581-shape-projection-visible-residual-overlay.md) |
| REVISE | VW-582 | [真实共享材质和纹理所有权](tasks/VW-582-three-shared-material-texture-ownership.md) |
| PARTIAL | VW-583 | [实际预览阴影目标与控制器的回收边界](tasks/VW-583-three-render-target-control-lifecycle.md) |
| PARTIAL | VW-584 | [真实街区预览切换的显示资源复用](tasks/VW-584-three-preview-scene-switch-reuse.md) |
| REVISE | VW-585 | [真实浏览器预览资源变化观测](tasks/VW-585-three-renderer-info-visual-lifecycle.md) |
| PARTIAL | VW-586 | [十一批真实通用工具联合候选（首阶段）](tasks/VW-586-eleven-toolchain-joint-candidate.md) |
| PARTIAL | VW-587 | [十一批候选的独立消费者交错与冲突复验](tasks/VW-587-joint-consumer-semantic-conflict-replay.md) |
| PREP_REVIEWED | VW-588 | [真实城市生成器的自由高度与楼层参数端口](tasks/VW-588-city-generator-height-parameter-port.md) |
| PREP_REVIEWED | VW-589 | [同一构件的随机参数局部稳定与无歧义分域](tasks/VW-589-stable-local-random-keys.md) |
| PARTIAL | VW-590 | [生成器原生楼层和立面标签的真实来源输出](tasks/VW-590-generator-authoritative-floor-facade-tags.md) |
| PARTIAL | VW-591 | [真实城市烘焙色与源色材质工具的双域接口](tasks/VW-591-material-source-baked-color-domain.md) |
| WAIT_INPUT | VW-592 | [屋顶可编辑参数与檐口屋脊装饰的真实锚点适配](tasks/VW-592-roof-detail-anchor-handoff.md) |
| PREP_REVIEWED | VW-593 | [真实画布坐标与相机射线统一入口](tasks/VW-593-preview-pointer-viewport-ray.md) |
| PREP_REVIEWED | VW-594 | [真实点选返回当前LOD成员与编辑上下文](tasks/VW-594-preview-pick-member-context.md) |
| PREP_REVIEWED | VW-595 | [玩家沿构件轴拉伸的真实米制增量](tasks/VW-595-preview-axis-drag-metric.md) |
| PREP_REVIEWED | VW-596 | [玩家在约束平面上移动构件的坐标计算](tasks/VW-596-preview-plane-drag-metric.md) |
| PREP_REVIEWED | VW-597 | [真实拖动指针捕获、取消和唯一提交](tasks/VW-597-preview-pointer-transaction-events.md) |
| PARTIAL | VW-598 | [OrbitControls与建筑编辑拖动互斥](tasks/VW-598-preview-orbit-edit-arbitration.md) |
| PREP_REVIEWED | VW-599 | [高频拖动合并与最终实际输入一致](tasks/VW-599-preview-pointer-coalescing-commit.md) |
| PREP_REVIEWED | VW-600 | [屏幕像素吸附阈值与滞回选择](tasks/VW-600-preview-snap-screen-distance.md) |
| PARTIAL | VW-601 | [编辑手柄和建筑表面竞争时的点选优先级](tasks/VW-601-preview-gizmo-hit-priority.md) |
| PREP_REVIEWED | VW-602 | [精确长度输入与合法参数单位适配](tasks/VW-602-preview-dimension-numeric-input.md) |
| PARTIAL | VW-603 | [在真实所选构件上自动聚焦且保留相机姿态](tasks/VW-603-preview-camera-member-focus.md) |
| PREP_REVIEWED | VW-604 | [真实主视角框选与清晰的可见性边界](tasks/VW-604-preview-screen-region-selection.md) |


**2026-12-26 00:48 第43批独立验收结案（VW-513–520）**：8/8补丁SHA/字节/独立tree匹配，16/16原单测；Node24.24三次真实单栋capture，两种种子共23,160法线，A1/A2全7缓冲一致。6 PARTIAL/2 REVISE；无生产或GPU/实战验证。
- VW-513 PARTIAL：真实seed11/17的9288/13872条normal.f32全部通过，但任意world/view重标、tol=NaN的9倍向量、空流仍valid；缺真实来源、角色、坐标空间/版本绑定，只保留有限单位长度检查。
- VW-514 PARTIAL：真实23160法线往返0°，10000随机方向最大约3e-14°；极端有限1e308输入ZeroDivisionError、bool仍接受。保留有限正规单位向量映射，不标通用解码。
- VW-515 PARTIAL：10000随机方向8bit最大误差0.934→0.625°，10bit 0.225→0.156°，12bit 0.0585→0.0392°，16bit 0.00358→0.00245°，0例变差；真实23160条轴向法线本身0°，不能用此夸大普遍收益，8.0 bitwidth抛TypeError。尚缺打包/实际显示及适用域。
- VW-516 REVISE：真实23160条（每5条1个掩码空位）往返39967B正确，但重签CRC后的非法bit位15、mask末尾非法padding、禁用SNORM值-128均接受。必须严格验证格式/有效数/空间及资源上限，不能把CRC当语义校验。
- VW-517 PARTIAL：真实23160条角度与独立半角公式0差；NaN输入使p50=NaN却max=0°掩盖坏标签，极端正交1e308向量错误0°。只保留正常有限范围角度函数，严格拒非有限/超域。
- VW-518 PARTIAL：Lambert单项可量化漫反射变化，但roughness=0/1完全同结果，残缺/非单位输入ndotl>1、NaN被吞成0；尚无真实材质角色、镜面/粗糙度与像素，非完整都市材质敏感性。
- VW-519 PARTIAL：真实23160条全有效normal.f32 277920B→49231B与8bit实际pack一致；80%有效掩码实际39967B却仍算49231；负header及小数count给出负总字节。仅可信全有效CPU字节估算，不是实际上传或GPU收益。
- VW-520 REVISE：独立Node24三次真实capture A1(seed11)/B(seed17)/A2(seed11)及实际量化B可测，但候选接受fake/garbage/fake+wrong base、以不相关seed17 B卡位、A2直接复制均PASS。必须真实独立A2、同源真实B解码、源/版本/空间及全部必需缓冲/身份绑定，拒绝无证据通过。

**2026-12-26 08:45–08:50 独立复核 VW-521～530（不含531～536）、537～544：** 18/18独立原件SHA/字节/精确候选tree匹配；25/25原始unittest通过（按实际测试方法计数，非回执报告的文件数）。Node24.24固定main `9b03fe4` 实际独立 A1(seed11)/B(seed17)/A2(seed11) 387/578/387件，4,644/6,936/4,644三角；七缓冲A1=A2逐字节匹配，B皆不同。18项候选并未实现真实源采集/联机；仅独立证据使用R3，不能视为候选实际处理。9 PARTIAL、9 REVISE。P1的537/538仍优先修真实范例图及端口；优先级不等同就绪，不自动派返工。全部详细反例记于原任务：
- VW-521 REVISE：仅检查自报target与replica_id；真实R3未被消费，ghost/缺命令ID/伪world/负revision仍ok。需真实墙窗装饰成员、源版本和字段级权限校验，不能用自报target证明写入边界。
- VW-522 PARTIAL：以4个真实成员ID构造16个集合，独立4096组三集合并集交换/结合/幂等皆通过；空状态、同ID异payload仍合并，缺作者/计数/版本及规范序列化。仅留G-Set数学内核。
- VW-523 PARTIAL：用真实玻璃成员ID的唯一tag并发添加/观察删除可保留新tag；不同真实玻璃/灯具复用同tag时删玻璃导致灯具也消失。需全局唯一或命名空间tag、版本、真实装饰引用及多端回放。
- VW-524 PARTIAL：普通向量钟严格支配/并发保留内核可留，但交换两个输入产生不同序列表达，负计数和同一时钟冲突值通过；缺真实成员/字段域/规范排序、来源与冲突表达。
- VW-525 PARTIAL：三事件依赖DAG六种投递次序全得a,b,c；重复a被投递两次仍ok，负epoch亦ok，无真实三复制端/因果向量状态。须去重、拒非法epoch/计数/循环并记录未送达。
- VW-526 PARTIAL：普通悬空边与自环检测有用；真实玻璃和窗框ID的重复节点/重复边同ID、空图仍ok，未核world/版本/真实关系及冲突。仅留有限引用检查。
- VW-527 PARTIAL：普通ID差集与数量提示可留；同ID不同payload重复返回，分数预算接受，fallback只布尔提示并仍返回全delta；无删除标记、实际字节/峰值/重连状态或真实历史确认。
- VW-528 REVISE：单空副本+两份假authority字符串、重复ghost与缺失副本均PASS；未执行真实三端事件、真源A/B/A或七缓冲；必须独立实际生成、有效集合/规范状态及版本证明，拒伪A2与漏覆盖。
- VW-529 REVISE：只有尺寸/坐标范围计数；4.5尺寸和0.25坐标、bool尺寸空数据均valid，真实R3成员不能直接消费；未绑定两seed七缓冲/区域原点尺度、真实成员和UNKNOWN。需严格采样合同与真源。
- VW-530 REVISE：六邻域已有二值集合的表面提取，2³全部256集合结果符合该有限域，但非三角到单元采样，0.5坐标/无源空集接受；须真实两seed不同分辨率、斜面/薄玻璃、边界接触独立真值，单元可追溯。
- VW-537 REVISE：实际任务P1。真实seed11 R3 387成员/4644tri直接输入缺id/kind拒，seed17 578/6936；只有人工nodes/edges检查，无实际提取。跨world ghost边/缺rel与bool ID均valid。须真实源点边面/有向邻接/角色及独立两风格、真实轮廓与窗洞验收。
- VW-538 REVISE：实际任务P1。真实R3窗框成员因无预填ports被拒，ghost端口NaN法线/默认attach及bool法线被接收；未从原始轮廓提取有向端口/位置/长度与角色。须真实端口、源身份和正反向独立几何；拒无效、跨层与不完整。
- VW-539 PARTIAL：普通标签排序保持排列等价，但int 1与字符串1签名相同、None静默转字符串；无源ID/方向/几何及小图独立同构。只留有限字符串邻域签名。
- VW-540 REVISE：只有DFS检环，合法四边闭合轮廓返回rule_safe=False，空图反而True，1500链抛栈溢出；未实现可保留闭环的接口替换与推导、内外环和预算。
- VW-541 PARTIAL：360组普通标量角偏差独立sin/cos真值最大1.11e-15，极端有限±1e308溢出成NaN及bool仍接受；未求连续二维坐标、闭合/长度/自交与真实源。仅留有界标量角差。
- VW-542 PARTIAL：仅按style过滤排序，unknown风格下两条同ID ghost、负长/零长规则仍选；无真实范例端口挂接、比例、材质角色或冲突约束。可留普通标签筛选。
- VW-543 REVISE：max_steps=1仍改20项，锁定当前越界999/未知锁/NaN均标locked_respected；无seed/搜索/真实规则与几何，须实际有界候选生成、锁定合法性及无解拒。
- VW-544 REVISE：仅hash A1/A2与B不等；空A、NaN ghost B/fake base及真实seed17非新图与复制A2均PASS。必须真实独立A1/B/A2、连接与连续坐标候选，约束、源身份、全部七缓冲和非零覆盖；不能把换seed当规则创新。

真实GPU/浏览器/实战/联机 WAIT_INPUT；未改产品，未推main。研究378项：72 PREP_REVIEWED / 226 PARTIAL / 58 REVISE / 22 READY。553项优先级仍14/54/264/221。


**2026-12-26 09:00：VW-529/530/537–544 v2 独立复核。** 10/10原件字节/SHA/tree，20/20原单测。原状态不变，537/538仍P1，其他P2。
- VW-529 REVISE：严格整数/空集拒绝已修，但七个空字典+fake/ghost仍标BOUND；没有实际缓冲读取/源hash/区域采样。
- VW-530 REVISE：真实4644三角输入产生2532格/41460关系；只是三角AABB枚举，三角(0,0,0),(10,0,0),(0,10,0)错误包含(9,9,0)，不可作真值。
- VW-537 REVISE：真实A1/B/A2 387/578/387成员及1467/2248/1467边；倒序A1 stacked_z 149→103，固定方向/轴错误，ghost无world仍valid，不是真实有向邻接。P1不变。
- VW-538 REVISE：387真实成员都可读，但1548/1548端口中点落在各成员真实AABB之外，最大47.7127m；误将局部二维轮廓当世界XY并旋转，真实轴系不符，ghost端口仍valid。P1不变。
- VW-539 PARTIAL：类型区分/排列修复；仅标签排序，无法区别方向及关系、真实源/同构仍缺。
- VW-540 REVISE：1500链与普通闭环已修；重复节点/边仍rule_safe且cycle_count=0，任意三角环均称closed_contour，没实现几何接口替换。
- VW-541 PARTIAL：普通方形闭合、极值拒绝已修；单段1m残差传inf容差仍closed，缺合法方向/自交/真实源。
- VW-542 PARTIAL：有限风格/长度/重复ID检查已修，host=ghost仍被选，缺真实端口/适用几何约束。
- VW-543 REVISE：简单max_steps/seed修复，但999→999.1无界，传迭代器锁[0]被消耗后仍修改锁定项，locked_respected=True。
- VW-544 REVISE：非空与固定base检查已修，但A1(a,b)、A2(x,y)、B(ghost,g)不同且七空缓冲仍accepted；缺独立A1=A2/真实新图几何验收。
真实GPU/浏览器/实战WAIT_INPUT。未改产品、未自动派发；378项72PREP/226PARTIAL/58REVISE/22READY，553项14/54/264/221。


**2026-12-26 10:10 PR #3 44份返修原件核验**：[PR #3](https://github.com/handlast/vector-world/pull/3) head 218dec9e3306d1460468eb0c879743143a762e69，115新增归档文件，44/44原件字节/SHA/候选tree及全部新文件manifest精确核对；原来件不在交付环境，替换候选非原patch增量修改。44份均属现有REVISE，5 P0/9 P1/12 P2/18 P3，现有17项REVISE未包含（465/466/467/468/469/472/516/520/521/528/529/530/537/538/540/543/544）。P0独立反例如下，均维持REVISE：
- VW-424：360真实Node眼睛记录仍可整体改id=99/draw=999/scene=fake_scene，VERIFIED_LOSSLESS 360，无拒绝，只有页内一致性而非真实帧绑定。
- VW-464：真实387/578成员、七缓冲完整B；复制A1目录为A2并写伪distinct capture_id，仍OFFLINE_PREP_PASS。必须实际独立采集，而非凭目录/inode/自报ID证明。
- VW-488：真实seed11新抓A1，复制到A2后仅改nonce=fake-relabel/pid=123456，verify_a2_independence返回independent=True；必须独立采集过程可信记录，不能接受自报凭据。
- VW-504：run_gate(sequence=[])返回passed=True/0 revisions；只A1也passed=True/1 revision。须拒缺B/C/A2、非法顺序、零覆盖和重复revision，验证真正四步。
- VW-512：伪record_sha256='not-a-hash'、伪state_sha256='fake'、伪B='changed'、复制A1改run_id仍返回A1=A2/B不同/独立=True；必须真实完整重新捕获并绑定源/实际缓冲。
其余39份只验原件完整/范围，候选自身测试不等独立验收；状态均不变。全部GPU/真实实战/联机仍WAIT_INPUT，未合并PR或推产品main；553项14/54/264/221。研究378项72PREP/226PARTIAL/58REVISE/22READY，另外3个早期REVISE。


**2026-12-26 10:14 VW529/530/537–544 v3独立复核；执行工作包已整理。** 10/10原件字节/SHA/tree，13/13原单测。状态与优先级不变。
- VW-529 REVISE：空字典拒绝已修，但七个{bytes:1,sha256:'0'*64}+fake/ghost仍BOUND，无真实缓冲读取或源校验。
- VW-530 REVISE：真实4644三角/2532格/36083关系；旧(9,9,0)反例修好但半对角球近似：三角x/10+y/9.8≤1,z=.5，格(5,5,0)最小1.010204>1不相交仍采样；共享边界另一侧漏，不能作为独立真值。
- VW-537 REVISE：实际A1/B/A2 387/578/387件、1467/2248/1467边，排序翻转完全一致，Y-up 460/723/460；但伪跨楼ghost边、bogus关系仍valid，AABB相交不证明真实边面/邻接；P1不变。
- VW-538 REVISE：两seed 1548/2312端口均在真实AABB内，旧坐标错位表面修好，但全部改用盒四轴面，不是实际轮廓；45°旋转4m×0.2m薄墙端口距中心横向1.05m（半厚0.1m），伪nonexistent member仍valid；P1不变。
- VW-539 PARTIAL：方向/关系及类型区分已加，但空direction/rel仍被接受，未绑定真实源/端口/独立同构；仅保有限签名。
- VW-540 REVISE：重复节点边已拒，普通闭环可过，但孤立节点+三角环仍标closed_contour；无几何内外环及接口替换真值。
- VW-541 PARTIAL：inf拒绝和最少三段已修，但三段同向长3m传有限tol=100仍closed；无可靠几何容差、自交、真源。
- VW-542 PARTIAL：提供valid_hosts可拒ghost，但省略可选参数仍选ghost；无真实端口/适用几何。
- VW-543 REVISE：迭代器锁与边界检查已修，但100到100零变化仍称changed_indices=[0]，缺实际合法规则/几何搜索及无解处理。
- VW-544 REVISE：A1=A2及元数据格式检查加严，但复制A1、七伪bytes/hash、自报valid_nodes含ghost，B仍accepted；未真实独立生成/完整源与图形验收。
完整工作包：[execution-plan.md](execution-plan.md)。553项14/54/264/221，378研究72PREP/226PARTIAL/58REVISE/22READY。真实GPU/实战WAIT_INPUT，无产品修改或自动派发。


**2026-12-26 10:53 两封Helium前置批次独立复核：7编号、两套14/14独立原件SHA/字节/tree精确，A 48/48、B 13/13原单测。** 02:48/02:49分别为不同候选，不按邮寄时间覆盖；优先积累较有实证的A。实质结果：
- VW-396 PARTIAL：早批A静态44/44真实归档manifest基线/SHA匹配，5工具登记保留；空候选/工具+count=0仍通过。晚批B仅汇总自报数据，空entries返回0；两者都非真实兼容门禁，优先保A静态清单，PARTIAL。
- VW-403 PARTIAL：A保留五工具兼容边界，但fake source SHA+1成员/999交集仍PASS；B虽实探Node24，seed17仍固定387交集，未重新跑适配。保留A真实历史交集和B能力探针，不称同源完整链。
- VW-404 PARTIAL：A记录numeric_truth 10/10、chc_offline 21/21路径的真实磁盘内容SHA独立匹配；但伪runtime_version仍EQUIVALENT，无采集过程真值。B两个相同自造fake map仍equivalent，不作独立证据。优先保A依赖矩阵。
- VW-425 PARTIAL：A七类公共CX资料可保，伪hash/nonce/PID/raw_token及覆盖1仍PASS；B空C置A2之后且篡改A2 position hash仍ACCEPTED。先作为前置反例包，不将自报元数据当独立采集。P0 PARTIAL，未启动高等模型。
- VW-472 REVISE：A真实30栋历史摘要可保，但未消费完整七缓冲，假A2/缺全部buffers、bool楼/成员、伪B仍PASS；B伪七哈希、coverage=999、复制A2换ID仍passed。缺真正街区独立编辑与A2重采，REVISE。
- VW-537 PARTIAL：A两真实seed 387/578件、1467/2248候选边，原R3 ID全匹配965件，包围盒误差≤1.757e-6m且明确0已证实共边；伪rel=COPLANAR_SHARED_EDGE仍通过，不能作实际邻接真值。B跨world同楼名的造假shared_edge仍verified。A几何源可用为PARTIAL（原REVISE→PARTIAL），P1不变。
- VW-538 PARTIAL：A两seed实际R3 965成员source_geometry逐项一致，2322/3468=5790端口全部匹配真实bake面平面及方向，最大误差1.7564e-6m，0错位/法线反向；但将端口中心改[999,999,999]仍validate_ports空错误，缺真实面约束及长度/宿主。B只接受手造local_size/center，ghost不传valid_members时仍EXACT_ORIENTED_FACE_PORTS。保A提取核为PARTIAL（原REVISE→PARTIAL），P1不变。
研究378项72PREP/228PARTIAL/56REVISE/22READY（537/538两项从REVISE转PARTIAL，其他不变），另3早期REVISE。553项分级14/54/264/221不变。前置批次已收齐并复核；高等模型仍未启动，原始源/权威/产品 main 未动。GPU/实战/联机WAIT_INPUT。


**2026-12-26 20:40 VW-170 只读返稿 PARTIAL（P1 不变）。** 基线 `a47c6e5` 与当前 `c24d267` 的 renderer 与 visible-instances 两文件 blob 逐一相同；核实 100,000 起始容量、超限 ×1.25、可见流在下次 prepareView 重建、版本变触发全槽扫描且回退不缩容。三份报告/JSON 原件 25,717 B 校验一致，未运行外部改名脚本。提交方 9 档仅 CPU JS 汇总：93,220 / 100,000 转镜头 p95 2.1642 / 2.3901 ms，180,000 4.6018 ms，250,000 5.4858 ms；250,000 单槽 delta p50 5.2898 ms；100,001 的 13.6716 ms 是静止阶段 max，不能断言由 GC/重分配造成。真实样本仅 174–471 槽，九高档未给真实 VEC1 原件且 125,002/125,003 各从 100,000 初始容量起跑，未验证同一实例第二次扩容；无原始逐帧时序、硬件 GPU、浏览器或 VW-170 新增 frameKeys 反例修订，不能称 244 Hz 实机最稳或完整通过。保留早期 CPU 审计线索，不合入/不重复派发；正式高档独立验证与真实资产仍 WAIT_INPUT。


**2026-12-26 21:11 七项 P2 返工来件原件复核（未运行）**：VW-516/520/529/530/540/543/544 七份独立补丁均与附报的字节数及 SHA256 逐一吻合，另报告 1,799 B；范围均为独立 docs/research、tests、tools，不涉生产文件。原件报告的 7/7 单测及树非本次独立实跑。先保留原编号及 REVISE 状态，不重复派高模；当前优先可见成品。
- 516：确有位宽、mask 尾位、SNORM、布尔与 CRC/长度检查；值得保留有界编码内核，尚缺真实源与集成。
- 520：B 检查仅头和 CRC，不完整解析 n/mask/payload；A1/A2 任意相同非空字节，伪 stage 元数据与七缓冲仍可通过，非真正独立采集。
- 529：直接委托 R3 是正确方向，但 verify_generator=False、可由调用者指定 _r3_verified=True，且未独立显示格与真实几何的对应。
- 530：13轴 SAT 与闭边界采样值得保留研究；固定绝对 EPS 与大范围无预算，仍未真实几何独立对照，不应称数学精确或实战可用。
- 540：孤立节点环拒绝已写；接口替换只查节点集合/闭环，未证实际面、方向、几何匹配。
- 543：仅记录实际变化、锁与无解有改进；固定方向单步无解不等全局无合法变体；仅候选数值内核。
- 544：fresh/run_id/time 仍为自报且可全部省略，非全零伪hash与自报节点仍可能通过；不能证明新语法和实际 A/B/A。
以上均为静态审查，不宣称已运行反例，不改分级或主线。GPU/真实体验 WAIT_INPUT。


**2026-12-26 21:17 P3 城市布局返工首批（VW-465–469）原件静审**：5/5 补丁字节及 SHA256 与报告一致，另报告 2,212 B。仅独立 docs/research/tests/tools；提交方5/5单测与独立树尚未在此复跑。优先保留有实际布局收益的内核，非成品，不变 P3/REVISE。
- 465：真实 district.mjs 的 cx/cz、null cornerYaw 对齐有帮助，真实语义仍丢 archetype，source_seed/hash 可省且 raw_bytes未绑定 lots，不能称已绑定实际30地块。
- 466：凸多边形裁剪及深复制有助地块编辑，但未查凸性/自交，受保护重叠与房屋规则仍需真实输入。
- 467：刚体旋转矩阵/yaw 约定正确方向，保留已有 port，但只改中心/frontYaw/port pos，未同时改 polygon/cornerYaw/port方向及实际构件。
- 468：Fraction精确交点/分段/邻接最值得后续复用；输出转换浮点，新增/保留/删除与父边稳定身份仍未接真实道路。
- 469：排除明显远路/反向/无宽候选有用；仅中心投影而非真实门口/净空与可达路径，CONNECTED不等可通行。
不运行/不升档/不重复派发；待当前影格可见成品完成后再按实际编辑缺口选择组合，不改产品main。


**2026-12-26 21:31 P3 完美空间哈希 VW-545–552 来件静审**：8/8 独立补丁 SHA256/字节与报告一致，另报告2,891 B，总37,830 B；均仅新增研究说明、测试与离线工具。提交方8/8单测、独立树尚未经根复跑，保留原状态与P3，非生产接入。
- 545：整数键去重/域约束有用，但真实 source SHA 与负载未进入 keys_digest，缺权威真实建筑来源。
- 546/547：有界偏移分配及查询键逐项核对是可保的静态字典内核；表内身份/完整性仍未连接真实源，不能代替现有动态索引。
- 548：仅邻接同缓存行比例，不是真实缓存命中/GPU测量；缺真实访问轨迹。
- 549：长度/CRC/flag 有用，但 int() 会静默截断浮点，且记录与546的 payload 表结构未联通。
- 550：仅字符串长度/版本与复制数据，不核验实际摘要，源可伪造。
- 551：字节估算接受低于占用数的槽数，非真实构建时耗/盈亏点证据。
- 552：缺失探针可为空，未遍历额外槽，且真实源及独立 A/B/A 不存在，PASS_OFFLINE_CPU 只代表输入子集。
仅收件归档，不加任务、不启高模、不改生产 main；后续若实际静态查询成为热点再挑选。真实场景/GPU/实机 WAIT_INPUT。


**2026-12-26 21:35 P3 建筑轮廓舍入与都市增量生成十项返稿（489/490/491/495/497–502）静审**：10/10 补丁 SHA256、字节与附报告一致（490 邮件正文 SHA 少一位且误抄，附报正确），报告3,500 B，总36,430 B。仅新增研究说明、离线工具与测试。提交方10/10单测、树未独立复跑；现PARTIAL/P3不变。
- 489：Fraction坐标、边界与同平面检查可复用；y缺失默认同平面、返回grid/plane为float，无真实源绑定。
- 490/491：有理数交点触发格、Liang–Barsky闭格裁切内核值得保留；490共线相交略过、交点转float且O(n²)，491闭格与490半开归属未统一，未证完整舍入拓扑。
- 495：仅自报计数判断上限，未真实构建或预算保护。
- 497/499/501：依赖传递、活跃分支、脏点序列是有用原型；依赖由调用者提供，未挂真实生成器，旧边剪除和完整DAG验证未闭环。
- 498/500：可变对象读出后可原地改且版本不变，缓存键未含函数/源版本且返回共享结果，不能承诺安全局部重用。
- 502：仅计数/插入顺序淘汰，无访问提升、真实字节和旧引用回收证据。
不改原优先级/状态、生产main或派新任务；静态可用内核后续按实际建筑编辑瓶颈选择。GPU/真实场景 WAIT_INPUT。


**2026-12-26 21:52 P3 分层深度图 VW-553–560 来件静审**：8/8 附报 SHA256/字节一致，含报告共247,330 B。提交方17项（3+7×2）测试与独立树尚未根复跑；只新增 docs/tests/tools。8份各自重复捕获/核心，未形成生产链路。READY/P3不变。
- 553：实际调用 planDistrict→generateBuilding→bakeSector 与 CPU 标量射线参考值得保留；只采样部份像素，成员ID上界/实际像素证据未绑定；不等同屏幕深度。
- 554/555：坐标投影、同成员近深度合并是候选离线内核，源/frame、颜色和身份全量一致性未由独立权威门禁保证。
- 556：SHA256/长度检查有价值，解码允许跳过中间样本、无深度/标志严格检查，sample struct 实际15字节而预算假定16。
- 557/558：点采样及深度合成可保留；近样本仍能覆盖跨深度跳跃，不保证真实边界；合成未约束完整色域与独立身份。
- 559：所谓warm仅计数两个mask，非缓存渲染实际p95；字节估算非原件。
- 560：仅拒绝同对象引用，深拷贝A可通过；跨机位 mask 直接 OR 未重投影，B/C彼此不查同视图。不可作独立证据门禁。所有呈现像素/GPU/实战WAIT_INPUT。

**建筑五路任务（50个独立补丁）与第一版可见联合候选**：5路10件加各自报告，50/50原件SHA匹配，55份已持久留档。第1路结构件、2门窗、3家具、4街景、5材质/压缩。第1/4有大量离线原型，5未接入，不等同50个成品。21:49云Astra High联合预览首版：青檐咖啡屋三楼、14模块、1172构件，32个新增文件，28JS+7Python提交方通过；独立HTML真实软件WebGL昼夜/剖视，已交用户。候选 `VW-checkpoint.patch` 163306B SHA256 `4939701815cdd31fd6d8d98a5da7821beed45b2ed1fabc82eabc38fd1a364d2b`，基线 `c24d267`；根复核实际32新增文件、正反应用空目录、HTML/patch SHA匹配及实拍图。无全仓联合实跑/硬件/实战证据，不合main，不改状态，不派更多高模。


**2026-12-26 22:27，22:09建筑选择8项返稿静审结案**：8/8独立补丁与报告 SHA256/字节吻合，总85,396 B；提交方8/8单测/树匹配尚未根复跑。仅独立研究、测试、离线Python，无实际浏览器或生产集成。当前状态/优先级不变；转向22:21游戏构件状态，保留未来自由建造复用内核。
- 494：重复ID/同楼层及0.035m间隙检查有实质改进；旋转检查仅角点距离，不能证整边间距；eps/min_member_width未严格校验，不是真实洞口几何，P1 REVISE仍保留。
- 475：矩形/L/T专门原型、任意凹多边形及孔洞WAIT，与通用真实轮廓未接。树连通不等几何正确。
- 478：有限值/索引/法线长度检查有益，来源表由生成器自报，只独立矩形屋顶，不调用真实bake/R3。
- 479：坡度纳入几何hash有所修复，但单边三角留顶面缺口，L分支仍模板；diff信任自报hash，无完整独立几何。
- 480：合成矩形三个版本非真实源，拒空/倒绕等有改进，不能作城市屋面最终门禁。
- 492：有序线段网格内核可留，但仍相信自报max_deviation，伪坐标/身份和子边内容未逐项验证；非完整精确访问格算法。
- 470：重复ID、拆合、位移冲突处理有改进；无真实world/revision绑定且NaN可能绕过距离，不得称全世界锚点可重绑。
- 471：明确预算stop及漏边检查，但 `build_district_graph` 生成合成地块且 `rebuild` 用字符串成员，不是真实生成器几何增量，不能声称性能收益。
不重复派、不启高模、不改生产main。真实像素、碰撞、实战均WAIT_INPUT。


**2026-12-26 22:36 通用游戏构件状态7项回执静审**：449/450/451/452/454/455/456 七份独立补丁及报告均与认证回执SHA256/字节吻合，共51,807 B。仅新增离线Python/研究/测试，提交方7/7测试与独立树未根复跑，只有合成样例，未产生实际游戏样板显示变化。不升验收状态，P1保留。
- 449：手写9件三楼型样本，并非真实生成器库存；不采R3，尺寸与材质标签未绑定真实成员。
- 450：类型/实例分离及材料许可、尺寸范围是可复用数据内核；只3种手写类型，同原点判断不是实际几何相交，不产生真实网格。
- 451：仅y向手写高度表；opening_ref可跨层，家具无水平位置，不是实际房间剖视。
- 452：有限数值、属性长度、索引、WORLD/REV/LOD校验有改进；仍用固定两三角quad加自报ID，无R3绑定与实际变体网格，语义未严格核验。REVISE。
- 454：变体是ID和比例标签，并未产生实际显示几何；未选对象重置为intact而非保留原有状态，不是可持续游戏变更。
- 455：通用图连通分类可作为离线软件内核；未真实来源/版本绑定，未知锚点悄悄忽略，不能证明统一游戏状态。
- 456：三个手写成员/体积及自报domain，换nonce复制A1仍可过；没有真实源、七缓冲、屏幕或实际构件更新。REVISE。
保留数据模型和有限内核；下一步以已交三层虚构样板直接演示通用可恢复图形状态，勿重造自报验收器；VW-453角色事件仍待前置，不涉及现实物理或武器，不改main/不复派高模。真实像素/GPU/实战WAIT_INPUT。


**2026-12-26 22:50 研究117–119（原作者书稿/官方技术文档，不冒称学术论文）**：Robert Nystrom (2014), Game Programming Patterns, Command（作者书稿，非论文）：https://github.com/munificent/game-programming-patterns/blob/master/book/command.markdown 。借鉴将用户操作与执行分离、记录必要旧值、历史游标和可撤销操作；不复制示例代码。 Three.js 官方 BufferAttribute 文档（技术文档，未标单篇出版日期）：https://threejs.org/docs/pages/BufferAttribute.html 。属性元素数与itemSize不同，局部上传范围按元素、needsUpdate触发下一次更新、版本增加；先检仓内Three.js实际版本与方法，不能把在线最新API当成本仓已支持。 OpenUSD 官方教程 Authoring Variants，24.08 版本：https://openusd.org/24.08/tut_authoring_variants.html 。借鉴备选方案、局部覆盖强弱顺序、编辑层与合成导出分离；不引入USD依赖或照搬其完整优先级规则。 选出12项，9新编号561–569，3既有180/503/543。本轮任务链接 [batches/helium-preview-state-20261226-2250.md](batches/helium-preview-state-20261226-2250.md)；与22:44八项区分。本轮以实现可见预览、真实渲染资源和自由建筑外观编辑为目标，不是新验证器，不承诺实战/原生GPU或未测结果。


**2026-12-26 22:51／22:56／22:58，22:44、22:50两批20项全部收齐（静审）**：20个独立补丁及3报告，共157,345 B；23/23原件SHA256及字节与回执吻合，全部路径限独立 `web/tw-buildings/research/vw-ID/`，提交方报告独立应用及测试通过，尚未独立重跑。8项+12项均结束接单，不重复领取；原状态/优先级不变，新增READY仅登记。实际 Node18、无真实 Three.js 库，使用自制最小 BufferGeometry 模拟接口；所有浏览器截图／原生GPU／正式游戏均 WAIT_INPUT。真实生成器确有调用，但不能把模拟renderer当真图。
- 458/459：真实生成器、memberAt及角色语义查询有用；458世界/版本缺参可跳过校验、registry仅memberId有跨楼风险；459无floor/facade标记诚实拒绝，但只有highlighted标签，没有真正像素高亮。
- 181：真实frontageW/lotDepth重算与冻结pending有用；返回的是参数/三角数/AABB摘要，没提供真实网格页面，失败stage可保留旧pending；不作生产编辑器。
- 272/269：真实仓内MAGNET室内设计参考（非测绘）有益；272无房间边界/无解仍回原件，269朝向默认0、NaN角度未拒，均非碰撞/通行判定。
- 542仅提取真实构件role与包围尺寸并记录装饰标签，未生成装饰几何；466真实lot显示层/撤销但不校验值类型、不消费渲染器；321实际bake配色，但以三角/字节数判断几何不变，非逐缓冲对照，未呈现画面。
- 563/564：真实bake范围与aCol的itemSize/局部更新思路值得先接；563用min/max包络，不足以证明稀疏/共享范围，仅返回pos/col映射；564无空变化检查、未独验所有其他缓冲，依赖模拟接口，不能声称真实GPU上传。
- 565：真实不同楼配置创建/替换几何思路有用，仅模拟dispose标记，非法NaN与共享资源/候选失败未充分验证，未连真实场景生命周期。
- 561/562/180：原子选中颜色组、历史游标与差量大小可留；561未核世界/版本且旧undo可覆盖后续编辑；562全量快照、克隆异常会截断redo；180序列化估算未实际应用颜色，不是完整收益测量。
- 566/567/568/569/543：真实配色表与局部覆盖概念可留；566缺真实两楼可见目录，567允许非法颜色，568仅共享摘要并人工inst ID，569只校验schema及可选rev、未核成员源，543锁色缺合法范围，均无页面与真实实例接入。
- 503：有实际generateBuilding+bake调用和CPU计时、计划局部字节数，但全量旧色与局部写0.5不是同画面等价对照；仅模拟BufferAttribute，不能以此断言性能收益。
下一步由实际浏览器/真实三层样板一次联合接入可见选择、变更状态及局部更新，再定哪些补丁可保；勿再单独追加假验收器。不推产品main、不启动高等模型，按01:40额度计划执行。


**2026-12-26 23:10–23:19 回执静审与P3清账**：收到4封相关回执，32份独立补丁（24个唯一编号，其中前置8项各有两个不同版本）及4报告，共210,056 B。32/32补丁与附报SHA及字节吻合；两份前置报告原件SHA与邮件一致，P3两报告邮件未给原件hash，已独立计算。均仅新增独立工具/预览/文档/测试，未独验执行。P3清账报告分组与本索引221项逐ID比对，无重无漏：8首批+8第二批有新补丁收件，60仍建议实施，52建议归档，92待输入，1被提交方标EXCLUDED，**均只是提议/收件，未删除编号或更改分级验收**。既有任务另有执行端，不重复派发。对可能超出纯虚拟展示的历史方向不自动推进。
- 前置首版（实际JS/r180）：570可复用真实仓内Three加载与已有tools/vw138_three_loader.mjs；573强制world/rev+楼/构件联合键和精确索引集合检查，仍没有实际 UI 颜色消费与源哈希核验；565真实库dispose事件与非有限尺寸拒绝有用，非实际渲染/GPU，仍需共享所有权。571只有实际数据生成/状态文本，缺真实renderer/canvas渲染，报告候选tree一处误抄待重核；574仅20项索引，未形成联合可应用物，不公开附件内私有thread信息；575只有计划与自报截图检查，真实图未测；572真实室内JSON解析有用，待实际浏览器取得允许输入、严格门洞和源hash；404依赖表可用。第二版8项是Python核对/清单/合成状态，不替代实际JS，不再次派同类。
- P3 364–371真实仓内生成器与r180入口、离线静态索引研究；220–227真实都市道路来源＋离线约束原型，225三层嵌套、小面、自交反例在提交方单测中已补。都未独立复跑/接实战/GPU，原状态与P3不变。报告SHA：P3 Group1 6ffad9863a8055618e5ca546c01b6e6a90dc62d9bb67e3d5a785b9e775d86d14；Group2 4e9f255bf7955d28830e40e878842c8695d5ca81b966ea1ff7a24934b6c85280；前置实际JS 01919ed5b9815bd79946daf8ebeaaf506da28849837ce0fb5b1ded886115cfee，Python核查6d8bb5d6413e65d25ce7f40a192e8582301db677d5381cc1ce66487ca3f24f75。

**23:20 研究#120–122**：Greg J. Badros, Alan Borning, Peter J. Stuckey (2001), The Cassowary Linear Arithmetic Constraint Solving Algorithm, ACM TOCHI 8(4):267–306, DOI 10.1145/504704.504705. 作者稿：https://people.eng.unimelb.edu.au/pstuckey/papers/cassowary-tochi.pdf#page=1 。借鉴增量线性等式/不等式与必需/软偏好层次；仅限虚拟建造布局，非物理结构求解。 Sofien Bouaziz, Mario Deuss, Yuliy Schwartzburg, Thibaut Weise, Mark Pauly (2012), Shape-Up: Shaping Discrete Geometry with Projections, Computer Graphics Forum 31(5):1657–1667, DOI 10.1111/j.1467-8659.2012.03171.x. EPFL 原文：https://infoscience.epfl.ch/record/183433/files/shapeup.pdf#page=1 。§2、3与局限：局部形状投影和最小二乘折中适合装饰几何的可见编辑；不保证全局最优、自相交检测或拓扑变更，不能冒充工程/碰撞合法性。 Three.js 官方手册 How to dispose of Objects：https://threejs.org/manual/pages/how-to-dispose-of-objects.html 。几何、材质、纹理、渲染目标分别管理，场景移除不是释放；共享资源不能随任一实例删除，renderer.info只是计数且部分内部缓存会复用。当前仓有真实r180，先用仓内 loader/API 而非模拟。。本轮12项 [接单](batches/helium-constraints-resources-20261226-2320.md)，与已在执行的P3组及前置任务区分；累计122来源，578编号。高等模型后续仅使用经核实的实质前置，不重复读仓；不推产品main。


**2026-12-26 23:34 根独立复验（用户要求不能只静审）**：从固定产品main c24d267/tree031f1e56 的远端元数据逐个校验26份实际基础源文件Git blob，0差异；在隔离源码子集应用28份实际JS原件，28/28正向与逆向 apply --check，102新增文件。Node v24.24.0、仓内真实 Three r180，无mock。**真实库原单测：23:05前置首版8/8；22:44/22:50旧20份19/20（旧565失败，原测试依赖模拟geometry.disposed，真实r180不存在该标记；新565真实dispose事件通过）。合计27/28。全仓精确候选tree、浏览器实际画面、GPU、实战仍 WAIT_INPUT，不合产品main。**
六项独立反例：
- VW-573 以seed11与17实际重生成同ID nw_01/core/main，position SHA 不同但相同world/rev复合键仍命中；REVISE。不作为可变更场景最终身份门。
- VW-575 不存在的pngPath加自报WebGL字符串 => READY_FOR_VISUAL_REVIEW；REVISE，必须核实实际文件及采集，不可作为像素门禁。
- VW-572 门洞 bounds_xz=[1,0,NaN,4]返回OK，缺bounds抛TypeError；REVISE，必须检查实际源与有限边界。
- VW-561 顺序颜色组 A/B 后旧A.undo把B的颜色4478310恢复成13946823；REVISE，旧命令不可覆盖后续状态。
- VW-564 同一真实构件重复同一颜色，仍报288B更新、属性版本1→2；REVISE，未消除无变化上传。
- VW-181 有效stage(frontageW24)后无效stage(lotDepth负数)再commit，旧待提交值仍执行；REVISE，清空无效后的pending。

量化边界／保留：570真实库加载通过（实际nw_01 387范围），PREP_REVIEWED仅真实库CPU前置，不改生产、不需要另造loader；571实际两楼387/1081成员但只文本状态，无真实renderer，PARTIAL；565-r180真实dispose一次、613008→945648字节、NaN/零/负拒绝，PARTIAL（共享实际渲染资源与完整场景未验、旧模拟版不采用）；563范围数学、562历史、566配色目录、568实例摘要保留有限部分；567非法颜色未挡、569未严格绑定源，REVISE；574仅真实索引未打包且未逐项验证原件，PARTIAL。404实际依赖读取通过仍PARTIAL。其余旧编号原状态不变，全部实战/GPU WAIT。用户已告，前置原件私有保存用于唯一后续高级模型，禁止把27/28原测包装为整体通过。正式验收须具体同源、独立反例、真实渲染和联合入口，不因模型产能而降门槛。


**2026-12-26 23:35–23:39 新回执36项独立复验**：5封共41份附件（36独立patch、5报告）400,000B，36/36补丁SHA256与报告一致，41/41字节吻合（报告邮件未给原件SHA，根计算留档）。以26份固定c24d267实际基础源文件Git blob已核全部一致的隔离子集，使用Node24.24.0、真实Three r180，不用mock；36/36正向和逆向 apply --check、36/36独立执行交付的测试文件通过。全仓精确tree、原生GPU、真实浏览器像素与实战未测。P3 Group3 VW244–251、Group4 VW372–379、Group5 VW380–387共24个新增回稿均在CPU离线测试范围通过，累积已有40项P3回稿，36项其余建议下一组、52归档提议、92WAIT、1排除标记；原分级和P3验收状态不更改，不称221整体过关。原件路径均独立新增，不合产品main。此前已领组勿重复。
23:20派单12项在真实库复跑12/12，但新增8个独立反例：
- 582 同一个真实Three Material以两个资源ID登记，释放a时b的refCount仍1却已dispose。REVISE，严禁当前所有权内核用于联合资源释放。
- 585 传普通假renderer.info并带负geometry与NaN texture仍为CAPTURED。REVISE，不可当实际运行统计。
- 577 修改leftMargin后锁住再undo，仍把锁定值2恢复为1，REVISE；需明确锁状态与历史顺序规则。
- 578 四个不共面固定点输出原样，maxResidual=0，REVISE；固定约束冲突绝不能报满足。
- 580 NaN目标坐标仍返回非法候选；581 NaN残差被判WITHIN_TOLERANCE，REVISE。
- 174 未知priority被接受且硬/软数均0，返回候选REVISE；早期PREP_REVIEWED资料保留，不视此版本通过。177负深度面板仍接受，REVISE（二维并集修复内核可保）。
其余576有限线性参数、579显示候选、583生命周期默认假控制器且未真实场景、584真实bake资源缓存未实际渲染/容量预算，均PARTIAL，不能宣称玩家可编辑建筑已经实现。
五报告实际SHA（顺序Group5/4、12项B2/B1、Group3）：d7b995f77bfb614aceabf00b72c2e5493645b750dc4fa2174010c59bd5fdcd8b；7f14208364aefca5a662e30646f895d360d76edfd9501784dfcd5bd5a3df8733；b4dc3b2dcce6a3178bd666ff7360069e9cd92567f87c0127cb1064fc2566dd39；1fd08e46607f5c49b9f7978afff276f2490fccf73fb30143dd382c2b1179b16c；64b40b9deb04ca0dbcc86ba57a4135e2201214056c56d4de7f721f91727aa53c。用户已告。当前真实展示/高模前置仍需按独立反例和共同可见样板验收，不因单测全绿而合入；后续P3组只保其真实可复用内核，不重新派已回任务。


**2026-12-26 23:50 P3 回执复核**：三件邮件合计22patch+3报告236,522B，22/22补丁原件SHA与报告一致、25/25附件字节一致。根真实Three r180 Node24隔离子集，22/22正反应用检查；VW276–283与292–298共15项原测试15/15过，CPU离线范围。VW412–418七项依赖/tmp三份真实夹具而附件未含且无完整再生步骤，根尚未独验执行，WAIT_INPUT（已发412补齐）。独立额外反例281重复逆置换被接收；282块头id改了但载荷摘要仍通过；293旧epoch写入覆盖较新状态。新候选REVISE，293旧资料仍保留。P3已收新62项，剩余建议14项（其中涉及其他方向需确认，不自动启动），52归档提议/92输入待定/1标排除，221编号不变。报告SHA: 6535a243ac8ac0c0c49c82499759fc88601063075baf5802e420f0c43c329dc2 / b64ca56046783c53f740a392199d25cc4400f528b75b5d74af81150f7c3f13ea / 20a38a7f670857ad5665286a332df9347698c9625b65d91d18bf7508c1ba591a。全仓tree/GPU/浏览器/实战未独验，不改产品main。

**2026-12-26 23:53 8项首轮返工回执**：8patch+报告合计59,773B，8/8实际补丁SHA与报告一致，9/9字节一致（报告正文合计59,735误抄，实际按附件）。报告SHA 9c174b667ebfc5329081a0d0f3ebada38f3624045c9133f4e7323b22ef2c832f。根隔离真实库原单测8/8、正反应用8/8，原独立8反例全部复验正确拦截。报告确实列旧反例复现/修复结果、新反例及SELF_CHECK_PASS，并非最终独验。**但换8个新反例全部暴露未覆盖类边界**：582跨注册表释放、585合法数字伪renderer、577未知键、578固定索引越界、580固定索引越界、581非法迭代预算、174重复约束ID/矛盾硬域、177缺宿主ID。精确复现与预期写在当前12项分类任务。8项仍REVISE、另外6项第一轮未回不重复派；所有浏览器/GPU/真实产品WAIT。

**2026-12-26 23:50 研究#123–125**：Hypothesis Stateful tests https://hypothesis.readthedocs.io/en/latest/stateful.html；NIST SP800-142 DOI10.6028/NIST.SP.800-142 https://csrc.nist.gov/pubs/sp/800/142/final；Playwright Visual Comparisons https://playwright.dev/docs/test-snapshots。两官方文档加一技术出版物，共累计125来源。此轮按显式不变量分类12项，原578编号/优先级不变，不再造测试工具为目标；只做被指派的虚拟游戏展示、建造、离线数据研究。详本批。


**2026-12-27 00:50 研究#129–131及封装准备**：LLVM New Pass Manager https://llvm.org/docs/NewPassManager.html；Google Benchmark User Guide https://github.com/google/benchmark/blob/main/docs/user_guide.md；Hunicke/LeBlanc/Zubek (2004) MDA https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/。用户方向以通用工具封装验证实际优化收益和玩法可行性为先，成熟后再由Helium批量生产建筑。已准备[自由建造联合可行性工作包](batches/packaging-hypotheses-20261227-0050.md)：174/177/181/460–462/576–577现有补丁与实际生成器调用、504/512/503/170同结果成本验证；明确采用/返工/停止条件。已有任务在途不重复派、不新增编号、不改分级；这是封装交接而不是新交付或完成验收。累计131来源，578编号。真实可调用模块与真实消费端联合结果优先，不再以单栋建筑样板为高级模型交付目标。不推产品main。


**2026-12-27 01:20 研究#132–134与源接口核对**：Rust Compiler Development Guide https://rustc-dev-guide.rust-lang.org/queries/incremental-compilation.html（依赖顺序、结果相等截断）；Godot4.5 UndoRedo https://docs.godotengine.org/en/4.5/classes/class_undoredo.html（单次拖动历史合并及逆序）；OpenSCAD Customizer 2016/2019官方发布 https://openscad.org/news.html（参数元数据）。[同一封装工作包](batches/packaging-hypotheses-20261227-0050.md)追加真实grammar源接口证据：frontageW/lotDepth是真输入；楼层/层高内部按种子规则分配，generateBuilding重调deriveBuildingSpec，当前入口没有直接消费height/floors；窗口凹陷背后实心内核，不是可通行洞口。实际需验证自由参数/开口接口，不能换seed冒充自由编辑。静态源码分析，不声称所有引擎均有此限制；对现有编号174/177/181/460–462/576/577及504/512/503/170继续封装准备。累计134来源，578编号，无新派单或分级变更，现有返工在途。


**2026-12-27 01:50 研究#135–137、FREEDRAW-1首批封装回执**：FreeCAD 原官方 [Pad](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/PartDesign_Pad.md) / [Pocket](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/PartDesign_Pocket.md)，CGAL 6.2.1 [Regularized Boolean Set-Operations](https://doc.cgal.org/latest/Boolean_set_operations_2/index.html)，OCCT [OCAF Shape Attributes](https://github.com/Open-Cascade-SAS/OCCT/wiki/ocaf#registering-shapes-and-their-evolution)。[封装计划与证据](batches/packaging-hypotheses-20261227-0050.md)已补充首批Astra结果及高度/真实虚构墙洞/稳定引用具体映射。PARTIAL：181/459实际编辑接口，两个地块387→501→387、201→285→201，提交方16/16，四交付文件SHA核对；高度/真洞口/锁/跨地块未接，完整仓执行/GPU/实战WAIT，未合main，未宣布最终验收。候选索引树4209da9da50404c100861f935742416ba09652c1。暂无新派/分级变动，累计137来源578项，继续现有返工，不造单栋样板。


**2026-12-27 02:20 第二批OCC-DAG-1封装及研究#138–140**：Astra实际整合531–535，真实原生VEC1位置（360/471点），XYZ 1154/1487B、掩码八叉树191/236B、整表DAG353/430B、分区674/865B；DAG较XYZ减少69–71%，但掩码树更小；分区降低额外Python分配峰值但增字节，查询无稳定优势。提交方30/30、4组各4096路径，四交付原件SHA已核对。候选索引treebe0d015648565c4357e6c39186dc54c2a0178335，有限采用，未合main；529/530仍REVISE。Museth2013 VDB DOI10.1145/2487228.2487235 https://ken.museth.org/Publications_files/Museth_TOG13.pdf#page=1；Chambi等2016 Roaring DOI10.1002/spe.2325 https://arxiv.org/abs/1402.6407；RFC8878 https://www.rfc-editor.org/rfc/rfc8878.html。[封装工作包](batches/packaging-hypotheses-20261227-0050.md)列真实收益、适用域与旧任务映射。不重复派单或改分级，140来源578编号。完整仓/GPU/实战/可见性/物理WAIT。


**2026-12-27 02:50 第三批 FURNITURE-1 + 研究#141–143**：10个原家具生成器、27有效变体，`furnitureCatalog` / `createFurnitureHost().bake(items)` 通用接口，真实两楼体各28件、47/47提交方测试、91单参数变化输出不同，原树10/10、正反应用验证。拒重复 bunk_low、限制截断/无效参数。四件原件SHA与字节上游已精确核对；候选索引tree f5c21c630302c014b95818f9893cfcd9eb4d05c3，OFFLINE_PREP，未合main，非实战/GPU/物理或性能结论。[工作包](batches/packaging-hypotheses-20261227-0050.md)补充 Three.js [InstancedMesh](https://threejs.org/docs/pages/InstancedMesh.html)、OpenUSD [PointInstancer](https://openusd.org/dev/api/class_usd_geom_point_instancer.html)、Khronos [EXT_mesh_gpu_instancing](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Vendor/EXT_mesh_gpu_instancing/README.md) 原型/实例身份/分组裁剪/生命周期的已有任务映射；无新派单、分级变更，143来源578编号。


**2026-12-27 03:20 第四批 ROOF-EDIT-1 + 研究#144–146**：真实楼顶读 parF/B/L/R 与 deck 配色、Three r180 坡面，矩形四坡/方形单顶可调，16×10→10×16→16×10脊向及独立ABA，30/30真地块，最终24/24提交方测试，四原树4/4，四交付SHA根核。473/474/477限域采用，476只是事件聚合不接入，底部敞开，近方形差<0.02m拒，现有棱柱不能消费四向坡面，非生产。候选索引tree04667cfadaa68c4d94c3cf5316e5ed7712f6bd6b，完整仓/GPU/UI/性能WAIT，未合main。[封装工作包](batches/packaging-hypotheses-20261227-0050.md)记录新一手 CGAL [Straight Skeleton](https://doc.cgal.org/latest/Straight_skeleton_2/index.html)、Shewchuk 1996 [Triangle](https://www.cs.cmu.edu/~quake/tripaper/triangle0.html) DOI10.1007/BFb0014497、OpenUSD24.08 [UsdGeomMesh](https://openusd.org/24.08/api/class_usd_geom_mesh.html)，映射既有475/478/479/480明确返工缺口，不重复派旧批，无新增/改分级。累计146来源/578编号。

**2026-12-27 03:50 第五批 FACADE-OPENINGS-1 + 研究#147–149**：十个原件，七件限定采用，`createFacadeHost` / `facadeCatalog` 统一真实楼体装饰合批，20参数端点改变缓冲，新增473构件、29/29提交方最终测试、10/10原树、独立ABA与回退，四交付SHA根核。05门廊、08橱窗、09招牌因错位/重叠返工；真实射线仍命中原窗与内核，DISPLAY_ONLY，缺可编辑宿主墙和真正洞口/替换/编译链，非实战。候选索引tree c3e8c8147e9f25e4b2fd12bd54b810d69e2cbba3，未合main。[封装工作包](batches/packaging-hypotheses-20261227-0050.md)新增 buildingSMART [IfcOpeningElement](https://standards.buildingsmart.org/IFC/DEV/IFC4_3/HTML/lexical/IfcOpeningElement.html) 工作草案、CGAL6.1.1 [Polygon Mesh Processing](https://doc.cgal.org/6.1.1/Polygon_mesh_processing/index.html)、Three.js [Shape](https://threejs.org/docs/pages/Shape.html) 对应现有177/174/149/183/185/460–462等合法宿主、真孔与失败回退。不重复派发旧返工，无新增或改分级，累计149来源578编号。

**2026-12-27 04:20 第六批 TREE-EDIT-1 + 研究#150–152**：324/326/328/329四件限定采用，323定位原树位，327权重溢出/全零未分配且未消费不接。真实 seed/三艺术形态、枝条编辑与撤销、三档Three r180拾取，真实16街景树位，原件23/23、最终34/34，独立ABA/正反重放、4件原SHA根核。1/20/30棵三档构建87.786/351.430/508.969ms，三档TypedArrays 48420/968400/1452600B，含同步子进程；编辑完成调用，不宣称实时或加速，DISPLAY_ONLY，未替换原生产树。候选索引tree10fa2c6f85a7b20f4f8cd22b372f1f3ef389ec9b，未合main。[工作包](batches/packaging-hypotheses-20261227-0050.md)补 Runions/Lane/Prusinkiewicz 2007 [Space Colonization](https://www.algorithmicbotany.org/papers/colonization.egwnp2007.html) DOI10.2312/NPH/NPH07/063-070、[Node24.22.3 Child process](https://nodejs.org/download/release/v24.22.3/docs/api/child_process.html)、[Three r180 LOD源码](https://github.com/mrdoob/three.js/blob/r180/src/objects/LOD.js)，针对已有323–329及资源/成本任务，先保留工具不重复优化。152来源578编号，无新派/改分级。

**2026-12-27 04:50 第七批 FENCE-WALL-1 + 研究#153–155**：SS-02受限采用，`buildRuns(rows)` / `build_parts` 可根据两端点、栏高、柱距、墙厚真实烘焙；两段10件120三角、3/3原测+3/3联合，19非法拒绝、真拾取、独立ABA及回退，四件SHA根核。候选索引tree a31fe5de854461b5649e5df47bb4cfb2a4295257。仅独立水平段、0.16m底、无接角/贴地/通行，DISPLAY_ONLY，未合main。[工作包](batches/packaging-hypotheses-20261227-0050.md)补 Angus Johnson Clipper2 2.0 [ClipperOffset](https://angusj.com/clipper2/Docs/Units/Clipper.Offset/Classes/ClipperOffset/_Body.htm)、Wang/Jüttler/Zheng/Liu 2008 [Rotation Minimizing Frames](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/12/Computation-of-rotation-minimizing-frames.pdf#page=1) DOI10.1145/1330511.1330513、[Godot4.5 Curve3D](https://docs.godotengine.org/en/4.5/classes/class_curve3d.html)。针对既有自由建造/局部身份/缓存和未来折线，非新增特例，不重复派旧返工。155来源578号；5h额度正常耗尽，等待刷新。

**2026-12-27 05:20 研究#156–158**：[Node24.22.3 Worker threads](https://nodejs.org/download/release/v24.22.3/docs/api/worker_threads.html)、WHATWG [HTML Structured data](https://html.spec.whatwg.org/multipage/structured-data.html)、[Python3.12 asyncio subprocesses](https://docs.python.org/3.12/library/asyncio-subprocess.html)。TREE-EDIT-1、FENCE-WALL-1目前同步Python，仍可编辑结束时调用；为未来实时交互补充已有VW181/188/201/293/337/460–462/503/504/512/561/564/565/577/582联合验收：同步/异步同输入对照、迟到结果/取消/崩溃不覆盖当前版本、缓冲转移不使撤销或已发布输出失效、真实成本分列。先验证收益再迁移，不再为工具数量重写。[封装交接](batches/packaging-hypotheses-20261227-0050.md)；158来源578编号，无新增/重复派发或改分级。产品main未变，5h0%等待正常刷新。

**2026-12-27 05:50 眼睛研究#159–161**：实际 [typed_shape_eye.js](https://github.com/handlast/vector-world/blob/c24d267347167d932f0bc8b84139ff7ddfd53852/web/arena/typed_shape_eye.js) 明确批提交不代表个体可见/像素；424 P0/REVISE仍需真实来源绑定，155 BLOCKED。补充 Three r180 [WebGLRenderer async readback](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/renderers/WebGLRenderer.js)、Khronos [EXT_color_buffer_float](https://registry.khronos.org/webgl/extensions/EXT_color_buffer_float/)、W3C [High Resolution Time 2026-11-06工作草案](https://www.w3.org/TR/2026/WD-hr-time-3-20261106/)。结合已有346/355/424/425/155/170等实际页身份、合法目标、真实同帧ROI/附件、空/错帧拒绝及CPU/GPU/读取等待分列。真实像素及原生GPU不足仍WAIT_INPUT，不新造眼睛、不依文档宣称已接入。[封装交接](batches/packaging-hypotheses-20261227-0050.md)；累计161来源578号、不重复派发。

**2026-12-27 06:20 编译器研究#162–164**：当前真实 [vector_structure_shapes.py](https://github.com/handlast/vector-world/blob/c24d267347167d932f0bc8b84139ff7ddfd53852/engine/vector_structure_shapes.py) 整数占用格、六形状、32768格上限，physical_bounds仅派生米制边界；现有VW307–314离线精确真值可复用，149仍BLOCKED。Goldberg1991 [浮点算术原文重印](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) DOI10.1145/103162.103163、[GNU MPFR4.2.0](https://www.mpfr.org/mpfr-4.2.0/mpfr.html)、Rundgren/Jordan/Erdtman2020 [RFC8785 JCS](https://www.rfc-editor.org/rfc/rfc8785.html)，补已有307–314/421/423/424/464等联合合同：格与米制派生分开、数值域及单位、七原始缓冲与真实来源分开核验。拒绝非整数伪几何、溢出、重签和数组错序；不新增库、不绕过当前合法入口。[封装交接](batches/packaging-hypotheses-20261227-0050.md)；累计164来源578编号，不重复发任务。

**2026-12-27 06:50 第八批 STREET-PROPS-1 + 研究#165–167**：SS01/03/04三原件有限采用，10类12对象84成员1008三角，7/7原测+5/5联合+10/10城市，26反例、独立ABA、四件SHA根核；候选tree27d4af4f75a8f4b885a1cad12570a9eed30e1476。真实合批与SS03实例化对照数组64944→39888B（−38.6%）但55.89→60.02ms无加速，实例全细节无独立拾取。花坛封盖、方井/水景、灯锚等明确边界，DISPLAY_ONLY，未合main。补三份一手参考 Three r180 [ExtrudeGeometry](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/geometries/ExtrudeGeometry.js)、[LatheGeometry](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/geometries/LatheGeometry.js)、Godot4.5 [CSGPolygon3D](https://docs.godotengine.org/en/4.5/classes/class_csgpolygon3d.html)，统一轮廓/拉伸/旋转/路径的可复用虚构显示构件，避免每类特例，真实洞口、退化、角色和预算验收；不新增库、不绕过编译合同。[封装交接](batches/packaging-hypotheses-20261227-0050.md)。167来源578号，无新增/重复派发。

**2026-12-27 07:20 第九批 BUILDING-DETAILS-1 + 材质研究#168–170**：六原件有限采用，真两楼588原构件+22外观箱体联合7320tri、箱LOD264/168/96/0/264及拾取；开放山墙/檐/脊24tri无城市LOD，26测33反例、独立ABA及四原件根SHA核对，候选索引tree3ac6494bfa33f544936fc508b9e53e19b6e7e3c2，未合main。研究 Lance Williams1983 [Pyramidal Parametrics](https://users.cs.northwestern.edu/~ago820/cs395/Papers/Williams_1983.pdf#page=1) DOI10.1145/964967.801126、PBRT4e [Texture Sampling](https://www.pbr-book.org/4ed/Textures_and_Materials/Texture_Sampling_and_Antialiasing)、Disney [PtexSeparableFilter](https://raw.githubusercontent.com/wdas/ptex/main/src/ptex/PtexSeparableFilter.cpp)（#20原论文实现补充）。真city/finish shaders均已用uv导数标量fp；针对332/334/335等已回补丁，限定真实邻边/分辨率/材质语义的离线检查，不能假称完整Ptex或去条纹实战。已有真实接缝不得被抹掉。[封装交接](batches/packaging-hypotheses-20261227-0050.md)。170来源578号，无重复派发。

**2026-12-27 07:50 第十批 FACE-SEAM-1 + 材质研究#171–173**：332/334/335限域，真实两楼8808面498对合法边/144材质断点，25测、独立ABA与四件SHA根核，候选c48615dc3b882c388c99c838a5c7a2ab6e455f06。基础层自适应9017856B/MAE32.22、统一16²9019392B/69.11、统一8²2254848B/33.76，原分配CPU4.86s，不宜交互；真实几何合成U/V每9960次跨边误差.021422/.014472→2.462e-7/3.687e-7，CPU更高，真实材质及屏幕去条纹WAIT。研究 Porter/Duff1984 [Compositing Digital Images](https://cseweb.ucsd.edu/~viscomp/classes/cse163/sp17/readings/p253-porter.pdf#page=1) DOI10.1145/964965.808606、W3C [CSS Color4 2026-12-07草案](https://www.w3.org/TR/2026/CRD-css-color-4-20261207/)、Khronos [glTF2.0 Materials](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html#materials)；限定321/289的颜色层序/单次sRGB→linear及AO仅间接参考。同源aCol，合成光照与真实shader分开，不冒充SH或完整BRDF，不改现有艺术shader。[封装交接](batches/packaging-hypotheses-20261227-0050.md)。173来源578号，无新增派发。

**2026-12-27 08:20 十批工具静态共存检查 + 研究#174–176**：真实累计patch路径检查，十批156次文件变更记录/147唯一文件，只有 docs/RESEARCH_TOOL_INDEX.md 共用；其余146路径不重合。共同索引同一blob，九批同末部hunk加行，OCC较前；后续联合必须保留全部10条。尚未应用合并或验证运行共存，不等同联合通过。三份一手参考 Git [git-merge-tree](https://git-scm.com/docs/git-merge-tree)、Node24.22.3 [Test runner](https://nodejs.org/download/release/v24.22.3/docs/api/test.html)、Python3.12 [unittest discovery](https://docs.python.org/3.12/library/unittest.html#test-discovery) 对应现有156/403/404/425/464/488/504/512/561/565/577/582。下一优先透明共同候选、核原字节、同进程真实消费与交错/资源状态/独立ABA；不重复建验收框架、不推main。第十一批云连接异常尚未启动。[封装交接](batches/packaging-hypotheses-20261227-0050.md)；176来源578号，无新增派发。

**2026-12-27 08:50 研究#177–179：联合运行冲突**：Brun等2013 [Early Detection of Collaboration Conflicts and Risks](https://homes.cs.washington.edu/~mernst/pubs/vc-conflicts-tse2013-abstract.html) DOI10.1109/TSE.2013.28；Da Silva等2024 [Detecting semantic conflicts with unit tests](https://doi.org/10.1016/j.jss.2024.112070)（85对改动/51场景、最佳仅9/29检出）；Kuhn/Kacker/Lei2010 [NIST SP800-142 Practical Combinatorial Testing](https://csrc.nist.gov/pubs/sp/800/142/final) DOI10.6028/NIST.SP.800-142。十批联合候选须真实四状态/独立合同对照、不能用无文本冲突/单测替代实际调用。已生成并枚举核对17行调用开关计划，10列45对×四值＝180/180二阶配置覆盖（非真实程序测试），另须真实编辑/创建/LOD/释放交错、原合同/负例/回退，分别报告不兼容或WAIT；不装新框架、不新增编号。[计划与三份来源](batches/packaging-hypotheses-20261227-0050.md)。179来源578号，08:40云连接未恢复，5h64%周56%，第十一批未启动，产品main未改。

**2026-12-27 09:20 研究#180–182：自由高度及语义选择**：SketchUp [Pushing and Pulling Shapes into 3D](https://help.sketchup.com/en/sketchup/pushing-and-pulling-shapes-3d) 2026-09-29；Krecklau/Kobbelt2012 [Interactive modeling by procedural high-level primitives](https://doi.org/10.1016/j.cag.2012.03.028)；Jesus等2018 [Generalized selections for direct control in procedural buildings](https://doi.org/10.1016/j.cag.2018.02.003)（出版摘要已核、全文未取）。真实grammar.mjs 180行总高派生，297–300层数改变可能使后续随机装饰变化，FREEDRAW-1明示拒height/floors/lock，459只支持role/material/LOD。明确固定层数调高与增减整数层两类编辑，真实楼体/屋顶/门窗锚点、未选构件ID和随机流、独立ABA与负例；缺合法高度端口或来源标签则WAIT_INPUT，不猜ID、不缩放冒充。映射174/177/180–182/459–462/473–480/538/561/576–577及108/155，[封装交接](batches/packaging-hypotheses-20261227-0050.md)。182来源578号，无新增/重复派发，main不变。

**2026-12-27 09:50 研究#183–185：随机流局部隔离** Salmon等2011 [Parallel Random Numbers: As Easy as 1, 2, 3](https://doi.org/10.1145/2063384.2063405)，Steele/Lea/Flood2014 [Fast Splittable Pseudorandom Number Generators](https://doi.org/10.1145/2660193.2660195)，[NumPy2.0 Parallel random number generation](https://numpy.org/doc/2.0/reference/random/parallel.html)。真源rng.mjs小探针：现有unit拼接存在分隔符及类型歧义，顺序流仿8→9层后下一随机值.028800986→.083797849；不是实楼测试。真grammar按楼共用顺序流供部分空调/屋面附属等，已有另一些窗格以局部key取值。补已有174/181/459–462/504/512/561/577及108/155身份合同，真实稳定ID+用途分域、乱序/增层/取消/回放，旧seed兼容，不用随机值作权威ID、不引入库。[交接](batches/packaging-hypotheses-20261227-0050.md)。185来源578号，main不变，额度重置，第十一批已开尚在运行。

| WAIT_INPUT | VW-605 | [真实高度与生成时语义标签端口联合](tasks/VW-605-joint-generator-height-tag-options.md) |
| REVISE | VW-606 | [街区切换时界面配置与实际场景一致](tasks/VW-606-city-preview-config-publication.md) |
| PREP_REVIEWED | VW-607 | [城市预览构建中途失败的资源收尾](tasks/VW-607-city-preview-construction-unwind.md) |
| PREP_REVIEWED | VW-608 | [真实城市对象释放后的终态保护](tasks/VW-608-city-preview-instance-terminal-state.md) |
| PREP_REVIEWED | VW-609 | [昼夜预设与新阴影纹理原子切换](tasks/VW-609-city-preset-shadow-transaction.md) |
| PREP_REVIEWED | VW-610 | [玩家预览显示开关的完整合法状态](tasks/VW-610-city-feature-option-validation.md) |
| PREP_REVIEWED | VW-611 | [基准或场景循环失败后恢复玩家状态](tasks/VW-611-city-preview-benchmark-cancel-recovery.md) |
| PARTIAL | VW-612 | [虚构建筑宽深参数配方保存与重开](tasks/VW-612-editable-building-recipe-source-roundtrip.md) |
| PARTIAL | VW-613 | [屏幕拖动到一次真实建造提交的联合消费](tasks/VW-613-joint-editor-gesture-command-consumer.md) |
| READY | VW-614 | [预览WebGL资源计数按实际上下文隔离](tasks/VW-614-preview-webgl-resource-context-boundary.md) |

| PREP_REVIEWED | VW-615 | [真实城市烘焙器的轮廓适用域](tasks/VW-615-city-bake-profile-convexity-gate.md) |
| PREP_REVIEWED | VW-616 | [凹形轮廓转换为现有凸棱柱接口](tasks/VW-616-city-concave-profile-prism-consumer.md) |
| PREP_REVIEWED | VW-617 | [玩家任意尺寸矩形窗门的可调用墙面分区](tasks/VW-617-city-wall-rect-opening-partition.md) |
| WAIT_INPUT | VW-618 | [门窗洞边的可编辑窗台/侧壁/上沿映射](tasks/VW-618-city-opening-reveal-component-adapter.md) |
| REVISE | VW-619 | [实际门窗宿主与墙面局部坐标提取](tasks/VW-619-city-aperture-real-host-local-frame.md) |
| REVISE | VW-620 | [都市实心core与显示用空心楼层壳体的转换接口](tasks/VW-620-city-core-shell-preview-adapter.md) |
| PREP_REVIEWED | VW-621 | [墙体内外不同材质的实际显示分层](tasks/VW-621-city-wall-inner-outer-finish-layers.md) |
| WAIT_INPUT | VW-622 | [凹形分片后原表面身份与跨片纹理复用](tasks/VW-622-city-convex-pieces-surface-identity.md) |
| WAIT_INPUT | VW-623 | [实际墙面分区的几何资源成本对照](tasks/VW-623-city-opening-partition-cost-baseline.md) |

- 北京11:54 [14项独验](batches/profile-opening-rework-20261227-1154.md)：8旧返修有限通过，6新P1定向返工；15补丁联合29/29不等于真实UI/实战。先封装旧项，不重复造工具。

- 北京11:50研究 [三份一手文档→六个既有P1返工](batches/research-20261227-1150-profile-boundary-identity.md)，不新增重复编号；未封装候选387。


| 状态 | 编号 | 任务 |
|---|---|---|
| PARTIAL | VW-624 | [街区根种子与楼体种子明确分域](tasks/VW-624-city-seed-scope-routing.md) |
| WAIT_INPUT | VW-625 | [街区内独立重生成一栋楼而不扰邻楼](tasks/VW-625-city-single-building-seed-override.md) |
| PREP_REVIEWED | VW-626 | [可版本化的建筑风格预设和继承解析](tasks/VW-626-city-style-pack-resolver.md) |
| PARTIAL | VW-627 | [风格字段真实消费矩阵与退回边界](tasks/VW-627-city-style-actual-capability-consumer.md) |
| WAIT_INPUT | VW-628 | [同一建筑风格预设驱动真实构件参数](tasks/VW-628-city-style-to-geometry-parameter-bridge.md) |
| PARTIAL | VW-629 | [傣族、佤族、拉祜族建筑语法的资料合同](tasks/VW-629-style-evidence-dai-wa-lahu.md) |
| PARTIAL | VW-630 | [俄罗斯族、日本街头和美国街头的类型与地域参考](tasks/VW-630-style-evidence-russian-japan-us.md) |
| WAIT_INPUT | VW-631 | [街区种子与地形语境的分层接入](tasks/VW-631-district-layout-style-context-bridge.md) |
| PREP_REVIEWED | VW-632 | [气候与光影独立于文化造型的实际能力表](tasks/VW-632-city-style-climate-axis-boundary.md) |


| 状态 | 编号 | 任务 |
|---|---|---|
| PREP_REVIEWED | VW-633 | [真实向量部件的独立放置端口](tasks/VW-633-manual-vector-part-placement-port.md) |
| PREP_REVIEWED | VW-634 | [相同模板多次放置的唯一实例与原型身份](tasks/VW-634-manual-copy-instance-identity.md) |
| PREP_REVIEWED | VW-635 | [玩家按指定局部轴拉伸真实单件的尺寸端口](tasks/VW-635-manual-member-axis-resize-consumer.md) |
| PARTIAL | VW-636 | [空白画布放置、编辑、删除的真实向量集合](tasks/VW-636-manual-vector-collection-command-consumer.md) |
| WAIT_INPUT | VW-637 | [临时吸附与玩家确认的持久连接分离](tasks/VW-637-manual-snap-opt-in-persistent-link.md) |
| WAIT_INPUT | VW-638 | [已确认连接关系下的共用尺寸联动](tasks/VW-638-manual-locked-relation-resize-consumer.md) |
| WAIT_INPUT | VW-639 | [玩家将多个合法构件组合保存为可重用模板](tasks/VW-639-manual-group-template-relative-transform.md) |
| WAIT_INPUT | VW-640 | [玩家明确重复摆放构件的有界间距与数量端口](tasks/VW-640-manual-repeated-component-array-port.md) |


| 状态 | 编号 | 任务 |
|---|---|---|
| PARTIAL | VW-641 | [旧高质量美术候选与当前展示的实际迁移预检](tasks/VW-641-art-actual-candidate-baseline-replay.md) |
| PARTIAL | VW-642 | [五类真实都市建筑的比例与层次输入取证](tasks/VW-642-art-urban-building-composition-evidence.md) |
| PARTIAL | VW-643 | [街道与环境构图的真实可表达范围](tasks/VW-643-art-street-landscape-composition-evidence.md) |
| PARTIAL | VW-644 | [都市与林间风格的独立审美参考材料](tasks/VW-644-art-two-style-reference-evidence-board.md) |

| 状态 | 编号 | 任务 |
|---|---|---|
| PARTIAL | VW-645 | [影格 V2 街段调性键与真实材质选择端口](tasks/VW-645-art-v2-district-tone-key-consumer.md) |
| PARTIAL | VW-646 | [影格 V2 完整街段基准线与高低节奏候选](tasks/VW-646-art-v2-street-datum-height-rhythm-consumer.md) |
| PARTIAL | VW-647 | [影格 V2 一街一主角及真实招牌取舍](tasks/VW-647-art-v2-street-focus-signal-budget-consumer.md) |
| PARTIAL | VW-648 | [影格 V2 夜间三段亮度和成组亮窗显示消费](tasks/VW-648-art-v2-night-height-band-consumer.md) |
| PREP_REVIEWED | VW-649 | [真实种子住宅屋顶坡度与朝向消费者](tasks/VW-649-house-roof-parameter-consumer.md) |
| PARTIAL | VW-650 | [住宅入口与店面语义选择](tasks/VW-650-residential-frontage-entrance-consumer.md) |
| PREP_REVIEWED | VW-651 | [真实立面开间的受约束变体](tasks/VW-651-facade-constrained-bay-variation-consumer.md) |
| PREP_REVIEWED | VW-652 | [真实立面格栅与遮阳语义挂接](tasks/VW-652-facade-anchored-detail-variation-consumer.md) |
| PARTIAL | VW-653 | [弧形饰边剖面真实凸片消费](tasks/VW-653-curved-trim-convex-piece-consumer.md) |
| REVISE | VW-654 | [真实后立面槽位角色及受约束布局消费](tasks/VW-654-back-facade-bay-pattern-consumer.md) |
| PARTIAL | VW-655 | [非主立面真实窗边与阴影层次消费者](tasks/VW-655-secondary-facade-window-trim-consumer.md) |
| WAIT_INPUT | VW-656 | [自由建造临时对齐辅助线与可见建议消费者](tasks/VW-656-preview-snap-guide-real-consumer.md) |
| PARTIAL | VW-657 | [手动墙片与开口的真实坐标及锚定联合消费](tasks/VW-657-manual-wall-opening-anchor-consumer.md) |
| PARTIAL | VW-658 | [真实墙体矩形洞口与内外材质层联合消费者](tasks/VW-658-wall-opening-finish-joint-consumer.md) |
| PARTIAL | VW-659 | [玩家选材与真实厚度独立编辑消费](tasks/VW-659-manual-material-independent-thickness-consumer.md) |


| 状态 | 编号 | 任务 |
|---|---|---|
| PARTIAL | VW-660 | [世界长种子/文字种子的规范输入与兼容版本](tasks/VW-660-world-seed-64bit-canonical-version.md) |
| WAIT_INPUT | VW-661 | [64/128位随机底座与局部种子分域真实消费](tasks/VW-661-world-seedwide-domain-stream-consumer.md) |
| WAIT_INPUT | VW-662 | [长种子在网页选择、存档和再生成入口贯通](tasks/VW-662-world-seedwide-url-recipe-browser.md) |
| REVISE | VW-663 | [城中村街区语法与真实地块/道路生成](tasks/VW-663-city-urban-village-district-morphology.md) |
| REVISE | VW-664 | [混合用途楼体与特色餐饮/小吃商铺的类型目录](tasks/VW-664-city-mixed-use-food-shop-role-catalog.md) |
| WAIT_INPUT | VW-665 | [真实餐饮店室内壳、房间分区与门窗宿主](tasks/VW-665-city-food-shop-real-room-host.md) |
| WAIT_INPUT | VW-666 | [餐饮家具与小吃摆件的通用组合模板](tasks/VW-666-city-food-shop-furnishing-catalog-consumer.md) |
| WAIT_INPUT | VW-667 | [城中村及真实餐饮商铺的跨层种子联合预览](tasks/VW-667-city-village-foodshop-seed-demo-joint.md) |

| 状态 | 编号 | 任务 |
|---|---|---|
| PARTIAL | VW-668 | [法国民居材料与构造案例增量](tasks/VW-668-france-vernacular-component-evidence.md) |
| PARTIAL | VW-669 | [意大利民居材料与构造案例增量](tasks/VW-669-italy-vernacular-component-evidence.md) |
| PARTIAL | VW-670 | [中国田园乡村空间与材料调查](tasks/VW-670-china-rural-field-component-evidence.md) |
| REVISE | VW-671 | [12类材料—形态—角色的公共构件目录增量](tasks/VW-671-material-form-role-cross-style-catalog.md) |
| WAIT_INPUT | VW-672 | [三大风格共用构件组合语法的联合证据包](tasks/VW-672-cross-style-compose-evidence-rule-pack.md) |
| PARTIAL | VW-673 | [单一、种子化的可组合地形高程源](tasks/VW-673-seeded-common-terrain-height-source.md) |

## 聚落生长方向（2026-12-28 11:42）

| 状态 | 编号 | 任务 |
|---|---|---|
| WAIT_INPUT | VW-674 | [有高差地块的真实建筑落地与基础构件](tasks/VW-674-settlement-terrain-plot-foundation.md) |
| WAIT_INPUT | VW-675 | [聚落道路至住宅入口的坡路与步行连接](tasks/VW-675-settlement-pedestrian-entrance-network.md) |
| PARTIAL | VW-676 | [聚落地块用途组合与公共空间分配](tasks/VW-676-settlement-landuse-shared-layout.md) |
| REVISE | VW-677 | [庭院、菜园与街景的共享构件组合规则](tasks/VW-677-settlement-outdoor-space-composition.md) |
| PARTIAL | VW-678 | [河岸与陆地的共享边界及桥梁接驳准备](tasks/VW-678-settlement-water-land-boundary.md) |
| WAIT_INPUT | VW-679 | [可编辑聚落的种子生成到玩家改造联合预览](tasks/VW-679-settlement-seed-to-player-demo.md) |

### 2026-12-28 14:44｜SHADOW-STREET-1 阴影实拍前置
Helium 复用 VW-299/VW-306（源修复与独立实拍验收）、只读依赖 VW-609/LOOKDEV-1：[任务包](batches/shadow-street-1-prep-20261228-1444.md)。原编号、状态及优先级不变；已有在途合并，不重复领。

### 2026-12-28 14:50｜Helium 缺 WebGL2 时的统一出图交接
439/299 先真实源码增量和CPU自测，屏幕 WAIT_INPUT；Dot 独立软件WebGL2复验；[三份官方资料、实际像素探测与交接](batches/research-20261228-1450-webgl2-capability-handoff.md)。已有编号/优先级不变，不假造结果、不改产品main。

### 15:00｜米制比例、墙漆饰面、开窗节奏
Helium 复用642、671/621、651/654：[三包](batches/architectural-proportion-paint-window-prep-20261228-1500.md)。既有已验模块不重做；真实生成与玩家自由编辑分开，浏览器由Dot接力，不改main。

### 15:06｜九份增量根独验
八件rev2 97/97，VW-439通用镜面56/56，真实5机位回退；新遮挡反例REVISE、旧聚落root seed修复但真实ground仍缺；[证据与精准缺口](batches/helium-rev2-eight-and-mirror-selection-review-20261228-1506.md)。

### 15:20｜真实尺度与漆面、窗口节奏三源
90+90栋实际统计，stock/terrace相邻层窗口同型约75.6%/76.0%；墙漆0件，已有paint角色主要道路标线。沿642、621/671、651/654补验收。[三源与可复跑取数](batches/research-20261228-1520-proportion-wall-paint-window-variation.md)。

### 16:50｜正上方阴影坐标基退化
三 seed 原影图正上方 0/65536 非零点、近正上方约2.8万；尺寸与有限数均不能识别。复用299/306，修稳定投影坐标基并保留原细构件阴影任务。[三源及复跑](batches/research-20261228-1650-shadow-direction-degeneracy.md)。

### 17:06｜VW-299 实际阴影候选独验
49/49，3组实际软件WebGL2复原，新增真实来源的600盒。关闭设施/细节仍留旧影、正上方退化，候选REVISE；旧通过范围不变。 [报告与返工](batches/vw299-shadow-real-consumer-independent-review-20261228-1706.md)。

### 17:16｜五份外观准备件根独验
47/47，5/5正逆精确；工具报告未进生成/渲染消费者。现成窗边真ray从玻璃变到core，墙漆五缓冲不变、角色Set可改。643/642有限PARTIAL，671/654增量返工，299沿实际影图路线。439缺失的基线已有公开可恢复正向patch。 [原号复核与交接](batches/helium-five-visual-prep-independent-review-20261228-1716.md)。


### 2026-12-29 05:20｜真实创作局部重算成本（研究#423–425）
实际6种板：12面真实砖墙540子件，单件移动全量重建855360B CPU数组而单件71280B，6/6独立A1/A2完全一致，真实全量最高106.4ms；非GPU/实际触控测量。[三技术来源、实测与原号六项验收](batches/research-20261229-0520-creative-local-bake-cost.md)。503 P3→P2，限定G已存范围、认领及验收不变。425来源/674任务。产品main未动。


### 2026-12-29 05:50｜真实砖木上重复模拟缝（研究#426–428）
八组原真实软件WebGL2，错缝砖35片（采样32片）30/32片内部有额外纹理假缝，木栏7片（采样6）各5片，临时去图案正控实际像素变化；整板原纹理保留、几何不变、8/8独立A1/A2。[三源、同几何实拍取证及六项原号验收](batches/research-20261229-0550-creative-double-pattern.md)。延续既有材质A范围不重领，428来源/674任务。main未动。


### 2026-12-29 06:15｜真实侧背窗饰边候选R1独验
[复核与同批返修](batches/creative-facade-detail-1-r1-independent-20261229-0615.md)：68/68新验收、正逆/HTML精确；根/Sol扩大56种子发现8/44/47共16处真实角柱交叠，独立真实浏览器可复现，R1 REVISE。已隔离归档22/22，原655有限通过保留、不默认开启、原main不动，同批一次返修在途。


### 2026-12-29 06:20｜真实触屏建造按钮边缘误提交（研究#429–431）
两模拟手机，8/8实际在按钮外2px释放仍建造/音次+1，正常点击2/2正确，长拖和cancel正确保持。[3技术来源、真实CDP事件与六项P0/P1/P2验收](batches/research-20261229-0620-creative-touch-release.md)。沿597/613和已有C/D/G工作包精准返工，不重领。431来源/674任务，main未动。


### 2026-12-29 06:30｜侧背窗饰边R2有限通过
[独立复跑与归档](batches/creative-facade-detail-1-r2-independent-20261229-0630.md)：R1 16处全修，根另48seed/288栋零重叠、Sol11seed真Float32约759万对零交叠，实际软件WebGL2原/回退精确。仅可选近景显示，普通工坊全景收益很弱，不默认、不推main。29/29归档。原编号不重复。


### 2026-12-29 06:50｜四按钮误放修复限定通过
[独立验收](batches/creative-touch-commit-1-independent-20261229-0650.md)：112/112旧回归、真实8边误放→0，Sol同源几何像素不漂移；相邻取消误清虚影与Enter重复仍需小增量。41/41归档，不改main。

### 2026-12-29 06:50｜相机焦点与真实编辑可达性（研究#432–434）
[三真实视口验收](batches/research-20261229-0650-creative-camera-access.md)：平移无效，局部缩放漂204/489/402px，两手机目标离屏；选中柜台→背板镜头不动，3/3全景恢复。603升P1仍PARTIAL人工择优，六条原任务增量，不重复认领。434来源/674任务，P0=17 P1=158 P2=298 P3=201，main不动。


### 2026-12-29 07:10｜取消误触与键盘重复切换R2通过
[两项实际缺口闭合](batches/creative-touch-commit-1-r2-independent-20261229-0710.md)：根两基线正逆重包、112/112、62实际操作及8边缘建造、Sol真实触鼠键盘与像素源等；36/36归档，限五按钮，原生/生产WAIT。既有任务状态不擅升，不增号，main不动。


### 2026-12-29 07:20｜真实构法尺寸与端部空隙（研究#435–437）
[5组实际UI和六项P0/P1/P2验收](batches/research-20261229-0720-material-end-envelope.md)：4种构法设定尺寸增加而实际范围不增，末端逻辑空隙分别0.15/0.17/0.015/0.02m，实际射线0命中、实体1；整板正例加宽，5/5撤销精确。不是强制填空，明确逻辑范围/实体接边及可选端部策略。437来源/674任务，原优先级与认领不变，main不动。


### 2026-12-29 07:50｜已放件真实移动入口差距（研究#438–440）
[4实际UI与6项验收](batches/research-20261229-0750-creative-move-access.md)：已选柜台/背板拖55×−25px，4场真实触鼠仅镜头移动，源/六缓冲/历史不改；独立真实636移件端口4/4，位移误差≤1.12e−8m、预览/提交/撤销精确。用户需要显式移动模式接真实入口，而非重复写新工具。440来源/674任务，原优先级、认领不变，main不动。

> 08:20 [真实单件移动独验](batches/creative-selected-move-1-independent-20261229-0820.md)：限定水平移动，Astra 13正27反与112回归，根/Sol真实触屏快释独验，精确归档，实际main不动。
> 08:20 [真实单件删除入口三源](batches/research-20261229-0820-creative-remove-access.md)：四实际桌面/触屏界面无删除入口，旧636真实remove/undo正控4/4，当前已有P0/P1/P2六条精准验收增补；443来源/674任务，原级别/状态及已领不动。

> 08:50 [真实已放件材质锚与尺寸跳轴三源](batches/research-20261229-0850-creative-material-anchor.md)：5实际移动构件相对同机位，原图/去光照材质均有变化、常色对照0差、A2全精确；木/金属高仅2cm换UV轴90°，砖控制不变。沿原B/C组和P0/P1/P2六切片，446来源/674任务，不重领不改main。

> 09:20 [真实建造虚影深度三源](batches/research-20261229-0920-creative-ghost-depth.md)：9组真实放置虚影，前景遮挡1566采样中原虚影填色1564，诊断深度开启1565恢复背景、可见4808/4810不变；真实合法部分挡可提交2/2，完全挡红不写1/1。仅提示优化、不要限制自由或隐去非法虚影；6原任务验收增量，449来源/674任务、main不动。

> 09:50 [真实叠放后移动与明确连接三源](batches/research-20261229-0950-creative-linked-move.md)：两次真实桌面/模拟触屏立柱放板顶，单独移动板后水平分离1.160/1.125m，柱不动，撤销原记录精确。属现有独立移动预期边界；明确持久连接/组才联动，保持玩家自由。沿原637/638/636/639/464/425六条P012验收，452来源/674任务，原状态及认领不动，main不动。

### 2026-12-29 10:00｜材质优先专项（用户指定）
[12条前置与联合验收任务](batches/helium-material-first-20261229-1000.md)：暂停建筑种类扩展，优先真实木、砖、水泥、金属、玻璃加工层/锚点/透明/影接收。Helium只余缺口与证据，Neon联合封装提示词已交用户、实际启动未确认，严格防重复。原优先级/状态及认领不变，不新增ID、不推产品main。

> 10:05 [所有者明确实时画墙/墙路交互的建造规则](batches/creative-gesture-grammar-20261229-1005.md)：第一点固定、后续轨迹实时生成真实构件；闭合墙带、路径相交动态开洞、不同材料/构建自动响应，非单件固定盒。原6条联合验收增补、不重领；材质专项不被打断。

> 10:20研究：[同色真实材料光照与饰面](batches/research-20261229-1020-creative-finish-response.md)。6真件同几何同源色、28,000面内像素；metal vs concrete 等底色诊断平均差32.85，实际玻璃单列；原5按钮无paint，源可用paint role但四饰面字段真实拒绝不写源。6现有验收切片沿431/434/621/671/659/464及共用门禁；455来源/674任务，不重领、不改main。

> 10:28 [七批28补丁独立接收与材质优先返工](batches/helium-seven-batches-20261229-1028-material-first-review.md)：35原件/28哈希/7树正逆/561原单测过；真实35组合拒22、实际4分片seed全不匹配、非有限UV/透明、真实烘焙长度错与资源误复用。组3/4相关REVISE，其余原型待独验，不升正式状态。原件在独立archive reviewed-receipts，产品main不动。

> 02:20 [H10/H12旧开洞消费者兼容诊断](batches/helium-tinyglade-playable-demo-15-20261229-2308.md)：同一实际board普通墙门洞2→0，但旧整sector使五构法各退化为12tri、992空隙全部填实，玻璃材质组13→0。当前UI未连接旧适配器，不声称玩家已触发。原号附真实子件/属性/组/账本门禁，不增编号。[证据](https://github.com/handlast/vector-world/blob/33cd5f5c559fd10a3b385d21ec6e05a9d4bd07c7/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305/independent/h10-opening-consumer-0220/INDEPENDENT.md)。

> 02:50 [H14/H15真实存档边界](https://github.com/handlast/vector-world/blob/44cebab899ea229c1d0287be304c0f402fb4634e/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305/independent/h14-persistence-0250/INDEPENDENT.md)：实际画墙7→8件、seed11→17保持新墙；刷新回初始七件/seed11。当前无保存入口，不将旧候选当已集成。原号补实际文件导出/导入及原子恢复验收，不改main。

### 15:49 进一步确认：轨迹驱动生长动效与构件联动是核心，不只是虚影
用户：“而是tinyglade那样放下来就随着动效生成，而且会最终鼠标轨迹自动接触其余构建的形式”。将 H9/H12/H13/H14 与 UI-02/04/07/08 原任务统一验收为 **轨迹→几何→连接建议→生长动效→真实提交**。初始接触点后，鼠标沿线/弧/平面移动，真实构件随着轨迹连续伸展、逐段出现（而不是全长从天上突然出现），预览与实际结果必须同源，真实确认后继续自然短动效和材质匹配的非音乐音效。接近现有墙端/墙面/柱/楼板/屋顶，系统根据实际几何及材质提出续接、转角、T形交汇、封边、贴面、开口或覆盖等可解释形态；实时显示建议变化，迟滞防抖，允许自由忽略/取消/关闭，不强行吸附到粗网格、不悄悄永久改邻件。不同用途由共享几何、材料规则演生，不给每个样板写特例。原H10真洞、H11真实闭合墙轮廓的屋顶仍需严格前置，尚未支持的关系明确拒绝或保持独立，不用假贴图。实际3套真实鼠标轨迹：慢拖直墙接已有墙端、快速弯线接墙形成转角、接近柱/楼板后改变方向脱离；按住W移动和预览一起变；按下至松开录屏逐帧真实几何增长、帧间不跳闪；预览时真源/邻件不写，提交真实关系及变形写同一事务，撤销后原邻件/新构件六缓冲完全回退；重复轨迹不同采样密度形状一致（合理容差），取消/无合法接触无写。不得以“单个构件点放成功”冒充体验通过。以本条为最新方向，P0优先，原编号与原owner不变。

> **1月2日19:54｜[圆尖顶实际塑形与瓦片稳定 A05–07 原号返修（3项）](batches/helium-dome-real-stable-edit-r-20270102-1954.md)。** 所有者明确要求立即挂前置。真实2mm高度调整235→184瓦且182同名瓦移动>5cm；1P0/2P1，真实轮廓和稳定瓦生成、独立双柄，木瓦真实几何，A08联验后消费。B177/178未实际接入，新任务只收真正消费者。当前main fd90d0c不动；不重复其它12组或WL。

> **1月2日19:00｜[石板、原木与木板房手作材质实际接入（15组/切片）](batches/helium-material-handcraft-real-20270102-1900.md)。** 所有者明确要求提前派工。6P0/7P1/2P2，SS-R1/R4石材范围（B176实际接线与错层手作）、RAWLOG-C1–5（整根原木错位与共享宽门）、A01–08（密封木板墙、可塑圆尖顶、真实木瓦及正常联验）。保已认可石材视觉、真实旧洞口/碰撞/存档；未交付或合入，不重复WL原号。当前产品main fd90d0c，原任务优先级和历史状态不变。

> **1月2日17:05｜[SS/WL 174–175原号实际接入返修（4组）](batches/helium-stone-windowlight-real-r-20270102-1700.md)。** B174/175前置已回件；3P0/1P1，按原号要求真实石墙稳定分件与手作、天光正确失效、着色器和门口时间过渡、真实小屋联合。前置测试通过不等同实际游戏接入，待新回件，主线 fd90d0c 不动；不重复SS01/02/05和WL04原有功能。

> **1月2日16:34｜[天然石材与室内天光 SS01–06 / WL01–06（12项）](batches/helium-stone-windowlight-20270102-1634.md)。** 当前正式产品基线 fd90d0c；已有石材与直接屋影先消费/独验不重做，增量优先石墙局部稳定、真实室内天光及缓存/画风。4P0/6P1/2P2，逐项正反例、真实入口、可逆回退；已公开技术任务说明，待实际领取和回件。不改变原任务状态或产品main。

> **1月2日08:56｜正式产品main当前实际接入基线为 [fd90d0c](https://github.com/handlast/vector-world/commit/fd90d0cad2b02c062507a43cc810b0cbaaf0fa38)，tree `f3fb788e8c5f3eb63ee060a9bbd5cf15c8d3a6ac`。** 在08:40发布的b4570cf/38b7上新增可选天然木质填缝与真实贴合细缝；1312 Node、57 Python，12个增量文件远端回读全部一致。真实四墙北墙填料首击占比18.52%→5.54%，同墙交叠90→0，剩余44对跨墙交叠；旧默认灰缝不自动迁移，新格式作品不能保证旧版本读取，代码可普通revert至b4570cf。先核真实当前main与已有消费者；历史任务BASE、旧回件重建pin、原号状态不变，未经实际验收不得关闭待办。复杂原木接头、真机GPU/真人手感仍待验。无新分支、无新任务发布。本条覆盖下方历史当前main引用。

> **1月2日08:40｜正式产品main已更新，当前实际接入基线为 [b4570cf](https://github.com/handlast/vector-world/commit/b4570cfc79eca921c3a76e1eef2fcd6f05b795cb)，tree `38b7a9c51cfa290f9493dcc8b236c0bcc510af33`。** 已验限定范围包括真实自由拖建、最终虚影一致性、原木/砖/石、实际双坡/单坡/圆顶、单木门窗及矩形整室铺装、真实第一人称进出及可逆保存、屋体阴影。1241 Node、57 Python通过，78个产品文件远端回读校验一致。**新工作先核此真实main与现有消费者，避免重新实现已有功能；历史任务、旧补丁的原BASE及固定重建pin保持不变，旧任务不得仅因本次版本升级直接标完成。** 复杂房型、多门、实际真机性能、人类手感仍待验；代码可普通revert至f9f5037，新格式作品不可假定旧版可读取。无新分支、无新任务发布。本条覆盖下方历史版本引用中的“当前main”。

> **1月2日00:23｜所有者批准3组实际接入原号返修（2P0/1P1），已挂待回件。** [B171/B172 R1–R3](batches/helium-roof-build-direct-integration-r1-20270102-0023.md)：两批13补丁完整、336项独验通过，但26文件仅隔离模块与单测，正式HTML重打包字节完全不变，12项真实接入REVISE。R1真实屋顶/封墙/圆顶瓦，R2真实操作/虚影/账本（各12正20反），R3实际入口从空地造房联合（10正14反）；仅真实消费与可玩证据才能关闭待办。产品main保持f9f5037，不新增远端分支。

> **1月1日23:53｜所有者批准12项三形屋顶/构件直接建造前置（5P0/6P1/1P2），已派待回件。** [ROOF-AND-BUILD-DIRECT](batches/helium-roof-build-direct-intent-20270101-2350.md)：真实闭环、单坡填墙、近圆意图与圆顶闭合旋转体、统一预览会话、瓦片、屋顶可发现UI、墙/门窗/地板吊顶/梁直接编辑、实际联合验收；不靠教程或复杂尺寸面板，原号复用，每项8/12至12/20，联合8/12。实际圆墙12/24段可生成但旧屋顶识别0，18°单坡约0.985m高侧未闭合。仅派前置，仍须真实接入和独验。

> **1月1日23:49｜产品main正式更新为 [f9f5037](https://github.com/handlast/vector-world/commit/f9f503731c4cedb19312ba96e1d749419b85d460)**，tree `0c5754985501ef65d7d7e856ac1a272d05afeb35`，前版69bb2f3可普通revert。已验手作木瓦限定范围：174瓦真实边缘轮廓、50立体缺角、木底板与24独立竖向山墙板，真实115项测试，玩家调整/撤销/保存恢复，旧城四光照逐像素不变；不宣称其余材料、真实硬件或全部交互完成。不改历史pin；新任务以f9f5037为真实基线，旧回件仍按其原BASE复验。

> - [x] 木瓦手作屋顶限定样板在main真实启用（其余通用形体与五材扩展仍未完成）。
> - [ ] 三形屋顶/墙窗梁与楼地板直观交互：按本批实际玩家入口验收。
>

> **1月1日22:44｜所有者批准手作感双路线前置，已挂待回件（12切片：4P0/7P1/1P2，另联合验收）。** [精致手作感 A/B](batches/helium-handcrafted-finish-two-track-20270101-2244.md)：A01–04通用稳定微瑕疵/真实微几何/表面处理/预算；B01–08原木、加工木、陶砖、瓦、石、水泥/漆、金属、玻璃专项。原号复用、每件8/12至12/20，联合10/14，真实现有入口同机位对照再由玩家选路线；仅派前置，尚未实际实现、不合main。不同材质区别不是换颜色；石材独立源不到则WAIT，保天然原木和接合功能。

> **1月1日22:37｜新增美术待办：精致手作感（两条路线前置已派，实际实现待验）。** 目标是自然且精致的人工制作痕迹，偶尔小缺口、轻微不规则与真实材质加工方向，整体干净、好看、保持原功能；不是脏旧、满屏随机噪声、整体破坏或平面假缝。
> - [ ] **路线A：通用手作微瑕疵**。统一确定性边缘微缺口、轻微形貌/色调变化、稳定身份与尺度，保真实接合、尺寸、孔洞和碰撞，不按帧随机。
> - [ ] **路线B：材质专项加工逻辑**。分别研究木材斧凿与天然纹理、陶砖窑变/磕边、石材凿刻、金属锻打/拉丝等；玻璃、水泥等各按自身制作方式，原木非加工部位保天然质感。不能只换颜色或套同一种噪声。
> - [ ] **同机位真实A/B/原始基线验收**。晴日/暮光，近中远；对比受控真实几何与单独纹理、稳态、实际成本、无破坏结构/穿模。用户已同意派前置；不新增全球VW编号，实际验收后再确认审美和实施选择，不称已实现。
>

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

> **1月1日15:07｜所有者批准8项原号P0 R3返修，优先实际消费者。** [8项原号R3派工](batches/helium-b148-r3-20270101-1400.md)：FPSP-02/03/12、VW181/613、ENTRY-A1、WORLD-B1、HOUSE-C1、MAT-D1、BRIDGE-01/02。59项原号回件已完整收到（另有1联合检测），独立模块测试不代表游戏入口接入。先按 [REBUILD_PLAYER.md](REBUILD_PLAYER.md) 重建真实第14步，接实际玩家入口、渲染、碰撞及同账本；原号不另计，仍待实际返修和独验。产品main不动、不新增远端分支。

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

> **1月1日｜8项林间木桥前置（2P0/5P1/1P2，待回件）**：[BRIDGE-01–08](batches/helium-forward-woodland-bridge-20270101-1120.md)。真正跨水施工与通行，复用WORLD/SHORE/DECK；不勾旧VW任务，不冒充已接入。

> **1月1日｜16项并行前置（4P0/10P1/2P2，已挂待回件）**：[正式入口、可步行林地、房屋组合、材质重生](batches/helium-p012-entry-woodland-house-material-20270101-1112.md)；每项独立正反例，沿原号，按实际消费者验证，不等连绘返修完成。不勾旧待办。

> **1月1日｜第一人称连绘3项返修（2P0/1P1，待回件）**：[实际连绘恢复与预览一致性](batches/helium-fps-chord-resume-20270101-1056.md)。复用原FPSP/H9/H13及VW-181/613/680；不勾完成，逐项10正14反、10正14反、8正12反，联合8正12反。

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

> **待办：新手第一次自由建造**（未完成）。[GUIDE-01–08](batches/helium-forward-first-build-coach-20261231-0250.md)，真实拖绘、尺寸编辑、撤销、切换视角与可跳过提示。按实际玩家入口、独立正反例验收，不替代原V01、原15核心门槛。

> **00:39 最新真实源码入口**：[一键重建第14步](REBUILD_PLAYER.md)，从公开 main + 固定 archive 增量自动重放14步；根两次14/14精确验证。对端不得因直接查不到候选tree便报“私有源码”，先执行脚本。真机/真人另验。

# 向量世界｜长期待办清单

更新：2026-12-31 北京时间00:27。**当前执行入口：[活跃P012派工总表（30个切片）](ACTIVE_WORK.md)**。此为所有者的长期创意、缺口和验收清单，**不代替正式VW任务/优先级/领取记录**。新想法落在这里；真正完成才勾选，并附可复跑证据。已领取/正在返工不重复派；候选、原测试通过不等于实际玩家完成。优先级按实际反馈动态调整，正式编号见 [priority-index.json](priority-index.json)，细节见 [任务索引](README.md)。每次整理任务、收件复验、封装或用户反馈后，维护对应项状态和下一步；保留未完成项，不因换话题删除。

**研究及拆题规则（16:00所有者要求）**：每轮先查这份清单以确定游戏当前方向；00:27最新要求按上一轮方案已完成的规划假设，自由选择下一代新能力方向，查论文/官方技术文档/开发者案例；真实验收失败另轨按原号返修。每个研究结果必须指向具体待办、原VW编号、真实消费入口及独立验收；已解决/重复/已领取不再派，缺少可执行收益不凑篇数。当前优先三渲二、构件组合、真实拖绘，随着实测进度动态排序。17:20所有者要求：验收证据出现具体失败后自动查成熟一手参考资料，提出真实修复路径及可复现门禁，沿原任务更新，再验收；不得只重复提出问题。交Astra之前，Helium先逐组消融、Sol独立回放；没有真实收益的重复代码不封装。

> **12月30日13:20 用户实玩纠偏：UI 和画风未达到目标，禁止再开新分支。** 当前原玩家复现基线 `b80bae64408c29c8adb8d39c101fb9f82d9940c1`，18:52已交第一人称窄试版 `27e92b3a65f5cc31b84a2fb2b2bb34dd2f8935aa`（独立软件浏览器通过，用户体验尚待反馈）；H13/H14 UI 与 H7/H8 画风提升为当前 P0 验收闸门（原正式VW号/领取不变），暂缓低收益新增工具/其它扩展。所有新增交付在此基线隔离工作区做可逆增量，沿现有 `archive/verified-tools` 保存证据，所有任务沿 `agent-briefs/main` 更新；不新建远端或本地命名分支、不动产品main、不删除旧分支。先 Helium 真实入口与消融（单一 app/index/shader 共同所有者有序变更），Sol 复验，再在实际额度允许时 Astra 小范围整合。只将同一最新版真实HTML交用户验证；未实玩或视觉不合格保留未勾。

## 当前所有者只需监督的五个方向（22:48）
**22:50：用户否决补丁数量式进度。只接受可以直接试玩的操作变化或同机位明显视觉改善；未得到玩家实际认可的整项继续未勾。**
1. **P0 鼠标直接塑形**：选材和构件，直接拖形状/范围/高度/厚度，旋转、自然接合、开洞。旧表单+连绘实验并未满足。
2. **P0 日系治愈手绘**：默认三渲二、材质自然、体积和真实光影。
3. **P1 第一人称花枝鼠**：原角色前置优先，第一人称小爪、能看完整鼠、动作不干扰建造。
4. **P1 小屋闭环**：真实墙板/楼层、门窗、屋顶、放后编辑、拆除、撤销、保存。
5. **P2 世界扩展**：坡地、不规则道路、种子街区、植物、室内。其他长期玩法暂后。
原26个未勾条目含重叠，15核心仍未全部验收；本摘要不是额外立项。唯一实际试玩树见[分支导航](BRANCH_POLICY.md)，不再从历史分支猜开发基线。

## 当前最重要：玩家真正自由建造
- [ ] **连续画墙、栏杆、路径**：先定一点，拖鼠标实时改变几何，直/折/闭环；采样快慢不应改变相同几何。状态：实际Astra候选已验证连续8m拖墙，独立鼠标预览/提交/普通撤销六缓冲恢复；折线和触屏仍待进一步独验，见下方18:24。早期16:33 R1有效前置保留；17:10采样退化；17:37新修四采样均175砖/2100三角，35/35真build+bake通过（水平），但5×245实际1225被估880，斜向墙偏.718596m、真实拖绘仍WAIT；[精确消费者源码](https://github.com/handlast/vector-world/blob/2da84a6cb545f2123d1ea282c641bb3c88cb582e/source-baselines/creative-material-realism-1-exact/README.md)已能从main重建。VW-181/613/175/636/671/503。 [真实失败](batches/helium-gesture-prerequisite-independent-20261229-1450.md)
- [ ] **构件组合反应**：墙碰墙收边，T/斜角接合，栏杆与地面/路径生成入口，墙与屋顶、楼板产生合法组合；反应基于双方实际几何/材质而非房型特例。状态：既有关系包+ABC有限候选待修，不把普通吸附当完成。VW-174/175/176/179/457/637/638。
- [ ] **门窗、路径交会真实开洞**：路径跨墙即时预览洞，移走恢复，确认后真挖；多个门窗、改墙尺寸、跨高度和旋转验证，圆拱后做。状态：15:50真实裁切有限通过；16:33 R3三实际旋转墙洞心0、房下路径拒（独立适配有限通过），实际自动连接和宿主仍WAIT。VW-177/617/653/657/658。
- [ ] **屋顶/楼层联动**：闭合墙围合生成可调屋顶，改墙后重新计算实际受影响位置；保留玩家自定义。状态：旋转屋脊、檐口前置待返工，非正交/多凹角WAIT。VW-473/474/477/479/480。
- [ ] **操作直观（WASD镜头 P0）**：按住 WASD 相对当前视角自由平移镜头、释放/失焦停止，不与建造键争抢，保留鼠标旋转和缩放；预览阶段大小/旋转/倾斜，已放件移动/旋转/删除，能在楼板上建造，相机、选择、绘制不抢手势，按钮触屏不重叠；支持自由厚度和非强制吸附。状态：单件移动/地板/部分触屏已有有限验收；连续预览、真实手机、第三轴、删除和聚焦未验完。VW-597/603/613/633–640/656/659。
- [ ] **单一事务与持久关系**：自动建议可关闭/忽略，确认后仅局部重算，单次撤销/恢复/解除；有意重叠不强制禁止。状态：G/ABC及真实跨board和存档返修；不建第二权威账本。VW-460/462/464/636/637/638/569/612。
- [ ] **搭建手感与音效**：连续预览、动效，木/砖/玻璃/金属等区别；取消/撤销无误响。状态：五材质放置音有限通过，真实拖绘动画及真机听感待验。既有 CREATIVE-SOUND-1 / CREATIVE-FEEDBACK-1。

## 与建造并列最高：三渲二手绘美术（16:00纠偏）
- [ ] **三渲二整体风格（首要视觉目标）**：保留3D真实构件、旋转和动态影子，画面转成原创温馨手绘动画感；少量柔和赛璐璐明暗层、暖光冷影、克制色彩边线、自然但简化的材质笔触，避免逼真照片、密集噪点和条纹。三渲二不等于把真实结构改成色块。在真实现有候选做同机位消融验收，发布时三渲二为默认，不给玩家增加开关，不改main。VW-431/434/609/641/644/645/648/671/299/306。[38项真实接入与画面验收](batches/helium-cel-shading-art-production-20261229-1642.md)；[20项原任务](batches/helium-cel-shading-granular-20261229-1603.md)；[方向合同](batches/creative-cel-shading-direction-20261229-1600.md)。状态：16:33首轮7份原型已收，未改真实shader/app；A1不接真实uniform，A2数值不一致、B4仅15/35真实组合；尚未实际出图。

以下旧自然材质任务保留真实几何/局部身份/方向/色彩差异，但**表面效果服从三渲二，不再追求无限增加写实微细节**。
- [ ] **木材自然感**：真实立柱纵向纤维、端面年轮/树节、不规则疏密粗细；横梁方向合理；平移/缩放/切割不跳轴，不是重复条纹或每帧随机。状态：M返修，当前真实木柱仍缺结构轴元数据；新候选不能直接消费。VW-187/393/430/431/671。
- [ ] **砖/石与接缝真实感**：错缝真实单元、温和窑变色差、微缺损和灰浆；避免砖内部假缝、不破坏接触尺寸；自然工艺随真实unit ID稳定。状态：矩形裁切有限核心通过；随机自然度/实际显示待验。VW-621/671/431/434。
- [ ] **水泥、漆面和金属**：低对比手绘微孔/色块、分材质的克制光泽、保留底色层、金属高频纹在远距不闪；接近看的细节不靠刷噪点。状态：M已收前置，真实底色/35种构法/滤波后效果待独验。VW-431/434/659/671。
- [ ] **真实玻璃与镜面**：透光、反光、非相交玻璃正确次序、清楚性能适用范围。状态：镜面为单静态面限定，Neon实拍仍有排序反例，复杂交叉WAIT。VW-340/341/347/439。
- [ ] **阴影、光照、环境氛围**：真实阳光、天光、接触阴影、昼夜、雾，手建东西应遮挡并接收投影。状态：已有晴日/斜阳有限通过，手建阴影接收实际0响应，原F返工。VW-299/306/609。
- [ ] **自然环境细节**：林间场景植被、地形、石头/水边和自然小摆件适配公共材质，草木/道路在建造后局部合理响应，非重复假摆件。状态：研究、真实生成前置，待真实共享地表及可编辑场景。VW-328/329/673–679。

## 长期游戏方向（保持，不因当前Demo丢失）
- [ ] **随机种子建筑/街道**：单栋与街区范围独立，长数字/文字种子和类型/风格分开，同一公共构件语法生成不同外观且保持好看；包括欧式/法式/意大利、日式、中国田园、云南特色民族，都市/城中村商铺先用可复用构件，非特例。状态：已有都市和住宅显示候选；完整可编辑种子/风格/地形仍未完成。VW-624–632/641–655/660–679。
- [ ] **地形起伏、不规则道路、室内与装饰**：公共坡地/道路/地块/入口共享来源；有可走室内、楼层、门窗、栅栏、摆件、食物店，玩家自由组合。状态：有限直街切片不是完整路网，继续按依赖。VW-178/223–227/465/469/620/663–679。
- [ ] **存档/资源性能/眼睛**：保存刷新/失败恢复真实一致，局部更新不重烘全部，眼睛能真实读源/面/版本而不反写；原生GPU、真机单独验。状态：[15:38 P012](batches/helium-p012-playability-priority-20261229-1538.md)已挂，尚待真实回件。VW-424/425/488/503/504/569/606/612/614。
- [ ] **第一人称花枝鼠与其他游戏玩法集成**：低多边形小鼠、可走可玩，创作Demo最终进入3D乡野经营及联机，不能成为无法复用的独立假引擎。状态：现可玩创作预览有限，第一人称/角色/联机/生产 WAIT。VW-680/681及原总体入口。
- [ ] **通用游戏构件后续破坏接口**：保持统一向量表示与材料、几何、身份源；本阶段先实现可编辑/可验证普通建筑，不展开其他玩法与现实相关系统。状态：本轮排后、虚构游戏接口按实际引擎支持逐步接入。
- [ ] **发布/打包**：后续游戏可启动且真实可玩后考虑Steam打包；目前不改产品main、不迁移Talos。

## 最新回件（17:58）
- 17:58 Helium首次用累计真树交1744六补丁；独验116/116，实际G02 1225拒、G04正确yaw横偏.06、M03真实y、三渲二实际shader已修改；但真G05默认scope失败，正确prefix后8m墙范围[-4,4]非[0,8]；L两段两事务、单撤仍1；既有980后新增245错误提交，真实bake拒。2×2消融仍硬写结论。实际UI未接、着色器需真实渲染验收。 [独验](https://github.com/handlast/vector-world/blob/31fc82e7d07c900e469b27cc0eb7b1701d166b50/reviewed-receipts/helium-20261229-1758-real-consumer/INDEPENDENT.md)。续跑Astra按已存WIP与1744实用部分择优整合，render重叠不盲apply；不重复造工具，不改产品main。

## 最新限时任务（17:55）
- 17:53 Astra Fast Ultra限额终止，5个源文件WIP已独立归档，正逆精确 5dd4c1943...→2ee4848186eac5d6f4d38fa90efba022f2058072→5dd4...；仅4mjs语法检查，实际app/着色器未接，不能宣布拖绘和三渲二通过。[检查点](https://github.com/handlast/vector-world/blob/487ce92bfb45911d9c6f2d77ba4a91caf8093433/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1753-interrupted/CHECKPOINT.md)。17:55所有者批准自然刷新后同一Astra用High Standard续做，从已保存检查点继续，不重领，不更新产品main。白天50%保留仅限距刷新超过30分钟；实际刷新前30分钟自动排有用任务。

## 最新验收（17:44）
- 6补丁原120/120；R1/R2/B2B3/B5有限前置，B1/A1仍REVISE。实际木纹meta未接，fake compile仍过，修正真预算与yaw。源重建包已归档，下一轮Helium真实改app/render/shader和消融，非再造research helper。[独验](https://github.com/handlast/vector-world/blob/2da84a6cb545f2123d1ea282c641bb3c88cb582e/reviewed-receipts/helium-20261229-1737-cel-gesture-fixes/INDEPENDENT.md)。

## 最新执行与验收（17:20）
- [17:20 16项真实修复与消融门禁](batches/helium-cel-gesture-real-consumer-rework-20261229-1720.md)：G七项（轨迹、真实预算/接口/方向、拖绘、开洞、事务），M八项（真实光阶、材质轴、面与间隙、漆层、滤波），J一项联合消融。已有任务负责人继续，无新ID。参考CGAL/W3C/Khronos/PBRT等成熟实践，实际玩家入口和可回退证据为准。

## 最新独立回件（17:10）
- 8返修补丁160/160原测，实际接口复查仍有缺口。A1模式写入真实Vector4、A2重叠光阶、B4目录35项、B5合法零导数有限前置；木轴仍缺实际元数据、防假缝仍不是真面，R1采样退化/R2实际0/35必须返修。无新HTML，不修改任务状态、不新号。[独验原件](https://github.com/handlast/vector-world/blob/c0db85b2c1ec0afa339cebf8584710dcff520aa1/reviewed-receipts/helium-20261229-1710-cel-gesture-rework/INDEPENDENT.md)。

## 已验证的有限成果（不是整项勾选）
- [x] 16:33拖绘R1四种采样真实砖阵一致及R3三旋转墙有限前置；仍未接实际UI。[验收与返工](batches/helium-cel-gesture-independent-20261229-1633.md)。
- [x] AGY R3 单栋真实楼离线工具链归档。
- [x] CREATIVE-MATERIAL-EDITOR-1 五材料/构法编辑器有限预览。
- [x] CREATIVE-TOUCH-COMMIT-1 R2 五按钮释放/取消和重复键有限验收。
- [x] CREATIVE-SELECTED-MOVE-1 限定水平移动；真实地板支撑路径另有验收。
- [x] CREATIVE-SOUND-1 五个实际放置音有限预览、CREATIVE-LOOKDEV-1 晴暖两档有限预览。
- [x] 1250 B2 真实三旋转墙15射线独立裁切核对，构件组合相关的有限可复用证据；仍非玩家交互完成。

最新派工：[构件联动与自然度专项](batches/helium-contextual-composition-natural-material-20261229-1555.md)（以原号为准），[15:50回件独验原件](https://github.com/handlast/vector-world/tree/archive/verified-tools/reviewed-receipts/helium-20261229-1550-composition-material)。产品main仍 c24d267，不根据数量或额度开工。



## 18:20 独验1803及三份一手事务参考（不重复新任务）
18:20 新1803回件4补丁（126/126原测、5/5字节、4SHA、真实604d1054→ec2ddcfa→逆回）已独验：四采样175砖2100三角真实x[0,8]，回走点保留，真实980+245预算拒绝不写入。G05仍REVISE：普通board.undo只撤L后一段；插入无关木件后undoLastStroke误删该木件并留第一段、声称成功，重建controller复用ID冲突。M01/M08仅真实宏Ng shader前置，J01四格仍CPU替代，不是真UI消融。[独验](https://github.com/handlast/vector-world/blob/c88064b353d20f2df094a51c0106963d8031de48/reviewed-receipts/helium-20261229-1820-real-board-fixes/INDEPENDENT.md)。当前Astra已另做真实批事务、拖绘及画风，禁止重复领/盲合；18:10用户实际反馈治愈日系三渲二不明显，18:18新图树冠/木材有改善但城市道路与楼体仍硬，必须实际同机位视觉评审。155项候选测试过，HTML已生成，浏览器验收仍在途。
- [Qt QUndoStack](https://doc.qt.io/qt-6/qundostack.html)：一个宏命令可含多个子命令，外部撤销是一个历史步。
- [SQLite Atomic Commit](https://www.sqlite.org/atomiccommit.html)：原子提交全有或全无的设计原则；只是内存账本借鉴，不引入数据库。
- [Unity Undo.CollapseUndoOperations](https://docs.unity3d.com/kr/current/ScriptReference/Undo.CollapseUndoOperations.html)：一次交互结束后统一历史步。与已有Godot UndoRedo研究#132–134互补。
沿原G05/J01/VW-636/633/613验实际同一账本：真实L一次历史步及版本增量，传统全局撤销一次整笔恢复；L后无关对象普通撤销只撤后者，再撤L；组撤销不得误删无关对象；控制器重建及存档恢复后ID无冲突；2段中第二段注入失败要求source/buffer/revision/undo栈完全不变；先完整预算预检。Astra在途只做独验，不转发重复Helium任务；如失败再针对真实返回源精确返修。美术以实际用户截图观感为准，不以像素数为目标。三源已去重，不新增VW号/不改P级或正式状态。


## 18:24 实际玩家候选（不勾选整项）
18:24 Astra High Standard完成 CREATIVE-REAL-CONSUMER-2，累计5dd4c1943→be877b9b22679d4e270b4ed8cc42518af0345d64；根56/56哈希、155/155独立回归、正逆树、HTML逐字节重建。真实软件WebGL2玩家菜单A1/B/A2差294617/0，真鼠标8m砖墙175子2100三角、松手前7件零写/虚影64764px，提交8件66180px，普通撤销7件/6缓冲精确、画面差227px不可称全像素复原。子任务L历史项、无关物件撤销及触屏模拟证据；根尚未独验L/实机。美术仍偏几何，自动开洞/持久化/真机/完整消融WAIT，LIMITED_PLAYABLE_CANDIDATE。31原件/blob留档，[独验](https://github.com/handlast/vector-world/blob/c09545042fc7516a098283929a9fcf65e2a01304/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1824-astra/INDEPENDENT.md)，[独立HTML](https://github.com/handlast/vector-world/blob/c09545042fc7516a098283929a9fcf65e2a01304/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1824-astra/Vector-World-Corner.html)。用户已收HTML，不改产品main；不自动继续高模，实际55% 5h、周71%，保50%。

## 18:36 用户新增验收：默认手绘、丰富材质、放置后编辑
> **18:36 Helium 挂起：20项实际画风与编辑收敛**：[最新READY_PREP工作包](batches/helium-creative-default-material-edit-20261229-1836.md)，精确累计be877b9b...；用户要求默认唯一日系治愈风格，五材质自然加工质感、移动/拆除与空场回退，根430×900真实模拟证据已归档。[独证](https://github.com/handlast/vector-world/blob/a10a487a5dfed7beab3cf8ce35cfd4fe6544f83c/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1824-astra/independent/mobile-edit-1832/INDEPENDENT.md)。先消融当前过度平滑原因，再按真实五材细化。不新VW号，不重复原领，不改产品main。

- [ ] 玩家默认且唯一治愈手绘画风；内部诊断保留，无玩家风格切换。
- [ ] 五材质同底色可辨、真实木砖结构、加工不规律、近看有笔触远看无闪、材质不磨成塑料。
- [ ] 放后直接选中移动/拆除、真实触屏、空场重建与单步可逆。当前根模拟显式移动PASS、真机困难/无拆除真实证据，待修。


18:50 移动性能真实前置：[独验](https://github.com/handlast/vector-world/blob/31bcbc291b19bf35f63c848301c3b1696f57ee4c/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1824-astra/independent/move-event-cost-1850/INDEPENDENT.md)：当前每个有效坐标确实重新烘焙整板；两板8/8预览替换，取消零写。沿E1/F2测试帧合并与末样本，真实触屏/原生GPU仍WAIT；未新增派单。


19:20 [手建玻璃独验](https://github.com/handlast/vector-world/blob/4950788521506e502a539214ab82706edceb59c4/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1824-astra/independent/glass-style-pick-1920/INDEPENDENT.md)：真实放置选取/水平移可，三档画风该片6003像素无一变化，须D3统一实际透明材质并保选择。真实手机、删件与多片交叉待验，不勾选整项。


20:02 回件，[独立验收](https://github.com/handlast/vector-world/blob/4a4539bc80fbcc84c548f0f455465535a72e9204/reviewed-receipts/helium-20261229-2002-default-material-edit/INDEPENDENT.md)：7补丁8原件，292/292（原155+新137）、正逆树精确。真实默认手绘/桌面逐件拆除→空场→撤销→再建、模拟触屏新直接移动/删除/撤销通过；木材局部切端三组4/6面错、第三饰面真实入口不可达、三档真实手建玻璃6003px均无画风变化，继续返工，不勾完整美术待办。候选da34bdeb，不推产品main。
- [ ] B2/B3 木轴真实面语义与可选木工饰面 + D3透明片手绘真实接入；复用原任务，其余C/D1-D2真实消融仍待。
- [ ] E1/E2桌面、430×900模拟触屏完成有限正控，真实手机、多点、复杂父子宿主及整包消融未过，保留待办。


20:27 用户试玩反馈：当前不像 Tiny Glade、要求首先接入WASD镜头。已将既有VW-680升P0，[最小修改与官方体验要求](batches/creative-wasd-p0-20261229-2027.md)。不新增重复复选项；第一人称与材质独立返工保持。


20:36 WASD最低切片实际通过，[独立验收](https://github.com/handlast/vector-world/blob/028e60d9968f8aba8793e9da044fa66e6b607db9/reviewed-receipts/CREATIVE-WASD-1-20261229-2036/INDEPENDENT.md)：da34bdeb→dd5cc6f6→原树→再正，327/327，真实W/A/S/D、斜向、停止Esc、菜单/输入不抢，触屏画墙中W不移动相机、删/撤六缓冲精确；已给用户HTML。不是完整FPS或第一人称角色，真实硬件手感WAIT。
- [ ] WASD 相机平移最低可玩功能重新验收：基础四向移动已通过，但用户实机要求与连绘并行、提速和即时预览；旧互斥验收作废。

21:05 用户实机反例：按住鼠标拖绘同时 WASD 不能移动，镜头速度太慢；长距离快速拖绘期间可能不即时显示，快速松手后才出现，具体触发待复现。20:36 旧“拖绘中W不移动”验收方向错误，撤销最低切片完成勾选，沿原 VW-680 / VW-181 / VW-613 / VW-503 P0 返修，不新增编号、不重复Helium材质。要求相机与拖绘并行、世界坐标跟随真实镜头和指针、按住实时可见几何、松手只提交、速度更快且帧率独立，快速与慢速、长路径、移动中拖、取消及撤销用真实页面重测；验证没有输入丢失/尾部截断/预算假通过。基线 dd5cc6f670139723b8c4f3823b859bb753e94c07，独立worker返修中。

21:06 [五步建造体验：画→长→通→盖→改](batches/creative-intent-house-loop-20261229-2106.md)：以新玩家实际空地画小屋为目标，底层共用生成关系、材质与向量真源；不追加新编号、不重复在途返修。五步先后验收。

21:13 用户指出机器设定轨迹不等于真人滑鼠标：自动化验收只证明有限输入与不回归，真人实际手感必须单列 WAIT/OWNER_RETEST；按住期间连续画面、非匀速/急转/急停/最后快速松手、鼠键并行及真实设备反馈优先；不把截图/自动测试成功当真实流畅。可提供本地可复现输入记录（默认无收集、无外联），仅按用户需要导出。已有P0不新增重复任务。

21:16 已交有限候选 CREATIVE-WASD-LIVE-1：dd5cc6→75db890fb3a8557430a8454ddfdf7c083a34d8a7→dd5→再正，4文件+36/-15，速度4→8m/s、鼠键并行、三帧真实50/90/135子件、相机单独移到140，松手只提交且连绘仍选中，Esc+CtrlZ恢复六缓冲。根精确index正逆树，18专项原件；软件Chromium非真人。[归档](https://github.com/handlast/vector-world/blob/84513a3b96fa7718503cb4e9b84ae19a2373bb4d/reviewed-receipts/CREATIVE-WASD-LIVE-1-20261229-2116/INDEPENDENT.md)。21:20 纠正CDP按钮后非匀速11样本真实复现虚影不见：内部微折点短于5cm导致整笔拒，现沿原VW-181/613/680返修，真实人手体验仍WAIT，不能勾选。产品main不动。

21:21 用户亲测截图确见“最短一段5厘米·未提交”；R2已针对性修复并发实际试玩HTML，急转预览7段/105子，末段1.0877m真实提交、下一笔无需重选、两次撤销恢复六缓冲。另实际90°水泥两段外角3射线0（实体正控有命中），下一优先原[构件组合接角](batches/helium-contextual-composition-natural-material-20261229-1555.md)，三一手资料已附原任务，未另领。圆墙真实闭合12段/180子通过软件浏览器，不代表接角圆润或真人手感已达标，仍不勾选。


22:44 新回件：B21/B22 8份增量、10原件逐字节归档，[独验](https://github.com/handlast/vector-world/blob/191153a940c64af8d50291b7f97fd3e26d68e6f9/reviewed-receipts/helium-20261229-2240-material-followups/INDEPENDENT.md)。同一 da34bdeb...分别精确正/逆/再正，B21 366/366，B22 362/366，4个旧合同失败须真实修订并保持兼容；两包玻璃代码重叠，不能盲叠。真实材料消费、视觉A/B/A及联合消融仍未过，未勾完整待办。用户对照小屋截图：瓦片/木板厚度真实、错位合理、接缝暗部、暖光与有色阴影，当前塑料感和规律条纹不足。用户明确要求用稳定随机噪声区分每一砖、木板等：从既有 stableSubpartSeed 身份取得非高频、可重现材质差异，受限微几何变化仅在真实结构和有效宿主开口/接合面/碰撞/尺寸不变时使用；避免每帧闪烁、规则条纹、固定建筑特例。以真正手绘近景和全屋画面验收，不以色值变化数冒充艺术。保持 79bb1d5d R2 玩家体验与旧测试。已启动云 Astra 6.3 High Standard 新增合装任务 CREATIVE-MATERIAL-CRAFT-2（thread 6b3381d8-c294-83e9-99af-f440816470c3，turn 01a2c242-f56d-72e5-9452-19bc8ef2282f），先验B21/B22真实三渲二、玻璃、木工、移动，与现有手势兼容；真实几何微瑕疵按可安全完成范围接入。原任务编号/优先级不变，不另派同义Helium。产品main不动。

22:49 用户补充：现画面缺乏体积感。把体积感作为现有材质光照验收而非新工具：同一木板/砖的顶、侧、正面应有清晰明暗和冷暖层次；实体厚边、受限倒角/错位且不破坏真实接合和洞口；接触处真实或明确标注的视觉阴影、暖日光与冷天空补光，暗部有颜色不糊成黑，避免用高频重复纹理、描边或全屏滤镜冒充。未通过真几何/接触阴影能力须诚实标后续。已向当前 CREATIVE-MATERIAL-CRAFT-2 同一在途任务追加验收（不扩大封装范围，不重复派单）。

22:50 体积感三一手参考与后续四格独立对照，沿[现有美术验收](batches/helium-creative-default-material-edit-20261229-1836.md#2250-体积感参考与后续独验不另领在途工作)，方向色阶、有色接触阴影、真实厚边区别；不勾选、不另领。

22:59 用户确认分工：Helium负责新增几何体积/稳定逐件形体/接触影/方向光前置；Astra只封装已有B21/B22，已steer限制范围。新增精细切片挂[Helium 体积感前置 H1–H8](batches/helium-volume-craft-prep-20261229-2259.md)，复用原任务号并逐项检查领取，不能与在途shader/原接角返修冲突。不直接改当前源码或主线，等真实新基线后联合。

23:08 主人批准全部挂起15项核心体验；[15项验收总表](batches/helium-tinyglade-playable-demo-15-20261229-2308.md)，8项材质前置已挂，追加7项智能建造/操作/小屋闭环协调，既有编号及领取不变。按实际玩与依赖排序，未完成不勾。

23:13 CRAFT-2 有限实际累计候选已独验及留档：[实证](https://github.com/handlast/vector-world/blob/fa015dba370f01df9bb2a0bd6a6e7b91e14319b0/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305/INDEPENDENT.md)。从精确 R2 79bb1d5dfa0ee27a29c9c4fd9815f972a6f23017→当前 754fd43538a82a850921c900cc053cf67258cbfd，正逆再正精确，根515/515、23/23软件WebGL2原始帧SHA精确一致、真实三木饰面与最终拖移误差0m、W+连续绘制，回退六缓冲；玻璃三时段真实贡献和2×2 A/B/A归零。木纹仍规律、砖水泥近似、无新的真实倒角/接触影/几何扰动，美术未通过，真实用户硬件WAIT。原包60/60、28归档文件核回读；[真实增量和原交付](https://github.com/handlast/vector-world/tree/fa015dba370f01df9bb2a0bd6a6e7b91e14319b0/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305)。已发实际HTML，产品main不动。**今后玩家候选前置从最新精确754fd树开始**：沿此前R2重建链再用此归档forward.patch（76894B SHA c3cb32af79b5dbadbb06b1e26c3fa35a22196e38bb1727af2bc31864ec91b5fa），核真实tree。不得拿档案分支整条当代码。已领取的前置先在原精确基线完成并注明，再按新TREE兼容/联合，不重复领取。H1–H15仍未完成，CREATIVE-MATERIAL-CRAFT-2合装已结束，不启重复Astra，等待Helium新回件。

23:55 B23/B24 8 patch 10原件（仅H9与H1–H3，4/15关卡）已独验，[实证](https://github.com/handlast/vector-world/blob/b0d37c4259a2028571bd712abccf13ffe34c0a99/reviewed-receipts/helium-20261229-2350-h9-volume-prep/INDEPENDENT.md)。两个同精确754fd...基线，正逆再正，Node24各575/575。H9实际60砖子件三外角0→独立接头2命中，外对照0，LIMITED_PREP；但实际tile不触发灰浆相位（仅brick/stone）、色差兼容判断及接头key随平移变化，缺aCol/aUv/aSem/真实身份，不能称玩家已连好。H1实际32三角XZ倒角有限，零倒角16vs原12，仍需真实编译；H2三seed偏移参数不同但三顶点SHA相同，新种子同ID与已有stableSubpartSeed不同；H3两真实砖yaw0接合面正确，yaw.47两块AABB接合均空。H2/H3及H9真实phase/身份REVISE，不能盲封装，实机/GPU/浏览器WAIT。保最新可玩TREE754fd...

**原工作切片的精准返修**（不新号、不重复其余在途，优先准备可合装合同）：
- H9 用真实tile、runningBond门类，规范化真实默认饰面/角色并尊重独立玩家配色；用父/相邻源ID与局部拓扑构 join稳定身份，验证同构平移/旋转/撤销。实体接头核心保留，真实同一bake材质、aCol/aUv/aSem、预算与拾取接口；实际弧长消费跨两段砖排而非只报descriptor。正负控重复21:24真实三射线，闭环、不同颜色、瓦砖、开洞及源身份不回归。
- H1 真实轮廓切角只作为有限原型，零倒角/锁全部回原12tri或明确16实际三角预算并不换旧源；真实几何和纹理/面语义、倾斜及正交源消费。无需重写32tri已经过的基础几何。
- H2 复用existing stableSubpartSeed而非同名不同值，既有旧seed保持；安全受限、露边真实实际顶点/颜色变化（3seed不同几何且同seed稳定），洞口/支撑/尺寸/接合锁面零变，不靠descriptor或每帧随机。
- H3 复用本地宿主真实接合面/旋转窄相，不以world AABB当接触面；yaw0/.47/π/2真实.24×.06×.12m双砖正控，非接触间隙、隔层、错误宿主与故意缝隙负控，真实射线确认零假漏；在舞台真合约缺失时诚实WAIT。
其余H4–H8/H10–H15当前未见新回件；先按实际到件验，不重领或声称全15已完成。产品main不动。


## 12月30日00:16 新一批并行前置
用户希望提前规划几十个任务，按ID分类并行。已挂[30个P0/P1/P2细切片](batches/helium-b25-prerequisite-parallel-30-20261230-0016.md)（相对batches目录：helium-b25-prerequisite-parallel-30-20261230-0016.md），沿原H1–H3/H9，B25 668/668根验，尚需真实边界、颜色、正交相接、局部UV和实际接角消费者。共30切片=6 P0 + 17 P1 + 7 P2；无新全局VW号、无重做原11在途关卡。Helium按组/切片ID并行，Astra合装；产品main不动。夜间多数回件预计09点多统一到达，用户可能促成提前一批。

## 12月30日00:20 B26 H4–H6独验及一手资料（原号增量，不另领取）
[真实独验与原件](https://github.com/handlast/vector-world/blob/4018cd3e399c697c8fb9d13f463b0623cd4e18bb/reviewed-receipts/helium-20261230-0020-h4-h6-b26/INDEPENDENT.md)。四patch字节/SHA及正逆精确，根575/575（501旧+74）。候选f8830ffab4a60457e4e74437bd8bf0db9c8af68a，实际最新可玩树仍754fd...。H4/H6 REVISE、H5 DISPLAY_APPROX有限前置。现H1–H6/H9共7/15有回件（含返修共16份patch），其余8未回件；没有实际新画面可宣称完成。沿原H4/5/6、VW-299/306/424/425与关联VW-503/504精准返修，B25P-01–30原领取不重复。
- H4 真实链：`shadow_receiver_audit.mjs` 将仅注释含 USE_SHADOWMAP、纯白输出、lightsEnabled/receiveShadow=true 判VERIFIED；真实 `app.mjs` 借用的city static ShaderMaterial灯光标记false，却有 `CITY_FS.sunShadow/uShadow` 城市静态采样。不能把静态接收与手建动态接收混为一谈。实现真实采样→光照输出的证据：移动实际manual物件遮挡、contact/near/far及非遮挡负控、一组标准材质正控、固定相机光照A/B/A；真实手建之间投影实际体现才通过。源码token只作预筛，未测渲染标WAIT。
- H5 真实形体距离：[Box3D Collision官方技术文档](https://box2d.org/documentation3d/md_collision.html) 将最近点/法向放入形体局部坐标并区分包围盒粗筛和精确接触；不引入新引擎，复用H3真实局部面合同。当前两实际.24×.06×.12m砖yaw .47，局部Z间距中心.18m，真顶点投影缝.06m，世界AABB却0/contact；最大遮挡.62 vs 实际gap代入模型.5548。应以近表面实际空间位置/局部距离及面法向生成有界近场效果，控制阴影范围，保留5mm缝、洞口、斜向空角、上下楼隔层；非邻域不统一压暗。B25P-11/12仅负责共享几何前置，本H5只消费，不重复开发。
- H5 原模型研究回核：[Jimenez、Wu、Pesce、Jarabo，Activision ATVI-TR-16-01 (2016)](https://research.activision.com/publications/archives/atvi-tr-16-01practical-realtime-strategies-for-accurate-indirect-occlusion) 是实际游戏研发的间接光遮挡方案，近场多次反弹补偿环境光损失，原PS4测时不应外推本项目。B26的Filament多项式并非论文完整GTAO，距离衰减也不是真辐照积分；保持DISPLAY_APPROX。只对漫反射间接/环境项进行适当颜色修正，与真实直射投影分开。加同色木/砖白/暖三对照、直接光不被二次压暗、0强度回原六缓冲与像素、阴影范围和稳定性，实际shader输出才算通过。
- H6 实际成本：[Three.js BufferGeometry 官方](https://threejs.org/docs/pages/BufferGeometry.html) 定义索引、drawRange和多材质groups对应的绘制范围。真实B26探针24/120/512/1024子全部Uint32索引、color和aCol共用BufferAttribute；1024子 CPU唯一底层缓冲1,622,016B，helper估1,843,200B（双计颜色且少计索引）；实际一轮bake 86.30ms，helper只跑checksum .0223ms，0真实geometry groups（非零绘制）而假设5。应将实际几何/唯一buffer字节、逻辑字节和GPU统计分开；引用renderer.info记录实际多材质/玻璃/阴影pass calls/tris，真bake预热5轮再采20轮p50/p95/max，局部编辑与全量重烘对照、关闭详细几何回原图，真实GPU/触屏WAIT。此批不另改全局资源系统，与B25P-05/16/28共用预算合同。
以上三项一手资料在README文本中未命中题名/链接（Jimenez已在回件中引用，Filament既有研究已用），不擅自增历史来源计数、不发重复任务。引用是技术依据/推断，不是项目实现证明。


## 12月30日00:48｜用户补充UI方向
[9项 H13/H14 UI 前置与实玩验收](batches/helium-ui-contextual-controls-20261230-0048.md)：参考截图的底部紧凑图标工具栏、直接围绕构件的移动/尺寸/旋转控制柄、按上下文出现、Ctrl多选提示；原创手绘视觉，手机安全区及不重叠，保留真实预览、鼠键并行、撤销与材质。用当前真实候选测试，不勾完成、不另计VW号、不改变15关卡总数。P0四项、P1四项、P2一项，先与H13/H14已领核重。

00:50 用户强调避免抄袭并设计第一人称建造控制：[原创视觉要求、FPS-01–05和3份一手参考](batches/helium-ui-contextual-controls-20261230-0048.md)。观察/建造/精细编辑清晰切换，共用真几何、事务及局部轴；保WASD、触屏替代和主动取消。第一人称正式接入放在现有长远方向，不假装已完成。


## 12月30日00:55 B27/B28 P0/P1 回件独验（不重复发布）
[独验和原件](https://github.com/handlast/vector-world/blob/61a94df41548c20e9ca0efd5de4208ddc7a3df81/reviewed-receipts/helium-20261230-0050-b27-b28/INDEPENDENT.md)。两批10patch+2报告12/12字节、10 SHA、正逆再正真实树：78e1ebd0...→f76e11fa9755bd1fd7b2d75d0e083c4fb2c3fabf→19d5a7c3f97da0aea4f85ce7c7d2aaf9e4922001。Node24独立776/776，1097/1098（并跑旧H9微折耗时1437>1000ms；隔离原14/14，同项39.52ms；不称完整原生性能）。30切片已回23（6 P0 +17 P1），余7 P2未见邮件。仍H1–H6/H9 7/15有关回件，共26patch含返修；不勾核心关卡。
- B25P-01 1m偏移超限已拒，真实受限倒角/色差helper和正交/局部接合可作为有限前置。B25P-19 真实两段720tri，独立12tri接头使三外角0→3命中，但两个mesh/pickMap不是正式统一事务。
- **B25P-19/18/21/23 真实消费者精准返修**：baseY=3时planGesture未传baseY，墙y[0,2.38]而接头[3,5.4]悬空；统一实际源、真实层高/宿主和接角位置，贴顶高度规则明确，正控同时同楼层；负控隔层和错宿主。colorRgb绿色仅接头变绿，实际墙aCol原样；不能称继承实际配色。wood solid实际aSem[13,.1,0,257] vs 接头[0,.39172,0,0]，concrete实际[0,.1,0,257] vs [2,.31088,0,0]，不能把角色默认枚举当真实shader语义。读取实际同一源材质、构法、饰面/方向、局部UV和颜色转换，玻璃不强加不透明连接件；变换、楼板、撤销、拾取、成本及旧ray控制均保持。以真实消费为准，不反复重做helper，不重复另领P2或H10等。
- B25P-06真实独立helper三seed三种RGB，仍未接真bake aCol；07粗糙度真实shader WAIT。P1 joint只有限前置，任意3D倾斜接触WAIT，可复用而非盲封；H4/H6返修与H5有限近场同前。当前最新玩家树754fd...及产品main不动。先等待P2并修正实际合同，再考虑Astra Standard合装。

## 12月30日01:20 B29 P2全回，真实合装树独验（沿原号，未接玩家）
[独验及原件](https://github.com/handlast/vector-world/blob/663c39cccb76d216ce41c5aafd1bc341b1e6b3d4/reviewed-receipts/helium-20261230-0120-b29/INDEPENDENT.md)。7patch+报告8/8字节、7 SHA全核对。从B27精确f76e11fa...→753940eb2802078b140d8a86511a563a75ad15e6正逆再正；叠B28真实19d5a7c3...→df191e2ec28d751843dba444d5e42445eab990ad正逆再正。Node24隔离288/288，真实合装前置1252/1252。B25P 30/30已回（6 P0+17 P1+7 P2），全部非玩家合格证；H1–H6/H9共7/15收到前置、累计33份补丁含返修，剩8核心关卡未回，15最终未勾。产品main不动，最新玩家754fd...不换，B29均新增独立文件，不再造独立历史和工具；保可用倒角、接头和稳定色差前置。
- **B25P-24 / H9 / VW-636/637/638 P0实际失败**：真实L有效version1、12tri，随后几何折返[[0,0],[1,0],[0,0]]抛COLLAPSED_BACKTRACK，却先dispose/写history/version，变version2、0tri/0source，需手动undo才能恢复；正常joinCount1但joinIds=[]。先验证全部候选、实际同一账本中原子提交，失败历史/源/选中/六缓冲/资源完全不变，验证原快拖及两笔、取消、错误宿主、楼板、用户编辑；测实际sourcePair/subpartId稳定，禁止第二套权威history。保既有Qt/SQLite事务依据（不引数据库）。
- **B25P-28 / H6 P1真实总预算**：16砖budget192，LOD=192但额外join=48，总240超限；如果仅LOD预算，明确字段和范围，不能报总预算；全包应先计不可降级基本几何/真实接头，预算不足拒绝不写或降可选细节；开关只改同一场景细节，不OFF时整个墙不构建冒充消融。同一世界内容、数组/身份/历史/指针不变；节点性能用预热及p50/p95，不以单次耗时承诺。
- **B25P-05/24/28/H6 内存统计**：真实L两墙720tri base view112320B、unique CPU95040B（color===aCol），接头12tri 2664B；合计unique97704B vs view114984B，现lifecycle仅计接头。依据[ECMAScript 2026 TypedArray底层缓冲接口](https://tc39.es/ecma262/2026/multipage/indexed-collections.html#sec-get-%typedarray%.prototype.buffer)，独立区分逻辑view长度和唯一ArrayBuffer容量（共享视图/索引/实际pass）；不能拿unique CPU当GPU显存或调用数。沿B26 H6真实renderer.info与原任务，不另领。
- **B25P-16 / VW-503/504/671**：真实helper两分离接触对 a|b–c 与 a–b|c 被同名字符串键合并，pairDetails=2但pairKeys=1，因oracle重复同错误仍exactMatch=true。仅说明接受任意非空ID的当前接口合同漏洞，不声称真实玩家ID已经撞；使用长度前缀或结构tuple，或依真实ID合同严格拒绝非法字符；独立oracle对比真实对+每对面归属，不复用被测编码。局部编辑现全量重建两次空间hash；cellSize>0未受下限/占格预算约束（未执行可能超大循环）。[Teschner et al., VMV 2003, ETH Zürich](https://cgl.ethz.ch/Downloads/Publications/Papers/2003/Tes03/Tes03.pdf) 空间格网hash仅候选粗筛、格大小与映射影响性能，原四面体场景不直接外推；[Box2D Dynamic Tree官方](https://box2d.org/documentation/group__tree.html) 2D移除/重插proxy及AABB局部查询可借鉴维护旧/新包围边界与邻居，不引入另一引擎。真实局部更新测候选访问数、独立精确对照、正负坐标、跨cell、相同ID及分隔符反例，用现有空间索引/预算合同；倾斜/非共面继续WAIT，极端坐标先预算检查而非跑巨大循环。
- 29几何SHA不是同机位真实图，真实WebGL2/手机/真人WAIT；30真实合装顺序与Git回滚已证（独立树），不等正式App合装。B27/B28楼层悬空/真实颜色及sem语义、B26阴影仍待。3份来源未命中本次README/TODO和批次文本，作为原任务参考，不擅增全库研究总数。修复上述可实际复跑问题之后再交Astra，不能盲合。


## 12月30日01:50 H7/H8 原函数真实光照诊断及跨设备边界（不另领）
[独立诊断](https://github.com/handlast/vector-world/blob/ebcc7d40c3c5b5381d9ef9006cde5519cbe04ad0/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305/independent/h7-light-floor-0150/INDEPENDENT.md)。最新真实玩家树754fd...只读。根提取实际GLSL paintedSurface原函数+S结构体，在真实 Chromium ANGLE SwiftShader WebGL2 54次RGBA8读回、0 GL错；灰材0.5、radiance和uSunCol均0、sunT0/.54/1、uAov1、softSpec关闭，日夜/顶部/侧面/底面/三个模式。无完整城市场景/真实新图、无原生GPU，不能称美术通过。sunT=0时原模式0全黑，crisp日间顶[63,82,105]、侧[75,69,76]、底[56,44,45]；夜顶[32,41,53]、侧[38,34,38]、底[28,22,23]。这是原设计不依赖实际辐照的手绘补光底色，不等于当前默认画面有bug；不可粗暴删掉夜间风格。需要分离原默认手绘fill与真正直射/天空环境/接触阴影，仅增加开发诊断的可独立关闭状态，明确非发光材质全部物理光和艺术补光都为0才黑；保留正常默认风格和透明玻璃路径。H7实际正/侧/顶方向光/昼暮夜A/B/A像素，H8真实四格同场景，H4/H5只提供实际影与近场合同，防止把写死艺术底光当间接全局光照；不同光色、sunT=0、接触缝、暖/冷环境、同材近/中/远、人手审美均独立验证。
- **跨GPU隐患**：真实 shaders.mjs 第26、77、238、336、850行五个常量倒序smoothstep（天空地面、底部AO/污迹、stud、星点），[Khronos GLSL ES 3.00 Rev 6 §8.3](https://registry.khronos.org/OpenGL/specs/es/3.0/GLSL_ES_Specification_3.00.pdf#page=97) 不保证此输入。保原下降曲线语义用有序low/high与显式反向结果，边界/中点/远端、真实同机位、跨设备无NaN，正常默认色阶不变；仅源码已确认规范不合，未实证其他GPU出错，原生硬件WAIT。沿原 H7/H4 与消费者同owner，不能在途shader另领。
- [Three.js Color Management 官方](https://threejs.org/manual/pages/color-management.html)：工作线性颜色与最终显示映射应分清。上述RGBA8是独立函数的原输出量化，不是最终城市显示像素；验收用同曝光/色调映射、锁相机/太阳/天空/材质真实几何、实际输出颜色路径，避免重复gamma及把单纯数值变化当审美，保留原有色空间合同。
- 已有[Ramamoorthi & Hanrahan, SIGGRAPH 2001 Irradiance Environment Maps](https://graphics.stanford.edu/papers/envmap/) 可复用，低频远场漫反射方向光依据，不等于本项目常量天空/地面fill是真球谐或全局光照；保简洁画风、不要为它盲加复杂渲染器。两新链接在近期README/TODO/批次未命中，第三篇已出现仅复用，不新增全库来源计数。H7/H8仍待Helium实际回件，原H任务号不变，产品main不动。


## 12月30日02:20｜H10/H12 旧开洞适配器真实消费者兼容门禁（原号，不另领取）
[真实几何独验与复跑](https://github.com/handlast/vector-world/blob/33cd5f5c559fd10a3b385d21ec6e05a9d4bd07c7/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305/independent/h10-opening-consumer-0220/INDEPENDENT.md)（当前754fd，同一真实ManualPartTransactionPort）。普通墙开门从2射线交点→0，残墙仍有6，源/版本/历史头不变；然而直接将旧VW657的整个sector替换现有bakeCreativeParts，远处五真实构法退化为各12tri（木96、砖528、水泥108、金属384、玻璃480），3565法向采样中992原空隙全部被填，玻璃13材质组→0。是旧适配器兼容边界而非实际玩家现有bug，当前app未连接此旧开洞入口。H10 VW-617/657/658/621/671、H12 VW-637/638沿原owner，H14共享历史：只复用真正局部开洞裁切，实际五构法real children保持；保未切邻件按ID的6属性/局部材质锚、独立A1/B/A2空隙/实体、玻璃组无漏/重叠、预览/取消/确认单账本、非相交/擦边/不同高度/宿主失效/多洞/预算。参考[Blender 5.0 Realize Instances](https://docs.blender.org/manual/en/5.0/modeling/geometry_nodes/instances/realize_instances.html)属性传播，复用Three BufferGeometry/Raycaster真实拾取官方规范，不迁引擎、不增号、不重复领取。具体8正12反与联合6正8反仍按原要求。H10/H12未回，15最终全未勾；当前可玩及产品main不变。


## 12月30日02:50｜H14/H15 当前实际可玩版本存档边界（原任务，不重新领取）
[真实鼠标与刷新独验](https://github.com/handlast/vector-world/blob/44cebab899ea229c1d0287be304c0f402fb4634e/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305/independent/h14-persistence-0250/INDEPENDENT.md)：精确754fd/HTML SHA8ed1aef4...，实际软件WebGL2画1段50子件600tri，7件rev7→8件rev8；切换seed11→17保全部源记录、6缓冲FNV32摘要；实际刷新后回7件rev7/seed11、初始源记录和6摘要一致，原新画墙消失；全程无保存/载入控件、storage空、0GL/页面异常/外联。当前是明确缺能力的限定预览，不声称已有保存功能损坏，也不涉及用户实际存档。沿原H14 VW-569/612/636/637/638/659/460/462/464、H15。旧ABC的存档不等于现有UI接入，复用其合格前置并封堵513/容量/身份/恢复异常等旧反例；[WHATWG Web Storage](https://html.spec.whatwg.org/multipage/webstorage.html)原参考（源/策略可能禁止本地存储）、[W3C File API](https://www.w3.org/TR/FileAPI/)实际离线用户文件读写入口、[JSON Schema object](https://json-schema.org/understanding-json-schema/reference/object)版本/必填与未知字段。优先用户可带走作品的导出/导入，不只靠file://缓存；逐项验证全部源构件、颜色/工艺/尺寸/姿态/稳定ID、关系/开洞实际支持字段、seed/类型及真实编辑状态，导入先预检及原子提交，派生网格不独立保存，负例不改原场景。历史是否跨会话恢复要明确，旧记录不能冒充新支持。用实际下载事件→刷新→实际导入、真实几何六缓冲SHA256（本次仅FNV）和源记录核验，空场/旧513/损坏JSON/陌生版本/超预算/重复ID/失效宿主/取消/存储异常等按8正12反联合6正8反。H14/H15仍待回件，产品main/当前玩家树不动，不增加VW号或全库未去重来源计数。


## 12月30日03:20｜H15/H13坡地附着与自由水平建造边界（原号，不另领）
[真实CPU几何独验及15射线采样](https://github.com/handlast/vector-world/blob/a2e36ed0fb04ad333ee2cb37c19e32f2da2cef02/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305/independent/h15-slope-0320/INDEPENDENT.md)：当前精确754fd，真实planGesture→bakeCreativeParts生成4×1.2×.2m水泥墙（1子12tri）。独立真实三角地面测试夹具0%、±10%坡；墙底固定.18m，平地5/5差0，上坡末采样−.399m、下坡+.399m，三维输入被真实拒INVALID_POINT_2D。当前app固定10×10m台、水平首击/水平整笔合同，与新坡地能力不兼容，**不是现有坡地的玩家bug**；不修改实际产品/候选/账本。沿H15 VW-328/329/673–679及VW-178/223–227/465/469/620/663–679、H13 VW-181/613/680/681、H12 VW-637/638。保已有GROUND-STREET-1、先明确两种意图：路径/地表附着栏杆用同一真实三角地表高度/法向/版本与局部覆盖；普通房基/墙/楼板保自由水平和有意悬空、桥和多层真实宿主不可折成单值地形。地形调整、台阶基础及道路边带是明确的可选操作，不能悄悄拉弯玩家墙。保原手感、WASD并行、虚影/确认同源、局部草移除按真实覆盖/取消恢复、单账本存档；至少原平地、±坡、边界、缝合、改变地面版本、双楼层、桥、取消/撤销与持久化原8正12反联合6正8反。参考[Epic Landscape Splines](https://dev.epicgames.com/documentation/en-us/unreal-engine/landscape-splines-in-unreal-engine)显式曲线宽度/局部升降与边带、[Three.js Triangle](https://threejs.org/docs/pages/Triangle.html)实际三角面内插值、[Godot 4.5 HeightMapShape3D](https://docs.godotengine.org/en/4.5/classes/class_heightmapshape3d.html)单值高度不能表示悬挑及多层。仅借公共合同，不迁引擎；近期3文档未命中，不增全库研究数。H15仍待实际前置，现未验真地形/UI/GPU，不另领，不勾核心关卡。


## 12月30日04:20｜H11 屋顶实际贴合与当前源迁移边界（原号不另领）
[独立CPU几何与源合同实证](https://github.com/handlast/vector-world/blob/3d60c3a4452b216cad9989ae2f5b62aae6217efe/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305/independent/h11-roof-0420/INDEPENDENT.md)：旧ABC原patch两新增模块blob精确核对，当前754fd真实ManualPartTransactionPort四墙4×3m、厚.2、高2.4、baseY.18。旧真实闭合检测南墙降低0/.4/.84m均1loop、eaveY2.58；.86m拒顶高差。旧屋顶spec直接交当前board三次均UNKNOWN_FIELD:roof，当前UI未接，不是玩家已有屋顶bug；只在隔离探针临时构造旧roof元数据做真旧deriveRoofParts→当前bakeSector 12tri，原真4墙48tri，射线实测原等高四中点0差、南墙降.4/.84实际间隙.4/.84，余三面0；账本版本/历史/4件全部不变。间隙可能是玩家故意通风窗，不粗暴判不合格。沿H11 VW-473/474/477/479/480/176、H12 VW-637/638、H14 VW-636/569/612：区别2D封闭轮廓与真实屋墙接合，建议显示实际间隙/关系；玩家明确选墙顶附着才裁切或填充，保留自由屋顶和有意空隙，不强行升高全部墙、封门窗/抹平真实五材或跨层假宿主。当前真源拒roof字段，先统一现有源验证/事务/预算/拾取/关系/存档，不能外挂第二权威账本。原旋转/檐口缺陷不重复研究但保测试、斜顶/原生GPU/真实手感仍WAIT。参考[Autodesk Revit 2025 Attach/Detach墙](https://help.autodesk.com/cloudhelp/2025/ENU/Revit-ArchDesign/files/GUID-ED60CE62-B955-45E9-9D7D-00F1552D858C.htm)显式附着及解除，[Blender 4.5 Raycast](https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/geometry/sample/raycast.html)实际面位置/距离/法向；复用原CGAL 6.2.1轮廓偏移，不将轮廓等同3D接触。只借原则，不迁引擎，不增加未全库去重来源数。H11仍待回件，验收8正12反/联合6正8反，产品main及玩家树不动。

## 12月30日10:20｜B30 六补丁独验与窄封装准入（沿原任务）
[实际独验和原件](https://github.com/handlast/vector-world/blob/58d7a69a4fbb652f8761da8fb2ec0aae4c1f05cf/reviewed-receipts/helium-20261230-1020-b30/INDEPENDENT.md)。六patch+报告7/7字节、6/6 SHA；原main树031f1e56→be1a3c84→031f1e56→be1a3c84，叠B29 prep df191e2e→4f03dc49640ef1dbe0279aa9fd8cec790e570ab0→逆→再正。Node24独立120/120、实际联合1372/1372（补齐12个精确旧缺失blob后重跑）。累计39份补丁含修改；H7/H14/H15也有回件但H15仅存档前置，10/15收到部分前置，H8/H10/H11/H12/H13尚未回，15最终仍未勾。真正试玩754fd不换，产品main不动。
- **H7** 实际754fd shader scanner检出五处历史常量反序，下降曲线样本1/.84375/.5/.15625/0；科学计数法反例漏检，限已知5处不宣称全局扫描。已交 Astra 6.3 High Standard 当前候选 **CREATIVE-LIGHT-PORTABILITY-1**，仅修5个真实着色调用及实际同机位A/B/A；不抢H4/H8光照美术、不加运行时scanner。回件前不计通过。
- **H14/H15 P0**：5个真实抬高倾斜构件、1596三角，实际源record被拒 MISSING_MATERIAL；假包允许自宿主和子项meshBuffers，出口丢yaw/construction/surfaceFinish。把 schema 对齐当前 real record（id/sourceId/part/generation/version，part真实 role/color/poly/z/origin/yaw/lod/seedVal/meta），禁止另造脱离原约束的一套数据。保持真实ID、源属性、材质/构法、6缓冲精确复建。以实际文件导出→刷新→导入进行独立 A/B/A，坏包不动现值，校验宿主图自引用/环/缺失/跨宿主、有意自由置件、未知和派生字段。复用 [JSON Schema object](https://json-schema.org/understanding-json-schema/reference/object) 的嵌套对象必填与额外字段策略，不把 schema 静态验证当真正账本预检。
- **H4 P0**：#if 0 假动态token+四个手填true仍VERIFIED。纯源码预筛最多CANDIDATE，真正状态来自同机位实际移动遮挡体帧+负控/近远与独立A1/B/A2；禁止自填真值当证据。实际动态shadow WAIT。
- **B25P-21/23 P0**：真正旧3m悬空拒，异顶高1m/2.4m同层仍允许2.4m接头在矮墙上空暴露。用真实生成墙顶/宿主/材质来源，区分附着边合并、玩家故意高低、预览，实际接合区域归属验证；旧颜色/sem问题继续返修。
- **B25P-24/H9 P0**：dispose回调先发生实际side effect=1再抛异常，账本版本仍1/12tri却报告dispose0；不能作原子提交。沿原ManualPartTransactionPort统一生命周期，预检全部真实源/几何资源，验证异常阶段旧画面拾取/历史是否仍在。
- **B25P-28/16 P1**：192+48 vs192正确拒，旧pair键冲突消除；实际极大网格索引2e17接受count1（未执行循环），2^53+1整数累加舍入被误判合格。依据[ECMAScript安全整数规范](https://tc39.es/ecma262/2026/multipage/numbers-and-dates.html#sec-number.issafeinteger) 每个端点/坐标/累计值可精确递增，先受限校验再分配，防死循环和溢出，实际计数不得用helper自报。正反例至少原8/12联合6/8，保全部1372旧用例、真实实际消费者、独立重跑及正逆patch。
其他5个补丁明确REVISE或有限先验；不新增VW、不重复领取，不为计数而生成工具。原owner优先实际可用的保存和墙角，而非继续生成离线重复helper。


## 12月30日10:31｜H7 窄封装独验完成（仅已知五处兼容，非新增美术）
[独验](https://github.com/handlast/vector-world/blob/93fbf77fdf00685879a32f427afe5283b74cc74d/reviewed-receipts/CREATIVE-LIGHT-PORTABILITY-1-20261230-1028/INDEPENDENT.md)，Astra 6.3 High Standard 10:23–10:28实际完成。原件93/93核验。真实玩家候选754fd43538a82a850921c900cc053cf67258cbfd→6362b1f97723a99bd49b27b1a6cd4b782876c7af逆再正精确；根独立501+20=521/521。实际根三轮软件WebGL2共24帧正/背同相机日暮夜和真实5材，GL编译链接实际过，0GL/page/net错，A1=A2 8/8，B七组完全相同，晴日街景单像素蓝色差一级。限定5处反序smoothstep改合法下降，默认风格/交互保持。新的可玩审查源码基线6362b1f97723a99bd49b27b1a6cd4b782876c7af，旧754fd为明确前置；未改变产品main。完整离线HTML可重建1671478B SHA7a57b70bcb9c4758a32448d81f8c3fd794d9343c8b687e1f72b405363e732fd7；硬件GPU/真人/完整光照美术/体积均WAIT，H7最终未勾。保H4/H8等原在途与精确返修，不重复派。

## 12月30日10:50｜H1 真木条倒角接入门禁（原号 H1/H3/B25P-02/03/04/05，不另造工具）
[独验](https://github.com/handlast/vector-world/blob/cd232d33038be3a1d55b3d195f8256c41c9ae072/reviewed-receipts/CREATIVE-LIGHT-PORTABILITY-1-20261230-1028/independent/h1-bevel-real-1050/INDEPENDENT.md)，真实最新6362b1f当前ManualPartTransactionPort 2.3×1.7×.19m木栏墙，8件真实子件，真实first slat .14×1.7×.19m。按真实尺寸、第一顶点aCol/aSem和真实世界位置调用既有B25P bevel helper（孤立，不接app）。原12tri/24vert，零倒角仍12tri/24vert、bounds误差约1e-7m，**但真实木端上下两面aSem.w=193，其余129；helper每面129，真实端纹64位丢失。真实UV u[0,1.7] v[-.19,0] vs zero u[-.165,.165] v[-.095,1.7]；不能称零倒角精确或材质无损。** 0.0168m正倒角32tri/50vert，竖向角顶射线2→0证明真实裁角；顶部前缘中心的水平/竖直两射线都2→2，仍尖锐（XZ挤出，不是真实所有3D边倒角）。原账本1件/rev1未改；非实际玩家bug，现helper未接。建议第一步：OFF和零量完全复用原bakeCreativeParts，不经新helper或假替换；真实有倒角的开放边沿用同一source/child、aSem角色/端纹/局部UV与真实法向/颜色、pick/LOD与共享账本，同世界同相机真正A/B/A。锁接触/洞口/地板、保有意缝隙；只允许实证可独立的露边，不能把盲替换称可封装。真实角材质视觉、顶侧光/总体积/总预算实算、木砖五材不同配方与近远均单测8正12反+联合6正8反、原1372及新真实玩家回归。参考[Three.js Custom BufferGeometry](https://threejs.org/manual/pages/custom-buffergeometry.html)并行顶点属性关联、[BufferGeometry](https://threejs.org/docs/pages/BufferGeometry.html)实际组与属性、[Blender 4.5 Bevel Edges](https://docs.blender.org/UATEST/manual/en/4.5/modeling/meshes/editing/edge/bevel.html)实际材质面/限交叠与法向，[Bevel Node](https://docs.blender.org/manual/en/4.5/render/shader_nodes/input/bevel.html)显示模拟不可替代几何。沿旧VW621/671/635/637/638/503/504，已有参考复用、不另增来源数。需要Helium从真实bake消费入口回件，不再写孤立工具，Astra待独立准入。

## 12月30日10:53｜B31 五份独验，停止脱离真实数据的helper返工
[独验](https://github.com/handlast/vector-world/blob/e186b6acab91fa554944fbc7c4e47fd52ea2ccd3/reviewed-receipts/helium-20261230-1053-b31/INDEPENDENT.md)，[真实五材原始record固定测试夹具](https://github.com/handlast/vector-world/blob/e186b6acab91fa554944fbc7c4e47fd52ea2ccd3/reviewed-receipts/helium-20261230-1053-b31/actual-record-fixture.json)（当前精确6362b1f真实源创建、抬高/倾斜1596tri，非手填模拟）。B31原main 031f1e56→1720be0bde8957733521839ea43542b45a1a0f5f逆再正；叠前置B30 4f03dc49→65ce83af7d97758268e6d846fed1ddfa66b49c86逆再正；6/6字节5 SHA、Node24 100/100、累计1472/1472。所有新增仍独立helper而非实际接入。累计44patch含返修；10/15有部分回件、15最后全部未勾。旧H7已完成限定修复不重领，真实可玩6362b1f及产品main不动。
### P0 先解决可玩存档：H14/H15 VW-569/612/636/637/638/659/460/462/464
**下次必须从当前真实6362b1f重建并直接运行附带真实fixture**，不得继续在旧main造另一套假schema。5真实record各5错误，共25：真实part.id存在且合法，color=10066329(24bit number)、z=[-.095,.095]、origin=[0,2]、lod='detail'，当前validator全拒；假role+空color+重复三点仍接受。要求导入必须使用真实源校验及同一ManualPartTransactionPort（必要时在候选添加受控原子批量恢复接口，不能外挂另一权威账本），保实际geometry source、generation/version策略、选中/编辑历史合同明示、真实seed及类型，当前支持的实际字段不丢失。先完成实际创建5材→真实文件导出→刷新/重置→导入→源记录+6属性SHA精确恢复，8正12反、联合6正8反，非法角色/坏color/退化poly、未知字段、越界、丢host、自环、嵌套派生、超容量/深度、重复ID/版本、真旧样例、真实用户取消和失效跨会话皆验证。**不接受只有helper单测的返工**；在隔离的当前试玩候选接真实UI并出离线HTML及可逆patch/真实A/B/A，产品main不动，原生GPU/实机如未具备仍WAIT。从真实fixture开始工作，不手工扭曲源数据来过测试。
### P0 H4 / 墙角与原子事务
- H4 无效flat shader只声明shadowMap，冻结伪64位digest与4个标志仍VERIFIED；冻结不等真见证。直接用现有真实shader/renderer及同机位捕获帧，按实际来源重算摘要、局部遮挡mask以及真实负控，未验只能CANDIDATE，不能再靠文字伪证。实际动态阴影真实场景待。
- B25P-21/23 两不同hostId且同floor仍接，0..1与3..5同标签接头返回base3>top1却committed；只依floorId无真实交集。先按当前真实几何与宿主身份算可交接区间，空/非有限/跨宿主拒或明确支持过渡；不禁玩家有意悬空。旧材料/UV/sem真消费者继承仍必测。
- B25P-24/H9 v2浅层freeze下nested meta.k由1→77；preValidate在已验以后改triCount=-1仍提交。单一真实账本，冻结/防御快照、回调纯化/前后预检、安全资源swap和真实拾取、实际错误保源/历史/geometry不变；dispose调用次数非实际资源成功数。不接第二套store。
### P1 B25P-28/16
旧2e17索引、2^53累加，以及192+48vs192真拒；两旧分隔符对键不同，有限可用。但仍接受空/self pair，caller maxCells可允许过大枚举（未执行大循环）；继承实际现有ID合同和总预算/索引守卫，按真实输出求和、先限坐标/迭代开销，避免检查本身大量枚举。保真正已验的小纯函数，不上生产新工具。 
以上按原任务owner返工准备；只有真实消费者回件独验合格才能下一个Astra Standard，不为消耗额度盲合。 


## 12月30日11:17｜B32真三维倒角前置回件（H1/H3/B25P-02~05 原号）
[独验与真实源probe](https://github.com/handlast/vector-world/blob/b9fd125fc4a39f949ca88abc2ae95be01e99ce29/reviewed-receipts/helium-20261230-1117-b32/INDEPENDENT.md)。4patch+报告5/5字节4SHA，原main树031f1e56→c929e3e5b5a9f7f3fdf73009be8d64549033cb84逆再正；叠前置B31 65ce83af→abdc3a6f74f1022ae58772c4beb6a6a00b564bd3逆再正。Node24独立80/80、累计1552/1552。真实当前6362b1f不变、产品main不动。累计48patch含返修，10/15有部分前置，全15最终未勾。
- **有限成果**：真实首木栏.14×1.7×.19m源取实际bakeSector属性，0倒角对真实数组wrapper同ref、helper调用0，直接传BufferGeometry不认。正3D形体竖/顶/底棱边切除射线0/0/0、中心2，较旧只竖角进步。原12tri/24vert；候选52tri/96vert包含12退化零面积三角（重复环端点），焊接1e-6后12边未恰好两面共享；没有反向法向，体积.04522→.04407。先清退化和封闭拓扑，再局部真实曝光边。
- **真实材质与消费者**：原aSem=[13,.420833945,0,129/193] Float32，helper假原/正均[1,0,0,129/193] Uint16，角色、实际纹理seed丢失；实际当前.14木条和出新几何的helper通过零passthrough wrapper但联合正量被ASEM_LENGTH_MISMATCH拒（旧12tri与新52tri天然长度变），禁止同长度逐顶点强配。按真实来源面/边/角色/局部UV/切面端纹、seed、实际属性类型传播，新倒角面实算法向，原零OFF直接返回真bake，无假原件。
- **锁边与验收**：分类会锁floor_base的top-front，但实际几何生成忽略lockedEdges，锁与解锁完全同位置。必须真实接触/门窗/楼板/有意缝隙检测并真正锁局部棱；negative index和NaN位置能通过属性长度guard，增加有限数值/非负索引/拓扑/射线真实测试。真实五role wood/tile/concrete/metal/glass+lod='detail'全被假五材recipe拒，使用当前canonical role+构法，不硬编码不存在材质；玻璃保透明、非必要不倒角。实际52tri却用参数12、预算15也报ok，按真实indices计总预算/内存，不能靠手填数字。
- **直接返修实际入口**：不再发孤立模块。沿原B25P-02/03/04/05、VW621/671/635/637/638/503/504，真实6362b1f bakeCreativeParts、原单账本和拾取，先有限独立木条正反、锁的真地板是否保持、原完整5材/特殊材料组与六缓冲、位置/旋转/移动/撤销不变，三维棱12验证、局部真实光照至少同机位近/中/远日暮A/B/A、总三角与真实GPU/浏览器边界，原8正12反联合6正8反。未真WebGL2及实际入口则WAIT，保正3D形体和zero bypass原则，禁止再用假工具循环自证。Astra仅接真正符合实际入口的可用小批，未准入不盲启。


12:20 [H15草地与玩家建造联动研究](batches/helium-tinyglade-playable-demo-15-20261229-2308.md#12月30日1220森林小屋的草地与玩家建造联动h15h12原号研究不另领)：Anno 117 真实开发者技术分享和JCGT草地论文。真地表通过后，路径/落地房基局部让草，撤销恢复原实例，悬空楼板/其他区域不受影响。同一源与空间局部更新，实际画面和存档验收；原H15仍WAIT，不新增编号。


## 12月30日12:32｜B33 六补丁实质突破与接入前限界
[独验](https://github.com/handlast/vector-world/blob/d9bfd882f614ce33da657a49c1dec0d79f36ee5b/reviewed-receipts/helium-20261230-1228-b33/INDEPENDENT.md)。7/7原件字节及SHA、精确main 031f1e56→42fcf9df→逆→再正，累计B32前置abdc3a6f→d0ddd8d630118e7da0e43369b43eb477132c7b31→逆→再正。独立 Node24 120/120、累计1672/1672；当前真实玩家6362b1f97723a99bd49b27b1a6cd4b782876c7af、产品main不动。54份补丁含返修，10/15核心有部分前置，15最终不勾。必须实际接入口，禁止再发脱离玩家的单独helper。
- **P0 H14/H15**：真实原B31 fixture字节相等；5真实材质倾斜/抬高记录导出→导入→真实bake，1596tri和6实际属性SHA完全相同。优先保留这项LIMITED_PREP。下一步真实文件保存/刷新/导入、实际同一账本和旧记录恢复、街区seed/type；真实meta.construction未知通过validator但烘焙UNKNOWN_CONSTRUCTION，非法tilt poly通过但烘焙INVALID_TILT_SOURCE。用实际源校验/真实bake预检及原子提交防止坏文件替换旧作品，失败保原src/history/6数组。严禁新独立store/schema。用已附fixture做实际玩家正控并复跑坏recipe/tilt、真实超容/重复宿主/取消等反例。
- **P0 H1/H3/B25P-02~05**：实际首木条正倒角60tri/零退化零未配边；三种棱切除0/中心2，锁top_front后顶部恢复2；实测预算59拒60，实际角色和seed首值保留。优先有限真实木条接入，但0量四组数据SHA不等原件，错误aSem=NaN/UV空仍审计过、反转一三角仍过，30m高40tri却12未配对边。零直接原bake引用/原六缓冲；正量按真实闭合邻接、反向边、属性长度和有限值、源面局部UV与材质/姿态、实际尺寸范围；只在真实安全且已有支持的构法接入，玻璃/锁边待原合同。不允许固定位置或颜色的样板替代。
- H4：unused声明已拒，但采样乘0+4字节伪数据仍VERIFIED，必须从真实renderer采集可复算同机位原帧，shader源码仅候选。
- B25P-21/23：旧异高/宿主冲突/真实高度不交三拒，1e308加法非有限仍允许，必须限制真有限几何与真实宿主真实接合，不盲合。
- B25P-24/H9：深冻结和preValidate修改拒绝有效；回调闭包重入commit后返回false，外层报告失败而真实version1→2/hist1/parts c。单一真实账本与不可重入、阶段预检，不以第二store为实现。
- B25P-28/16：旧unsafe/超格/预算/空self配对已拒，小纯函数LIMITED_PREP，仍须实际总预算和真实consumer。
真实文件/几何接入及软件WebGL2+用户实际可玩优先，Helium完成前置真实入口/消融后交Astra，保原8正12反+联合6正8反与原1672回归，产品main不动。


## 12月30日13:00｜H10–H12 与 B33-WIRE 四批实验、人机入口安排
[独立验收与原件](https://github.com/handlast/vector-world/blob/e1d2937de9f5e062d72f3f06ea7442dec055b98b/reviewed-receipts/helium-20261230-1254-h10-h11-h12-wire/INDEPENDENT.md)：21patch、25文件合计331859B，21个原补丁SHA、两个报告已公布的SHA全部匹配；四原树分别正逆再正，独立97/97（24+24+25+24），B33-WIRE从最新6362b1f也精确逆再正至9aa8527a2d9f58de4cb6bb38f535cb748b9807a6、额外24/24。75补丁含返修，13/15有部分回件（H8/H13本轮未回），15最终未勾。
- **P0 H14/H15真实存档窄封装已交云Astra**：B33-WIRE实际同一账本replaceSnapshot、真实五材实际1596tri/6 SHA即可恢复，坏recipe拒、reentrant保护有限有效；根模拟正常浏览器缺Buffer直接TypeError，需真实UTF-8长度及实际文件UI、长输入/坏文件保护、刷后恢复街区与记录及真实可玩。Astra 6.3 High Standard CREATIVE-SAVE-1 已实际开始 thread6b3381d8-c294-83e9-99af-f440816470c3 turn01a2c550-4768-70ba-8979-847a9e83cf1a，从精确最新6362b1f仅消费0001/0002存档前置、独立可逆候选。不再重复领存档；产品main不动。
- **H1/H3倒角原owner返修，不纳入Astra当前包**：真实yaw .43原木条体积0.045219976→0.080158349（+77.26%），闭合审计仍OK；yaw0、π/2有限正常，不能用世界包围盒代替实际旋转实体。单个真实木条60tri，整墙96→480tri。保真实0量、锁边与属性审计、30m动态范围正控，正量必须使用现有子件真实局部边/法向、旋转倾斜后实体与原材质保持，不扩大原实体或填空角；非可证明几何fallback原样。真实局部、同一源、完整parent、H3接合、拾取和实际预算与画面，不接受又一个独立helper。
- **H10**：原真实木墙4m居中范围[-2,2]，路径x3拒、x-1命中，真实射线对照正确；但开洞木栏168tri→36tri，被开洞同一壁内门外原27个真实空隙全部填实，非相关兄弟水泥12→12，说明仅保存兄弟项不够。原B的局部裁片与实际宿主各子件身份必须保持，开窗只裁有交集的子件，玻璃组/原空隙、真实材质与UV、同一账本及解除/取消、实际浏览器；保持有限检测正控。不得整面替换或第二交易记录。
- **H11**：真实当前合法墙part被拒NON_FINITE_WALL_GEOMETRY（现尺寸在meta），RoofTransactionPort另存后尺寸丢失、baseY .18→0，不能称已有UI联动。复用真实墙原id/meta/几何/关系、同一账本，保独立四高度间隙测量、有意间隙与显式附着，禁止再次独立假屋顶源；斜顶仍WAIT。
- **H12**：实际五材fixture中tile runningBond拒，wood slats被当column/metal openFrame当railing/glass glazedFrame当opening，4/5 meta丢失；localYaw .43原真实坐标(0.908966,-.416871)被算作(0.908966,+.416871)。材质role必须独立于构件用途/实际统一局部坐标；支持判断从真形体/有效宿主而非只AABB、真实材料不受风格强制。禁止第二账本。组件局部可选联动与源身份、真实空隙/接合、草地反应后续使用原实际源，未具备正确场景不得表示已完成。
继续沿各原VW编号/owner，不另领。H10/H11/H12三组前置同时返修，不阻塞存档窄包；实际入app、software WebGL2同机位A/B/A，旧回归、8正12反+联合6正8反，原生GPU/用户实玩WAIT。


## 12月30日13:13｜CREATIVE-SAVE-1 真实存档玩家候选独验（不勾整个H14）
[独验](https://github.com/handlast/vector-world/blob/8707746306ec5c0b3183701f96d2df2f6ba74e7e/reviewed-receipts/CREATIVE-SAVE-1-20261230-1310/INDEPENDENT.md)。Astra 6.3 High Standard 12:58–13:09实际结束682571ms，本轮仅实际文件保存/导入，不合倒角/门洞/屋顶/组合，产品main c24d267不动。原 manifest 37/37，根独立真实6362b1f→**6419907613e2f81000c983add5cc6e52c00d6728**正逆再正，重打包HTML 1701587B SHA c679ee649ed400b34468ef0f505ecc5b41c18c411510c57f202e83219128815a，与原逐字节相同；根558/558（521+37）。实际软件Chromium用鼠标移/画新增作品8件、seed23/dusk，实际下载JSON、关闭/重启回默认7件/seed11/day，打开时取消/坏构法保持B源/历史/六缓冲/画面不动，真实确认恢复8件/seed23/dusk/选中源记录/六属性与A1画布PNG完全相同。再画一笔至9、普通Ctrl+Z回8，六属性/原源与A1相同。根六状态source/6SHA/png与worker各状态逐项完全一致、下载JSON字节一致；0 GL、page、external，真实shader链接全过。另独立注入读取错误保持原源/几何引用/版本不动、旧空记录v2实际打开成功。HTML已交用户。H14手动存档子切片LIMITED_PLAYABLE_PASS：打开显式确认替换、清空旧撤销历史，后续新操作可撤销；非自动存档/线上备份，临时预览/相机不存，当前支持真实tokyo-city/同宿主格式。真实用户/原生GPU、独立全场景WASD、其他H14及整个H15仍WAIT，15核心不勾。后续玩家消费者最新**精确64199076**，不要使用旧6362或仅前置9aa8527做默认；沿[BRANCH_POLICY九步重建](../BRANCH_POLICY.md)；保H10–12、H1/H3返修和H8/H13原任务。实际完成后5h45%/周91%，低于白天50%目标，本窗口不再启新高模；14:53:30真实刷新前核查保持。
- [x] CREATIVE-SAVE-1 手动文件保存、刷新/重启浏览器重新打开并恢复，旧撤销栈不保存；实际真实试玩候选，整体H14和H15仍待。


## 12月30日13:48｜Batch34独验：UI和画风仍未接真实入口
[回件独验与原件](https://github.com/handlast/vector-world/blob/55445ef025bfe98104f6f490c4ce91698c765169/reviewed-receipts/helium-20261230-1345-b34-ui-art/INDEPENDENT.md)：7件82353B/SHA匹配，原main→95db4b5e→原→候选，120/120 Node24；6全是独立helper，无实际app/index/CITY_FS修改。UI真part五柄3拒、余2无法连接真实账本；画风仅CPU，粗糙度/高光变化RGB完全相同，night拒、假四格通过。正量局部倒角不再扩体积但只4水平边，无UV/颜色，零量仍非原输出。H10真14子0裁/三角NaN、z50米误切；H11真实widthM/depthM和origin不匹配/真实port拒；H12五真实构法全default、poly/z/color丢失，保5材meta与yaw修正有限有效。全部不够资格进入当前实际试玩，81补丁含修订，15/15有部分前置或回件，15正式仍未勾。不新建分支，现有唯一64199076试玩树保持。**优先原UI-01–04/H7–H8实际消费者与消融，Helium原owner必须交真实app/index/shader改动及可运行HTML，禁止再交相同孤立helper。** 验收明确：UI接现有widthM/depthM/height/yaw和原controlled transaction、实际拖移/旋转/缩放，真实DOM手机尺寸点击命中、未激活工具不暴露、超预算收敛折叠；风格实际正/侧/顶面光照、材质粗糙高光真正作用、同机位真实WebGL2四格（不可只检查cameraId）、支持原默认日/暮/夜。固定558旧回归、8正12反、联合6正8反、真实用户反馈；现有其他owner修复上述真实字段和顶点，不另领或新工具。产品main不动。

## 长期返工闭环（12月30日14:08 所有者明确要求）
每次独立验收发现可修复缺口，即刻将原任务标记 REVISE 并自动挂回现有 Helium 批次，附复现证据、精确基线、真实入口、具体修复及正反例和交付要求；同步本待办，核实仓库更新，不只做报告或等用户催。已有 owner 不重复领取，真缺输入才标 WAIT_INPUT 并注明阻塞。返修须实际接入、消融、Sol 独验，通过后才允许 Astra 合装并按实际玩家结果勾选。UI 与默认手绘三渲二优先；不添新分支，不动产品 main。

14:20 已补充 [UI-03/04 原任务真实屏幕布局与命中规范](batches/helium-ui-contextual-controls-20261230-0048.md)，不额外拆号。

## 12月30日14:37｜B34-FIX 4补丁独验后自动挂返工（原编号/原owner）
[9份独验及原件](https://github.com/handlast/vector-world/blob/7cc39900d6be7443a84c5de2615f0cced0005788/reviewed-receipts/helium-20261230-1434-b34fix/INDEPENDENT.md)。5件65742B/5 SHA一致，最新真实试玩基线 **6419907613e2f81000c983add5cc6e52c00d6728**→ec8d06b33322bd74479dca63f46a083802c9ef4f→64199076→候选精确；Node24实跑67/67（26新/37存档/4真实材料）；独立probe两次字节一致。只新增 B34 helper，未动 app/index/CITY_FS/bake，未返回UI/画风。因此保15/15部分前置、正式15未勾，累计85补丁含修订，不能合装或宣称玩家体验升级。

| 原任务 | 覆盖优先级/状态 | 真反例及下一份可执行返工要求 |
|---|---|---|
| H1/H3 | P0体积体验前置 REVISE | 真木条12→44三角，体积0.06642012≤.0672，水密，零量原引用有效，保留该几何。实际原亮色/UV语义 aSem=[13,.405354,0,129/193]（材质、种子、发光、模式）改成[1,倒角标,.1,面ID]，颜色[.284551,.2714,.234331]→[.627451,.611765,.564706]、UV米[-.2,2.4]→[0,1]。复用真实 bakeSector 的语义/稳定种子/米UV/线性颜色和原源身份、既有贴面加工/端面；倒角标识不得冒充材质/发光字段。真实零量6缓冲原样，正量三角只改变轮廓，沿seed/材质/倾斜/移动同材色固定真实 WebGL2 消融，预算完整。 |
| H10 | P1 REVISE | 真14木条完整深度3裁、11不动、192真实三角，z50米0裁通过。部分深度.01m与.2m整深度均移除.1148m³，错误；.65rad斜木条空角裁切从.0672放大至.624018m³（9.29倍）、48真实三角。必须实际相交与真局部多边形裁切、有限深度明确支持或无写拒绝，不能用包围盒替代真实几何；有效/无效切口三维采样、五构法原空隙和玻璃组保持、精确子件种子/颜色/UV及事务。 |
| H11 | P1 REVISE | 真实账本可写，直墙顶高度正确；但4×2.4m tilt .65真实topY4.511346739，声称2.58接触且写rev2；仅.2m高4×4地板当墙也写rev2。必须依真实结构源/实际墙轮廓/倾斜顶点，区分几何闭合、真实屋面相交及可编辑屋面；开放/地板/无效拓扑不写，接触不是比较标量，真实射线/屋脊檐口证据与单次事务/撤销。 |
| H12 | P1 LIMITED_PREP + REVISE | 真5族meta/poly/colors/seed正确，yaw符号正确；无construction的真实部分默认solid，helper猜slats；真实yaw/meta均NaN仍接受为0。沿现有constructionOf/源validator，真实默认为solid；非法yaw不写；实际derive/bake和undo、来源与父子不丢，不造第二账本。 |

原 UI-01–04/H7–8 仍优先P0，交真实播放器入口和同机位四格，未返回不得混计。每独立补丁8正12反（不是四份合计10正16反），联合6正8反，保558旧回归；前述历史反例必须真实复现并消失、真实 HTML/实际软件WebGL2，真实人手/GPU另标WAIT。统一精确64199076，禁止新命名分支、不动产品main、原已领owner自行补上本次要求，Helium消融再Sol独验，不让Astra盲合。

## 12月30日14:57｜P0-WIRE 独验/窄封装+画风自动返工
[14件独验与原件](https://github.com/handlast/vector-world/blob/3839b6a4e3688442c745aede3c082f53b64191c6/reviewed-receipts/helium-20261230-1450-p0wire/INDEPENDENT.md)，[同机位图](https://github.com/handlast/vector-world/blob/3839b6a4e3688442c745aede3c082f53b64191c6/reviewed-receipts/helium-20261230-1450-p0wire/visual-contact-sheet.jpg)。5件27488B SHA匹配，实际64199076→63999b736e30847d93ff1a2fb6387f668bf87803→原→候选。此次首次真正改app/index/CITY_FS，不是helper，但非全通过。Node24针对69/69（28新、37存档、4真实材质），宽扫556过/4历史缺文件非新增失败；不能冒称558回归已验。实际软件WebGL2 640×400同机位昼暮夜 A1/B/A2 共9帧，A1=A2全部0差、0GL/page/external、所有shader link过；B晴日0差，暮120344/256000像素max13，夜114209/256000 max24，仅暮夜高光有限变化。原H7/H8 **REVISE**：用户所求默认日系原创建筑手绘画风未变；不把夜高光当全风格。必须真正修改默认 shader 中光照/paint wash/几何法线与真实材料响应，同机位真实2×2（旧几何旧光、新几何旧光、旧几何新光、新几何新光）及粗糙/高光/日暮夜、外加真实物体近中远和玩家截图。检查实际材质、体积和接触影，保现有线性颜色/UV/稳定身份，不以CPU镜像或日图完全相同过关，不能假截图；原Helium owner继续H7/H8，不与窄UI重领。
真实桌面1280×800 25个可用控件16不足44→全达标，中心命中全部对；A/B夜景普通鼠标尝试未激活，不能称鼠标操作已过。360×740模拟触屏原25中22不足44→25/25达标无两两重叠/中心实际命中，真实柜台拖25°，during rev7→pointerup rev8、7件数不变、旋转面板收起，0页面外联。430×900启动超时、A360截图超时，真实手机/真人仍WAIT。仅这两项 **LIMITED_PREP**，当前窗口45%周91%距刷新1583秒，14:57已向同一 Astra High Standard 发窄封装实际已启动 turn01a2c5bd-4125-74eb-8719-5eb659f3276c；只择优0001 CSS/0002 app，独验真实桌面+触屏+旋转、历史、存档、鼠键并行，保持原558和正反例，禁与Helium同范围重复。H7/H8 shader补丁不混合。开发基线仍唯一64199076，全部15仍未勾，89补丁含修订，No new branches/main unchanged。其他H1/H10–12既有返工继续原owner。

## 12月30日15:08｜B34-FIX-V2 新返修实测及自动挂回原号
[完整10件独验](https://github.com/handlast/vector-world/blob/f48398706df853fb8f1c54171ff5dd34d70a6011/reviewed-receipts/helium-20261230-1505-b34fix-v2/INDEPENDENT.md)。 6件83210B，5份声明SHA全匹配，旧独立前置 ec8d06b3→a924578ef35c4738d3bfed8ce1d39fa801d2b290→旧→再正，Node24共223/223，新增4×8P12N、联合6P8N、旧B34与核心回归实跑；仍全是tools/creative_corner_b34未接实际消费者。真实probe两次逐字节一致。当前唯一实际试玩64199076，累计94补丁含返修，15完整关卡仍未勾。

- H1/H3 **P0 REVISE**：保44tri局部正确几何与零量直通、实际原材质角色/种子/线性色及总体米UV范围现正确。**同一真实主表面坐标重心插值比较，直木条与倾木条分别24/24个顶点UV错2.244m最大，横向木纹实体8/24 UV错、8/24面语义错，max1.692m**。不是全局范围相同就正确。直接沿原bakeSector/localVertexUV/真正物件局部轴与faceKind传入同点真实UV、原grainAxis与各面模式；倒角边缘只改几何位置和明确真实法线，旧主面同点米UV/端纹位/角色/线性色/种子保真。测试两个方向、world/local、旋转倾斜移动、跨相邻面，实际三角的重心坐标对照，UV误差≤1e-5m，零量六缓冲完全相同。真实WebGL2同机位与预算是必须，不增工具或造第二材质语义。
- H10 **P1 LIMITED_PREP+REVISE**：部分深度明确拒、真倾斜相交明确拒，斜木条空角原9.29倍放大已消失，真实12tri和.0672m³保持；真3裁11保持，192tri。**5个留存分片全部随机种子变，例如 .19521184→.12885115/.58942956**。继续用原源ID和稳定材料seed/米UV，派生分片自己的几何ID不能换木纹/砖色。真实保留表面同点UV/相同材质seed，守真实玻璃组、空隙、取消无写。斜向有效真实裁切仍未支持，明示WAIT或继续原任务，不合到玩家工具或用拒绝代表可用。
- H11 **P1 REVISE**：斜墙真实topY4.511346739正确、倾斜及地板拒且rev1保持；**单独真实开放直墙 closed2D=false、contact3D=true仍提交屋顶 rev1→2**。自动屋顶须实际闭环、真实屋面和墙顶空间接触（用真实几何射线/截面），不是高度标量相同；非闭合、重复边/断裂/多个不相连环明确拒不写；需要有意自由棚顶则独立玩家显式工具且不谎称闭合，不偷偷改变创作规则。依实际轮廓生成而非全局AABB平板，单交易/撤销。
- H12 **P1 LIMITED_PREP+REVISE**：五真实族、默认solid与NaN yaw已正，**有限矛盾yaw=+.43/meta=-.43仍通过并能实际bake，两个来源冲突**。必须用现有权威源validator，拒或从唯一真值规范化，保证derive/bake/选中/移动、存档/撤销同一朝向，绝不默默用两个来源。真实源和精确回退。
沿四原任务/原owner继续这些明确验收，保早期已过前置，H7/H8与UI优先，当前Astra仅窄UI在途不重领/不混合本批。不新建命名分支、不动产品main，真实app/材质和实际用户体验未接入不勾完成。

## 12月30日15:18｜CREATIVE-UI-01–04 窄玩家合装，最终树真实独验
[独验及准确十步增量档案](https://github.com/handlast/vector-world/blob/130cdad7f5570e485eac10a43cf3dfc3c19977f2/reviewed-receipts/CREATIVE-UI-01-04-20261230-1514/INDEPENDENT.md)。Astra High Standard 同一个thread 6b3381d8-c294-83e9-99af-f440816470c3 turn01a2c5bd-4125-74eb-8719-5eb659f3276c实际完成996791ms，只接P0-WIRE 0001/0002并修实际鼠标按钮跳位、真实触屏精调面板兼容click。只修改app/index，未混画风、倒角、开洞、屋顶。Worker 52/52原件sha；根从64199076精确正逆再正至 **b80bae64408c29c8adb8d39c101fb9f82d9940c1**；HTML 1708509B，SHA7d005ba51432b57f8cfe00e176fb2bdf890ad38a6c7b83284e68a6a9d932aa9d，根重包字节完全相同。根旧回归558/558且0跳过，最终非中间树独立真实桌面夜景1280×800 40/40，430×900与360×740模拟触屏各32/32，合104；真实拖25°/倾20°预览不写、释放一次、34°快速抬手、无误选误删、撤销六缓冲精确，实际保存夜景与旋转，选择/精调/菜单/虚影面板可见，取消无写，控件44px实际命中与无重叠。最终WASD独立真实鼠标移动/撤销、W键连绘相机移动3.0404m，7→9件、单撤销回7六缓冲原样。0GL/page/net，实际软件WebGL2。用户已收到最新独立HTML。UI-01–04窄子切片LIMITED_PLAYABLE_PASS，不勾整个H13/H14及15核心；更高阶原UI/第一人称、真实人手与GPU未验。H7/H8三渲二未改且仍原owner返工；H1/H3/H10–12 V2真实反例保持，不重领不混合。**新增消费者精确重建唯一b80bae644；64199076明确第九步前置，已在途任务先按自己原精确树完成并报告兼容。** 不新建分支、不动产品main。 

## 12月30日15:36｜所有者实际试玩否决当前UI，升为P0阻塞（原号返工）
用户实际体验 **“没看出画风有什么不同，而且ui设计也不精美很杂乱，关键是左键和旋转镜头都坏了”**。15:18 的软件浏览器104个场景和558回归不能代表真人体验；撤销“完整UI可用”判断（此前仅窄子切片通过），当前唯一源码候选 b80bae64408c29c8adb8d39c101fb9f82d9940c1 保留为精确复现基线、不是产品可用发布。前一真实6419907613e2f81000c983add5cc6e52c00d6728供比较；不得私自回退整个作品或新增命名分支。先恢复核心输入，再做视觉设计与画风并列，禁止继续扩大无关建筑样板/孤立工具。

| 原号 | 优先级 | 必须实际达标 |
|---|---|---|
| UI-04/H13/VW-613/680 左键/镜头 | **P0 REVISE，阻塞任何新试玩发布** | 对实际前后两个HTML做真实输入A/B/A，分别冷启动/选构件/已放件拖柄→松开/精调或取消/移除→撤销/开关街区与精确面板/退出预览/切灯/触屏后换鼠标。短左键点真实可见几何应选中；选材后短左键点实际有效地板、楼板、构件顶面应一次放置；按住拖画仍连续且WASD可并行；非建造模式下单独拖动空处或构件应正常环绕观察；旋转镜头和构件拖转不能混为同功能。复核真实OrbitControls开关、pointer capture、内容层命中、overlayExitGuard、pressedTool、gesture/hover/焦点状态；每一状态要回到正确控制权，不要通过拦截整个画布、隐藏功能或两套监听器修。窗口失焦、取消/长按/多接触、鼠标跨UI→canvas不吞后续输入，正常拖镜头无几何写入；不要以单测导入处理器代替点击。真实用户报告须在发布前复测并分清未复现与已修。 |
| UI-01/02/03/06/07/09、H13/H14 | **P0 REVISE，视觉设计不是按钮尺寸** | 从“满屏功能按钮”重构为原创单层工具袋：仅当前动作必要入口，主要5–7类清晰图标（建造/道路/门窗/材质/移除/环境/视图，未实现能力不可展示），二级随玩家主动点击或选件展开，小型统一线描/SVG原创，自主配色、少重边框和重复文案，默认收起精确面板；同类操作同一入口，不重复在底部和构件旁堆动作。屏幕视觉图标适中但触控热区仍≥44 CSS px，箭头/弧仅出现在对应几何旁、有明确方向，选择态能辨识，背景轻薄、避遮挡。首屏真实可视区域优先，不得用放大按钮堆成数行或缩小点击区达到伪美观。使用我们自身视觉语言，不临摹Tiny Glade图标和独特排列，先交同一真实场景桌面/移动/未选中/已选中/预览/二级面板实际截图与原创SVG（非独立UI样稿），最终真实人手确认。候选保持同一源与历史，不破坏已验功能。 |
| H7/H8 | **P0 REVISE** | 当前试玩压根未接新画风，P0-WIRE日图像素完全相同，仅暮夜高光幅度小。以默认原创日系治愈手绘三渲二视效为目标，自然不条纹的木/砖/水泥/金属/玻璃、明亮暖太阳与冷阴影、柔和接触影、真实边缘与结构体积。先同相机白天（优先）近/中/远原版对照，四格旧/新几何×旧/新光照，实际材质差异有贡献，别仅换高光或颜色滤镜、别用开关美化；真实能看出不同且用户认可才通过。 |

按原owner自动挂回；输入修复最优先，界面美术和H7/H8可由原owner独立前置，app/index共享文件协商顺序，禁止另起同义号码/分支。原558/104事实保留但新增用户实玩拒绝，至少8正12反、联合6正8反；必须有上述真实左键选择/放置/实际镜头的回归序列和原版对照、真实桌面浏览器与360/430模拟触屏、实际可玩HTML和原件SHA。旧合格子切片不得代替最终体验评估。

> 15:41独立定位初步：[原/新真实软件浏览器事件对照](https://github.com/handlast/vector-world/blob/4872d6de19ab354a1065dd52cc7383fb4e6b5a5d/reviewed-receipts/CREATIVE-UI-01-04-20261230-1514/independent/user-input-1536/INDEPENDENT.md)。A64199076/Bb80bae64精确HTML，1280×800，实际短左键均选中顶棚（rev7不写），空处左拖80×20镜头均位移5.134m，右拖均0（旧代码右键pan关闭，非此次新增回归）；实际左键放立柱均7→8、Esc后左拖正常，0页面异常/外联。只说明基本序列未复现用户反馈，**不撤销P0**。下一步针对各种工具退出/跨UI、旋转控制权卡住、人手点击和浏览器差异继续复验；已问用户何时发生，不能要求用户先提供信息才修。保持真实用户验收和原创UI画风要求。

## 12月30日15:48｜所有者纠偏：建造不是点击放置预制件（P0体验需求）
用户此前描述左键/镜头坏，随后明确“是我形容错了”“我想要的不是点放构建”。**不得把15:47的“刚打开HTML就坏了”定性为已确认启动回归。** 当前根软件A/B短左键选择、点击放件、空处左拖镜头均正常，但点击放件的通过不是用户要的玩法。保留实际输入稳定门禁，不把用户反馈解读为单纯鼠标绑定故障；真实故障若有另实测。主线改为通用画/拖伸建造：先选材质/用途、先确定起点，按住鼠标/触摸拖动实时生成可见真实几何虚影，拖动中形状/长宽高/厚度/旋转等可变，松手一次真正提交；取消零写，保持选中后再编辑/撤销/保存、真实破坏接口不丢。不能用固定大小现成盒子点击摆放代替玩家画形状；既有点击放置仅可保为非默认精确选项或少量确需固定的小摆件，不把点击建造准入当完成。

**细化原H9–14、UI-01–04/07、VW-181/613/633/635/636/657/671/680现有消费者任务，原owner，不增加新编号/分支：**
- P0 墙/栅栏/路径：连续拖出线段、曲线、闭环；实际材质驱动真实构件（错缝砖/独立木杆等），从首点实时重算，正确端点，快速最后点松手、移镜同时绘制；闭环不靠逐块点，路径交墙的真实门洞仍沿H10，未支持显示原因。
- P0 面与体：地板/顶板可以拖出平面面积，再用选定构件的局部拖柄改变尺寸和厚度，立柱/横梁可以以真实起点拖长/拖高至有效尺寸，拖动中真实反馈非单一尺寸示意矩形。复用真实source、bake与现有事务，不按材质硬编码特例。立柱、墙、面、屋顶等不同构件使用适合自身的生成规则，用户可随意搭配，非强制模板；非矩形/曲线高级支持如仍待注明。
- P0 输入模式：选择状态下短左键选件、拖动观察；建造工具下左键拖绘/伸展而不是立刻摆放成品，镜头操作方式明确不冲突（保WASD；单独明确镜头入口、可用的右键观察/触屏操作应实际测试），Esc/失焦等恢复正常，手柄与画布不抢输入。不要把自动测试模拟称真人体验。
- 真实验收：实际最新版b80bae644→新候选，冷启动直接选材→按住画10种不同长度/方向和闭圈、预览每帧跟随鼠标且不落件→松手只一次历史；同一起点短拖与长拖长度确实不同，不以点击固定块达标；在楼板上继续建、墙转角/门窗/屋顶依现有能力，不可用明确WAIT；取消与鼠标快放、按W移动同时拖、切换视图和尺寸、保存重开、一次撤销全笔，真实鼠标/触屏事件、真实六缓冲与软件WebGL2。保证原558回归及专门8正12反/联合6正8反。三渲二和原创简洁UI仍P0，建筑规则不限制用户自由。所有者实际反馈高于测试。当前唯一精确复现基线b80bae644不变，无新分支、不动产品main。

### 15:49 进一步确认：轨迹驱动生长动效与构件联动是核心，不只是虚影
用户：“而是tinyglade那样放下来就随着动效生成，而且会最终鼠标轨迹自动接触其余构建的形式”。将 H9/H12/H13/H14 与 UI-02/04/07/08 原任务统一验收为 **轨迹→几何→连接建议→生长动效→真实提交**。初始接触点后，鼠标沿线/弧/平面移动，真实构件随着轨迹连续伸展、逐段出现（而不是全长从天上突然出现），预览与实际结果必须同源，真实确认后继续自然短动效和材质匹配的非音乐音效。接近现有墙端/墙面/柱/楼板/屋顶，系统根据实际几何及材质提出续接、转角、T形交汇、封边、贴面、开口或覆盖等可解释形态；实时显示建议变化，迟滞防抖，允许自由忽略/取消/关闭，不强行吸附到粗网格、不悄悄永久改邻件。不同用途由共享几何、材料规则演生，不给每个样板写特例。原H10真洞、H11真实闭合墙轮廓的屋顶仍需严格前置，尚未支持的关系明确拒绝或保持独立，不用假贴图。实际3套真实鼠标轨迹：慢拖直墙接已有墙端、快速弯线接墙形成转角、接近柱/楼板后改变方向脱离；按住W移动和预览一起变；按下至松开录屏逐帧真实几何增长、帧间不跳闪；预览时真源/邻件不写，提交真实关系及变形写同一事务，撤销后原邻件/新构件六缓冲完全回退；重复轨迹不同采样密度形状一致（合理容差），取消/无合法接触无写。不得以“单个构件点放成功”冒充体验通过。以本条为最新方向，P0优先，原编号与原owner不变。

## 15:49–15:50 用户明确：不是逐点追踪，自动圆/曲线拟合与第一人称兼容
**P0 原H9/H12/H13、UI-04/07、VW-181/613/680 等手势生成前置**：左键长按画近似圆、直线、弧线时系统识别意图，实时拟合标准圆/圆弧/直线，复杂笔划用平滑曲线，不把原始抖动鼠标每点转成碎墙。以世界米坐标和实际承载面为输入，按弧长/固定空间尺度采样而非事件频率；拟合候选按残差、闭合距离、角度跨度、曲率与简洁度择优，设置迟滞（勿抖动换形），玩家可忽略建议、保持自由曲线，不因漂亮规则强制圆/直角。第一点/最后点按预览协议保留或显示闭环吸附建议；轨迹与邻件自动接触/增长动画同一真实几何源，松手原子提交一笔。算法落在现有stroke/gesture/placement_suggestion/真实consumer，不另做孤立绘图工具。
验收：2m、4m、8m半径圆，近似圆加自然鼠标抖动、圆弧、直线、S弯与主动非圆自由形；同一世界形状2/9/81/161采样密度、慢/快速释放、相机移动与旋转、闭环与近闭合（不把故意缺口封闭），真实拟合残差/半径/闭合、端点、弧长、实际接缝与材质seed一致。圆心/半径应为可重复参数、曲线采用连续切向而非多折线锯齿；无法识别则保留平滑自由曲线或明确提示，禁止假闭环与穿模。视频见按住虚影实际成长、松手一笔/撤销完整，支持玩家自由编辑。

### 第一人称交互（P0接口兼容/其后P1实际接入，既有FPS-01–05/H13/H14/VW-680/681）
1. 行走：WASD控制小花枝鼠，鼠标相对位移转头，中心准星目标高亮；建造用Tab进入明确的自由光标模式（可配置），镜头位置不跳，未提交笔划不得偷偷写入。 
2. 建造：在当前世界承载面用绝对鼠标射线，按住左键设起始点，拖出平滑形状；同一地形/墙体/楼板来源与俯视创作完全共享。移动WASD持续可用，摄像机每帧用当前实际投影重新求世界指向而非在屏幕上拟合；角度不利时显式选择水平工作面/构件局部平面或切鸟瞰，不强制墙和地板随镜头弯折。
3. 自由光标模式按住右键暂时转动视角（相对位移），松开回原编辑状态；与左键笔划同时保持时，明确暂时冻结新笔划采样/节点，保留活动笔路和已固定起点，恢复光标后真实重投影，禁止把镜头变化的虚假点接进形状。如果目标投影无效，不提交。左键松手只一次真实写入；Esc/锁定失败/失焦取消，无误删/误写。
4. 复杂房子可主动切创作鸟瞰并返回第一人称，不另造世界，不另造第二个编辑器或账本；共享同一构件ID/几何/材质/历史/存档/破坏接口。视角切换保选中、位姿与明确草稿取消/确认策略。触屏提供独立左区移动、非操作区滑头、点按开建造与真实拖绘；不依赖浏览器Pointer Lock。UI保持几何柄可辨和原生控制优先。
5. 验收真实：先行走看向不同目标→Tab进入→长按画近圆（真实标准圆拟合）→WASD、按右暂时观察再继续拖→松手形成一次源事务→切视角选中/缩放/旋转/删除→撤销/保存/重开，实际浏览器/人手反馈区分。现有俯视模式不冒称已第一人称，先用统一建造源完成地面拟合/联动再接真正FPS。

### 15:50 三份一手依据（现有任务细化，不增ID）
- [Paulson & Hammond, PaleoSketch: Accurate Primitive Sketch Recognition and Beautification, IUI 2008](https://www.cs.ucf.edu/courses/cap6105/fall2015/readings/paulson.pdf)：对手绘低阶几何做识别与标准化，给予可替换解释，参考直线/圆/弧/曲线判断和递进反馈。不是推测Tiny Glade实现；仅用作我们自己识别意图的参考，不复制UI。
- [Schneider, An Algorithm for Automatically Fitting Digitized Curves, Graphics Gems 1990](https://github.com/erich666/GraphicsGems/blob/master/gems/FitCurves.c)：分段三次贝塞尔拟合，按误差划分并保证合理切向连续，适合非标准弧的自然自由线；错误度量改成实际世界米制及采样一致，严格保留用户可控起止点。
- [W3C Pointer Lock 2.0 工作草案](https://www.w3.org/TR/pointerlock-2/)：相对鼠标转头与绝对光标绘制应分开，锁定状态/错误/退出可观察；右键观察和Tab切换的状态边界在真实浏览器验证，不把PointerLock等同实际FPS已做成。此来源已有原任务引用，只复用、勿重复计来源。

仍原owner、不增分支不改产品main。用户明确玩法不是点放，不能拿点击单件或按钮44px的成功替代体验。优先实现玩家手绘几何/自动接触/生长动效，默认原创三渲二画风仍未通过。

## 12月30日15:52｜所有者明确直接推两条成果线：三渲二 + 第一人称花枝鼠建模
任务方式：Helium 原owner协调两条独立前置并行，不因数量硬凑。同一真玩家基线 b80bae64408c29c8adb8d39c101fb9f82d9940c1；仅隔离工作区/既有 archive/verified-tools，禁止新命名分支/产品main变动。不要重复占有app/index/shader；艺术owner负责真实现有渲染，角色owner独立做原创资产+现有预览可插拔接口，最后串行接入共享代码（geometry/材料角色不特殊造例）。所有参考只学技术和审美原则，不临摹Tiny Glade/动画电影画面或独特UI图标。两条均要实际出图、可运行HTML和可逆patch，不以报告代替。主线智能手绘拟合/连绘和P0输入仍原owner，画风与角色并行不阻断，不把角色展示冒称完整第一人称玩法。

### A | 默认原创日系治愈手绘三渲二（原 H7/H8+H1–H6/VW-299/306/431/434/671等既有任务，P0）
| 切片 | 工作与真实验收 |
|---|---|
| A1 P0 | **昼景主艺术方向**：以同一当前真实街角/小屋视角、相同相机几何材质制作两种原创艺术参数候选（暖阳冷影偏柔和、偏清晰手绘层次），目标从平滑色块变为柔和有体积的日系动画感。真实预览图实际看得出差别；最佳方案默认，不做玩家开关，保内部可切消融。不能把同一白天图或全屏滤镜当新画风。 |
| A2 P0 | **光阶与色温**：宏观法线控制分层明暗，保真实直接光与天空补光，接触阴影不死黑，不让木纹的微法线导致每条高对比条纹。实测顶/侧/背/接触处同色控制、日/暮/夜与移动太阳响应；光源关断和真实遮挡正反例。 |
| A3 P0 | **材料手绘细节**：5材同底色区分，木顺纹/木节微变化而非横条，砖块错落与浅色灰缝，水泥/抹面粗粒与刷痕，金属柔化局部高光不变木纹，玻璃有限反光/透光；稳定源seed，纹理米尺度与原几何身份不变。近中远可见而不过度写实，距离过滤不闪烁；实际材质开关有限复验。 |
| A4 P0 | **形体积感**：先用已存在真几何和初步可验表面法线，真正软化边缘与阴影；未通过的倒角/开洞补丁不能盲接。光照效果必须能在原几何上验证，后续合格倒角需H1单独真材质、UV、预算与回退。 |
| A5 P1 | **场景空气和植物**：天空、草地、树冠、远景渐层和自然阴影；原场景只调可复用规则与可用组件，不以写死一栋样板掩盖生成器问题。前中后分层及地面联系，同seed多景，明确是否真实几何。 |
| A6 P0 | **UI与世界色调协调**：原UI owner负责原创轻薄工具袋、可发现建造动作，不用换成饱和粗边框假风格；角色组用同一套视觉颜色规则。只协调视觉不在此重复UI输入任务。 |
| A7 P0 | **真实四格消融**：原几何原光/原几何新光/新几何原光/新几何新光；若新几何未通过，用合法已可用几何切片且注明。5材同色/近中远/昼暮夜实际WebGL2截图，A1/B/A2可逆，像素变化不代替视觉评价；提交正反例、CPU和真实资源成本、实际链接/GL状态。 |
| A8 P0 | **用户视觉验收**：固定3个真实构图（街景远景/低角度木屋墙瓦/近景材质），在相同镜头、同种子和白天条件对比原图和两候选。视觉主体有暖冷体积、自然不规律、可辨材质、非过曝和非全局滤镜。玩家能实际编辑。保留原图/新图实物、用户选择后定默认；未达到审美就REVISE。 |

### B | 花枝鼠第一人称角色建模试作（原 FPS-01–05、H13/H14/H15、VW-680/681；角色试作品 P1，不冒称完整FPS）
| 切片 | 工作与真实验收 |
|---|---|
| B1 P1 | **原创轮廓与比例候选**：低多边形治愈型花枝鼠（长尾、圆耳、尖鼻、细胡须、四肢和小爪），不是通用圆球仓鼠。两种原创轮廓（略写实比例、更加柔和小巧）；保留三维体积，展示正侧背、3/4正面，灰模+着色对照。 |
| B2 P1 | **可复用实际模型**：在已有Web引擎可消费的网格/骨骼/材质资产（或程序化同等真实几何）；明确顶点/三角/关节/材质统计、坐标轴、局部原点和尺寸参数，不用只有2D图片/占位。所有部位有独立合理体积，尾巴衔接正确，耳、脚和须不能错位；资产与代码原创。 |
| B3 P1 | **低多边形手绘表面**：奶油/柔棕/浅灰的有限调色（可自选原创建议），暖光冷影、柔和耳内与毛色分层、少量稳定手绘细节不过度写实。使用与A共享默认光照原则，没做完A前可在相同原真实预览渲染，不创建第二种引擎。 |
| B4 P1 | **第一人称可见小爪**：真实角色视角下屏幕边缘可见自然前爪（空手/开始按左拖建造/释放/取消的原创轻量动作），不遮准星、建造柄和场景。角色身体/头不阻挡相机或穿镜，外部3/4相机可检查看到整只小鼠。视图手部是同一角色的表现层，不是第二套玩法。 |
| B5 P1 | **基础自然动作**：呼吸/眨眼/行走/尾巴轻摆/简单建造反馈；状态切换连续，无急速抖动，不要求此轮战斗、复杂AI、骨骼破坏。低负担动画与静态同源，展示几个方向的真实WebGL2动效录像。 |
| B6 P1 | **首人称操作兼容试装**：行走WASD/鼠标看向、Tab释放光标进入建造、右键临时看向、左拖保持有效草稿和世界源、切回后实际角色预览；摄像机高度参数化、避免近裁切/地面穿透。鸟瞰和第一人称共享真实建造源，未具备完整FPS导航只标角色预览及接口，绝不假装完成。 |
| B7 P2 | **真实交付与验收**：实际可运行同一场景HTML/独立角色检视入口，正侧背/低角度图+短操作录像；可逆patch、资产源、真实三角/资源、源坐标和兼容证据，0GL/page外联，原558回归与至少8正12反、联合6正8反。有意不完整先诚实标WAIT。 |

两条独立可并行，H7/H8画风不再只改夜间高光；主人明确“直接点进行”，不为了研究拖延交出实际样片。角色不硬塞进当前正式主线、不让开发模型误以为已完整第一人称。真实建造体验P0仍沿原任务，不用角色替代。用户可以先在真实场景里挑偏好的画风和角色轮廓，再由原owner迭代；最终独立Sol验收，满足后Astra才做同一玩家版本合装。

## 15:55 B34-FIX-V3 独验（同一原owner）与A4真实接入前置
[独验及原件](https://github.com/handlast/vector-world/blob/0102f05914e637703b7de7bcd4d31b0aaf24dc7e/reviewed-receipts/helium-20261230-1554-b34fix-v3/INDEPENDENT.md)。6件27221B，5声明patch SHA一致，a924578e→fbdb9a5dd3874b118268dde7b49197b29a6b645c→原→再正，Node24原/新联合230/230，真实probe重复一致。仍未接app/bake/CITY_FS。累计99含返工，15完整门未勾，实际唯一复现b80bae64。
- H1/H3 P0 **LIMITED_PREP**：三类真木主面各24/24同世界坐标UV与真实aSem一致、max1.703e-7m；44tri体积.06642012≤.0672，原色，零量同引用/父168真实三角。上轮错误2.244m已修，不重复做算法。直接给A4原美术/实际几何owner接**真实 current b80bae64**材质烘焙入口做受控窄倒角：正量真实选择/源ID/玻璃组/六属性、零量原始旁路、源破坏接口不丢、资源预算/p50；真实A/B/A、旧新几何×旧新光四格/近远材质，不用假geometry map。真实颜色/端纹/种子实际渲染并保原558。H1前置不是整关通过，先Helium实际消融再Sol验、Astra合格择优。 
- H10 P1 **REVISE**：5真实分片seed现全等，但16子件实际只有14唯一几何ID，r0c2/r0c4各重复。保持材料来源seed与不同真实几何ID独立（同源稳定噪声但unique子件、memberAt/childAt真实映射），验证真实切后select/undo/局部dirty/glass组、留存UV，拒绝部分深度/倾斜未支持区域如实WAIT。
- H11 P1 **REVISE**：单开墙现拒rev1；三次重复同一真实墙ID仍closed2D=true写rev2；两组相距20m真实4×4闭环错误输出24.5×4.5m跨空地屋顶rev8→9。需要图唯一边、连通单闭环、无重复/分支/自交及多环正确分别处理或拒，真实墙轮廓/屋顶接触、合法屋顶可编辑和一次撤销，不能全球AABB。 
- H12 P1 **LIMITED_PREP**：矛盾有限yaw拒正确、默认solid和NaN门槛保，五族存在；可给原H12真实连接/轨迹关系前置，只允许依权威validator真实消费、actual derive/bake/存档和一次事务，不能复制第二状态。
用户最新两条成果线A原日系手绘三渲二、B第一人称花枝鼠模型/实际图优先，轨迹生长/自动拟合P0保持；H1真实倒角只作为A4合格前置，未真实合格H10/H11不可混合，原号和原owner，不新建分支、不动产品main。

### 16:20 B34-FIX-V4 独验与精准返工（原号不变）
[真实独验证据](https://github.com/handlast/vector-world/blob/88f27461212590854b1dd84fec804549d8657a46/reviewed-receipts/helium-20261230-1620-b34fix-v4/INDEPENDENT.md)：5原件17,919B，4声明SHA匹配，V3→bbaaeed8→V3→B，独立Node24所选212/212，无失败/跳过。累计103补丁含返修，不等于玩家验收。当前唯一实际复现源码b80bae644、产品main不动。
- **H10 P1 LIMITED_PREP**：真14木条裁后16件16唯一ID、192真实三角，5切片seed全部保持原值，部分深度/倾斜切拒、远深度0改保留。只交原H10实际消费者接线：同一次真实开洞与撤销、真实子ID选择/局部dirty、实际局部UV保持、重复开洞、五族及玻璃组；多次开洞与原用户轨迹联动，不重复已过唯一ID或种子算法。无真实app、浏览器验收，未勾整关。
- **H11 P1 REVISE**：此前重复墙ID和双不连通闭环均正确拒绝零写；真4×4正环通过。但真实四墙蝴蝶结路径[(0,0),(4,4),(0,4),(4,0)]自交仍写rev4→5；真实6墙L形仍输出4.5×4.5全球矩形覆盖缺角；旋转菱形输出6.4414×6.4414轴对齐屋顶而非旋转轮廓。必须从连通图获得有序简单闭合轮廓，非相邻线段相交、零面积、重复/近重合拒绝；不支持的轮廓如实零写拒绝；合法旋转矩形实际屋顶跟随，L形复用既有真实生成器或标WAIT，逐面接触，不以高度/AABB重叠冒充，保一次撤销。参考CGAL官方[简单多边形判定](https://doc.cgal.org/latest/Polygon/group__PkgPolygon2Functions.html)、[直骨架与轮廓偏移](https://doc.cgal.org/6.1.4/Straight_skeleton_2/index.html)（只学习算法约束，不新增依赖）。8正12反及真实两组对照，保原回归，Helium先消融再Sol。
- A画风/B花枝鼠原15切片仍优先；本件仅几何前置，无真实绘图/角色交付，不抢已领路线，不新建分支，不扩任务号。

### 16:32 VW-613/680/H13 轨迹自动拟合首批独验（P0 原owner）
[证据](https://github.com/handlast/vector-world/blob/c006b436ee3ea2507d9ef2230afbf4dd126aebe5/reviewed-receipts/helium-20261230-1632-stroke-fit/INDEPENDENT.md)：4原件43,242B，3SHA准确，bbaaeed8→5a3ccee1→原→再正，Node24 24/24。真实planGesture/ManualPartTransactionPort/材质消费者与b80bae644实际源码相同；5种9/24/25/81/161采样4m圈均生成64段实体墙/768三角/一笔rev1及撤销0剩余，LIMITED_PREP保住拟合核心，非玩家入口完成。
**原H13/613/680/VW-UI-04 P0继续返工，具体证据：**
1. 原始轨迹[0,0]→[5,0]→[3,0]被错误当直线，实际生成4.936m到点而松手在3m（偏1.936m），两圈重叠被压一圈甚至提交51件；先校验全部原始轨迹拓扑和方向变化，拒绝无意回走、交叉、重绘，若明确是拖回缩长度则按实际起止点，不可偷换。拟合前后保持意图及真实提交一致。
2. 4m半径352°开弧被吸合为整圈，关闭约0.558m缺口；建议可以自动出现，但实际虚影明确显示开/闭切换，允许保持平滑开弧不强迫折线，松手只提交确认所见；迟滞随样本数变化稳定，24→25采样半径/端点突变2.26/2.21cm纳入连续性门禁，小0.2m圆落成折线，尺度化转角阈值或公开可用最小半径，禁止假声称全尺寸。
3. 同4m圆砖墙实际BOARD_BUDGET_EXCEEDED, rev0（真实木墙可建）。先使用真实材质子件成本评估与曲线误差自适应细分，合法预算内曲线实际成形；无法实现明确红虚影、零写，不能靠绕限或把砖变为色块。无效NaN配置被接受，maxAbsCoordM=20000错误容许10001m；配置有限域和硬上限不可覆盖，输出点/最短段/量化再检查。
4. 真玩家入口接入，逐帧显示轨迹→拟合虚影→随笔生长→自动可忽略真实接触建议→同一来源单提交，WASD并行、FPS Tab建造/右键观察暂停采样、取消/松手/失焦真实事件；嘴上不称完成。正反例8/12、联合6/8、旧回归558保留，前置先由Helium实际消融；Sol独立软件WebGL2+真用户验证后Astra择优封装。参考[Taubin 1991 原始论文](https://research.ibm.com/publications/estimation-of-planar-curves-surfaces-and-nonplanar-space-curves-defined-by-implicit-equations-with-applications-to-edge-and-range-image-segmentation)（几何拟合不等于意图）、既有[PaleoSketch 原文](https://www.cs.ucf.edu/courses/cap6105/fall2015/readings/paulson.pdf)（单圈总转向约2π、多个解释可选择）。无新增编号或新分支；A三渲二画面/B花枝鼠并行，不抢其owner。累计106补丁含返工，15核心关未勾。

### 16:50 补充真实开发者参考（仅供 A/B 原工作包直接出图，不另领任务）
已核对公开一手原文，当前现有README/TODO/priority及原批次未见以下条目。只借方法，原创美术、模型、图标、代码不得复刻素材。
- **Adam Robinson-Yu, 2021-08-05, A Short Hike 开发者自述**（[原文](https://blog.playstation.com/2021/08/05/crafting-a-tiny-open-world-a-look-behind-the-scenes-at-the-creation-of-a-short-hike/)）：低像素的目标首先是实际游玩时清晰，配合统一的平面式光照和柔轮廓，不是简单缩低分辨率。A1/A3/A6/B1/B3原owner追加验收：同场景原始分辨率与低像素角色渲染各一张/短运动序列；花枝鼠耳、鼻、长尾和爪在实际近/中景辨识，不使用全屏像素化来掩盖建筑材质或遮挡UI；原始操作热区及字体仍清晰。适用其阅读性方法，不照搬画风或复刻动物。
- **Unity 对Shedworks开发团队的2022-07-12 Sable案例**（[原文](https://unity.com/resources/shedworks-sable-modular-design-approach)）：团队用可复用模块、手绘纹理与色彩塑造统一的情绪，用噪声辅助生成环境；不是靠逐栋手工样板。A1/A2/A3/A5原owner追加：同三组真实种子、晴日同机位与角色近景，用统一色调键/材料局部稳定变化/真实光影比对；昼间画面必须可见差别，保持五材相互辨识、低饱和背景与受控焦点，不能全景贴统一色滤镜。只借模块统一、可读性与色彩组织，不搬Sable线稿或资产。
- **Three.js 官方 Layers API**（[原文](https://threejs.org/docs/pages/Layers.html)）：按摄像机与对象共有图层控制可见性。B4/B6原owner可在现有Three.js场景用专用角色可见层隔离第一人称小爪与身体，同时保真实世界摄像机/拾取；如需独立前景渲染只作为渲染层，不是第二套场景状态。用黑白测试几何/前景角色正反例验证不遮挡建造准星、不误入世界选取/可建宿主、切到第三/鸟瞰能检视全身，切回不改任何建筑ID或历史；真实WebGL2正反例、资源成本，必要时诚实WAIT。不得建一个假FPS壳。
不新建编号、不多建工具、无实图不验画风。A/B依既有15切片推进；本轮研究支持原owner实际渲染，不重复派、未宣称成果已做。

### 16:50 H13 R2独验：弧形砖墙真正能建，回拖仍阻塞（原P0）
[独立证据](https://github.com/handlast/vector-world/blob/2cf257c49e2234569d62f1752b23a3a916bdb177/reviewed-receipts/helium-20261230-1650-stroke-r2/INDEPENDENT.md)，5原件40314B、4SHA、5a3ccee1→53ead0e9→原→再正，Node24 48/48。原有效前置保留，无新编号。
- **闭合及自适应细分 LIMITED_PREP**：实测4m半径缺口.558/.9m默认保留、显式不开闭.1m亦保留；22/23段真实砖墙已经能过现有真实planGesture并写单笔rev1：.558/.9的2m墙594真实子件7128三角、2.4m墙660子7920三角；.1的2.4m墙690子8280三角。原64段超限已由几何细分解决，不再重复做该算法。样线与声明真实端点仍偏1.3–1.4mm，需在精确接合/释放点保留真实端点，不能把元数据当实测。保留开/闭可选和同源几何。
- **预算 REVISE**：该helper并非精确砖数（同2m弧2530估计 vs 594真实，8m×2.4m直墙864估计 vs 175真实），默认假上限1200将拒合法曲线；报告放宽到4000只是测试，不能放宽实际板1024/预览256，也不能改真实砖为假纹理。原material consumer的真实配方/烘焙计算为唯一权威；含存量、预览LOD与最终一致形状，允许有控制的预览简化；真实超限零写且明确红虚影。实际墙段逐项child/tri误差0及高占用板、五材质对比，避免虚构新预算工具。
- **回拖 REVISE**：密采0→1→…5→3正确缩到3m；稀采0→5→3仍写4.936m（偏1.936m）。真实前进1m圆81采样误撤39次，只剩3点并被真实consumer拒绝；双圈吞至3点误成直墙，距释放点0.167m；靠近旧点正常继续画也被删。必须检测沿尾段实际反向投影及持续反向，包含仅两点和落在段内的快回拖，不按距离删除正常前进曲线；保持起止点、原始拓扑、快/慢/交叉/闭圈/回走的明确手势、撤回迟滞索引。0→5→3、1m圈81采样、双圈、近邻交叉必重跑；实际输入接线不是孤立helper。
- **硬限制 REVISE**：NaN config通过、maxAbsCoordM20000错放10001m，closeGapMaxM1/ratio.28等覆盖所谓硬闭合阈值封.9m门洞。配置有限且硬限不能覆盖；只有真实用户主动确认闭合才可改变有意缺口，合规空间内一次事务。H13保原8正12反/联合6正8反/558回归，真生长动画、开口、自动接合、鼠标WASD/第一人称、真实画面尚未实现，不勾门。A/B原美术与花枝鼠独立继续；不扩分支；不动main。累计110补丁含返修。

### 17:20 H13/UI-04 原始输入与预测显示分离（两项一手参考，仅原返工增量）
- [W3C Pointer Events Level 3](https://www.w3.org/TR/pointerevents3/) §4.2.5–7、§10：浏览器可能合并多次快速移动，原始子事件可恢复中间转折；预测点只适合临时显示。鼠标多键同时按住时 pointerup 不一定对应每个按键松开。**原H13/613/680/UI-04验收增补**：在现有 stroke_input 与 app 的唯一输入入口，能力检测 getCoalescedEvents()，按真实活动pointerId/时间顺序消费，每批只一次拟合/渲染，缺API或空列表回退当前真实移动及最终抬起，不能同时重复消费 rawupdate 与 move。快速0→5→3、长按左键再按右观察、先松左仍按右及相反次序，检查 buttons 位与明确状态变化，不等所有键松开；真正取消/失焦/捕获丢失不写。真实相机在WASD移动/右键观察时不得用未来相机回投早期点造成漂移，不能获得可靠时点则仅用最终真实投影且明确降级。若选择预测虚影，预测只用于可丢弃展示，下一真实事件清空，不进预算/吸附/接合/账本或最终几何。实际软件浏览器快慢拖、左右按键交错、API缺失/空合并、突发帧延迟和最后松手必须分别记录真事件与源写数。此项是便于查漏的验收设计，不声称本版已经使用API或验证真实设备。
- Wobbrock、Wilson、Li，UIST 2007，[Gestures without libraries, toolkits or training: A $1 recognizer for user interface prototypes](https://depts.washington.edu/acelab/proj/dollar/index.html)；[作者公开伪代码](https://depts.washington.edu/acelab/proj/dollar/dollar.pdf) 按路径弧长重采样来降低速度、采样量差异。仅借等距采样思路，不移植其模板缩放/旋转归一化（我们真实世界尺寸方向和端点不可改），也不忽略时间顺序。**原回拖返工**：原始时序轨迹保留给尾段反向判断，拟合另一份按米均匀采样但保留转折、原起止点与显式开闭；对同一1m半径前进圆、0→5→3稀/密回拖、两圈与近邻交叉使用不均匀快慢点、重复点、丢帧；对照实际消费者真实端点/闭合意图/材料成本/单笔undo。预算直接用现有真实材料配方而非另造估算规则。测试明确区别实测浏览器事件和人为轨迹，真实人手仍WAIT。两参考只帮助已领取H13修复，不另起算法或新增VW号，不改变原验收状态。

### 17:27 H13 R3 回件独验（P0 原owner继续，保有效修复）
[独立可复验档案](https://github.com/handlast/vector-world/blob/e63588bf2de28ec08e92719fdf7514cc058b86b4/reviewed-receipts/helium-20261230-1723-stroke-r3/INDEPENDENT.md)：4原件49294B/3 SHA均一致，R1/R2档案及真实消费者依赖子集重建；72/72 Node24复过、子集正逆再正，完整精确树53ead0e9→a25b6e0d尚未复建（旧本地工作区不可见）；无实际入口修改。实测两次完全相同。累计113补丁含返修，15核心未勾。
- LIMITED_PREP：真实1m半径81点圆误撤39→0，26实体木墙/312tri/rev1；稀和密0→5→3实际释放位置精确3m、一笔提交1件。近旧点交叉不再误撤，真实consumer SELF_INTERSECTION rev0。真实砖预算改用实际生成器，0.2/1/3/5/8m×2.4m预算=真实10/30/70/115/175子件；4m弧2m高/.558或.9间隙594真实子件、.1开弧621，保实际能力，勿重复算法。预算需计入已有存量、真实1024和预览256、避免在每次指针移动复制整套几何开销（候选独验单次弧约数十ms）；预览/正式同源预算，超限明确红色零写，不能假用贴图。
- REVISE：完整双圈101点不再被误撤，但仍被拟合为单圈并真实提交51件，不能把双圈静默偷换；近距离平行折回[0,0]→[5,0]→[4,.3]→[3,.3]→[2,.3]误撤3次，实际端点错.3m；[0,0]→[5,0]→[5,.2]→[4,.2]→[3,.2]不撤但拟合直线末端偏2.0011m。要求区分明确沿尾段倒退和新平行折线，必要时迟滞/可见提示，保存原始转折/圈数/端点；自动拟合不得替玩家改意图，不能支持的双圈/自交直接拒绝零写或给可确认建议。以上四个原样回放+真实consumer；保持此前已通圆/快速回拖和8正12反/联合6正8反。
- REVISE：R3未改fit配置硬边界，NaN配置仍接受、maxAbsCoordM=20000可拟合10001m、closeGapMaxM1/ratio.28封.9m；NaN backwardCosThreshold又让5→3偏1.936m。session坐标覆盖导致10001点进入active，之后fit才抛出异常，污染草稿。全部有限/固定硬域检查应在改草稿之前，失败原active/fit/历史不变。原输入真实捕获、左右键交错、预览生长/连接、鼠标和WASD/第一人称、实际软件WebGL2和玩家实测仍WAIT，按17:20两份参考落地。原任务H13/613/680/UI-04续做，不增号/分支，不碰main，唯一真实复现b80bae644不替换。A三渲二/B花枝鼠仍并行，不抢owner。

### 12月30日17:50｜H13原P0返修：轨迹顺序、真实转折与圈数（R3证据驱动）
- **先识别转折再拟合**：Wolin, Eoff & Hammond (2008), [ShortStraw: A Simple and Effective Corner Finder for Polylines](https://www.cs.ucf.edu/courses/cap6105/fall2011/readings/Wolin_Eoff_Hammond_SBIM08.pdf)，Eurographics SBIM，§3。利用等距样本的局部窗口两端距离与分段共线性辅助定位转折。我们的适配仅作候选提示：原始时序点保留、真实世界米尺度；不能用固定窗口吞掉短边，也不能把连续小圆强制折角。R3 两个平行回折实测（0→5→4,.3→3,.3→2,.3；0→5→5,.2→4,.2→3,.2）分别误删与误拟合，需在尾段撤回前保留明显侧向偏移/新转折，单纯共线反向仍缩短。按原样、镜像/旋转、0.02–0.30m间距、慢/快/稀疏采样，记录消费者端点、转角及墙体实际几何；无法辨认时保守显示建议，不暗删。原 H13/VW-613/680/UI-04，复用现有 stroke_input/fit/planGesture，勿另开算法模块或领新任务。
- **圈数先验**：Jeff Erickson (2023), [Winding Numbers, computational topology lecture notes](https://jeffe.cs.illinois.edu/teaching/comptop/2023/notes/02-winding-number.html)。对明确闭合且中心不在轨迹上的候选，沿有序原路径累计绕中心的带符号转角或有向射线交叉；单圈±1，双圈同向±2。用于阻止R3把双圈静默变一圈，不用它判断开放路径是否应该封闭，也不能只用净圈数（正反两圈会抵消，八字与多中心需交叉/分段另验）。正反例：原1m圆、双圈101点、反向圈、正反两圈、八字、352°及有意门隙、中心落在边上的退化输入。不能支持重复/相交几何就明确红色拒绝、零事务；须保原有效1圈和真实间隙，不强制闭合。
- **独立验收顺序敏感**：CGAL 开发者 (2025-12-31), [New in CGAL: Computation of Fréchet Distance in Any Dimension](https://www.cgal.org/2025/12/31/Frechet_distance/)；[算法手册](https://doc.cgal.org/6.1.3/Frechet_distance/index.html)。有序曲线路径距离能识别仅看覆盖范围时不可见的前后折返、重复绕圈。只用于离线诊断/对比，不引入C++依赖到JS玩家入口，不每帧运行全量精确距离，也不能代替圈数/真实端点/有意缺口与硬域验收；先在真实原路径与拟合输出上分别量化顺序误差，再经过真实planGesture/账本/烘焙。测试拟合输出与原轨迹同点集合但不同顺序、同直线正逆、双圈和单圈及两个R3平行折回。用等弧长离线采样并报告误差来源；任何简化阈值明确单位/适用范围，不能吞掉用户刻意新段。保留当前已通过真实预算与快回拖、现行严格正反例/回归。
本次三份一手参考只补现有返工的算法选择与可验边界（未宣称已经编码、未新增任务/分支/升状态；全库历史来源未完整去重不更新总数）。用户真实画风/花枝鼠工作保持独立；产品main不动。

### 12月30日18:20｜A1/A2/A3/A5/A7、B3 原艺术owner的3个开发者实例（非新任务）
当前实际问题不变：用户认为昼景画风没有显著改变；先前 H7/H8 真实 shader 灯源关闭仍有固定 paintedSurface 填色，避免把固定冷暖染色称为真实光照。以下只给已有A/B成果线具体选型，不拖延出图、不重复开发。
- Mitchell, Francke, Eng (Valve, 2007), [Illustrative Rendering in Team Fortress 2](https://cdn.steamstatic.com/apps/valve/2007/NPAR07_IllustrativeRenderingInTeamFortress2.pdf)，§5、Fig.6–7：对漫反射光照响应作可控色彩映射，保留形体光照而在明暗交界压紧过渡，用独立环境补光让物体扎根。**A2/A7 借用原则**：真实CITY_FS/手建相同消费路径以宏观几何朝向与真实光源控制2–3柔阶，材料低频笔触不参与硬明暗分段；太阳贡献与天空/接触项分开，真实太阳禁用后该贡献归零、环境仍可见；太阳改变角度，墙顶/侧/背光阶与实际遮挡对应、不是只换整体颜色。先5材同底色/同相机作原光、新光、仅环境、仅太阳对照，提交实际图和采样；色阶需在正常光照下看得出体积，不能为配色牺牲真实阴影。仅参考通用美术技法，不移植游戏视觉资产或其他玩法。
- Junya C. Motomura (Arc System Works, GDC 2015), [GuiltyGearXrd's Art Style: The X Factor Between 2D and 3D](https://media.gdcvault.com/gdc2015/presentations/Motomura_Junya_GuiltyGearXrd.pdf)，slides 16–22：着色朝向的艺术控制、顶点属性、明/暗两套配色与清爽低噪线条。**A3/B3**：花枝鼠皮毛、耳朵、鼻尖、小爪各自明暗配色与稳定视觉法线，不能仅全局乘暗色；原创正侧背、低视角、旋转与昼/暮实际检视，剔除微法线条带、暗侧仍辨认头部轮廓。建筑仍保真实几何/法线/拾取/碰撞，绘画法线若采用必须是单独展示属性；不照搬该作品逐角色固定灯、造型或动作，不使真实可变太阳失效，不追求高面数。
- Jane Ng (Campo Santo, GDC China 2015), [The Art of Firewatch](https://media.gdcvault.com/gdcchina15/slides/Ng_Jane_Art%20of%20Firewatch_EN.pdf)，dynamic lighting / Stylistic Fog 部分：以距离驱动的色彩渐层加强森林前中远分离，动态照明协调色彩。**A5/A7**：仅在真实现有场景利用现有深度/距离与已有雾入口试原创柔和渐层（不靠全屏染色），保前景砖缝、木柱、轮廓、手建虚影和可选构件清楚。远层降低饱和/对比、暖光冷影随天气配置协调，第一人称转头/移动时层次连续；同一真实seed三机位分别无雾与新雾，近/中/远采样、相机转动、日暮切换和旧A1/A2像素一致性；玻璃/天空无不合理双重雾。远景优化不写死场景、不改源几何或UI深度，视觉收益由实际截图+用户评判。
三份直接开发者资料只补 A/B 原owner 实际视觉试验，以真实现有候选 b80bae644 重建、原8正12反/联合6正8反/558回归及四格消融不变；若已有实现则仅对照证据查漏，不新增VW、分支、正式状态，不更新未完全核历史去重的来源统计。不把研究/参考图片当实际新画风、角色或已验通过。产品main不动。

## 12月30日18:23｜用户最新优先级：先接第一人称实际试手感
用户明确“优先接入第一人称试试手感”。**原 B6/FPS-01–05、VW-680/613/H13 的可玩窄切片提升为 P0 体验门禁**，不等待花枝鼠模型/大规模画风完工；不更改正式VW编号或旧任务领取历史。原角色owner继续 B1–5/B7 原创实际模型与动作，艺术owner A1–8 并行。为避免同一 app/index 竞争，当前优先用已实际独验的 b80bae644 UI/WASD 基线做独立第一人称试玩接线；云 Sol Standard 单批负责这一窄切片（不占6.3 Astra战略整合，不合未验 Helium 新补丁），Helium 原 B6 仅做接口兼容预检/反例及后续独立消融，不再重复实现首轮相机；若已有在途B6代码保持独立原件，勿盲并入或重复派。后续正式联合仍执行 Helium 前置消融、Sol 真入口独验、再择优Astra。
- 在实际现有HTML里让用户可试：可切第一人称及返回已有鸟瞰，WASD 按镜头水平朝向移动，鼠标转头、可配置速度/眼高，低头向实际地面绘制；Tab进入/退出自由光标建造，WASD仍有效，左键拖墙/路径真现有消费者，不假实现完整智能拟合；右键暂看时不抢左笔划，恢复后真实重新投影。若指针锁失败有明确替代控制、Esc/失焦安全，实际本地file HTML可用；第一人称先视觉/操作试验，完整角色、地形碰撞、硬件与真人试验未验即WAIT。
- 建造、选中、删除、移/旋转、撤销等仍复用既有真实来源、账本、材质，不造第二世界；切视角保持场景、编辑状态和历史，已有效俯视完全不退化。记录实际前后帧、不写入的切换/取消、真实左键笔划单次提交和一次撤销、WASD同时拖、右键观察、延迟/失焦恢复、不同相机高度及第一人称返回；原558 Node及新具有意义8正12反、联合6正8反、真实软件WebGL2桌面/至少模拟触屏、不把模拟称真实人手。只交可逆可运行预览，产品main不动、不新分支，独立核证后让用户亲自试手感。

## 12月30日18:27｜第一人称前置 P0/P1/P2 已挂（6/4/2）与 R4 独验
[12项并行前置/消融（复用原VW/FPS/H13编号）](batches/helium-fps-p012-prerequisites-20261230-1827.md)，原B6仅真实测试及边界，Sol Standard狭义第一人称正在实际接入，不重复主入口/分支；A/B其他任务继续。用户要求仍整理P012，后续研究依实际待办。
R4 [独立证据](https://github.com/handlast/vector-world/blob/04c9558709553c188e7d5dccbd84e243cd38f5f6/reviewed-receipts/helium-20261230-1824-stroke-r4/INDEPENDENT.md)：6件43886B、5 SHA、88/88 Node24，真实受影响子集31cd912f→f007b788→原→再正（完整申报树仍WAIT）。双圈真实0写（R3错误51件）、.2/.3平行真3墙且端点零偏，NaN/越硬域/恶意放宽闭合正确拒；保有效前置。P0原H13返工：0.04m木墙0.05–0.12m合法平行折返结果误写1件（原实可写3），410–720度rejected预算却OK，重复rawTrace max4→7、字符串false仍真，精准复测见档案。累计118个补丁含返修，15核心完整门仍未勾；未接实际玩家输入，不合主线，产品main不动。

### 18:30｜两份同基线R4并行候选，已择优防重复
[第二份三patch原件与独验](https://github.com/handlast/vector-world/blob/b218ccda129734b1f6ca57945824412a45b20c8b/reviewed-receipts/helium-20261230-1828-stroke-r4-alternative/INDEPENDENT.md)：4件27,794B、3SHA、94/94，受影响子集31cd912f→e2449ea3→原→再正，真实探针重复一致；与18:23五patch**并行同R3基线**，不能先后apply。实测第二份.2m直角折回仍1件、端点偏2.001m；.2m斜回偏2.994m；NaN/10001m/强封.9m仍放过。第一份五patch同组真3件端点0、硬域正确拒，双圈0写。后续**仅第一份五patch R4作有价值修复底稿**（仍LIMITED_PREP/REVISE，不是玩家主线），第二份只归档，垂直连接腿可作为独立消融思路。不重复开发两个R4、不另领原FPSP-06/H13/613/680，不抢Sol第一人称。累计121个补丁含返修，15完整门仍未勾。产品main不动。

### 18:37｜H13-R5 独验：薄墙短步、真实拒绝与rawTrace已修；稀疏快拖仍返工
[独立可复验原件](https://github.com/handlast/vector-world/blob/ab1cc20aae64e9610ce69c1bc155f5672ff0441b/reviewed-receipts/helium-20261230-1835-stroke-r5/INDEPENDENT.md) 5件20223B、4 SHA一致；首份R4真实受影响子集f007b788→0e937d6b→原→再正（完整申报树WAIT），Node24 98/98，重复真实探针SHA72e8b0b7c0dd49f2a2825e833e8269f35daee7206e55da8bfc4c65dc9edcdee6。短步0.05–.12m薄木墙真实3件36tri端点0，圈数410–720°默认采样/预算拒，maxSamples4原收7现4、布尔/NaN/硬域/门隙非法覆盖均拒，原真实圆/快回拖/砖预算保。**LIMITED_PREP 保留已修。**仍REVISE：同样合法折返稀采[0,0]→[5,0]→[3,z]→[1,z]的z=.05/.08/.10/.12四例却误撤2次、实际1墙替代3墙/端点偏z；显式freeform实际3墙0误差，用户需清晰可见意图、默认不要按1.5m采样间距暗删；thinWallLateralGuardM=.5仍可覆盖保护。allowRejected:true可输出双圈60点预算OK972砖但真consumer拒，限定仅诊断、正式入口预算及提交都不可绕；400°真实拒也需统一反馈。既有原FPSP-06继续，不再重做已通过的短步/硬域；真实输入、库存/256预览/1024正式与每帧成本WAIT。首人称Sol独立在途，不混入未验真实入口。累计125补丁含返修、15核心未勾、产品main不动。

## 12月30日18:52｜CREATIVE-FPS-HANDFEEL-1-CHORDS 限定试玩交付
[根独立验收](https://github.com/handlast/vector-world/blob/70cbca7b93622cf82588e7b30bc76803bbb8ee25/reviewed-receipts/CREATIVE-FPS-HANDFEEL-1-20261230-1848/INDEPENDENT.md)：用户收到真实可玩HTML，base b80bae64408c29c8adb8d39c101fb9f82d9940c1→**27e92b3a65f5cc31b84a2fb2b2bb34dd2f8935aa**→base→candidate精确，原80/80、根Node579/579、独立浏览器76/76（桌面23、双键/安全14、锁5、两模拟触屏14+14、AB6），0GL/页面/外联。真实左拖+WASD、右键临时观察、松右再松左一次提交、先松左仍按右时立即取消零写，恢复可新画、一撤六缓冲；两视角跨编辑/撤销同一源。AB原鸟瞰/B鸟瞰/B回鸟瞰/反向A2的PNG SHA完全一致。HTML 1727788B SHA964013758123da92354f14d658bcb78722554160f207b60f02361cd7d25de847。新视角为限定试玩，眼高1.62m、水平10m平台、固定入场，建筑碰撞/可走真实坡地/角色/人手与GPU未验，R5智能拟合和艺术未合；保持真实源与目标。**FPSP-01/02/03/05/12 对应狭义软件浏览器已通过的子项，不重复实现，真机/完整控制仍WAIT**；FPSP-07/08下一步跟真实用户反馈，与B组角色/H15地形衔接。当前优先实际试玩反馈，15核心整体仍未勾，不改产品main。
新候选仅通过[归档](https://github.com/handlast/vector-world/tree/70cbca7b93622cf82588e7b30bc76803bbb8ee25/reviewed-receipts/CREATIVE-FPS-HANDFEEL-1-20261230-1848)的 `original/forward.patch`（35809B SHA6e6c8a1b4bc99b44274f368b6ada9c8b7493d46e296762a445382a3eb5671a90）添加至十步b80树；只复建目标候选，不从archive整条开发。**b80 是原Helium前置基线，已在途继续原基线并报告兼容；新建实际玩家入口验证才用27e92b3a，不是生产main。** 无新分支。

### 18:52｜FPSP-07/08 真实移动适配的三份官方技术参考（不迁移引擎）
当前真实源码 `first_person.mjs` 的 `tick` 只是将 x/z 限在 extent，每次移动固定 y=floorY+1.62，并非建筑碰撞或多层地面。延伸用户测试需求，而非声称该项已实现。
- [Three.js Octree 官方](https://threejs.org/docs/pages/Octree.html)：空间粗筛可查询三角面与胶囊/盒子接触；本项目优先复用现有向量几何真实子件和空间索引，不直接将所有显示三角（含幽灵/玻璃/装饰）塞入固定一次构建的Octree。FPSP-08补：实际旋转木墙、楼板、门洞、斜板的走动探针，从真实可编辑源取得候选并用实体局部面确认，移动/拆除/撤销后只更新受影响区域；真实门洞放行、墙体阻挡；视觉预览/选择柄/角色自身视图不属于承载面，粗AABB空角不当碰撞。单帧重建次数和局部性能记实。
- [Rapier 官方 Character Controller](https://www.rapier.rs/docs/user_guides/javascript/character_controller/)：区别期望移动与依据形体/障碍调整后的位移、斜坡角度与步阶高度/宽度；只学通用合同，**不引入Rapier或替换向量引擎**。合法真实斜坡应连续支持、过陡视作阻挡，台阶确认落脚面/上部净空、离地不自动跃上；取真实支承ID及子件face，以有界的小步推进/扫掠防快移越过薄板，读写相机但不改变建造源/账本，不写死具体尺寸，参数随小鼠身高实验。坡/台阶、门槛、低矮顶、隔层、平台边缘、移除支承、极低帧逐一验证实际移动；先真实CPU探针，不冒称完整玩家碰撞。
- [Godot 4.5 CharacterBody3D 官方](https://docs.godotengine.org/en/4.5/classes/class_characterbody3d.html) 区分地面/墙/天花板、下坡贴地距离及速度策略。FPSP-07/08用实际地面竖向连续性记录眼高=实支撑高度+眼高参数；近距下坡随真实三角地面，悬空/异楼层不能无条件吸上高处；相机观察/建造模式切换不重置脚底高度，WASD同时画时投影跟真实相机。先原有单平台体验作为A，B只验证合法移动和实际地形，原用户手感后再调参数。保持目前第一人称实际通过项，不重复开Sol，不改变用户暂未批准的其他玩法。三份资料只补已有FPSP07/08，未全库去重不改累计数，待下一批真前置/用户反馈。

### 19:17｜H13-R6 真消费者独验：无误撤，但细窄转折仍被拟合删除
[原件和独立证据](https://github.com/handlast/vector-world/blob/b9be2285fe8bf0c1e6e0f7500e2adffaa097c0a5/reviewed-receipts/helium-20261230-1917-stroke-r6/INDEPENDENT.md) 5件18976B/4SHA一致，真实R5受影响子集0e937d6b→49c0a6b9→原→再正，完整申报树WAIT；103/103。实际稀疏 .08/.10/.12m 三件36tri端点0；默认400–720°、allowRejected:true均拒、guard .5原子拒、原同线撤回与砖预算保持。**LIMITED_PREP保留**。**REVISE 原FPSP-06/H13/VW-613/680**：.04/.045/.05/.055/.06m合法稀疏 [0,0]→[5,0]→[3,z]→[1,z] 无误撤、四active且端点正确，但拟合静默丢转折[3,z]，真原3件36tri→拟合2件24tri；.07/.08正控。要求保真实转折/平行通道或显式零写拒绝，拟合点和真消费几何/局部轨迹偏差必须验证，不只看终点/active。maxSingleCircleSpanRad=3π绕开默认门槛，395/400/420/450°实际33采样点预算OK而consumer SELF_INTERSECTION rev0；默认390°也假预算OK。所有合法配置必须确保玩家真实采样/预算/提交一致，相交检查优先，限制诊断参数。保持本轮默认修复及显式retract/自动同线既有行为；真实输入/库存、帧预算仍WAIT，保持新实际首人称27e92...不污染。累计129独立patch含返修，30活跃切片及15核心整体未勾，产品main不动。

### 12月30日19:20｜H13-R6：保形简化不等于保终点（三份一手参考，追加原任务）
实际 R6 [消费者证据](https://github.com/handlast/vector-world/blob/b9be2285fe8bf0c1e6e0f7500e2adffaa097c0a5/reviewed-receipts/helium-20261230-1917-stroke-r6/extra.json) 确认合法薄墙的0.04–0.06m折返顶点丢失、3件变2件，终点没偏；395–450°在放宽拟合选项时可预算但真实交易拒。不是再发一套绘制工具。
- Christopher Dyken, Morten Dæhlen, Thomas Sevaldrud (2009). Simultaneous curve simplification. *Journal of Geographical Systems* 11:273–289. [DOI 10.1007/s10109-009-0078-8](https://doi.org/10.1007/s10109-009-0078-8)，[作者机构书目](https://www.sintef.no/en/publications/publication/353571/)；只核书目及作者同主题论文材料，具体工程实现以CGAL手册为依据。
- Andreas Fabri, [CGAL 6.2.1 2D Polyline Simplification](https://doc.cgal.org/latest/Polyline_simplification_2/) 官方开发者手册：删顶点先判断新线不会改变拓扑；成本可考虑附近线段间距，保存特定顶点。借思路，不引入C++依赖：现有 fallback 的局部近邻间距、墙厚和实际米制误差相结合，保留造成平行回折/相交关系、真实门缝和人工明确转角的关键点；候选简化先比较相邻和非相邻原/新段关系。不要为保点停止普通直线化。
- [GEOS TopologyPreservingSimplifier 官方API](https://libgeos.org/doxygen/classgeos_1_1simplify_1_1TopologyPreservingSimplifier.html)：简化要保有效几何和原组件，约束位移误差；它本身并不保证建筑通道宽或墙体厚度。本项目追加**双向局部路径偏差+实际实体关系**，不安装新依赖，回归：同一 .04/.045/.05/.055/.06/.07/.08m折返，旋转/镜像/不同采样密度；合法普通圆/直线简化与显式撤回正控继续。以原合法的三段几何、实际通道/侧向间隔、端点、非相邻交叠及真实交易记录为真值，端点相等不能单独过关；默认及所有可接受配置先检查交叉/开放路径合法性，再编制真实预算，若不能确定保形则保守保原轨迹或明确无写提示。记录旧/新候选消融、真实256/1024预算和帧成本，接入由已在途入口owner协调。原 H13/FPSP-06/VW-613/680 继续，不另领、不建分支、不改main；本轮查现有README/TODO/priority-index未匹配，但未核全部历史研究源，不冒称增加累计数。

### 12月30日19:50｜第一人称手感：视线稳定、可调灵敏度与角色动效（原FPSP-07/10/12）
实际已交试玩27e92b3a的[第11步原源码](https://github.com/handlast/vector-world/blob/70cbca7b93622cf82588e7b30bc76803bbb8ee25/reviewed-receipts/CREATIVE-FPS-HANDFEEL-1-20261230-1848/original/forward.patch) 显示固定 WALK_SPEED=3.6m/s、EYE_HEIGHT=1.62m、LOOK_SENSITIVITY=.003rad/px，按帧调用cameraPanDelta，视角俯仰限幅，不含自动头部抖动。尚无用户实玩反馈/角色落脚或可调眼高，故仅补原B5/FPSP-07/10/12的测试选择，不声称现有操作故障，不改已验输入路径。
- [Microsoft Game Dev Xbox Accessibility Guideline 117: Visual distractions and motion settings](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117) 官方指南：视野、水平/竖直灵敏度和非必要自动相机运动可调。对本项目的设计建议：默认平稳走动，小爪和呼吸做表现层，非必要头部晃动关闭；不要为可爱让玩家拖墙时镜头自行晃。实际不同鼠标移动量、屏宽、默认速度和俯视地面，以原副本验两个有限参数方案与现行基线；不要求给玩家再造复杂配置UI。
- [Godot 4.4 Advanced physics interpolation](https://docs.godotengine.org/en/4.4/tutorials/physics/interpolation/advanced_physics_interpolation.html) 官方开发者文档区分物理位置平滑与鼠标直接控制旋转。若后续FPSP-08真地面接入需要插值，只平滑可见相机位移，转向不刻意延迟；显示画面与真正用来构建的射线必须用同一最终视图矩阵。实际30/60/120fps或受控时序，用户键鼠同时操作、释放右键继续拖绘、停下看向和坡地/台阶过渡，记录视点坐标/投影点/时间。验收注意不跨越墙板、不因相机平滑导致虚影与落点不同、一笔一次提交/撤销原六缓冲；真人舒适度及GPU仍WAIT，现有软件测试不冒称真实手感。
仅两份新参考、原任务owner不变。现有README/TODO/priority-index未匹配上述链接，未完成全库来源去重，不报新总数；不增VW号、不复制相机、不启高级模型、不动产品main。

### 12月30日20:20｜门窗开洞和填充件是两种关系，不应把墙替换为壳（HOUSEP-02/04/07/08）
依据真实[H10 V4独验](https://github.com/handlast/vector-world/blob/88f27461212590854b1dd84fec804549d8657a46/reviewed-receipts/helium-20261230-1620-b34fix-v4/INDEPENDENT.md)：真实14木条→16件16唯一ID/192三角，5切片seed保持；独立裁切LIMITED_PREP，实际app、UV、重复洞、撤销、玻璃组仍WAIT；旧整墙adapter会填992真实空隙/玻璃组13→0。不要重写已过子片ID算法或复制新工具。
- buildingSMART IFC 4.3.2.0 [IfcRelVoidsElement](https://standards.buildingsmart.org/IFC/DEV/IFC4_3/HTML/lexical/IfcRelVoidsElement.html) 与 [IfcRelFillsElement](https://standards.buildingsmart.org/IFC/DEV/IFC4_3/HTML/lexical/IfcRelFillsElement.html)，官方工作草案（非要求遵循IFC）：区分宿主与实际开洞的几何扣除关系、开洞与独立门窗填充件关系。原H10/H14只借该数据契约：墙/洞/可选门窗三类稳定身份，以现有权威源记录宿主及局部u/v/深度和填充件，派生裁片不得另占宿主身份。删除填充件时可保空洞；取消路径创建洞必须原子撤销；移动或缩放墙时复算/显式提示不合法，不能直接把同名异层门洞套到墙上。保存/重载只从真实源与明确关系重建，不保存显示三角冒充对象，不另加第二账本。
- [Blender 4.1 Boolean Modifier 官方手册](https://docs.blender.org/manual/en/4.1/modeling/modifiers/generate/booleans.html)：布尔差集几何与材质归属分开，材质传递不同于索引替换；重叠、共面、非流形适用算法也不同。本项目不调用Blender或通用布尔，沿已有实际deriveCreativeParts/bakeSector与明确真实限定裁切；保留原材质role/seed/米制UV，不用新切面索引冒充母材。仅用当前真实五构法，测试同墙两个洞的交叠/相离、父移动/尺寸或楼层改变、玻璃框填充移除/撤销、原有木栏空隙、斜板不支持时零写；真实中心射线和保留空隙分别测、记录材料组/源ID/子ID/六缓冲、一次事务及逆向恢复，原UI预览/提交来源一致。独立测试及A/B/A后再给Astra，不把结构线稿当发布成果。
三份一手页面仅精化原HOUSEP02/04/07/08，无新VW、无重复领取；README/TODO/priority-index/ACTIVE_WORK此前未匹配该两关系/Blender布尔手册，但未核全历史不增来源统计。产品main不动，15完整门保持未勾。

## 20:50 屋顶真实边缝与覆盖前置
沿原HOUSEP09–11/VW473/479/480补[实际V4反例与Mapbox开发者参考](ACTIVE_WORK.md#12月30日2050屋顶边界与面缝的真实验收补充housep-091011)：矩形/L旋转、合法轮廓、真实檐口与共享脊、独立覆盖及网面边接合，显示可用不等于几何宿主可用。旧屋顶仍REVISE，不增工具/编号/分支，不动产品main。


## 12月30日21:14｜夜间优先执行批（所有者明确要求发任务）
已发布[18个执行切片：P0 7 / P1 8 / P2 3](./batches/helium-night-p012-playable-house-20261230-2114.md)，从现有30活跃切片及原A/B组抽取，按原ID/owner认领、已领继续追加验收、已证子项跳过。包括R6细窄转折/真实预算、第一人称真实拾取与地面/墙门接触、同一事务、门窗/屋顶实际消费、三渲二真实光材、花枝鼠、联合小屋场景。首人称重复进入固定初始坐标是实际源码可见边界，非已收到玩家故障，I-08只做可选连续性方案。原批次30项与原A/B状态不变，无新增VW，无产品main或分支变动。按依赖独立并行、已领不重派，准备完即送独验。

21:20 原I-07/A3追加[手绘局部材质细节与同机位消融](./batches/helium-night-p012-playable-house-20261230-2114.md)，保持真实木纹方向、独立砖种子、默认三渲二；未真实出图不勾。

21:50 原I-15/18追加[角色表现动作与真实建造状态隔离](./batches/helium-night-p012-playable-house-20261230-2114.md)，真实小鼠和联动动效仍待交付。

### 12月30日21:52｜H13-R7（I-01/I-02）真消费者独验、精准返工
[独立原件与复现](https://github.com/handlast/vector-world/blob/53909cc9ac630f82d644254a62215935236ad707/reviewed-receipts/helium-20261230-2152-stroke-r7/INDEPENDENT.md) 5件22,869B、4SHA一致；R6真实受影响子集49c0a6b9→ceafcb29a61ac9eccc6ffd086b067e84b32c5b6f→原→再正；独立Node24完整111项 **110 PASS / 1 FAIL**。R4-P03正反双圈安全拒绝，但旧诊断期望MULTI_LOOP_DETECTED/INFLECTION_DETECTED，实际SELF_INTERSECTION；保安全拒绝并对齐旧调用契约，不能计为全过。
- **LIMITED_PREP 保留**：原合法稀疏0.04/.045/.05/.055/.06/.07/.08m折返全四点实际3件36tri/rev1与原轨迹一致（R6五例2件），25个旋转组合真实一致；390–450默认及400–720样本/预算双拒，3π配置拒绝，真360°及旧直线、短回拖、原砖预算10/30/70/115/175与594开弧保留。
- **REVISE R8 继续原 I-01/I-02 / FPSP06 / H13 / 613/680**：输入 [0,0]→[5,0]→[3,z]→[4,-z]→[1,z]，z=.005/.01/.02m 三例真实原轨迹SELF_INTERSECTION零写，但拟合丢两点后SHARP_CORNER_DETECTED未拒、预算OK、真实际写2件24tri rev1；.03/.04/.05/.06/.08/.1/.15m负控已正确拒。**必须在简化前由实际有效轨迹判定相交，并保真实意图；不能把删掉非法段当成合法建造。** 允许用户明确缩回或可见的近闭合建议；361°轻微超绘已有意拟为整圈真实可写（原轨迹相交）；需要清晰意图和虚影对应而不是盲拒所有闭环/默默吞任意交叉。保R7合法细窄、旋转、同线、圆和预算正反例。再测真实不同采样率、镜像、局部厚度及真实消费者，失败0写；资源/帧、实际UI与真机仍WAIT。续同owner不抢别的I-03–18，无新VW号，不新增分支，不动产品main。累计133独立patch含返修、15整关未勾。

## 21:56｜Tiny Glade开发资料触发架构纠偏
[公开证据与A/B原型合同](./batches/tiny-glade-control-point-architecture-20261230-2156.md)：不再沿I01/I02机械叠阈值；原owner以当前真实入口（已有前后checkTopology）为基准，R7只保已验前置。验证可编辑控制点/曲线源→用途材质派生→真实关系→统一事务的最小真实原型；可见选择、有意闭合/撤回、原始拓扑和实际预算统一。其他I03–18不变，禁止重复领取/新分支，不动main。


22:04 [Tiny Glade原作者公开资料包](./references/tiny-glade-developer-reference-pack-20261230.md)已挂对应VW任务及夜间批次；不改变待办状态。

22:20 原控制点架构补实际局部派生/受影响身份验收，见[架构方案](batches/tiny-glade-control-point-architecture-20261230-2156.md)，不新增编号。

22:25 原控制点A/B真实入口原型开始，稳定点/边身份、采样密度、真实尺寸材料及一次事务验收，现有试版未替换。


## 12月30日22:45｜CREATIVE-CONTROL-POINT-AB 有限实际试玩候选
[20文件公开授权归档与独立验收](https://github.com/handlast/vector-world/tree/7ad2d45a49b756d2f9fcb66790c9c81917137ccb/reviewed-receipts/CREATIVE-CONTROL-POINT-AB-20261230-2238)。**最新窄实验玩家树 dbf3d3521d802af47274b6c674efe3551aa4482f**，精确第11步27e92b3a65f5cc31b84a2fb2b2bb34dd2f8935aa→正→逆→再正，根重包HTML 1801747B SHA256 3c6dd4cf0653b9b29515dd1ced1b1aa21fe33622a8456a4b2d206aaad3e8a68c，根实际Node602/602、原浏览器76/76、新控制点33/33，0 GL/页面/外联错；已交用户试玩。A为原连绘，B是可切换实验：原木/陶砖直墙、单折角的实时真实虚影、同一路径疏/密同源ID与六缓冲，确认一次事务、草稿可拖端点和转角、显式拉直/取消/撤销、第一人称与鸟瞰共用账本。原始窄交叉、闭环及361°过画零写。**LIMITED_PLAYABLE_PASS 仅本子项**，真人手感、B触屏、圆弧/多折角/闭合确认、已放整组控制点持久化、墙/路/屋顶联动与完整美术仍WAIT；15核心不勾、不以测试数量代替体验。后续Helium原I01/02、FPSP06、VW613/680只做独立数据合同和消融（固定密度无关的自适应段、真实5cm/预算、稳定点/边身份、闭合意图），既有原领取按原精确前置树完成并注明兼容；共享app/gesture/stroke_input不并发改。新实际玩家入口才从第12步树复建，先用户反馈，不新增正式VW编号、不新建branch、不动产品main。


## 12月30日22:48｜用户真实试玩否决旧放置UI：P0直接塑形（原I01/02/03、H13、VW613/633/635/636/659/680及UI-02/04/07/08）
主人实际反馈：选完构件仍是旧UI，鼠标不能直接决定范围、形状、大小、厚度。第12步 `dbf3d3521d802af47274b6c674efe3551aa4482f` 仅直墙/单折角A/B试验；不得视作交互完成。**下一用户体验为“选材质+用途 → 直接鼠标绘制和塑形 → 真实预览 → 确认建筑”**，数字表单只做可选精确输入，不是必须流程。共享app/index/stroke_input只由单一实际入口owner串行更改，Helium先独立输入/几何合同、消融与验证夹具，为真实入口联调准备，不重复领取。
- 选墙/栏后：按下设世界起点，按住拖动实时生长，拖直线、折线、弧或闭环（合法闭合显式可见，未支持拒绝）；范围/长度由真实指针和当前相机决定。不要求先打开连绘/实验/数字菜单才真正画。选地板/顶板直接拖二维范围，立柱高度及梁的端点由真实拖动确定；构件用途与材质分离，不搞固定建筑样板。
- 预览及已放件：通过贴近实际构件的小拖柄调长、宽、高、厚度与旋转/倾斜；滚轮或明确修饰操作可于草稿阶段调整厚度，避免与镜头缩放抢手势，不能仅拖数字文本。默认自由连续且可选智能建议，不强制网格；材质的实际几何、真实小爪/相机以及拾取源必须与最终提交一致。左键松开默认合法形状一次提交，显式微调可先保草稿；取消、非法预算、相交零写；WASD同时绘制、右键临时观察后恢复、单撤销保持原门禁。
- 验收真实用户路径（不只helper）：新开HTML未读说明可选材后直接画直墙、转弯、圆弧、改变长度、面积、杆高和厚度（薄木 vs 厚水泥）、拖柄旋转/缩放、直接二次编辑/移除。录真实鼠标路径和桌面/触屏界面、预览→落件同源、改尺寸时有效几何、单次提交/撤销及0写取消；在相机移动、快速松手、UI近邻、多键、超预算、无合法拾取等代表反例测试。每独立包≥8正12反、联合≥6正8反，保602 Node和109软件浏览器旧回归；真人与真机另验，不以自动脚本等同手感。不新增正式任务号/新分支/产品main变更。


## 12月30日22:48｜用户追问第一人称花枝鼠，本轮角色回升为优先（原VW-681、B1–5/I-15/FPSP09–10）
当前第12步实际玩家版本 `dbf3d3521d802af47274b6c674efe3551aa4482f` 仍是相机控制而非完整角色。旧12月28日独验：真实浏览器在隔离诊断替身能见两爪，但正常页面启动失败，第三人称切换不改变真实相机且角色出视锥。保原始几何可用部分，不重新写完整旧demo或把旧页面直接叠进新入口。
原B角色owner优先交可复用原创低多边形/低像素花枝鼠：圆耳、尖鼻、长尾、短毛手绘色块，正/侧/背/3/4真实渲染核形。独立角色模块，第一人称小爪可见但不遮中心拾取/拖柄、第三人称实际相机能观察全身，同一角色姿势/移动状态。呼吸、步态、建造一次确认/取消/撤回的局部爪部反馈不驱动世界位移、拾取或构件事务；不自动头晃。与现有首人称真实相机共享、比例/眼高明确，后续支承及碰撞仍原FPSP08。严格≥8正12反、联合≥6正8反：真实两视角、实际身体网格与材质、切换20次/快速操作/退出锁/遮挡拾取/资源释放，保602/109回归；真机/GPU/真人分列WAIT。实际玩家app只由唯一owner整合，Helium先独立前置和消融、有合格原件再Sol接入，不另开旧网页或重复B组，不新编号/分支、不动main。


## 22:51｜从“封装数量”改为肉眼可验证的玩家成果
用户明确反馈持续补丁、封装却看不见明显效果。**不再按补丁、测试数量或工具数量报告产品进度。** 三个短期验收目标：(1) 不进数字菜单，选材和构件后直接用鼠标拉出真实基本形状、厚度/尺寸、再组合；(2) 第一人称小爪与完整花枝鼠第三人称实拍和走动；(3) 同一街景、同一机位光线下能一眼辨出治愈手绘材质/体积、真实色影。一个实际可玩切片或同机位显著视觉差异才上交；如果未显著改善，只记前置/返工，旧测试用于防退化而不是玩家完成度。当前同一Sol Standard只接第1项，实际启动，原Helium B角色/A美术及接合前置独立不抢共享app。无新任务号/分支、产品main不动；用户真人验收独立于脚本。

### 直接塑形：两份新增一手参考与一个复用来源（非Tiny Glade内情）
- [SketchUp 官方 Drawing Basic Shapes](https://help.sketchup.com/en/sketchup/drawing-basic-shapes)：矩形通过鼠标空间位置直接确定长宽，精确输入仅在需要数值时使用，轴/相邻几何关系有可见提示。借操作约定，不照搬界面或网格。测试玩家选楼板后按鼠标起点拖对角，实际尺寸随世界投影连续变化，不需额外选择连绘或精确尺寸面板；可选相邻边提示，取消0写，真实合法薄木板/厚水泥台的同材质几何应真实不同。
- [Epic Unreal Engine 官方 EDrawPolygonExtrudeMode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/MeshModelingTools/EDrawPolygonExtrudeMode)：区分平面、定高与画轮廓后由鼠标决定立体高度三种交互。借这种平面范围与高度/厚度分阶段但同一草稿的设计，并非移植UE或通用布尔。我们的墙、板、柱和梁选用合适现成真实类型；鼠标拖范围，厚度可在有效草稿中直接调，尺寸拖柄跟几何而非表单；同一真实候选验证松手或显式确认才写一笔，退出或非法0写，旧相机操作与拾取保留。
- 复用历史已收录的 [SketchUp 官方 Push/Pull](https://help.sketchup.com/en/sketchup/pushing-and-pulling-shapes-3d)：鼠标针对已选择真实面增减实际深度，数值输入并非必需。与原VW635/659接口结合，记录0.04m薄木 vs 0.3m厚水泥实际顶/底/侧面、选中源与局部轴、存档回退一一对应。这里只学交互，不借其法线外推或宣称支持一般实体差集。真实旧版与候选比较从选材到首次实心墙的鼠标动作/菜单次数、预览每步画面、最终实物尺寸/六缓冲；同轨迹独立A1/B/A2，真机再验，保持已有602/109。两个新增链接当前主要清单未匹配，历史全库未核不增加累计统计，旧Push/Pull不重复计数。


22:54 所有者明确要求继续挂Helium前置：[原任务10切片执行顺序（6 P0/3 P1/1 P2）](batches/helium-night-p012-playable-house-20261230-2114.md#2254helium-并行前置仅重排当前原卡服务下一个可玩变化6-p0--3-p1--1-p2)。仅重排现有任务、先角色/美术与真正可消费的数据，独立验收后交Sol；当前Sol仅负责直接鼠标塑形共享入口，其他前置不抢文件。原编号/领取/状态不变，无新分支、不动产品main。


### 23:05｜I01/02、FPSP06、VW613/680 控制点前置复验后精准返修（LIMITED_PREP + REVISE）
保留自适应弧分段的可用前置：独立实际消费者对非均匀9/25/81/161采样、半径0.5/1/2/4的180°半圆做真实事务后，每半径分别5/7/10/13段；数量相同不等于形状字节恒定（需明确合理空间误差及局部材质身份）。现有真实第12步玩家入口 dbf3d3521d802af47274b6c674efe3551aa4482f 作为已验证对照，仍由Sol独立做直接鼠标塑形，不混入未合格曲线helper。以下是原owner下一次真实前置验收，原任务号不新增、不改变领取或产品main；外部原件原始数据本批私留等待单独归档许可。
1. **真构件合同，不是复制允许名单。** planGesture 实际5材7构法，枚举与真实创建/烘焙全部一致。检查 wood/tile/concrete/metal/glass、solid/slats/runningBond/precast/thinRibs/openFrame/glazedFrame 正控，stone/plaster、framed/plank/lattice 非法负控；引用真实校验器与构件生成器（不硬写另一张表），检查真实允许高度/厚度上界、baseY越界与非法ID等。真正发往 buildManualPartFromSpec 的字段必须为真实 origin、widthM、height、depthM、yawRad、baseY及材料/稳定身份；中心线start/end只是中间源，不能改称真实spec或通过删一个UNKNOWN_FIELD掩盖另一字段错误。正常模式不拒现有合法材质/构法。不得盲接旧新互斥的role/recipe表。
2. **闭环删点小范围真身份。** 对四点闭合方墙挨个删第0/1/2/3点，保持其余未变边的稳定ID、两个旧边应消失，新合并边分配新ID；开放/闭合插点、移动与撤销一起验。真实提交/派生子件也消费稳定ID和局部seed，不允许只在helper显示eID、实际生成仍按顺序/1、/2重新编号。源权威单一账本、不造新历史。人手可编辑形状才是最终目标。
3. **闭合意图和实时预算必须贯穿同一个事务。** 用合格360/361°明确闭合建议、正常开弧、已知窄交叉、多圈与伪造suggest_close对象。只有由真实原轨迹/有效可见草稿/版本/鼠标确认绑定的凭据可收口，诊断字段不能伪造为用户确认。实际材料的预览256/正式1024分别预算，预览失败不允许直接commit或偷偷生成未见的墙；特别测试2m砖环及已有作品。拒绝和取消0写，一次撤销完整恢复。
4. **自适应采样约束一致。** 过小弧长、不可同时满足误差和最短5cm的请求、maxSegments=1、非常低chordError、NaN/负数配置、超圈，明确拒绝或显示合法替代，不得悄悄突破上限/返回空点且OK。真实合法半圆疏密/旋转/镜像、0.04～.08m平行细转折与原安全多圈回归都要过。每独立包≥8正12有区分度反例、联合≥6正8反，旧完整回归与真实数据消费者，明确实际B闭环/身份与真人仍WAIT；不抢Sol正在改真实UI。只有能看见且可操作的圆墙、正常构法和编辑才算产品完成。


### 23:18｜用户实际操作方向的新有限试玩结果（非全部H13）
已将真实第12步 dbf3d3521d802af47274b6c674efe3551aa4482f 的普通墙板/地板选择改为桌面鼠标直接塑形：选类型材质后左键拖直墙/一折墙/轴对齐矩形楼板，按住滚轮调真实厚度，松手一次提交；可选微调后移动世界手柄改高度/长度与两角，数字表单不再必需。真实旧A相同墙工具拖动0写，而新默认入口1次真实写；新版本真实几何/最后虚影/一次撤销吻合，第一人称WASD与右键观察恢复交互保留。根独立最终树613 Node、157软件浏览器全过（旧109、新48），已将实际HTML交用户。**直墙和矩形地板子项有限可玩；等待用户真实鼠标认可，不勾整个操作或15核心**。仅水平平台/明确支持的局部平面、桌面直接建造；手机直接拖绘、圆弧/闭环/多折、全墙组永久控制点、鼠角色、明显手绘美术以及屋顶/门洞组合仍按原任务。新实际玩家源精确增量目前保留私有，等待明确公共归档授权后再更新可远端重建的第13步；所有已领取Helium前置保持原精确输入与兼容合同，不从未归档中间或产品main猜基线。只交可见玩家进步，不新增正式任务、分支或重领，不动产品main。


## 23:27｜两批具体原件授权公开、最新第13步可重建
33份文件经所有者明确批准，现有 archive/verified-tools 前进至 a5c09de95e47f220b631fa1917e75035e4a032a2，tree c285f25437af43ab1a6cc71e8d8136eb85d1f81e；33/33文件远端逐字节核对，产品main c24d267 不变、无新branch。
- [CREATIVE-DIRECT-BUILD 20份归档](https://github.com/handlast/vector-world/tree/a5c09de95e47f220b631fa1917e75035e4a032a2/reviewed-receipts/CREATIVE-DIRECT-BUILD-20261230-2310)：第13步唯一真实玩家入口 **b80d57a7c1c5455fb2b68a9362f6bf1199918f97**，由第12步 dbf3d3521d802af47274b6c674efe3551aa4482f 应用已验[forward.patch](https://github.com/handlast/vector-world/blob/a5c09de95e47f220b631fa1917e75035e4a032a2/reviewed-receipts/CREATIVE-DIRECT-BUILD-20261230-2310/forward.patch)（41401B SHA256 afc6f93dc9b755f6e754fad883f3f0c5d066ecad085efdda53e3c263570010bd），逆回同树再正精确；根重建HTML 1817097B SHA9b55b8307de744c5eb178fe6faf05fc7518b63e93310de8dace3607dbdcf9eee，613/613 Node+157/157最终软件WebGL2，已交主人。默认墙板/地板选材即拖，实际滚轮厚度、微调端点/墙高、松手一笔、一次撤销、旧FPS双键；仍限桌面直/单折墙与轴向矩形楼板，闭环曲线、真实触屏/GPU、角色、美术与人手验收未过。15核心保持未勾。正式main不动。新玩家入口验证仅按第13步重建，所有在途原Helium前置按原领取精确基线并验证兼容，不把归档整条或R2数据树当玩家源码。
- [Helium H13-CP-R2 13份原件及独验](https://github.com/handlast/vector-world/tree/a5c09de95e47f220b631fa1917e75035e4a032a2/reviewed-receipts/helium-20261230-2300-h13-cp-r2)：LIMITED_PREP/REVISE，半圆疏密实际段数一致；真实schema、闭环身份和预算仍有反例。沿23:05原I01/I02/FPSP06继续，不盲合、不作为玩家树，不重复认领。两批公开仅本次具体33文件，后续回件按独立授权范围处理。


### 23:32｜所有者手机实玩截图否决大块遮挡UI（原H13/UI-02/04/07、VW635/680，P0实际交互）
实际反馈：选中构件时居中浮动的大尺寸移动/旋转/倾斜/拆除栏、宽高厚大白框连同底部多行重复按钮严重盖住模型；希望用简约线条直接替代。**优先把截图所示的已放置构件和绘制草稿，改成贴合几何的细线、原创建造箭头、旋转/倾斜弧形、小端点；不复制参照游戏图标、布局或资产。** 仅有选择或调整意图时显示上下文交互，删除等次要动作收至明确安全位置，不常驻大块浮栏，不重复顶部/底部/物体上的动作。尺寸文本只在实际操作时短暂或小量显示。顶部设置/视角更紧凑、底部压缩原工具/材料图标行；精确数字仍作为可选深入设置，而非默认第一层。手机393×852、430×900、360×740与桌面1280×800同一机位同一模型对比，实际可见控件遮挡面积下降，拖柄不重叠/越界，视觉箭头可小但触控命中区域仍至少44px，不能缩小触控换视觉简约。
真实验收：原选中物体、预览草稿的宽/高/厚/长度、移动、水平及倾斜旋转、拆除及撤销都须实际操作（不以DOM或CSS截图替代输入）；真实构件源和六缓冲、单次提交/取消零写、WASD、右键观察、直接拖墙/地板、旧触屏选择编辑不回退。至少8正/12代表反例、联合6/8及旧613/157实际适用回归；真实软件WebGL2与用户手机实玩分列。当前唯一本次Sol实际玩家UI owner从第13步 b80d57a7c1c5455fb2b68a9362f6bf1199918f97 改装；其他Helium原前置照旧，不重复抢app/index/shader，不新VW号、不新分支、产品main不动。视觉前后同机位及可玩HTML是实际成果，完成后用户再判断，未验证整关不勾。


### 23:39｜用户同图对比：材质仍明显落后（原I06/I07、A2/A3/A4/A7/A8、H1–H8；P0视觉验收）
主人从实际截图判断材质仍有差距。结合此前参考中木板/瓦片的层次、自然边缘、体积和柔和接缝，以及现有截图中偏平整的木构件、规律纹理、色块和硬边：这是观察到的视觉差异，并非对参考游戏内部实现的断言。**不再以增加材质数量、色值或随机噪点当美术进展。** Sol当前只做线条UI，原Helium A美术owner独立先做有辨识度的真实材料/光影候选，保原领取及当前第13步精确重建源 b80d57a7c1c5455fb2b68a9362f6bf1199918f97，不抢共享玩家入口或另造渲染引擎，不复制参照图案、资产或色板。
- 木料优先：真实条/板/柱的长轴与端面分别正确、木节/纤维/刀痕少量自然变化，独立稳定ID、方向和低对比手绘笔触；可见微倒角/真实厚边、受控不同板端/缝隙暗部。拒重复横条、塑料感、贴图式假缝与每帧随机。不能因视觉小瑕疵改变真实接头尺寸、碰撞和门窗开口。
- 砖/瓦与水泥：真实错缝单元和瓦片重叠/轮廓，温和个体变色、微缺损、真实接缝投影；灰浆与水泥/漆面有粗糙度差异，边缘不过度洁净；已有薄边和真实开口不被填实。玻璃与金属保持独立光泽、清晰度和材料识别，未支持的实体形状标WAIT而非贴图冒充。
- 体积比纹理重要：同一真实几何分别旧光/新光、旧材/新材、已验证真实边缘/旧边缘做独立消融；太阳移动，暖顶斜光、冷侧阴、接触阴影与真实投影可辨，不能用恒定填色或全屏滤镜假装真实光。近景看木板/砖缝/厚度，远景不闪、不花；真实稳定来源及几何缓冲不反写。
- 最终用**同一现有场景与同机位**放一段木栏、一面砖墙、一块水泥、金属框/玻璃，旧版A和新候选B实拍对照、关闭新项生成独立A2，晴日/暖暮与第一人称近景/普通街景各验。再提供一个原木小结构的真实整体截图供用户判断，而不是只交材质格或报告。用户一眼看得出手绘体积、细节和材质差异才是验收结果；整体美术仍WAIT，至少8正12代表反例、联合6/8及真正源与适用回归，真实软件与硬件分开，无新VW号或产品main变更。


### 23:43｜用户实际第一人称看不见花枝鼠小爪：B组先交可见手部闭环
这是当前第13步已知范围缺失（实际只有相机输入），不谎称正常游戏已有角色但随机消失。所有者明确关心第一人称小鼠的手，**原VW681 / FPSP09/10 / I15(B1–5) 优先将可见双爪作为第一批交付，不用等完整第三人称全身、真地形碰撞或所有角色动作做完才给用户。** 无新的正式VW号，也不重复已领取的B组；延续原角色owner的可复用原创鼠网格设计，旧诊断曾经出现两爪但非正常启动，需从当前可启动的真实第13步 b80d57a7c1c5455fb2b68a9362f6bf1199918f97 隔离验证。
- 在实际第一人称相机视野下沿下方左右两侧显示可辨认的小鼠前爪，原创低多边形、圆润指节/短毛/低细节手绘色块，和未来第三人称身形材质同源；不是两块方块/图片HUD或人手。正常静止、走动、转头、看近地面及建造中均有适度可见性，编辑/放置的中心和新线条拖柄保持可读。不要全屏遮住画面，禁不必要头晃。
- 小爪表现层独立于真实相机/拾取/地面支承/构件账本；通过现有渲染及可见性层/明确过滤复用，第一人称关闭身体遮挡、第三人称不残留第一人称爪；移动/取消/有效松手动作纯表现不驱动世界物理，不能产生假点击或重复构件写入。正常浏览器入口而不是旧独立demo/临时替身；给实际可挂载的无外联角色模块、可复跑真浏览器截图及前置接口，当前Sol只改真实极简UI，Helium先独立模块/消融验证，准备完即交后续真实入口合装。
- 安卓竖屏模拟360×740、393×852、430×900及桌面，空地/近墙/朝地/转身、行走停步、左拖建造、滚轮厚度、交互取消、切鸟瞰再返回、资源20次释放测试；实际同机位小爪有/无对照，真实落点/ray host id、相机位置、board revision、一次提交/撤销六缓冲不变。≥8正12代表反例、联合6/8、保旧613/157（或当时最新真实累计）及GPU/真人WAIT如实。用户要的是实际可见，不把模型代码或截图报告当玩家接入完成；不新分支，不动产品main，不抢别的共享app owner。


### 23:44｜所有者新增明确体验：局部辅助网格 + 邻接自动对齐（原VW600/633/637/638、I03/I04/I11/HOUSEP13/H13）
主人希望放置构件时出现网格，方便对齐，并希望相邻构件自动对齐。**这是辅助网格和默认近邻吸附，不是恢复旧强制粗网格。** 原VW600有限屏幕阈值/迟滞、538实际端点提取、637持久连接分离等已有工具优先复用，不新造第二吸附求解器。当前Sol只改极简线条UI，Helium原I03/I04/连接建议负责独立预览/真实几何接口，后续同一个玩家入口owner接。原任务号与领取状态保留，依赖不齐如实WAIT，不推产品main，不新分支。
- 局部辅助网格只在选中建造工具/拖绘或移动草稿时于实际命中支承面显示：地面、真实楼板、合法墙面，倾斜面采用已验证局部轴或明确不支持，不能固定悬空假地面。细网格、浅线、主辅刻度控制可读性，表现尺度随相机自适应（例如近处5/10cm、远处适度稀疏，参数从实拍择优），显示网格不默认把自由坐标全量离散；允许临时关闭网格/吸附，手机明确轻量开关、桌面不抢现有WASD/旋转。退出、取消、确认后无残留，不能遮住原有极简拖柄。
- 真实近邻默认吸附：根据当前有效世界宿主、构件真实端点、边线和共面关系，候选靠近时预览自动对齐，给一条清楚的对齐线；墙续墙端、转角、相邻板共享边、柱/梁连端、同层楼板，比视觉上对齐颜色块更重要。必须用实际变换与相同版本ID、确认后真实落点和预览一致；屏幕像素阈值合理有enter/exit迟滞避免闪跳，过滤背面、跨楼层、已删除、不可见、非法碰撞/超预算；歧义明确提示，摆开即释放，玩家临时关吸附仍可任意自由偏移。默认临时吸附只动当前草稿，不自动锁死已有部件或偷偷建立持久关系；玩家明确选持久锁定才用VW637/638真实关系与一笔事务。
- 真实验收：当前第13步 b80d57a7c1c5455fb2b68a9362f6bf1199918f97 保真实鼠标绘制、自由厚度。桌面/竖屏模拟实际地面和楼板，长短墙、两板并边、墙端与柱、相邻45°/90°、俯视/第一人称、缩放后enter/exit，比较画面辅助线、真实端点残余误差、实际构件源/ID、抬手一次提交及撤销六缓冲；取消、无宿主、跨层、重叠灰区、陈旧版本、超预算、临时关闭均测试，合法自由偏移不得被强扭。至少8有意义正例/12代表反例、联合6/8，真实可见预览与实际提交同源；已有613/157旧回归保留（如新候选UI完成后二次核当轮实际回归），真手机和真人体验另列WAIT。显示线条和鼠标吸附都不算屋顶/门洞/联动全部完成。


### 23:53｜H13-CP-R3 原号实际复验：保留有限枚举修正，拒绝猜测真入口
独立真实消费者检查已确认五材七构法的枚举、四种闭环删点未受影响边ID及新合并边的逻辑修正可留前置，伪造字面量建议对象也能拒绝。必须纠正：新“真实构件Spec”必须直接传给第13步 b80d57a7c1c5455fb2b68a9362f6bf1199918f97 的实际 buildManualPartFromSpec/planGesture/board 和 bakeCreativeParts，不准只用 stub、复制字段表或自定义测试证明自己对。**35组合直接真实创建全部未通过；用实际现有构件合同实测到原因后才再发修订。若无真实源码/依赖，直接WAIT_INPUT，不再用替代程序假称全过。**
- 实际seedVal而非seed，origin为二维世界XZ中点、baseY单列；现有向量局部+X转换到世界XZ时方向为(cos(yaw), -sin(yaw))，45°端点实际输出需贴原中心线。对同一个4×4斜墙，真实宽厚0.04m的顶点到期望中心线应不超半厚度加数值容差；校验四象限/反向/不同baseY与实际35构法、真实sixBuffers。用现有生产源校验真实合法高度/厚度限值、已有seed与表面字段，不人为缩窄合同。
- 正常闭合建议必须绑定当前草稿、真实可见预览、版本和该次合法确认；WeakSet防止伪造字面量但同一真token重复确认或改ID/高度不得当新合法操作。真实砖环256预览超预算却独立1024 commit合法时必须拒绝未显示的成交或重新给出合法预览。弧分段误差和最大段数/最短5cm不可能同时满足时显式拒绝或提供可见合法替代；maxSegments=2且小误差阈值不得产出违反该约束的弧。按原I01/02复验实际旧回归、≥8正12反、实际真实消费者与可见效果，而不是继续累加不接引擎的helper。新回件原件暂私留，现有原号唯一归属、无新branch/product main变化，当前UI合装与此隔离。


### 23:53｜辅助网格与邻接对齐：3份官方文档的真实可迁移点（已附原VW600/637，不新增号）
- [Unity Grid snapping 官方手册](https://docs.unity3d.com/es/current/Manual/GridSnapping.html)：显示网格轴、密度、透明度与增量编辑设置可分别调节。应用：只在合法当前宿主面短范围画细线，网格视觉密度从近/远相机变化，但自由坐标和真实吸附阈值不能被画线密度隐性重置；切换关闭应不写板、无幽灵网格。只借独立视觉与输入参数的原则，不移植Unity。
- [SketchUp 官方 Snaps](https://help.sketchup.com/en/sketchup/snaps)：部件的吸附点与方向决定相邻对齐，靠近时先给可见线索，面/边/端点具有不同对齐含义。应用：在真实端点与面法线、局部边方向形成唯一候选，先真实ID/version和合法空间近邻，再用已有VW600屏幕进入/离开迟滞，草稿预览精确显示最终候选；不把临时对齐自动写成永久连接。支持旋转后45°墙、柱梁端、两楼板共边，跨层错位与遮挡区域不可误吸。
- [SketchUp Desktop 2024.0 开发者更新记录](https://help.sketchup.com/en/release-notes/sketchup-desktop-20240)：官方列出同平面矩形与面内边线对齐、画线利用引导线、操作中撤销及减少旋转控件遮挡。应用：同一楼板实际局部平面内矩形拖动仅识别共面合法边，2D屏幕重叠而世界高度不同强制排除；拖动过程中取消只取消本次草稿、不撤上一笔。与原用户极简UI结合，细线网格和对齐提示不挡构件或成为可拾取宿主。旧原号与引用链保持，本轮仅匹配当前主要索引未见这三个链接，未全库去重不增累计来源数。


## 12月31日00:02｜两批34份公开归档，第14步唯一真实玩家试版
所有者明确批准本次Sol UI+Helium R3具体34份文件。现有archive/verified-tools 前进至 56fb990766bda6a778aeee16ea7061308ba432b6 tree1b2681daca33887b96df7988b0833abc562212c5；34/34远端逐字节一致，产品main c24d267未动，无新分支，用户原始参考截图不公开。
- [CREATIVE-LINE-UI 22份项目源码及独验](https://github.com/handlast/vector-world/tree/56fb990766bda6a778aeee16ea7061308ba432b6/reviewed-receipts/CREATIVE-LINE-UI-20261230-2350)。第14步唯一实际玩家入口 **ee9bf7321eac1730f894f1dbf511ef675c70a6ff** 从第13步 b80d57a7c1c5455fb2b68a9362f6bf1199918f97 应用[forward.patch](https://github.com/handlast/vector-world/blob/56fb990766bda6a778aeee16ea7061308ba432b6/reviewed-receipts/CREATIVE-LINE-UI-20261230-2350/forward.patch)（45576B SHA256 3000d3ae039fdffd994fcef3a745b5feee613a006afff81bd603241bb0a2db45），正逆再正精确；根独立重建HTML1831906B SHA256 ba948a6fb1269255dd92d51d88beffe5aee39803fd9ca6d722a4d27c3b397f21，613/613 Node、224/224最终软件WebGL2检查（新增67、旧157）、0GL/页面/外联。真实393×852同机位选中柜台，浮控矩形面积由24862.5降至2904 CSS px²（非像素覆盖率），底栏158→94 CSS px，44px有效触区不缩水；拖高宽厚、移动、旋转倾斜、拆除及单撤、草稿、旧直接鼠标路径实际通过。已给主人改前改后图和实际HTML，真实用户手机/审美待复验；仅有限线条控制，辅助网格邻接自动对齐、小鼠爪、材质/美术、圆弧闭环和完整玩法仍WAIT，15核心不勾。新实际玩家入口只能按实际第14步重新建。已在途Helium前置按原指定精确树、回件注明兼容；旧第13步仅对照。
- [H13-CP-R3 12份原件及真实独验](https://github.com/handlast/vector-world/tree/56fb990766bda6a778aeee16ea7061308ba432b6/reviewed-receipts/helium-20261230-2348-h13-cp-r3)。有限5材7构法枚举与闭环删除ID修正可留；真实构件直传仍0/35、origin/seed/yaw真实接口错误、明确确认凭据可重用和真实预览预算不一致。原I01/02返修保持，要求真构件/真实消费者测试，不继续用stub冒称ready；绝不把R3树当实际玩家候选。两批仅本次授权，后续新邮件及源码包单独明确授权。


### 00:17 本轮全部前置继续挂起
[16个原号执行切片](batches/helium-night-player-prereq-20261231-0017.md)：网格/吸附、花枝鼠可见手、真实光影材质、圆弧、开洞接角、屋顶、保存、地形与五分钟验收；先P0，14步实际入口不变。小爪真实52°投影竖屏完全出界须修，网格依赖缺失，材质倒角只统计未产几何；三个回件只作有限前置，不勾待办。原件未获本批公开批准。


### 00:21｜人物必须重调
沿原R01/R02/R04追加6工序，完整低多边形花枝鼠、同源小爪前臂、镜头自适应、拾取隔离、建造动作、实际两视角闭环；[验收与三份官方技术资料](batches/helium-night-player-prereq-20261231-0017.md)。已查实际横竖屏出界，先确保可见而不挡操作；不以补丁数量判进度。

### 00:27｜默认前瞻发散（覆盖00:23误解）
12月31日00:27所有者纠正：**新派工的规划默认上一批Helium方案都已做成，从下一阶段自由发散，不需要等旧任务清仓。** 手感、画面、玩法拓展、内容增量和性能优化均可主动选重点；每半小时按一个有潜力的新方向找可靠资料/案例再具体拆题，每项标正反例数量。旧验收状态、返修、阻塞照实维护，原号续修但独立于下一轮规划。真正未交付/未合装不可勾完成；实作依赖未到就写明确假设与真实接口边界，先做独立前置，不假PASS。
[现行派工规则](HELIUM_DISPATCH_POLICY.md)。当前16切片和6人物工序测试数字保留。

## 00:50｜前瞻新增：花枝鼠住进去（不是已完成）
- [ ] 房屋从单纯搭建扩展为可用生活空间：真实通用家具锚、准星提示、坐/起身、门灯、小摆件、局部可达性、同源保存与5分钟生活联测。与旧静态家具布置/材质和原建屋任务分开；[LIFE-01–10](batches/helium-forward-living-home-20261231-0050.md)，三份官方技术资料。当前实际第14步不变，规划假设上一批完成；不等待清仓，依赖实际源码或明确WAIT。

### 00:55｜CP-R4真实第14步独验：有限进展 + 两个关键缺口
本次4patch+报告原件私下保留，4SHA匹配；A/B/A/B精确 d6c2a723ce0f66da63f2db571c8b4c5a53785c9e→ffb144c5677e8b2c6728f440191f00e34f5268df，Node24真实vendored Three 211/212（旧R4-P03正确安全拒绝、拒绝原因旧断言分歧）。第一次使用公开一键重建的实际第14步 ee9bf732 的 builder+bake，35/35直接原样通过，无手工桥，45°厚0.04m实体最大横向偏0.0200000283m。高度13/20m、厚度2.1/5、极薄/低正控已匹配；高度65及厚17均拒，但baseY501真实合法helper误拒。正常单次凭据重复确认与改ID拒；弧段数无法满足误差时拒，合法半圆5段实际误差0.02447174m。
**REVISE（C01 原号）**：砖环19段实际494子件，真实planGesture预览预算256拒，但不传estimateChildren或传-1会获合法确认；实际board执行19件 rev1。只有传真实估算器才正确拒绝。真实当前board从rev0改到rev1之后，旧token没有显式传当前rev/head仍获确认，用当前真实board commit后rev2/20件。必须让当前真实board revision/head、真正已显示的预览及真实budget来自唯一权威消费者且为必填、当下核验；拒负估算、可调用假回调或未显示的成交，不仅比较调用者可省略字段。按 [一键重建](REBUILD_PLAYER.md) 实现真入口，14步源不是私有；在真实遮挡/取消/预算/快速重放并验证零写及单步撤销前，不合装到现玩家。保已纠正的schema、误差上限及一次token子逻辑，不重启旧fitStroke R8+阈值。每次返修12正20反，全部旧真回归保留。原件未获这批公开授权，不上传源码/原附件。
### 01:20 前瞻规划（实际未完成）
- [ ] **自己建的家园有生命**：从可种花坛/容器、播种浇水、游戏日推进、真实植物生长、采收到带回家摆放；不做强迫签到/复杂农业经济。 [GARDEN-01–10](batches/helium-forward-living-garden-20261231-0120.md)，与[上一轮入住](batches/helium-forward-living-home-20261231-0050.md)相连；原自然植被/地表任务、旧15核心真实状态不变。实际接入和用户认可方可勾选。

> **01:28 真实源码阻塞已解除**：Helium R组用一键入口两次完整重建第14步；6补丁正逆、52/52通过，真实软件WebGL2双爪可见但粗大、两视角状态仍REVISE。见[原人物返工](batches/helium-night-player-prereq-20261231-0017.md)。非新玩家交付。

### 01:50 前瞻待办（实际尚未通过）
- [ ] **温柔的动态天气**：在小屋里听雨看窗外，真实遮雨、湿润的石砖/木材、轻风草花、雨后晴天、自然雨水连接花园；不改变建造手感、源与存档，晴天完全退原预设。 [WEATHER-01–10](batches/helium-forward-cozy-weather-20261231-0150.md)，依LIFE/GARDEN，原VW609等验收状态保持。


### 02:20 前瞻待办（实际未完成）
- [ ] **记录自己建成的家园**：轻量拍照取景、真实PNG输出、私人离线相册，返回建造时相机/世界/历史完全保持。[PHOTO-01–08](batches/helium-forward-photo-journal-20261231-0220.md)，沿真实视角和视觉证据端口，不复制参照UI；不重复已有VW639模板任务，前瞻假设不替代旧验收。


> 02:25 L01保四光影诊断真实开关，24帧恢复，非美术完成；L02把真实砖缝及木栏空隙填满，退回局部真实几何，实际画风/体积关仍未通过。[具体原号修复](batches/helium-night-player-prereq-20261231-0017.md)。

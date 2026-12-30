# Tiny Glade 开发者公开技术参考文档包
获取/复核：2026-12-30，北京22:04。**13条官方/开发者资料入口 + 1条明确标注的社区入口**，既有来源去重集合，不是新增14篇论文；部分原文只能索引查验，完整原创中文摘要与任务指向在本仓存档。为避免侵犯原作者版权，保留原文/演讲/作者开放PPT直链而不复制全文、付费课程、原游戏资源。无法获取原PPT字节，特标未下载；不宣称掌握闭源代码。所有后续实现原创，学习规则和交互，非抄素材。对应 [21:56控制点架构纠偏](../batches/tiny-glade-control-point-architecture-20261230-2156.md)、[此前系统研究](../batches/tiny-glade-system-study-20261228-2013.md)。

## 资料目录
|ID|资料（原文入口）|获取范围|可用于本项目的要点|
|---|---|---|---|
|TG-01|[Pounce Light｜Tiny Glade info（官方技术入口）](https://pouncelight.games/tiny-glade/info/)|已读原页|Rust、Bevy数据组件/任务调度、FMOD及自研图形。官方只列技术入口，没公开拖绘拟合或房屋生成源码。用于明确技术层次，不替换向量引擎。|
|TG-02|[Pounce Light｜Tiny Glade modding（官方技术文档）](https://pouncelight.games/tiny-glade/info/modding/)|已读原页|真实资源有米制和坐标轴规范，装饰网格可派生碰撞、图标、雪覆盖；支持有限表面材质、纹理距离过滤和稳定资源身份。该规范针对可扩展装饰，不等于整个游戏内部；不能把不支持动画/透明的Mod限制强加给我们。参考现有资源/角色/存档身份边界，原始艺术全部原创。|
|TG-03|[Anastasia Opara、Tomasz Stachowiak｜80 Level 开发者访谈（2024-05-30）](https://80.lv/articles/exclusive-tiny-glade-developers-discuss-bevy-proceduralism-publishers-cozy-games)|已读开发者访谈原页（生成管线和玩家测试部分）|不同元素需要针对性的实时生成和变形机制，交互原型多次重做；共同源与关系编排比单一万能拟合更有意义。明确这是开发者原则，不知道其具体几何算法。|
|TG-04|[Pounce Light｜Dev Diary: Chimneys & fences（2024）](https://store.steampowered.com/news/app/2198150/view/4220517501568004801)|官方搜索索引读到正文；直接页返回壳|可编辑自由墙控制点，围栏操作一致、路径形成拱；门宽适配空间。用作可编辑形状源、连接建议和真实洞口参考，具体计算未公开。|
|TG-05|[Pounce Light｜Dev Diary: Cobblestone & Stairs（2025）](https://store.steampowered.com/news/app/2198150/view/507328875549688874)|官方搜索索引读到正文；页面访问壳|楼梯开发重作生成、挂接及状态管理并经过多次原型；路面变体用手绘深度感。用于真实支承、局部关系、适配材料和受控原型，不推断楼梯或屋顶数学实现。|
|TG-06|[Tomasz Stachowiak｜Rendering Tiny Glades With Entirely Too Much Ray Marching（GPC 2024）](https://www.youtube.com/watch?v=jusWW2pPnA0)|官方站链接及会议记录、视频说明已核；未逐分钟重看|讲座涉及GPU驱动渲染、连续日照下稳定阴影、实时全局光照、水与景深。只提炼可在当前WebGL2验证的局部适用思路，非直接迁移高级图形管线。|
|TG-07|[Tomasz Stachowiak｜GPC 2024 原作者幻灯片发布](https://bsky.app/profile/h3r2tic.bsky.social/post/3lcjm5hdml22z)|已读作者发布原帖，直达PPT无法在当前网页工具下载验证|[作者原PPT（OneDrive）](https://1drv.ms/p/s!AqBt0HDa3ufriLseDF_reXAi3ck_7A)；[会议组织者入口](https://graphicsprogrammingconference.com/archive/2024/)。保留可打开的作者链接，未获取原PPT文件、不假称读过全部图页。对应TG-06。|
|TG-08|[Pounce Light｜Patch 1.11.2: camera rotation & zoom modes](https://store.steampowered.com/news/app/2198150/view/543346166601876515)|官方索引读到关键段；直接页壳|镜头支点使用中心点与中心区域方案来降低意外跳变。用于真实第一人称/鸟瞰支点体验、明确模式，不直接搬其相机UI；不要改变已验证双键及同一建造账本。|
|TG-09|[Martin Kvale / Pounce Light｜Dev Diary: The sounds of Tiny Glade（2023-11-29）](https://store.steampowered.com/news/app/2198150/view/3887232108503707091)|官方索引读到声音设计正文；直接页壳|用现实材质录音与替代拟音，反馈手感而非物理声学完全模拟。仅借声音类别、节拍和交互语义；不复制、提取或下载原游戏声音音乐。为真实一次事务只触发一次，相机观察/未确认/取消不误发声。|
|TG-10|[Anastasia Opara｜Believability in Procedural Modelling（SIGGRAPH/Houdini HIVE 2017）](https://www.sidefx.com/learn/talks/believability-in-procedural-modelling/)|已核作者及公开讲座简介（视频未逐段观看）|用有限局部规则组合复杂可信结构。属作者早期方法论，不是Tiny Glade算法说明。|
|TG-11|[Anastasia Opara｜Procedural Lake Houses Volume 3（2016-12-14）](https://www.sidefx.com/tutorials/procedural-lake-houses-volume-3/)|只读公开课程简介与章节列表；付费正文未获取|轮廓到屋顶/窗门/附属模块的关系及裁切。只用于区分形状、宿主和派生零件；未读取付费课程，不移植其代码/资产。|
|TG-12|[Pounce Light｜Dev Update: Terrain & Stairs（官方）](https://store.steampowered.com/news/app/2198150/view/3651890488940565185)|官方搜索索引可读|地形手绘与多层地形，坡度与路径形成阶梯。用于在真实可编辑地面建立合法挂接，不能把固定平台说成真实地形。|
|TG-13|[Pounce Light｜Steam官方开发日志及更新总入口](https://steamcommunity.com/app/2198150/allnews)|官方可访问的日记索引|木墙/花草/Workshop与自适应开口、材料工艺、控件及修复。复查具体版本及条目后再引用，不能把2026功能当2024实现。|
|TG-C01|[Rapunzilla｜Tiny Docs 社区资料（官方Mod文档指向）](https://hbeau.github.io/tiny-docs/)|社区公开入口已核|[Meshes Rendering](https://hbeau.github.io/tiny-docs/game-knowledge/meshes/) 为社区观察的资源属性，不是官方内部建造代码。不要反编译或利用非公开资产。|

## 任务阅读与验收对应关系
- I-01/I-02 / FPSP-06（VW-613/680）：TG-03/04/10。优先控制点源状+真实几何生成，真实合法轨迹、可见建议、撤回/释放，与R7原件实际反例对照。禁止将公开现象当作某种算法已证。
- I-03/08/09/10，VW-680/681：TG-01/02/08/12。保已验视角输入，实际近墙/支承/门洞、可见角色与拾取分离。不把装饰Mod文档当角色动画技术。
- I-04/05/11/12/13、VW-174/175/176/177/473/479/480/657：TG-03/04/05/10/11/13。真实宿主和实际轮廓，先控制点/墙/路后派生，开口和接头局部真实重算、屋顶有效边界、同一事务撤销。屋顶和切洞数学算法继续按此前已挂论文核验。
- I-06/07、A组三渲二，VW-299/306/431/434/671：TG-02/06/07/13。先分清真实光照、材质语义、微细节与实际遮挡；同机位消融、近中远。未获取的PPT需由对端正常打开原作者链接查验；不作为已验证算法。原图形owner继续。
- I-14 / VW-569/612：TG-02/03/05。资源稳定身份及关系源保存、版本/取消/恢复，使用现有权威账本，不把Mod标识实现直接移植。
- I-16/17及VW-328/329：TG-06/12/13、TG-C01（辅助）。实际树草、地表共享和资源成本，近远按真实预算，不声称美术模型已达标。
- I-18 / H14 CREATIVE-SOUND-1/FEEDBACK：TG-09；真实音效与建造反馈，不复制音频/音乐。验合法提交仅一次、撤销取消零误响、真实动效不接管世界状态。

## 使用原则
原已领取与正式状态保持；其他相同资料已存在的旧任务不再重计。Helium先按已有明确BASE真实复现并消融，不复制资料作为代码交付；Sol复验、Astra成熟方可封装。真正Tiny Glade未公开的源算法仍UNKNOWN，不能拿社区推测填空。

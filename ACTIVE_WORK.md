# 12月30日18:34｜当前活跃 P012 派工总表（以可玩小屋为目标）
原Helium真实玩家复现树 **b80bae64408c29c8adb8d39c101fb9f82d9940c1**；已交用户第一人称窄试玩 **27e92b3a65f5cc31b84a2fb2b2bb34dd2f8935aa**，后者仅新的实际试玩入口；当前在途前置照原基线。旧64199076是存档前置，旧754fd是材质前置；禁止猜基线或开新分支。Sol Standard 狭义第一人称试玩接入已完成并独验（相机/真实已有输入），待用户真人反馈，Helium先独立前置、消融，Sol负责独验，Astra成熟后择优合装；所有新代码只在精准隔离候选，不动产品main。
## 已挂与本轮重新整理
- 首批 [FPSP-01–12](batches/helium-fps-p012-prerequisites-20261230-1827.md) 已挂：P0 6/P1 4/P2 2；原 B6 相机负责独立测试，不抢正在接线的Sol。
- 本轮额外从具体未解决证据拆出 **18个可推进切片**（P0 4/P1 10/P2 4），沿原H9–15、VW编号，不是新18个VW号，也不声称对端已领取。若已经在途只附下列验收条件，禁止再领或重发同一工作。两批共30个优先切片。A1–8及B组原任务仍保持，不将其重复计入30项。目标：第一人称不仅能走，还可真正建小屋、门/屋顶/地板变化正确、修改与保存可靠，同时有用户认可画面。
- H13 最新R5已独验，短步薄墙和硬限制修复保留、稀疏快拖仍返工（下方18:37证据）。只用首份R4→R5有限证据，第二份R4归档不采用。以下独立组不依赖R5或Sol首版即可开展，待实际新入口合装再验。
## 第二批：结构闭环与实际表现（18项）
| 切片 | 级别/原任务 | 要解决的真实缺口与前置交付 |
|---|---|---|
| HOUSEP-01 | P0 H9/VW-636/637/638 | **接角原子性**：B29实际L version1/12tri后非法折返抛异常变version2/0源；真实一个账本中先validate全部接头，再 提交。已有正确L、两笔、手动undo、取消、非法折返和异楼层复测，失败原六缓冲/历史/选择保持。复用原事务，不再建第二ledger。 |
| HOUSEP-02 | P0 H10/VW-177/657/671 | **门窗真开洞消费**：V4 14木栏变16唯一残片与种子已独立通过，直接把该能力接现有材质消费合同（独立adapter/测试，暂不改app）。真实木栏、错缝砖、预制板、金属开框、玻璃开框五族各用实际源；开洞中心射线0且门外原空隙、aUv/aSem/组ID保留，不能拿整墙替代。 |
| HOUSEP-03 | P0 H7/H8/VW-299/306/431/434/671 | **白天实际灯光作用验收**：A2/A7原美术owner；之前真实shader太阳0仍有固定填色，P0-WIRE昼景零差。先复跑日间真实同相机、关太阳/移动太阳/关天空补光、真实手建遮挡；测真实明暗与接触、4格消融、女儿墙/木梁/石砖，明确直接与环境贡献，剩余方向只做真实新图，不重复A的算法。 |
| HOUSEP-04 | P0 H14/VW-569/612/636 | **复杂关系保存**：保持已验手工导出导入；对开洞/接头/屋顶关系和重复ID逐项模拟真实待接入口，持久化仅权威源/明确关系，不保存派生三角假装对象；启动或坏文件/跨版本失败时原源不变。有依赖未就绪先码schema往返/真实账本验证，禁止改Sol输入。 |
| HOUSEP-05 | P1 H9/VW-175/176/671 | **同高/楼板墙角**：先前接头在baseY3、墙却0；在真实floor host 0/.18/3m，90/45/锐角、木/砖、真geometry的3外角射线，原允许门缝保留，隔楼层无接头。只补共享局部面当前缺口，已有12tri独立接头保留。 |
| HOUSEP-06 | P1 H9/H3/VW-187/393/430/671 | **接角实际材料继承**：木/砖/水泥、不同玩家色、平移旋转后真aSem/aCol/aUv、局部纹理及ID稳定；玻璃不强装不透明接头，已有灰浆命中等过测不重做。 |
| HOUSEP-07 | P1 H10/VW-617/653/657/658 | **重复开洞和回撤**：对实际同墙合法门+两窗、边/高度/槽缝、重叠或超范围，先用V4子件裁切前置，二次裁片保稳定来源seed且几何ID唯一、真选择、单笔undo和取消不填原洞。 |
| HOUSEP-08 | P1 H10/H12/VW-174/177/657/638 | **路径真正触墙自动门**：历史50m外、楼下错孔已知；绕开、平行、擦边、跨45°实际旋转墙、真实楼板同层路径，未确认仅虚影，撤回路径恢复洞，确认后真切。先在真源/宿主probe做，不预支app。 |
| HOUSEP-09 | P1 H11/VW-473/474/477/480 | **闭环合法性**：V4四墙蝴蝶结写rev5，简单闭合矩形正控、重复/双环/缺口已通过继续保留。有序真实端点、非相邻边交叉、极短边、零面积、重复/多环边界；拒绝零写，不借AABB充当轮廓。 |
| HOUSEP-10 | P1 H11/VW-473/479/480 | **真屋顶轮廓**：V4正交L输出4.5×4.5方框、旋转菱形6.4414×6.4414 AABB。先真实旋转矩形及已支持L，按真实墙局部边界、屋脊/檐口、坡度，真三角/射线/覆盖；无正式支持的凹形拒绝，不能把占用框说成屋顶。不新编一套authoritative source。 |
| HOUSEP-11 | P1 H11/H12/VW-176/460/462/637/638 | **屋顶随局部墙改动**：真实一次改高度/旋转/删除墙，合法部分局部更新或提示人工接受，手工锁定屋顶不覆盖，非法墙不让旧合法屋顶 disappear。一次undo真实来源/关联/六缓冲恢复；不造第二roof ledger。 |
| HOUSEP-12 | P1 H12/VW-174/175/176/179/457 | **构件用途与材质分离**：H12运行砖误拒、木栏误作柱、玻璃框误作开洞；实际5材7构法、不同用途必须读源的明确类别及实际几何，不依赖角色名猜形状；原有限yaw拒不重做，45°和倾斜真实位置验证。 |
| HOUSEP-13 | P1 H12/VW-637/638/460/462 | **连接建议不绑死**：真墙端/柱/板/顶的候选位置及方向；接近/离开、上下楼、角点空处、玩家有意重叠和关闭建议，提前展示，确认才写、无关件不改；同一原账本关系ID，不写死建筑类型，独立前置不抢Sol主入口。 |
| HOUSEP-14 | P1 H14/CREATIVE-FEEDBACK-1/CREATIVE-SOUND-1 | **生长和音效实际工件合同**：已有五材有限真实音效，勿重做合成音。以真实预览/确认/取消/undo事务ID绑定逐段生长；快速拖/WASD/短停恢复/材质切换不重复发声、动画期间实际几何预览同源，非虚构完成判定。现有统一事件入口兼容probe，角色小爪由B5/FPSP-10另做。 |
| HOUSEP-15 | P2 H5/VW-299/306 | **有色近场阴影边界**：旧AABB把.06m真缝判0；复用H3局部真实距离，仅间接光项，5mm有意细缝/洞口、斜空角/跨层严格不遮；真实材质同色对照与强度0真实A2恢复；不得把近场近似当真全局投影。原A组owner验收增量。 |
| HOUSEP-16 | P2 H6/VW-424/425/503/504 | **真实合装总三角/资源**：B29 192+48=240超限、unique97,704B vs逻辑view114,984B（颜色引用别名）；按真实接头与基础几何先预留、唯一码合计，LOD降仅可选细节；A/B/A不改变可编辑源和栈。不与FPSP-11的相机/轨迹开销重复计。 |
| HOUSEP-17 | P2 H15/VW-328/329/673–679 | **建造与草木真实局部相互作用**：现有地表与真实草/树的稳定来源ID；绘路径/房屋真实投影覆盖才隐藏或移动对应草，取消/撤销完整恢复、远处草不跳色/不消失。坡地支承另由FPSP-08，当前只处理可复用自然布置。 |
| HOUSEP-18 | P2 H15/VW-178/223–227/465/469/620 | **可玩世界简场景前置**：现有生成入口3个种子同一原规则（长数字/类型分开），一块合法可编辑小坡地、可接道路与树草，提供连续实际地面、门口与可建楼板，不交固定建筑模型。真正五分钟画→长→通→盖→改留在合装后用户验；不抢地形支承或美术owner，尚无地表消费者则真实WAIT。 |

## 不再重复
- 现有手工存档可用、WASD、狭义旋转移动、真实预算计数、V4子片唯一ID与UV倒角有效核心，先复用不重新实现。第一人称实际窄入口已交；Helium继续原前置与消融。美术默认日系治愈、花枝鼠模型原A/B保持，不另复制。长期新风格、规模建筑样板、联机、其他玩法、发布先排后。
- 各独立补丁至少8真实正例12代表反例，联合6正8反，保真实原558回归及实际适用的R4/R5回归；精确 BASE/TREE/SHA，正逆再正与真入口/软件WebGL2，Helium消融→Sol独立真验→Astra成熟封装。实测原件优先，历史失败复现，不能凭helper/PASS、截图或数量关闭关卡。
- 实据：[H10/11/12 12:54独验](https://github.com/handlast/vector-world/blob/e1d2937de9f5e062d72f3f06ea7442dec055b98b/reviewed-receipts/helium-20261230-1254-h10-h11-h12-wire/INDEPENDENT.md)、[16:20 V4](https://github.com/handlast/vector-world/blob/88f27461212590854b1dd84fec804549d8657a46/reviewed-receipts/helium-20261230-1620-b34fix-v4/INDEPENDENT.md)、[B29](https://github.com/handlast/vector-world/blob/663c39cccb76d216ce41c5aafd1bc341b1e6b3d4/reviewed-receipts/helium-20261230-0120-b29/INDEPENDENT.md)、[真实存档](https://github.com/handlast/vector-world/blob/8707746306ec5c0b3183701f96d2df2f6ba74e7e/reviewed-receipts/CREATIVE-SAVE-1-20261230-1310/INDEPENDENT.md)。所有原等级/原领取保留；本表P0/P1/P2是当前执行顺序，非全库优先级擅自变更。

### 18:37｜H13-R5 独验：薄墙短步、真实拒绝与rawTrace已修；稀疏快拖仍返工
[独立可复验原件](https://github.com/handlast/vector-world/blob/ab1cc20aae64e9610ce69c1bc155f5672ff0441b/reviewed-receipts/helium-20261230-1835-stroke-r5/INDEPENDENT.md) 5件20223B、4 SHA一致；首份R4真实受影响子集f007b788→0e937d6b→原→再正（完整申报树WAIT），Node24 98/98，重复真实探针SHA72e8b0b7c0dd49f2a2825e833e8269f35daee7206e55da8bfc4c65dc9edcdee6。短步0.05–.12m薄木墙真实3件36tri端点0，圈数410–720°默认采样/预算拒，maxSamples4原收7现4、布尔/NaN/硬域/门隙非法覆盖均拒，原真实圆/快回拖/砖预算保。**LIMITED_PREP 保留已修。**仍REVISE：同样合法折返稀采[0,0]→[5,0]→[3,z]→[1,z]的z=.05/.08/.10/.12四例却误撤2次、实际1墙替代3墙/端点偏z；显式freeform实际3墙0误差，用户需清晰可见意图、默认不要按1.5m采样间距暗删；thinWallLateralGuardM=.5仍可覆盖保护。allowRejected:true可输出双圈60点预算OK972砖但真consumer拒，限定仅诊断、正式入口预算及提交都不可绕；400°真实拒也需统一反馈。既有原FPSP-06继续，不再重做已通过的短步/硬域；真实输入、库存/256预览/1024正式与每帧成本WAIT。首人称Sol独立在途，不混入未验真实入口。累计125补丁含返修、15核心未勾、产品main不动。

### 18:41｜FPSP-02/03/12 真浏览器双键与指针锁门禁（原切片，不重复派）
参考 [W3C Pointer Events 3，Chorded button interactions](https://www.w3.org/TR/pointerevents3/#chorded-button-interactions) 和 [W3C Pointer Lock，MouseEvent](https://w3c.github.io/pointerlock/#extensions-to-the-mouseevent-interface)。左键释放而右键仍按时可能没有独立pointerup，锁定时绝对clientX/Y不更新。此为基于规范与现有投影代码的风险，不声称Sol候选已有此缺陷。实际离线HTML通过浏览器真实输入（不手工伪造两次pointerup）重放：(A)左按住画短墙、右按看向、松右再松左；看向冻结虚影，恢复后投影真实，最终一次提交/一次撤销。(B)同样动作但先松左仍按右，此刻立即用最后合法可见ghost完成一次，或明确零写取消；不可等松右或用未显示的射线。右单独观察无落件，Esc/blur零写、无粘键，Tab锁定退出确认才允许绝对画笔，零过期事件。记录实际buttons(左1/right2)、事件序列、光标/锁状态、模式、最后合法虚影坐标、账本版本/历史以及撤回后源/六缓冲；实际浏览器回放非真人。已向同一在途Sol窄任务补这项验收，不扩第一人称范围、不等R5或角色，不另启工作。R5稀疏与密采几何意图区别仍按FPSP-06原证据，不能仅加浏览器输入采样便声称修好。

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

### 12月30日20:50｜屋顶边界与面缝的真实验收补充（HOUSEP-09/10/11）
实际 [V4独验](https://github.com/handlast/vector-world/blob/88f27461212590854b1dd84fec804549d8657a46/reviewed-receipts/helium-20261230-1620-b34fix-v4/INDEPENDENT.md) 蝴蝶结四墙误写rev4→5，L形误铺4.5×4.5方框，旋转菱形误铺6.4414×6.4414轴对齐框；原VW-480已有等面积复制三角漏面仍通过反例，VW-479有自报hash及长矩形单尖顶反例。三条均仍按原任务处理。
- [Mapbox Earcut 官方开发仓库（Robustness/API）](https://github.com/mapbox/earcut#robustness)：浏览器三角剖分在不合法输入上可能返回看似可用、实则重叠或漏面的三角；输出还可能有不共边的T形接缝，对显示无影响却影响导航或几何接合。已有Shewchuk、CGAL轮廓及直骨架参考不再作为新来源。此处仅借验收原则，**不引入Earcut，不创建新屋顶工具**。在当前H11真实墙源提取与bakeSector范围，按现有精确局部轮廓先判合法，按实际檐口参数独立核候选屋面投影；若现有凸棱柱编译器不能正确表达，就保留明确WAIT/拒绝，不做铺满外接框的替代。新增实测约束：每个屋面边界的裸边必须能映回合法檐口/屋脊或正确连接相邻面，内部T接处若真实只显示而不形成可供后续接合的边，就不授权它作几何宿主；在6×12旋转矩形和L形用独立点/线及向下射线验证缺角不被覆盖、共享脊无贯穿缝、实际几何覆盖无漏重，面积总和仅作辅证。墙编辑旋转/坡度后重算真实几何，反向撤销不只还原自报hash。既有支持形状必须保留，不支持形状零写，记录真实源/六缓冲/合法状态、预览与最终面一致；GPU/实玩另验。本轮仅补原HOUSEP09–11/VW473/479/480，不另领、无新VW、不更改正式状态，历史来源未全核不增计数。

## 12月30日21:14｜夜间优先执行批（所有者明确要求发任务）
已发布[18个执行切片：P0 7 / P1 8 / P2 3](./batches/helium-night-p012-playable-house-20261230-2114.md)，从现有30活跃切片及原A/B组抽取，按原ID/owner认领、已领继续追加验收、已证子项跳过。包括R6细窄转折/真实预算、第一人称真实拾取与地面/墙门接触、同一事务、门窗/屋顶实际消费、三渲二真实光材、花枝鼠、联合小屋场景。首人称重复进入固定初始坐标是实际源码可见边界，非已收到玩家故障，I-08只做可选连续性方案。原批次30项与原A/B状态不变，无新增VW，无产品main或分支变动。按依赖独立并行、已领不重派，准备完即送独验。

21:20 [I-07材质局部笔触参考](./batches/helium-night-p012-playable-house-20261230-2114.md#2120i-07a3-自然手绘局部变化的开发者参考原owner)：稳定源、少量不规则局部变化、远距过滤与实际同色五材，不新增任务。

21:50 [I-15/I-18动效前置](./batches/helium-night-p012-playable-house-20261230-2114.md)：以现有真实相机与构件账本为权威，角色局部动画不得移动真实落点或触发重复事务。

### 12月30日21:52｜H13-R7（I-01/I-02）真消费者独验、精准返工
[独立原件与复现](https://github.com/handlast/vector-world/blob/53909cc9ac630f82d644254a62215935236ad707/reviewed-receipts/helium-20261230-2152-stroke-r7/INDEPENDENT.md) 5件22,869B、4SHA一致；R6真实受影响子集49c0a6b9→ceafcb29a61ac9eccc6ffd086b067e84b32c5b6f→原→再正；独立Node24完整111项 **110 PASS / 1 FAIL**。R4-P03正反双圈安全拒绝，但旧诊断期望MULTI_LOOP_DETECTED/INFLECTION_DETECTED，实际SELF_INTERSECTION；保安全拒绝并对齐旧调用契约，不能计为全过。
- **LIMITED_PREP 保留**：原合法稀疏0.04/.045/.05/.055/.06/.07/.08m折返全四点实际3件36tri/rev1与原轨迹一致（R6五例2件），25个旋转组合真实一致；390–450默认及400–720样本/预算双拒，3π配置拒绝，真360°及旧直线、短回拖、原砖预算10/30/70/115/175与594开弧保留。
- **REVISE R8 继续原 I-01/I-02 / FPSP06 / H13 / 613/680**：输入 [0,0]→[5,0]→[3,z]→[4,-z]→[1,z]，z=.005/.01/.02m 三例真实原轨迹SELF_INTERSECTION零写，但拟合丢两点后SHARP_CORNER_DETECTED未拒、预算OK、真实际写2件24tri rev1；.03/.04/.05/.06/.08/.1/.15m负控已正确拒。**必须在简化前由实际有效轨迹判定相交，并保真实意图；不能把删掉非法段当成合法建造。** 允许用户明确缩回或可见的近闭合建议；361°轻微超绘已有意拟为整圈真实可写（原轨迹相交）；需要清晰意图和虚影对应而不是盲拒所有闭环/默默吞任意交叉。保R7合法细窄、旋转、同线、圆和预算正反例。再测真实不同采样率、镜像、局部厚度及真实消费者，失败0写；资源/帧、实际UI与真机仍WAIT。续同owner不抢别的I-03–18，无新VW号，不新增分支，不动产品main。累计133独立patch含返修、15整关未勾。

## 21:56｜Tiny Glade开发资料触发架构纠偏
[公开证据与A/B原型合同](./batches/tiny-glade-control-point-architecture-20261230-2156.md)：不再沿I01/I02机械叠阈值；原owner以当前真实入口（已有前后checkTopology）为基准，R7只保已验前置。验证可编辑控制点/曲线源→用途材质派生→真实关系→统一事务的最小真实原型；可见选择、有意闭合/撤回、原始拓扑和实际预算统一。其他I03–18不变，禁止重复领取/新分支，不动main。

## 22:04｜Tiny Glade开发资料集中附件
[原作者参考文档包](./references/tiny-glade-developer-reference-pack-20261230.md)，按原任务逐项链接，保留原论文及真实验收边界。
22:20 原I-04/11/13/16追加[真实源局部派生与版本依赖参考](./batches/tiny-glade-control-point-architecture-20261230-2156.md)，缓存只作显示、失败原子回退。

22:25 单一Sol Standard实际入口原型已启动；[原I01/02控制点架构门禁](./batches/tiny-glade-control-point-architecture-20261230-2156.md)，Helium保持独立数据合同，不重领。


## 12月30日22:45｜CREATIVE-CONTROL-POINT-AB 有限实际试玩候选
[20文件公开授权归档与独立验收](https://github.com/handlast/vector-world/tree/7ad2d45a49b756d2f9fcb66790c9c81917137ccb/reviewed-receipts/CREATIVE-CONTROL-POINT-AB-20261230-2238)。**最新窄实验玩家树 dbf3d3521d802af47274b6c674efe3551aa4482f**，精确第11步27e92b3a65f5cc31b84a2fb2b2bb34dd2f8935aa→正→逆→再正，根重包HTML 1801747B SHA256 3c6dd4cf0653b9b29515dd1ced1b1aa21fe33622a8456a4b2d206aaad3e8a68c，根实际Node602/602、原浏览器76/76、新控制点33/33，0 GL/页面/外联错；已交用户试玩。A为原连绘，B是可切换实验：原木/陶砖直墙、单折角的实时真实虚影、同一路径疏/密同源ID与六缓冲，确认一次事务、草稿可拖端点和转角、显式拉直/取消/撤销、第一人称与鸟瞰共用账本。原始窄交叉、闭环及361°过画零写。**LIMITED_PLAYABLE_PASS 仅本子项**，真人手感、B触屏、圆弧/多折角/闭合确认、已放整组控制点持久化、墙/路/屋顶联动与完整美术仍WAIT；15核心不勾、不以测试数量代替体验。后续Helium原I01/02、FPSP06、VW613/680只做独立数据合同和消融（固定密度无关的自适应段、真实5cm/预算、稳定点/边身份、闭合意图），既有原领取按原精确前置树完成并注明兼容；共享app/gesture/stroke_input不并发改。新实际玩家入口才从第12步树复建，先用户反馈，不新增正式VW编号、不新建branch、不动产品main。

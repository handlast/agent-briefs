# 2026-12-30 18:27｜第一人称 P0/P1/P2 前置与消融（Helium）
所有者要求优先接入第一人称试手感，并明确前置/ P012 仍要持续安排。12个**原任务切片**：P0六、P1四、P2两。不是新12个VW号。精确当前复现树 b80bae64408c29c8adb8d39c101fb9f82d9940c1（详见 BRANCH_POLICY），云 Sol 同时独立实现第一人称最小试玩 app/index 相机接线；Helium 仅做独立前置、真实入口适配测试、边界、消融，不重复主入口或开分支。若 Sol 新候选尚未回，先在当前真实源码做测试夹具、明确原入口WAIT，之后用原测试验其真候选；既有 H13 拟合仍独立，不将 R4未验部分接入试玩。艺术A1–8/角色B1–5/B7原任务继续，不需等待画风或角色完工。以下为可领的具体工作切片（原owner唯一）。
|编号|优先级/对应原任务|前置目标与必须交付的验证|
|---|---|---|
|FPSP-01|P0 FPS-01 / VW-680|相机空间坐标与水平移动测试：0/45/90/180°朝向、pitch -80/+80°、对角移动归一、不同帧率同时间距离；W/S前后、A/D左右按视线水平投影，非沿世界固定轴。只提供独立测例与参数建议，不再次写主相机控制器。|
|FPSP-02|P0 FPS-02 / VW-181/613/680|锁鼠标与自由光标状态合同。冷启动、用户拒绝锁、Esc、失焦/重进、Tab长按、左键按住或右键观察时切换、file HTML 不可锁定的明确备选；测试真事件/无误落件。保单一状态机与现行app输入，禁止复制第二份。|
|FPSP-03|P0 FPS-04 / VW-597/603/680|实际左键与右键同时按、左右松开顺序、WASD移动、右键暂看时冻结采样但保起点；恢复用当前投影，取消不改变账本。给真实鼠标事件重放脚本和原候选与未来Sol候选对照。|
|FPSP-04|P0 FPS-02/03 / VW-633/635/613|射线与近裁切/可建造宿主：同一真实地板、墙、柱、天空、墙后目标、倾斜表面，最近合法命中，空射线不偷落，第一人称光标和鸟瞰用同一来源ID；保已有真几何与开口，不以屏幕框猜测位置。测试在现有拾取/宿主接口。|
|FPSP-05|P0 FPS-03/05 / VW-636/637/638/680|跨视角同一账本：第一人称画墙、鸟瞰移动/旋转、第一人称选择同ID，再撤销或取消草稿；记录真实事务数、六缓冲、材质与源版本。视角切换未产生新构件或第二世界。提供真实消费者联合回归。|
|FPSP-06|P0 H13 / VW-613/680/UI-04|R4窄间距返工与实际消费者：0.04m木墙0.05/0.08/0.10/0.12m平行转折仍误删、返回3件而非1件；双圈rejected须从预算/虚影到提交一致；rawTrace重复采样上限与布尔型校验。保R4有效.2/.3m平行和快回拖/一圈及真实砖预算。原任务继续，不抢Sol相机。|
|FPSP-07|P1 FPS-01 / VW-680/681|视点高度和转向舒适度：以真实尺度的可建造场景对照两个可调候选眼高、默认移动速度/灵敏度、近裁切、低头看地面；日志列移动距离、是否穿过地面。仅现有相机参数/独立预览，不宣称完整角色碰撞。|
|FPSP-08|P1 H15/FPS-01 / VW-328/329/673–679|地面/楼板/坡道支承采样前置：真实水平地面、楼板上/下、斜坡、台阶、无合法地面、不同高度的支承面，使用现有真实几何输出合法高度与可解释拒绝；单体墙自由几何不自动弯折；正常单元测试不改主玩家相机、整合留后。|
|FPSP-09|P1 B1–4 / VW-680/681|花枝鼠实际模型和小爪遮挡前置：正/侧/背/3/4真实网格，长尾圆耳尖鼻正确比例；检视相机/小爪透视不遮准星、选中手柄或落点；视图表现层不进入可选/建造宿主与账本。延续现有B组，不重做已在途资产；提交真实效果图和几何成本。|
|FPSP-10|P1 B5/FPS-01 / VW-680/681|基础动作的测试与小幅参数：行走/停下/鼠标转头、建造确认/取消；可选轻微头部运动和爪部反馈，不强制抖屏，拖绘期间相机不因此改变射线。提供真实动画预览、前后位置对照；不新增战斗或其他玩法。|
|FPSP-11|P2 H13/H14 / VW-503/504/612|性能真基线：2/9/81/161采样、8m墙与4m弧、有限已有存量高占用；监测真实帧开销、几何/材质/缓冲重建数，预算来自同一真实生成器；固定光标相机移动只更新需要的显示与投影。CPU与软件WebGL2如实标明，不推断原生GPU。|
|FPSP-12|P2 B7/FPS-05 / VW-680/681/636|用户手感验收夹具：真实离线HTML冷启动、步行→看地→Tab建造→左拖+W→右观察→松手→鸟瞰编辑→回FPS→单撤销；桌面与模拟触屏分别检查，真实原生输入仍由用户试。原候选/新候选/逐项消融可重复，附截图/录像或真实trace、GL/页面错误数和源SHA；不能用人工构造PASS。|

**R4实际独验**：[归档证据](https://github.com/handlast/vector-world/blob/04c9558709553c188e7d5dccbd84e243cd38f5f6/reviewed-receipts/helium-20261230-1824-stroke-r4/INDEPENDENT.md)，全部6件43886B、5SHA、独立88/88、受影响子集31cd912f→f007b788→原→再正，完整申报树尚WAIT。真2m双圈现在0写（此前51件），.2/.3m平行折回真实3件且端点准确，硬坐标、NaN、过宽闭合配置正确拒。0.05–0.12m平行转折合法薄木墙原实际可写3件而R4误写1件；410–720°拒绝标志被预算忽略仍OK，rawTrace配置max4→7、字符串'false'仍当true（见真实探针）。**保已有效修复，原H13继续精准返工**，不能凭88/88称完整体验。
严格门槛：每个独立实际代码补丁至少8个真实正例、12个代表性反例，联合6正8反，保原558回归及R4 88（独立真实前置的回归边界）。非源码研究/测试前置提交对应实际反例和可复跑证据，不凑测试数或虚构已完成；成品必须真实接入口/实际软件WebGL2/正逆A→B→A→B和精确BASE、TREE、SHA，阶段未验标WAIT。只收增量独立patch+原任务报告；不新建分支、不动产品main、不发布第二套工具、不重复占有 app/index/现有 Sol 工作。

### 18:30｜两份同基线R4并行候选，已择优防重复
[第二份三patch原件与独验](https://github.com/handlast/vector-world/blob/b218ccda129734b1f6ca57945824412a45b20c8b/reviewed-receipts/helium-20261230-1828-stroke-r4-alternative/INDEPENDENT.md)：4件27,794B、3SHA、94/94，受影响子集31cd912f→e2449ea3→原→再正，真实探针重复一致；与18:23五patch**并行同R3基线**，不能先后apply。实测第二份.2m直角折回仍1件、端点偏2.001m；.2m斜回偏2.994m；NaN/10001m/强封.9m仍放过。第一份五patch同组真3件端点0、硬域正确拒，双圈0写。后续**仅第一份五patch R4作有价值修复底稿**（仍LIMITED_PREP/REVISE，不是玩家主线），第二份只归档，垂直连接腿可作为独立消融思路。不重复开发两个R4、不另领原FPSP-06/H13/613/680，不抢Sol第一人称。累计121个补丁含返修，15完整门仍未勾。产品main不动。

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

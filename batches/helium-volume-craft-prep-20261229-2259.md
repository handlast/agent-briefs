# 22:59 Helium 前置｜真实体积感、稳定材料差异、可读光影（P0/P1/P2，8切片）
主人22:58明确：前置技术研究和增量补丁由 Helium 做；Astra 只合装已返回/经独验的真实补丁并作实际消费者验收。当前 Astra CREATIVE-MATERIAL-CRAFT-2 已在途，已将其限制为 B21/B22 合装，不要求它写以下新算法。这些是已在任务库登记方向的精确前置切片，**不增VW编号、不重复已领任务**，按既有领取/返修状态逐项检查；对于已有执行者，附加验收而非第二次认领。只可在隔离工作树开发；等待合装输出的精确TREE，不盲改当前shader或主线。允许先以精确 R2 基线 79bb1d5dfa0ee27a29c9c4fd9815f972a6f23017 做只读探针、独立纯算法与契约测试，分开交付真实工作；生产main c24d267 不动。用户提供的效果参考是一般小屋近景，要求是厚度、光影、手工不齐，不复制固定房屋或游戏素材。
 
## 第一包 P1｜几何体积（VW-621/671/635/637/638，复用15:55第8切片）
H1 **真实可控边缘形体**：审计现有真实 bakeCreativeParts→bakeSector、子砖/木条/板形状，找可产生真实厚边和轻微倒角的最小通用接口。对于当前仅凸挤出编译器，独立测试二维轮廓倒角/小切角和挤出端部是否能真实表达；三维多面倒角若现有编译不支持，明示 WAIT 并给前置设计，不能靠 normals/AO 声称实际几何。至少8真正例12代表反例，包括不同厚度、旋转、短件、极薄片、自交、超预算；同一个真构件顶/侧/正面，实际射线、边界、三角记录。
H2 **受限每子件扰动**：复用 stableSubpartSeed(sourceId,childId,role)，用长度前缀稳定身份，按砖/瓦/木条分布而非每帧重新随机。分立颜色/粗糙度与几何扰动；实体接合面、洞口、母件轮廓、支撑面固定，只有暴露边允许微小加工偏差；别动玩家设置尺寸、实际缝隙/裁片与子件IDs。3个seed，同一构件不同位置、缩放、重新开洞、存档/撤销复现；边缘离得很近不跨进邻居，极短厚度关掉扰动。候选先对每种分别给量纲及上限，不任意写死一种砖厚度。
H3 **子件互相接触与视觉完整性**：已有真错缝砖/木条使用实际相邻关系，接触边不削出漏光，暴露边可见。真实局部射线、独立A1→候选→逆A2；重复噪声/丢ID/洞口填死/零厚度/负预算等反例。近看边缘不规则、中远保持简洁。与墙角补接175/176/637/638已既有返修分开：本项只做单个子件的细部与真接触边，不能重复接角算法。

## 第二包 P1｜接触阴影体积（VW-299/306/424/425，沿原真实阴影接收）
H4 **真实接收链审计**：在当前真实玩家材质入口检查现有 custom CITY_FS/手建部件与动态阴影状态，历史曾发现 cast/receive标志不等于shader实际消费；用一块固定墙下的真实木条前后移开，记录近处、空隙和远处。只针对已有待解决的299/306实际缺口，不重复已在途。已有已验批 B21 夜间天空和玻璃不重做；若现有动态阴影方案已完成，优先真实独验后报告。
H5 **有色软接触影原型**：在现有材质与渲染接口独立验证可行的 AO/有色间接遮蔽（明确是视觉近似还是动态真实遮挡）。真实接触/离开/跨高度、阴影方向变化、近中远和低光不一片黑；不能造悬浮假暗线或用全屏叠色替代真实遮蔽。参考 Filament 多次反射AO，保留直接光源、原有Fresnel玻璃，透明和原生GPU无法测标WAIT。实际方法须清楚分离 shadow、contact AO 与材料微纹，材质/几何态不变。
H6 **成本与边界**：比较一组同真实子件 count（几十与接近既有1024预算）、glTF/新引擎不是方案；真实 render program/draw/tri/帧时间分列软GPU/原生；运动或用户视角变化不闪不漏，不可用“新增大量三角”当收益。缺WebGL2允许真实CPU几何合同、原瓶颈分析，诚实 WAIT 截图和性能。

## 第三包 P2｜形体光照与联合验收前置（既有 VW-431/434/641/464/503/504）
H7 **冷暖宏光阶的单变量探针**：用真实同灰材质正侧顶三面，真实宏观Ng、太阳方向、天空补光与暴露边；光线转动，颜色和亮度响应，不能让微纹理N变成一堆脏斑。B21手绘天空与B22木端、现有Astra代码重叠的实现暂不修改：只独立诊断/API建议并等新精确基线，不重写 shader。参考 Gooch 与 Valve，避免硬阈值让背光完全黑，保留方向感，深浅冷暖不同，近远灯光同机位。
H8 **交付证据与消融**：同真几何同底色，实拍现几何/厚边增量 × 旧光/接触与宏光阶两变量四格，真实A1/B/A2原件、最小构件与场景都可运行，严格基线/forward/reverse/树/SHA/真实入口。每独立包≥8正/12反、联合≥6正/8反，各例要检真实消费，不做数学报告冒充。待Astra CRAFT-2完成后向根提交依赖关系及独立增量补丁，不直接合并或推main。
 
资料来源（已纳入22:50验收，不新增统计）：[Gooch 1998](https://users.cs.northwestern.edu/~ago820/SIG98/paper/)，[Valve 2007](https://cdn.steamstatic.com/apps/valve/2007/NPAR07_IllustrativeRenderingInTeamFortress2.pdf)，[Google Filament AO](https://google.github.io/filament/main/materials.html)，以及原[18:36自然材质](helium-creative-default-material-edit-20261229-1836.md)与[15:55几何组合](helium-contextual-composition-natural-material-20261229-1555.md)公开参考。不得误称这些是Tiny Glade私有实现。

23:13 CRAFT-2 有限实际累计候选已独验及留档：[实证](https://github.com/handlast/vector-world/blob/fa015dba370f01df9bb2a0bd6a6e7b91e14319b0/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305/INDEPENDENT.md)。从精确 R2 79bb1d5dfa0ee27a29c9c4fd9815f972a6f23017→当前 754fd43538a82a850921c900cc053cf67258cbfd，正逆再正精确，根515/515、23/23软件WebGL2原始帧SHA精确一致、真实三木饰面与最终拖移误差0m、W+连续绘制，回退六缓冲；玻璃三时段真实贡献和2×2 A/B/A归零。木纹仍规律、砖水泥近似、无新的真实倒角/接触影/几何扰动，美术未通过，真实用户硬件WAIT。原包60/60、28归档文件核回读；[真实增量和原交付](https://github.com/handlast/vector-world/tree/fa015dba370f01df9bb2a0bd6a6e7b91e14319b0/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305)。已发实际HTML，产品main不动。**今后玩家候选前置从最新精确754fd树开始**：沿此前R2重建链再用此归档forward.patch（76894B SHA c3cb32af79b5dbadbb06b1e26c3fa35a22196e38bb1727af2bc31864ec91b5fa），核真实tree。不得拿档案分支整条当代码。已领取的前置先在原精确基线完成并注明，再按新TREE兼容/联合，不重复领取。H1–H15仍未完成，CREATIVE-MATERIAL-CRAFT-2合装已结束，不启重复Astra，等待Helium新回件。

23:55 B23/B24 8 patch 10原件（仅H9与H1–H3，4/15关卡）已独验，[实证](https://github.com/handlast/vector-world/blob/b0d37c4259a2028571bd712abccf13ffe34c0a99/reviewed-receipts/helium-20261229-2350-h9-volume-prep/INDEPENDENT.md)。两个同精确754fd...基线，正逆再正，Node24各575/575。H9实际60砖子件三外角0→独立接头2命中，外对照0，LIMITED_PREP；但实际tile不触发灰浆相位（仅brick/stone）、色差兼容判断及接头key随平移变化，缺aCol/aUv/aSem/真实身份，不能称玩家已连好。H1实际32三角XZ倒角有限，零倒角16vs原12，仍需真实编译；H2三seed偏移参数不同但三顶点SHA相同，新种子同ID与已有stableSubpartSeed不同；H3两真实砖yaw0接合面正确，yaw.47两块AABB接合均空。H2/H3及H9真实phase/身份REVISE，不能盲封装，实机/GPU/浏览器WAIT。保最新可玩TREE754fd...

**原工作切片的精准返修**（不新号、不重复其余在途，优先准备可合装合同）：
- H9 用真实tile、runningBond门类，规范化真实默认饰面/角色并尊重独立玩家配色；用父/相邻源ID与局部拓扑构 join稳定身份，验证同构平移/旋转/撤销。实体接头核心保留，真实同一bake材质、aCol/aUv/aSem、预算与拾取接口；实际弧长消费跨两段砖排而非只报descriptor。正负控重复21:24真实三射线，闭环、不同颜色、瓦砖、开洞及源身份不回归。
- H1 真实轮廓切角只作为有限原型，零倒角/锁全部回原12tri或明确16实际三角预算并不换旧源；真实几何和纹理/面语义、倾斜及正交源消费。无需重写32tri已经过的基础几何。
- H2 复用existing stableSubpartSeed而非同名不同值，既有旧seed保持；安全受限、露边真实实际顶点/颜色变化（3seed不同几何且同seed稳定），洞口/支撑/尺寸/接合锁面零变，不靠descriptor或每帧随机。
- H3 复用本地宿主真实接合面/旋转窄相，不以world AABB当接触面；yaw0/.47/π/2真实.24×.06×.12m双砖正控，非接触间隙、隔层、错误宿主与故意缝隙负控，真实射线确认零假漏；在舞台真合约缺失时诚实WAIT。
其余H4–H8/H10–H15当前未见新回件；先按实际到件验，不重领或声称全15已完成。产品main不动。


## 12月30日00:12｜B25返修验收（替代23:55已修的缺陷，不新增编号）
[独立复验及原件](https://github.com/handlast/vector-world/blob/ba6a80431a84b07657f0bd4483495e054ec214a5/reviewed-receipts/helium-20261230-0010-b25-revise/INDEPENDENT.md)。四patch SHA与正逆再正均吻合，根668/668 PASS。B25基线148f869ffd25f4641f9a130300995a965e65fd10→候选78e1ebd0a182f90f2379eaeafdc9614136d29eeb。实质已修：H1零倒角12tri、6属性；H2原canonical种子和3真实顶点差；H3同朝向旋转接触；H9 tile灰浆标记、配色冲突、sourceID平移稳定与6属性。只作有限可复用前置，未接实际消费者。剩余针对性条件：H1禁止1m外露偏移越尺寸/材料边界（现0.24m砖maxX=1.12m）；H2导入颜色/粗糙度真实属性，三实际子件顶点不同但aCol相同；H3真实正交贴面两砖均被遗漏（.24×.06×.12m，第二中心+.18m，yaw=PI/2），需处理局部换轴/反向接合；H9平移后局部材质UV稳定、继承真实砖语义而非默认水泥，真实bake外角三射线仍0、需同源合装与拾取/预算，不能外挂。保留已修部分；后续合装由Astra，Helium只补真实前置缺口。其余11关卡未见新回件。当前玩家baseline仍754fd...，产品main不动。


## 12月30日00:20 B26 H4–H6独验及一手资料（原号增量，不另领取）
[真实独验与原件](https://github.com/handlast/vector-world/blob/4018cd3e399c697c8fb9d13f463b0623cd4e18bb/reviewed-receipts/helium-20261230-0020-h4-h6-b26/INDEPENDENT.md)。四patch字节/SHA及正逆精确，根575/575（501旧+74）。候选f8830ffab4a60457e4e74437bd8bf0db9c8af68a，实际最新可玩树仍754fd...。H4/H6 REVISE、H5 DISPLAY_APPROX有限前置。现H1–H6/H9共7/15有回件（含返修共16份patch），其余8未回件；没有实际新画面可宣称完成。沿原H4/5/6、VW-299/306/424/425与关联VW-503/504精准返修，B25P-01–30原领取不重复。
- H4 真实链：`shadow_receiver_audit.mjs` 将仅注释含 USE_SHADOWMAP、纯白输出、lightsEnabled/receiveShadow=true 判VERIFIED；真实 `app.mjs` 借用的city static ShaderMaterial灯光标记false，却有 `CITY_FS.sunShadow/uShadow` 城市静态采样。不能把静态接收与手建动态接收混为一谈。实现真实采样→光照输出的证据：移动实际manual物件遮挡、contact/near/far及非遮挡负控、一组标准材质正控、固定相机光照A/B/A；真实手建之间投影实际体现才通过。源码token只作预筛，未测渲染标WAIT。
- H5 真实形体距离：[Box3D Collision官方技术文档](https://box2d.org/documentation3d/md_collision.html) 将最近点/法向放入形体局部坐标并区分包围盒粗筛和精确接触；不引入新引擎，复用H3真实局部面合同。当前两实际.24×.06×.12m砖yaw .47，局部Z间距中心.18m，真顶点投影缝.06m，世界AABB却0/contact；最大遮挡.62 vs 实际gap代入模型.5548。应以近表面实际空间位置/局部距离及面法向生成有界近场效果，控制阴影范围，保留5mm缝、洞口、斜向空角、上下楼隔层；非邻域不统一压暗。B25P-11/12仅负责共享几何前置，本H5只消费，不重复开发。
- H5 原模型研究回核：[Jimenez、Wu、Pesce、Jarabo，Activision ATVI-TR-16-01 (2016)](https://research.activision.com/publications/archives/atvi-tr-16-01practical-realtime-strategies-for-accurate-indirect-occlusion) 是实际游戏研发的间接光遮挡方案，近场多次反弹补偿环境光损失，原PS4测时不应外推本项目。B26的Filament多项式并非论文完整GTAO，距离衰减也不是真辐照积分；保持DISPLAY_APPROX。只对漫反射间接/环境项进行适当颜色修正，与真实直射投影分开。加同色木/砖白/暖三对照、直接光不被二次压暗、0强度回原六缓冲与像素、阴影范围和稳定性，实际shader输出才算通过。
- H6 实际成本：[Three.js BufferGeometry 官方](https://threejs.org/docs/pages/BufferGeometry.html) 定义索引、drawRange和多材质groups对应的绘制范围。真实B26探针24/120/512/1024子全部Uint32索引、color和aCol共用BufferAttribute；1024子 CPU唯一底层缓冲1,622,016B，helper估1,843,200B（双计颜色且少计索引）；实际一轮bake 86.30ms，helper只跑checksum .0223ms，0真实geometry groups（非零绘制）而假设5。应将实际几何/唯一buffer字节、逻辑字节和GPU统计分开；引用renderer.info记录实际多材质/玻璃/阴影pass calls/tris，真bake预热5轮再采20轮p50/p95/max，局部编辑与全量重烘对照、关闭详细几何回原图，真实GPU/触屏WAIT。此批不另改全局资源系统，与B25P-05/16/28共用预算合同。
以上三项一手资料在README文本中未命中题名/链接（Jimenez已在回件中引用，Filament既有研究已用），不擅自增历史来源计数、不发重复任务。引用是技术依据/推断，不是项目实现证明。


## 12月30日01:50 H7/H8 原函数真实光照诊断及跨设备边界（不另领）
[独立诊断](https://github.com/handlast/vector-world/blob/ebcc7d40c3c5b5381d9ef9006cde5519cbe04ad0/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305/independent/h7-light-floor-0150/INDEPENDENT.md)。最新真实玩家树754fd...只读。根提取实际GLSL paintedSurface原函数+S结构体，在真实 Chromium ANGLE SwiftShader WebGL2 54次RGBA8读回、0 GL错；灰材0.5、radiance和uSunCol均0、sunT0/.54/1、uAov1、softSpec关闭，日夜/顶部/侧面/底面/三个模式。无完整城市场景/真实新图、无原生GPU，不能称美术通过。sunT=0时原模式0全黑，crisp日间顶[63,82,105]、侧[75,69,76]、底[56,44,45]；夜顶[32,41,53]、侧[38,34,38]、底[28,22,23]。这是原设计不依赖实际辐照的手绘补光底色，不等于当前默认画面有bug；不可粗暴删掉夜间风格。需要分离原默认手绘fill与真正直射/天空环境/接触阴影，仅增加开发诊断的可独立关闭状态，明确非发光材质全部物理光和艺术补光都为0才黑；保留正常默认风格和透明玻璃路径。H7实际正/侧/顶方向光/昼暮夜A/B/A像素，H8真实四格同场景，H4/H5只提供实际影与近场合同，防止把写死艺术底光当间接全局光照；不同光色、sunT=0、接触缝、暖/冷环境、同材近/中/远、人手审美均独立验证。
- **跨GPU隐患**：真实 shaders.mjs 第26、77、238、336、850行五个常量倒序smoothstep（天空地面、底部AO/污迹、stud、星点），[Khronos GLSL ES 3.00 Rev 6 §8.3](https://registry.khronos.org/OpenGL/specs/es/3.0/GLSL_ES_Specification_3.00.pdf#page=97) 不保证此输入。保原下降曲线语义用有序low/high与显式反向结果，边界/中点/远端、真实同机位、跨设备无NaN，正常默认色阶不变；仅源码已确认规范不合，未实证其他GPU出错，原生硬件WAIT。沿原 H7/H4 与消费者同owner，不能在途shader另领。
- [Three.js Color Management 官方](https://threejs.org/manual/pages/color-management.html)：工作线性颜色与最终显示映射应分清。上述RGBA8是独立函数的原输出量化，不是最终城市显示像素；验收用同曝光/色调映射、锁相机/太阳/天空/材质真实几何、实际输出颜色路径，避免重复gamma及把单纯数值变化当审美，保留原有色空间合同。
- 已有[Ramamoorthi & Hanrahan, SIGGRAPH 2001 Irradiance Environment Maps](https://graphics.stanford.edu/papers/envmap/) 可复用，低频远场漫反射方向光依据，不等于本项目常量天空/地面fill是真球谐或全局光照；保简洁画风、不要为它盲加复杂渲染器。两新链接在近期README/TODO/批次未命中，第三篇已出现仅复用，不新增全库来源计数。H7/H8仍待Helium实际回件，原H任务号不变，产品main不动。


## 12月30日13:20｜用户实玩画风未通过，H7/H8当前P0验收
> **12月30日13:20 用户实玩纠偏：UI 和画风未达到目标，禁止再开新分支。** 当前唯一累积试玩基线 `6419907613e2f81000c983add5cc6e52c00d6728`（存档仅有限通过）；H13/H14 UI 与 H7/H8 画风提升为当前 P0 验收闸门（原正式VW号/领取不变），暂缓低收益新增工具/其它扩展。所有新增交付在此基线隔离工作区做可逆增量，沿现有 `archive/verified-tools` 保存证据，所有任务沿 `agent-briefs/main` 更新；不新建远端或本地命名分支、不动产品main、不删除旧分支。先 Helium 真实入口与消融（单一 app/index/shader 共同所有者有序变更），Sol 复验，再在实际额度允许时 Astra 小范围整合。只将同一最新版真实HTML交用户验证；未实玩或视觉不合格保留未勾。
现有画面仍只是有限底层实现：光照兼容修复不是风格，美术需在当前真实CITY_FS/creative材质入口默认启用原创温馨日系手绘风，不把后处理滤镜、平涂或开关当完成。以同一个实际街景和一个真实构件近景，验证木材顺纹/错缝砖单件温和色差/水泥手绘粗糙质感/金属克制高光/玻璃透反；自然稳定而非横向条纹、强微噪或光滑塑料，顶侧正光阶、暖日冷影、实物互遮和接触暗部可见。保真实三维体积和材质派生几何，优先已有H1–H6合格前置，不把未验倒角盲合；H8实拍四格（旧/新几何 × 旧/新光）分列，额外原/新自然材质消融，A1/B/A2近中远、晴日/暮景，使用现有场景而非手做固定小屋，不加额外用户开关。图必须让真人能一眼判断改善，像素差/GL编译不是视觉通过。真实 shader/default、实际输入同源，保558回归和8正12反/联合6正8反；没有真实光影消费者明确WAIT。保持现有owner及原号，不另造helper，不新建分支。


## 12月30日13:48｜Batch34独验：UI和画风仍未接真实入口
[回件独验与原件](https://github.com/handlast/vector-world/blob/55445ef025bfe98104f6f490c4ce91698c765169/reviewed-receipts/helium-20261230-1345-b34-ui-art/INDEPENDENT.md)：7件82353B/SHA匹配，原main→95db4b5e→原→候选，120/120 Node24；6全是独立helper，无实际app/index/CITY_FS修改。UI真part五柄3拒、余2无法连接真实账本；画风仅CPU，粗糙度/高光变化RGB完全相同，night拒、假四格通过。正量局部倒角不再扩体积但只4水平边，无UV/颜色，零量仍非原输出。H10真14子0裁/三角NaN、z50米误切；H11真实widthM/depthM和origin不匹配/真实port拒；H12五真实构法全default、poly/z/color丢失，保5材meta与yaw修正有限有效。全部不够资格进入当前实际试玩，81补丁含修订，15/15有部分前置或回件，15正式仍未勾。不新建分支，现有唯一64199076试玩树保持。**优先原UI-01–04/H7–H8实际消费者与消融，Helium原owner必须交真实app/index/shader改动及可运行HTML，禁止再交相同孤立helper。** 验收明确：UI接现有widthM/depthM/height/yaw和原controlled transaction、实际拖移/旋转/缩放，真实DOM手机尺寸点击命中、未激活工具不暴露、超预算收敛折叠；风格实际正/侧/顶面光照、材质粗糙高光真正作用、同机位真实WebGL2四格（不可只检查cameraId）、支持原默认日/暮/夜。固定558旧回归、8正12反、联合6正8反、真实用户反馈；现有其他owner修复上述真实字段和顶点，不另领或新工具。产品main不动。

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

### 14:50 H1/H3 原号补三份实用一手依据（不新增任务）
[Three.js BufferGeometry](https://threejs.org/docs/pages/BufferGeometry.html) 说明自定义属性随顶点/索引、绘制组必须准确，不重叠不漏；原倒角只验数组长度不够，以真实 index 的每个三角属性映射、原件身份、玻璃组全覆盖验收。[Three.js Color Management](https://threejs.org/manual/pages/color-management.html) 明确顶点颜色在线性工作空间；实际旧 bakeSector 的urbanAlbedoFor是唯一颜色来源，不得简单RGB/255替代。 [Khronos GLSL ES 3.00 §4.3.9](https://registry.khronos.org/OpenGL/specs/es/3.0/GLSL_ES_Specification_3.00.pdf) flat 属性每三角采用固定值；我们真实aSem.x/y/z/w分别角色/稳定种子/发光/面模式，新增倒角三角每三个顶点保该源语义一致，端面用既有面规则，不能插值/复用为倒角标。测试原木真实种子、投影米尺度/端纹细节、实际线性颜色及真实shader读取，局部几何改变才有贡献，零量输出字节一致。非要求新增属性/框架，沿H1/H3原返工。

## 12月30日15:08｜B34-FIX-V2 新返修实测及自动挂回原号
[完整10件独验](https://github.com/handlast/vector-world/blob/f48398706df853fb8f1c54171ff5dd34d70a6011/reviewed-receipts/helium-20261230-1505-b34fix-v2/INDEPENDENT.md)。 6件83210B，5份声明SHA全匹配，旧独立前置 ec8d06b3→a924578ef35c4738d3bfed8ce1d39fa801d2b290→旧→再正，Node24共223/223，新增4×8P12N、联合6P8N、旧B34与核心回归实跑；仍全是tools/creative_corner_b34未接实际消费者。真实probe两次逐字节一致。当前唯一实际试玩64199076，累计94补丁含返修，15完整关卡仍未勾。

- H1/H3 **P0 REVISE**：保44tri局部正确几何与零量直通、实际原材质角色/种子/线性色及总体米UV范围现正确。**同一真实主表面坐标重心插值比较，直木条与倾木条分别24/24个顶点UV错2.244m最大，横向木纹实体8/24 UV错、8/24面语义错，max1.692m**。不是全局范围相同就正确。直接沿原bakeSector/localVertexUV/真正物件局部轴与faceKind传入同点真实UV、原grainAxis与各面模式；倒角边缘只改几何位置和明确真实法线，旧主面同点米UV/端纹位/角色/线性色/种子保真。测试两个方向、world/local、旋转倾斜移动、跨相邻面，实际三角的重心坐标对照，UV误差≤1e-5m，零量六缓冲完全相同。真实WebGL2同机位与预算是必须，不增工具或造第二材质语义。
- H10 **P1 LIMITED_PREP+REVISE**：部分深度明确拒、真倾斜相交明确拒，斜木条空角原9.29倍放大已消失，真实12tri和.0672m³保持；真3裁11保持，192tri。**5个留存分片全部随机种子变，例如 .19521184→.12885115/.58942956**。继续用原源ID和稳定材料seed/米UV，派生分片自己的几何ID不能换木纹/砖色。真实保留表面同点UV/相同材质seed，守真实玻璃组、空隙、取消无写。斜向有效真实裁切仍未支持，明示WAIT或继续原任务，不合到玩家工具或用拒绝代表可用。
- H11 **P1 REVISE**：斜墙真实topY4.511346739正确、倾斜及地板拒且rev1保持；**单独真实开放直墙 closed2D=false、contact3D=true仍提交屋顶 rev1→2**。自动屋顶须实际闭环、真实屋面和墙顶空间接触（用真实几何射线/截面），不是高度标量相同；非闭合、重复边/断裂/多个不相连环明确拒不写；需要有意自由棚顶则独立玩家显式工具且不谎称闭合，不偷偷改变创作规则。依实际轮廓生成而非全局AABB平板，单交易/撤销。
- H12 **P1 LIMITED_PREP+REVISE**：五真实族、默认solid与NaN yaw已正，**有限矛盾yaw=+.43/meta=-.43仍通过并能实际bake，两个来源冲突**。必须用现有权威源validator，拒或从唯一真值规范化，保证derive/bake/选中/移动、存档/撤销同一朝向，绝不默默用两个来源。真实源和精确回退。
沿四原任务/原owner继续这些明确验收，保早期已过前置，H7/H8与UI优先，当前Astra仅窄UI在途不重领/不混合本批。不新建命名分支、不动产品main，真实app/材质和实际用户体验未接入不勾完成。

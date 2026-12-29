# 17:20｜三渲二与连续建造：真实消费者修复、文献依据及消融门禁（Helium）
**既有任务返修增量，不新增VW号、不抢占已有M/G/F领单，不改产品main。** 对应 [17:10独验](https://github.com/handlast/vector-world/blob/c0db85b2c1ec0afa339cebf8584710dcff520aa1/reviewed-receipts/helium-20261229-1710-cel-gesture-rework/INDEPENDENT.md) 和 [38项美术专项](helium-cel-shading-art-production-20261229-1642.md)。先复建累计候选树 5dd4c1943d799a302a314c49ae98295d1d745831，保存实际文件和入口，严禁只在 c24d267 主线 research/ 里新造同义helper。若候选树不可复建，明确阻塞，勿用测试假替代。以下16切片为执行顺序，不改变正式P级。
 
## 依据：从真实失败反推成熟方案（公开资料不是Tiny Glade私有实现）
- [CGAL 6.2.1 2D Polyline Simplification](https://doc.cgal.org/latest/Polyline_simplification_2/)：简化以几何误差和拓扑不变为约束，而不是把每个采样都变为一块墙。借原理，不移植CGAL或增加重依赖；在已有16:33简化器基础上修量化和折角/G01/G02。
- [W3C Pointer Events Level 3](https://www.w3.org/TR/pointerevents3/)：输入事件可能被合并，指针捕获维护输入所有权，预测点只能短暂预览。G05：真实鼠标/触屏同一路径，真实采样点才决定提交，取消不写权威。
- [CGAL Surface_mesh](https://doc.cgal.org/latest/Surface_mesh/)：每面/边有真实关联和可持属性；B2/B3局部面或边归属不能从包围盒最小距离推出。G06/M05/M06复用现有子件ID、实际多边形相邻关系和真实射线，不引入大型网格库。
- [Khronos glTF 2.0](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)：切线、法线、UV须在同一局部坐标基表达。M03/M04材质轴应绑定构件实际工具语义、变换与面，不从尺寸长宽临时猜；不要求改为glTF资产或扩传输协议。
- [PBRT 4e Texture Sampling and Antialiasing](https://pbr-book.org/4ed/Textures_and_Materials/Texture_Sampling_and_Antialiasing)：纹理高频必须按实际像素采样足迹滤波，不是整体降低噪声；[GLSL ES 3.00 §8.11](https://registry.khronos.org/OpenGL/specs/es/3.0/GLSL_ES_Specification_3.00.pdf) 导数为带符号的差分，fwidth为绝对值之和。M02/M08真实着色器使用局部UV频率投影的二维足迹；符号、零轴、旋转都合法。宏观几何Ng控制光阶，微扰N仅控制笔触/光泽。保留三渲二38项一手案例，未完成历史资料去重不加研究计数。
 
## G｜7项，最先可并行G01–04，之后真实入口G05–07
### G01 几何等价笔划（VW-181/613/175）
- 恢复16:33 R1真实8m四种采样都1段的已验行为。量化精度必须正且有限，量化后再次去重复/零长；先判局部共线且前向，再合并中间点。一般曲线以世界米误差简化，保转角、端点和自交分类；短距离回走可删除但不把A→B→A当房屋闭环。有效闭环需最少3非共线点和非零面积，不静默改玩家路径。
- 正控相同8m直线2/9/81/161点均1段，实际175子件/2100三角（按现候选配方），六缓冲、稳定ID一致。负控4e-7m/NaN/Inf/重复点/反走/自交/短折角/不同采样下L角保留。若轨迹真实不同则结果可不同，不强行抹平。
### G02 真实子件成本（VW-503/671/636/464）
- 依真实buildManualPartFromSpec→bakeCreativeParts（或现有真实family共享无副作用计数路径），按实际构法/长宽高/厚度/间隙/开洞计算候选子件和三角数。preview≤256、提交全局≤1024（包括已存在），限额取可信配置而非调用者参数。无副作用预检后才发布；超限可显示简化预览并明确禁止提交，不能删砖冒充真结果。
- 复现17:10的175/240/800/980对175–176估算；旧6×175=1050、5×245=1225、有90+4×245=1070拒，90+4×175=790通过。伪childrenPerMeter=0、NaN、用户改预算、重复句柄、0长度及极大坐标拒；接近边界实算256/257、1024/1025。资源释放/取消不泄漏。
### G03 真实规范接口，不再造35目录（VW-671/636/613/659）
- 从现有consumer导出CONSTRUCTION_LABELS及实际材质，唯一调用 research/vw_636/manualPartTransaction.mjs 的 buildManualPartFromSpec。端点转换为现有 id、role、widthM、height、depthM、origin:[x,z]、baseY、yawRad、construction；不要material/yaw/3D origin/comboKey等未知字段。中心、基底高度、宽度均独立从端点推导；不支持斜坡的明确拒，不吞Y。通过真实board的创建/浏览器入口确认，不能先人工另写映射才说候选接口成功。
- 5材×7构法真实35/35直接build+bake；覆盖wood/slats、tile/runningBond、metal/thinRibs、openFrame/glazedFrame。未知plank、framed、非法role/宽高深、空id、重复id、伪长度必须拒。保留自选厚度。
### G04 世界/局部方向与实际端点（VW-613/175/657）
- 读实际yawRad变换约定；用几何端点独立验证正/负朝向，禁止直接照搬atan2号数。以同一真source生成0/.37/π/2/负角/反向，比较墙中心、两端、厚度、baseY与真实渲染顶点；实际斜板/楼板/y不同或超出支持范围如实拒而不落地。旋转后墙洞坐标仍匹配R3。
### G05 真实拖绘事件与虚影（VW-597/603/613/181）
- 只修改真实tools/creative_corner/app.mjs及现有输入模块：pointerdown锁定实际命中宿主/起点，capture同pointerId；pointermove合并实际采样、映射世界平面，连续刷新可见ghost（raf合并、不重建整街）；pointerup使用同一规范路径原子提交一次；cancel/lost capture/第二手势清ghost、释放、无权威写。绘制状态与镜头互斥，正常选择/旋转/缩放依旧可用。预测点若使用只能显示，提交不消费。
- 实际桌面/触屏模拟同样拖8m、慢/快/离开画布/取消、UI遮挡、已有地板、连续折角，逐帧截图/事件记录；ghost存在、随手、确认前0写、确认后1事务、撤销全部恢复，镜头不抢手势。
### G06 路跨墙接合与真实洞口（VW-177/657/175/613/621）
- 用现有R3有限核心+真实host id/version/baseY，真正穿墙路径才给洞建议；使用已有partitionWallRectOpenings/reanchorOpening，走bakeFamily真实裁片；AABB只粗筛，真正局部多边形/平面交线与厚度/高度判定，不能让50m外路径或墙下路径触发。移动离开恢复真实ghost、确认后单事务。
- 三yaw 0/.37/π/2、偏心窗、门贴地、上下余片、15射线真洞空侧实，重演低层路径、远路径、伪宿主version77、旋转空角。不要额外模板/假门/永远挂洞，非矩形曲线明确WAIT。
### G07 全链事务、保存及恢复（VW-464/636/569/612/637/638）
- 单一ManualPartTransactionPort；冻结合法候选前检查真实版本/同一board与cost，批量一次提交/undo、更新相交局部；失败不写，旧source ID/未编辑兄弟稳定。跨board、回退后旧版本、损坏存档、资源释放失败、预览关闭、重复up、取消均不可留下部分写。复用存档工具，真实刷新恢复六缓冲/几何/材质锚，未支持范围标WAIT。
 
## M｜8项（M01–02一名shader负责人，M03–07材质负责人按依赖，M08协同不得争抢同一文件）
### M01 实际三档uniform（VW-609/431，A01）
- 在实际render.mjs U.uFc.value为THREE.Vector4处及每次preset刷新入口保持w (或同一共享显式模式uniform)，真实app/index界面写入，旧默认0。只在真实WebGL2 compile/link+render出图后判编译成功；禁止validateShaderSource正则冒充编译，17:10无意义GLSL误过必须失败。
- 模式切换/seed/昼夜/重载/旧模式/未知mode/真编译失败回退，旧A1=A2像素精确。无法WebGL2仍须真实接线源码及可复跑命令，实际图片WAIT。
### M02 宏法线光阶和柔边（VW-431/434/641，A02–04）
- 真实shadeUrban用几何Ng·uSunDir量化直射2–3档，保留真实shadow/环境补光，微细bumpN仅作材质/弱高光。CPU与GLSL同公式、明确宽度0分支，重叠阈值合法则sequential mix同值，或一致拒；此前 .48/.52、.2、ndl=.5、levels[0,.55,1]→.5829472。边缘用基于实际fwidth的柔过渡，限制细纹放大。
- 同色木/砖/金属三墙，细纹开关只改变表面，不显著挪动宏观明暗；真实遮挡不伪造。角度扫描、逆光、宽度0、重叠、相机384/768、旋转太阳，光阶不闪；不硬塞纯黑描边或新滤镜。
### M03 材质轴元数据（VW-187/393/430/671，B01）
- 真实木柱role=wood并不等于pillar，meta目前只有yawRad/尺寸/baseY/origin/construction。用既有创建工具语义（柱、梁、栏、板）写合法grainAxis x/y或现有等价显式局部轴，沿实际创建、复制、缩放、倾斜、保存恢复传递；旧件无语义先使用既有合法默认或要求选择，不根据宽高临时猜。不得增加结构权威字段而未接真实validator。
- 实际0.28×2.4×.28柱、横梁、slats、板，都必须直接消费；木柱端面与侧面区分，2.09→2.11、旋转.37/π/2、拖移、撤销/保存后轴稳定。
### M04 木笔触与端面（VW-431/434/671，B02/B03/B04）
- 使用真实局部米制UV+部件稳定seed，从同一轴构造切线与端面；端面用实际变换后的面法线与材质轴夹角，绝不能把世界轴和局部轴混算。低频稀疏笔触、淡色差、局部木节/年轮，强周期横纹减少；不增加真实几何或更改碰撞。粗糙和亮度细节仅辅助。
- 同一立柱侧面纵向、顶面年轮，横梁正确方向，5seed三角度、近/中/远、暖暮及改尺寸，稳定ID不跳轴；保留自然节疤而非平色色块，实际截图交用户。
### M05 真实间隙与面归属（VW-621/671/431，B2/B04/B06/C02）
- 在已有family/实际bake路径获取每个child ID、实际三角、局部面与边。只对相邻实际面有共同边/距且投影重叠的关系计算接合；AABB只召回，不以全局最近邻距为任意表面画灰浆。用真射线验证洞/杆间隙；realSubpart禁整板假缝；接触面不额外磨损，不更改真实子件。
- 17:10 sample x=0远离真实接缝仍mortarAllowed=true需拒；两个实际木柱齐平/2cm缝、旋转、T接、木栏7根间隙0 ray、砖35子件内部假缝494/1075px与木191/231px历史反例均复跑，15洞口射线旧正控。非共面/内面/共面对角无假缝。
### M06 单元颜色与缺陷稳定（VW-621/671/431/434，B3/B05/B07）
- 复用真实child stable ID和局部坐标seed，统一低频有限色差、边缘瑕疵，仅真实外露面可有，开洞/切割后未受影响的child ID及底色不变；不逐帧随机、不靠奇偶格强对比或伪裂缝。
- 真实砖墙扩缩/门窗裁切、旋转/复制/撤销，比较未变child的颜色和六缓冲；近距有独立错落砖块，中远景不闪，不把洞口错涂成实体。
### M07 真实目录+漆层（VW-659/671/431/434，B4/B09）
- 复用G03的唯一材质构法表，不建函数自报comboKey即过；paint仅合法surfaceFinish/现有底色覆层（真实接口当前能力以源码为准），保存底色0xAAA999，raw→paint→raw精确恢复。35/35真实build、bake及显示样本，同色木/水泥/砖/金属/玻璃区分。无非法paint/未知finish、旧存档兼容。
### M08 金属/光阶抗闪（VW-434/671/641，B5/B11）
- 真实shaders.mjs根据局部u/v与条纹方向的投影相位计算dFdx/ dFdy，频率乘进去，再以hypot或fwidth等可信足迹绝对值做衰减；零单轴导数/负导数合法、两零足迹安全，非有限明确拒。不要在调用者传两个“正数UV”模拟。近处保宽柔拉丝、高光随视角，中远滤高频；无需搬入完整EWA、非全局blur材质。
- 实际金属相同面不同yaw/镜头方向、高频138/220、距离2.5/5/10m、384/768像素斜视连续序列；对比2D符号反向、零轴、缩放倍率、标量伪验证；无明显闪、近处保可辨金属，木纹不受金属滤波干扰。
 
## J01｜联合与**交Astra之前强制Helium消融实验**（VW-424/425/464/503/613/636/641/609）
- 先给实际可跑的最小新版本，而非十六个孤立helper。Helium以原精确候选A和实际接入的B比较；所有修复按依赖记录为 G简化 / G真预算 / G规范接口 / G交互事务 / M真实模式与光阶 / M材质轴与面 / M细纹滤波 七组可逆增量或仅诊断开关。同一历史反例，A1旧版→B全开→独立A2旧版精确。逐组在B中关闭该组再恢复（B−Xi→B），依赖组若不可独立关则成对报告，不制造无效状态。关键交互 G简化×预算、M轴×滤波、M光阶×细纹做2×2，单独关一个能定位旧缺陷或说明功能确实冗余。禁止为了消融改变权威数据或额外改业务默认项。
- 逐组列：真实调用入口、用于修复的旧反例、A/B/减项量化值、实际图片/几何哈希/交互日志、成本（CPU重建、draw/triangles/program/texture、原生GPU未测单列）、结论 保留/合并/移除/仍返修。若切掉代码没有证据变化，先检查切换是否真的作用于消费者，而非立刻判无用。回退只测试诊断副本，不删除生产能力。
- 每独立实现包≥8真实正例、≥12代表反例；联合≥6正≥8反，历史反例必须包含（量化/采样回退/预算伪造/35接口假通过/木轴缺失/假缝/假GLSL/负导数/取消无写等）。不重复计数同一断言。16切片允许按共享真实文件合成少量可逆patch，不强制拆16个同义工具。附旧版本复现、真实调用链、基线/候选及反向精确tree、patch SHA/字节、测试命令、实际同机位三档图、可运行HTML（有浏览器能力才出图；无设备标WAIT）。Helium 自验/消融证据先齐，Sol 独立按照真实入口复跑，确有联合收益再由6.3 Astra High Standard择优封装；未经所有者确认不设新美术默认、不推产品main。


## 17:44｜真实源码阻塞解除，下一轮接线与消融（原16切片继续）
**不要再从旧main新写research-only。** 先按 [完整累计源码重建包](https://github.com/handlast/vector-world/blob/2da84a6cb545f2123d1ea282c641bb3c88cb582e/source-baselines/creative-material-realism-1-exact/README.md) 中命令校验9片/full SHA，在隔离worktree应用并核真实tree 5dd4c1943d799a302a314c49ae98295d1d745831。此为实际源码，而非review目录。现可直接访问实际app、render、shader与ManualPartTransactionPort。17:20新回件 [独立复跑](https://github.com/handlast/vector-world/blob/2da84a6cb545f2123d1ea282c641bb3c88cb582e/reviewed-receipts/helium-20261229-1737-cel-gesture-fixes/INDEPENDENT.md) 6补丁120/120，真实35/35和四种采样8m=175砖/2100三角已确认有限前置，保留后接线，不重做同义算法。
- G01保留已过的DP几何简化/零长与伪预算拒绝；G02真实5×8m×3.2m总1225 >1024必须失败，估880是假通过。用bakeCreativeParts的实际子件计数/共享无副作用规划，先测256/257、1024/1025，无权威写。禁止以固定每米数拟合。
- G03目录35/35实际过，不再重复造目录；G04以实际bake 2m厚.12m墙 yaw±.37：旧候选最大横向.718596m，正确≤.06m+浮点误差；0/π/2不能排除符号错。检查真实yaw变换，候选角度符号需与几何端点一致，保持origin、baseY；验证正/反路径两端，斜向真实实际画出来。
- M03真实part.meta.grainAxis=y，helper错误只读part.grainAxis并fallback x；优先读取实际meta及已有合法x/y，旧件显式迁移不能覆盖已选择值。真实复制/缩放/旋转/存档检查。
- M05点邻距只堵远面，同样不是实际几何面，沿原真实child/射线/面标签继续，不得声明真缝已成。M08负号零导数有限可用，接真实着色器、微纹不再跨光阶，出真图。
- M01假GL对象三个空方法+lastLinkOk=true仍COMPILED_WEBGL2；必须调用实际shader编译及link状态并实render，以真实日志/像素验，不接受caller字段。无设备则真实接线+WAIT，不称编译通过。
- 现在真实输入具备，要求先做G05实时拖绘预览和M01三档真实接线；沿J01先Helium完整消融，再Sol独立验证，最后才择优交Astra。没有实接、真效益和可逆证据时不启动高级整合。无需新任务号，不改产品main。


## 17:55 在途接续
17:53 Astra Fast Ultra限额终止，5个源文件WIP已独立归档，正逆精确 5dd4c1943...→2ee4848186eac5d6f4d38fa90efba022f2058072→5dd4...；仅4mjs语法检查，实际app/着色器未接，不能宣布拖绘和三渲二通过。[检查点](https://github.com/handlast/vector-world/blob/487ce92bfb45911d9c6f2d77ba4a91caf8093433/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1753-interrupted/CHECKPOINT.md)。17:55所有者批准自然刷新后同一Astra用High Standard续做，从已保存检查点继续，不重领，不更新产品main。白天50%保留仅限距刷新超过30分钟；实际刷新前30分钟自动排有用任务。


## 18:03真实回件指导Astra续接
17:58 Helium首次用累计真树交1744六补丁；独验116/116，实际G02 1225拒、G04正确yaw横偏.06、M03真实y、三渲二实际shader已修改；但真G05默认scope失败，正确prefix后8m墙范围[-4,4]非[0,8]；L两段两事务、单撤仍1；既有980后新增245错误提交，真实bake拒。2×2消融仍硬写结论。实际UI未接、着色器需真实渲染验收。 [独验](https://github.com/handlast/vector-world/blob/31fc82e7d07c900e469b27cc0eb7b1701d166b50/reviewed-receipts/helium-20261229-1758-real-consumer/INDEPENDENT.md)。续跑Astra按已存WIP与1744实用部分择优整合，render重叠不盲apply；不重复造工具，不改产品main。
实际修复：使用真实scope生成ID；origin取两端中心；保持yawRad=atan2(-dz,dx)；DP保真实回走语义；真实同一board读取既有children，先完整预检，再原子batch commit，单撤全部；验错scope/stale版本/既有980+245/两段L撤销。M真实shader的宏光阶由Ng而非N；图中仍要保阴影和材质，Astra的真实setter及UI与1744 shader协调使用同一模式状态，真正同机位与真实B-X/2×2消融。已通过的G02 count、正负yaw和元数据读取不重做。


## 18:20 独验1803及三份一手事务参考（不重复新任务）
18:20 新1803回件4补丁（126/126原测、5/5字节、4SHA、真实604d1054→ec2ddcfa→逆回）已独验：四采样175砖2100三角真实x[0,8]，回走点保留，真实980+245预算拒绝不写入。G05仍REVISE：普通board.undo只撤L后一段；插入无关木件后undoLastStroke误删该木件并留第一段、声称成功，重建controller复用ID冲突。M01/M08仅真实宏Ng shader前置，J01四格仍CPU替代，不是真UI消融。[独验](https://github.com/handlast/vector-world/blob/c88064b353d20f2df094a51c0106963d8031de48/reviewed-receipts/helium-20261229-1820-real-board-fixes/INDEPENDENT.md)。当前Astra已另做真实批事务、拖绘及画风，禁止重复领/盲合；18:10用户实际反馈治愈日系三渲二不明显，18:18新图树冠/木材有改善但城市道路与楼体仍硬，必须实际同机位视觉评审。155项候选测试过，HTML已生成，浏览器验收仍在途。
- [Qt QUndoStack](https://doc.qt.io/qt-6/qundostack.html)：一个宏命令可含多个子命令，外部撤销是一个历史步。
- [SQLite Atomic Commit](https://www.sqlite.org/atomiccommit.html)：原子提交全有或全无的设计原则；只是内存账本借鉴，不引入数据库。
- [Unity Undo.CollapseUndoOperations](https://docs.unity3d.com/kr/current/ScriptReference/Undo.CollapseUndoOperations.html)：一次交互结束后统一历史步。与已有Godot UndoRedo研究#132–134互补。
沿原G05/J01/VW-636/633/613验实际同一账本：真实L一次历史步及版本增量，传统全局撤销一次整笔恢复；L后无关对象普通撤销只撤后者，再撤L；组撤销不得误删无关对象；控制器重建及存档恢复后ID无冲突；2段中第二段注入失败要求source/buffer/revision/undo栈完全不变；先完整预算预检。Astra在途只做独验，不转发重复Helium任务；如失败再针对真实返回源精确返修。美术以实际用户截图观感为准，不以像素数为目标。三源已去重，不新增VW号/不改P级或正式状态。


## 18:24 Astra实际封装终态
18:24 Astra High Standard完成 CREATIVE-REAL-CONSUMER-2，累计5dd4c1943→be877b9b22679d4e270b4ed8cc42518af0345d64；根56/56哈希、155/155独立回归、正逆树、HTML逐字节重建。真实软件WebGL2玩家菜单A1/B/A2差294617/0，真鼠标8m砖墙175子2100三角、松手前7件零写/虚影64764px，提交8件66180px，普通撤销7件/6缓冲精确、画面差227px不可称全像素复原。子任务L历史项、无关物件撤销及触屏模拟证据；根尚未独验L/实机。美术仍偏几何，自动开洞/持久化/真机/完整消融WAIT，LIMITED_PLAYABLE_CANDIDATE。31原件/blob留档，[独验](https://github.com/handlast/vector-world/blob/c09545042fc7516a098283929a9fcf65e2a01304/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1824-astra/INDEPENDENT.md)，[独立HTML](https://github.com/handlast/vector-world/blob/c09545042fc7516a098283929a9fcf65e2a01304/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1824-astra/Vector-World-Corner.html)。用户已收HTML，不改产品main；不自动继续高模，实际55% 5h、周71%，保50%。
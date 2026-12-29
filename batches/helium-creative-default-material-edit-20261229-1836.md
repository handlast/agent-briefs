# 18:36 Helium 接单｜默认日系手绘、五材质自然度与放置后编辑（P0/P1/P2 20切片）
**状态：READY_PREP / 供 Helium 认领。** 继承16:42的38项与17:20的M/G/J原任务，另用08:20已有删除任务。不是新VW号，不重复已经交付的功能，不另造第二工具。优先修可见真实缺口，生产main不动。用户18:32/18:33/18:34/18:36明确：物件放好能随意移动/拆除；当前材质像塑料、平滑色块；原创日系温暖手绘三渲二设为默认，不再给玩家画风切换。
## 精确基线与证据
- 从产品main c24d267347167d932f0bc8b84139ff7ddfd53852 按[完整累计5dd4c重建包](https://github.com/handlast/vector-world/blob/2da84a6cb545f2123d1ea282c641bb3c88cb582e/source-baselines/creative-material-realism-1-exact/README.md)重建，随后从[当前 Astra 正向增量/报告/实际HTML](https://github.com/handlast/vector-world/tree/c09545042fc7516a098283929a9fcf65e2a01304/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1824-astra)取 forward.patch（67239 B SHA256 df6d4c1765b117ca944fbc10aaf8a37f12e89693adefc1892b2cb938c0a3bcf3），git apply --index 后 git write-tree 必须 **be877b9b22679d4e270b4ed8cc42518af0345d64**。不能拿产品main或1744/1803树作为入口。
- 最新候选155/155独验、实际HTML三档与连续拖绘；用户真机截图木柱近乎单色、金属平板青色、砖缝平直，整体像塑料，光滑且立面僵硬。根[430×900模拟触控独证](https://github.com/handlast/vector-world/blob/a10a487a5dfed7beab3cf8ce35cfd4fe6544f83c/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1824-astra/independent/mobile-edit-1832/INDEPENDENT.md)：连绘3.9m 90子，松手前7件零写，松手8件；实际移动钮明确可点，由 (1.250139,2.267631) → (1.225677,1.816300)，高度0.18不变，rev8→9；但用户真实真机体验仍不便，不能宣称已解决。不存在移除按钮和键接线，Delete/Backspace均零变化。board.remove(id,opts) 已有，app.sync/updateToolUi/undo假定至少1件与非空selected。
- 实际 shader `city/shaders.mjs`：`creativeWoodMat` 大量混到stroke，`s.h*=1.-amount` (晴日amount=.70) 及 `s.alb=mix(s.alb,vC,amount*.32)` 对各材统一变平，疑似贡献需真实消融，非结论。宏观光阶正确用Ng，严禁重新使用微扰N放大纹理。已有局部米制UV、材质锚与稳定child seed优先复用。
## 三份真实资料：只取原理，非Tiny Glade私有实现
- [Jaume Rovira，Forest Waypoint 制作复盘](https://80.lv/articles/forest-waypoint-in-ue4-creating-stylized-landscape-and-materials)：作者用低面数与材质图层、瓦/石随机色差、实体边缘磨损、颜色统一实现手绘感。我们以真实几何单元和局部稳定颜色替代假贴图块，不复制素材。
- [Autodesk Maya 2026 LookdevX 程序噪声教程](https://help.autodesk.com/cloudhelp/2026/CHS/LookdevX/files/LookdevX_for_Maya/Tutorial_Files/Noises/LookdevX_LookdevX_for_Maya_Tutorial_Files_Noises_Noises_html.html)：大尺度纹向、细粒、表面光泽独立、磨损限制于易受影响位置。借两/三尺度和局部磨损，不借写实化强度。
- [NVIDIA GPU Gems 20 Texture Bombing](https://developer.nvidia.com/gpugems/gpugems/part-iii-materials/chapter-20-texture-bombing)：稳定伪随机小图案的非周期分布、密度控制、邻格边界和成本。优先已有数学噪声，勿引大纹理库，勿直接每帧随机。已有PBRT滤波与局部轴等参考继续复用。
## P0｜A：默认单一风格与诊断（3切片，沿609/431/434/641）
A1 让首次加载、新seed、刷新、晴暮夜、存档以后始终使用同一个晴日手绘风格（时段仍独立），状态只在一个权威入口设置；移除玩家菜单中的画风切换及相关可见选项，实际默认 `render.mjs S.celMode`、app 初建/重建/DOM 一致。保留原版仅开发者诊断，不能在玩家设置出现。不要以仅 CSS 隐藏旧默认充数。
A2 用当前真实五材子样本，逐层关闭/恢复 `s.h` 压制、albedo混色、宏光阶、柔反光、程序纹理，固定同机位/同几何/同光，近景及中景记录差异；确认哪个让材质成为光滑色块，先出有效消融再定各材幅度。不得通过增加统一噪声同时改变一切。
A3 统一基础材质“颜色/微结构/光泽”三通道：基色来自真实玩家选材，低频色差、中频笔触、稀疏微瑕疵各自控制。宏真实法线Ng支配阴影色块，细节N仅局部反光；显示衍生不改权威几何或碰撞。独立材质标签与同色控制，不引第二目录。
## P1｜B：木材（3切片，沿187/393/430/431/671）
B1 木柱/栏杆与横梁纹向按真实局部长轴、显式grainAxis；用少量弯曲/分叉、不规则长短木纹而非重复横纹，纹样米制稳定，旋转/拖移/缩放/撤销不换轴/漂移。
B2 木节与端面：通过真实端面所属局部轴/面标签选择偏心年轮和稀疏木节，少量树脂色；同一木条端面与侧面语义正确；旧真实子件无假缝回归。拒绝每面一样树节或规律正弦纹。
B3 区分原木、刨光、清漆和木板/竖栏：真实独立条/裁切保留，磨痕、哑光/半光及色差按材料工艺，有纹但不脏；不能用纹理假造不存在的杆/孔；同灰基色对照下可识别木。
## P1｜C：砖、水泥、漆面（4切片，沿621/671/431/434/659）
C1 真实错缝砖逐子件稳定窑变色（候选轻微3–8%色差先做三档小样），不做规则棋盘、纹理贴图冒充错缝。灰浆仅真间隙，单砖内部无假缝，保留真射线穿隙。
C2 陶砖局部烧制/手工边缘差异：低频色斑加少量非周期小孔，边缘微暖/暗色取真实面和边标签，不在全几何叠统一黑线；剔除规则噪点，防假裂纹/假破坏。真实砖厚度、窗洞和ID不改。
C3 水泥分清水、抹面、粗粒三种工艺：面内低频抹灰方向和局部浅色斑，颗粒尺度经米制UV与像素足迹过滤；不全部同濒白纯色，不周期密孔，全材统一上噪点失败。
C4 涂层：paint只是现有表面工艺，保真实材料，漆面哑/缎/半光分别可读，真实边缘低覆盖微磨损（不将整件做旧）。raw→paint→raw=真实源/几何不变；玩家自选颜色不被美术键覆盖。
## P1｜D：金属与玻璃（3切片，沿434/671/340/341/347）
D1 金属粗糙/拉丝/抛光/喷砂至少三种清楚不同：宽而柔的光泽带、高光受视角和光向，稀疏顺向加工痕不产生高频栅纹。当前金属背板实样不能与同色水泥像一个材质。
D2 真实过滤：已有138/220双向导数足迹保留，增局部稀疏斑的频率带；近中远、高斜视、相机微移动不闪不跳，不以全部滤没“解决”；真实shader执行，并记录各开关实际出图。
D3 玻璃背景透视与有限柔反光，窗框/边缘为真实结构。实际非交叉独片/双片视序与A/B/A守住，不能以平色蓝板冒充玻璃。复杂交叉OIT仍WAIT，勿另造玻璃引擎。
## P0｜E：放置后的完整编辑（5切片，沿636/634/613/597/633/635/639/640；继承08:20）
E1 点选后工具在触屏360×740/430×900/桌面可见且不挡实体，手指点中即显示尺寸/移动/拆除；选件、相机旋转、连绘与拖移互相不抢；选中构件从明确手柄直接拖移，不必牢记先切模式。保留现有水平move API和高精度数值，竖向移动以真实顶面/显式轴预览为P1，不能假改baseY或物体穿入。
E2 真实「拆除」/Delete选中手建父件，走现有board.remove的revision/version；独立子件几何、玻璃资源均从实际父件重烘焙，其他件完全不变。不是游戏破坏/实时物理；种子城市不被此操作删除。选错撤销，取消零写。
E3 最后一件删除/空场可重新建：sync/updateToolUi/undo/refresh不可假定selected存在或at(-1).id，清空选择/手柄/旧点击缓存，不造假占位。撤销最后删除恢复源/版本/6缓冲；空时移动/拆除禁用。
E4 单笔连绘折线明确“选该段/整笔”，玩家明确选段才删段，整笔操作一次历史项；关联构件不能悄悄跟移或误删。只有实际持久关系才联动，缺关系标WAIT；保留Astra新批事务和ID。普通撤销先去最新无关编辑，再撤整笔。复制、换材、模式切换不让原选择串号。
E5 放置、立即移动/拆除、已放件重新点击、移动后取消、拆除后重建/撤销串联实机路径。松手/触控cancel/多点/过期命令/遮住的对象/文本输入键盘/非法宿主不得误删或写入；删除时不播放放置声。不要做鼠标能用但实触控不可用的方案。
## P2｜F：联调验收与性能（2切片，沿424/425/464/503/504/641/644）
F1 五材同底色灰、原木/红砖/水泥/金属/玻璃真实近中远、晴/暖暮/夜，同灯镜头，至少3seed不同物件与工艺；截图表明材料有差别、手绘自然且色阶明显，原来塑料色块与规则横纹都是负例；玩家自选色、原几何6缓冲、局部材质锚、真门洞与边界不变。先提供一张同场五材对比及近景原/新；不直接推main。
F2 消融 A/B/独立A2 开发诊断仅留，2×2真实组合（纹理×宏光阶、材质×滤波）实际GL编译和绘制；手动鼠标、模拟触屏，真实状态、像素、性能 draw/triangle/program/texture、CPU明确记录。用户新默认最终HTML无可见风格选项、无外联；原生GPU/真实手机不能跑则标WAIT，不用静态截图蒙混。
## 接单/测试/交付
A/B/C/D修改同一shader须单一负责人有序合并，E为独立真实操作入口可并行；F等A–E有实际产物。建议 A+B+C+D 形成 4 份有价值独立增量（不硬拆同文件冲突），E拆为直接移动与拆除事务两份，F为联合证据。每个实际包≥8真实正/12代表反，联合≥6正/8反；历史条纹、494/1075与191/231像素假缝、980+245预算、普通撤销误删无关物件等已证反例逐项复现。不调用伪GL对象、不用假样板。独立完整正反patch+BASE/TREE/SHA与报告（纯文本），不把历史patch混改；缺真实WebGL2可先纯源码+离线真实合约、诚实WAIT，不能报美术通过。必须逐组关闭做消融与真接口自查后再交 Sol/Astra；没有价值的重复补丁不提交。全部产品main保持不动。

## 18:40 Sol 独验补充（已在精确 be877b9b 源码复核，不新增切片或派单）
- D3/F1 真实玩家玻璃必须与生成城市窗分开：`shaders.mjs` 665–672 的宽高光分支是 `CITY_FS` 不透明路径；`app.mjs` 144/151 真手建透明片走 `CREATIVE_GLASS_FS`（691–725），目前仅独立Fresnel、skyEnv、finishCol，不执行 paintedSurface/该宽高光。必须实际手建玻璃片放在高反差门框/木栏前，固定同机位正视及掠射角出图、真背景透射与反光、分离双片正反排序；生成楼窗作为独立对照，不能替代。平台 app:84 独立 MeshStandardMaterial，不受city手绘调色完整控制；若仍平滑/突兀，应纳入统一光色但不改平台实体支撑。
- A1/F1 默认风格必须在全新启动（没有调试脚本切换）、同一五材裁切、晴日/暮/夜逐次真画面验证。paintedSurface 当前 amount=.86*(1-uNight*.88)，全夜 .1032；天空手绘分支 uNight<.92 才启。仅mode flag正确不足以证明夜间仍是日系手绘，不等同所有赛璐璐效果消失。固定曝光、相机、选择状态，单列平台和实际透明片。原版仍开发者诊断，仅一个玩家默认样式。
- E1/F2 真实 selected_move.mjs:106 每次被接受的不同坐标都从 board.list 重新烘焙全部手建部分，调用 onPreviewDisplay/syncDisplayGlass；若直接操作手柄只复用旧路径，复杂场景可能卡顿，尚无实测性能结论。以同一真实短拖动、相同相机与机器，对比小板及较密集板（在256预览/1024全局预算内），采集pointer事件数、实际预览bake数、实际frame/CPU时间、最终up位置所有权和cancel零写。只有实测过重才借现有 stroke_input:133 requestAnimationFrame合并，避免漏最后一点、不为优化而重写编译器。模拟触屏与真机分开。
以上为同批验收补充，不要求新补丁或新认领，已有Helium返回前后均以实际拍摄/计数为准，源码观察不是浏览器通过。


## 18:50 实际移动消费者工作量（E1/F2 非重复验收）
[根真实软件WebGL2探针](https://github.com/handlast/vector-world/blob/31bcbc291b19bf35f63c848301c3b1696f57ee4c/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1824-astra/independent/move-event-cost-1850/INDEPENDENT.md)：实际鼠标连续8独立移动坐标，小板8父件/142子、密板9父件/277子均生成8次非权威预览全板几何替换；两次各仅提交1revision，密板取消9坐标8preview、revision11不变且6缓冲一致。探针集中setter观察，确实是现有selected_move:106整板预览，不是模拟构建器。两次放置尝试被拒/退出，密板仅277子；由于视角/软件GPU/工具调度不同，原始frame interval不作为密度导致卡顿的因果基准、不得冒充原生性能。
- [Chrome Aligned input events](https://developer.chrome.com/blog/aligning-input-events/)（Chrome 60 开发者技术文）区别连续输入帧对齐与离散结束事件顺序；[Build with Chrome 实际3D项目](https://web.dev/case-studies/buildwithchrome) 采用缓存真实指针输入、帧回调更新3D。两源在当前已查README未见相同链接，补充既有W3C与性能研究，不增任务号、不要求再做一个调度器。
- 真实直接操作移动优先复用现有 stroke_input 的帧采样，只有实测一帧多次烘焙或明显阻塞才改；单件移动可用最新合法坐标，连绘保全部有效弯折样本。释放时同步消费末样本并确认一次事务；Escape/多点/失焦须撤回临时几何，源六缓冲/rev/音效零变。下一轮Sol在实际新HTML同一机位、同宿主和真正密度近1024预算内对照；本轮不重复派Helium、不增新工具、不改main。


## 19:20 实际手建透明玻璃基线（D3/F1/E1/E2 非重复）
[19:20 独立实际浏览器证据](https://github.com/handlast/vector-world/blob/4950788521506e502a539214ab82706edceb59c4/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1824-astra/independent/glass-style-pick-1920/INDEPENDENT.md)：真实UI放置1片玻璃、重新点击选中、显式水平移动、撤销，7→8、rev8→9→10，原origin及6缓冲精确，1片/1共享材质；说明已有透明拾取不应重做，真机/删除负例仍待。固定800×500、玻璃真实可见/临时隐藏确定6003像素贡献掩模，原照/黄昏/夜三档中手绘切换整体294638/294630/269178像素变化，**已放置玻璃贡献掩模0/6003像素变化（全三时段）**，玻璃叠加差值均值0。12原PNG、真实源与计算可重跑；该场景背景及当前透明着色未变，不推广所有背景。证明18:40所述实际玻璃路径未经hand-painted宽高光，仍须D3实际接入真实透明片，不拿城市窗替代。保持1共享材质/正确alpha排序与hiddenGlassSlot真实拾取；选择、移动、拆除后撤销均守父ID。已有移动正控不重复做新工具。追加一手[Raycaster](https://threejs.org/docs/pages/Raycaster)、[Picking](https://threejs.org/manual/pages/picking.html) 对真实最近交点/纹理透明和几何选取区分；当前无证据需要GPU picking，不引额外渲染通道。只补原D3/F1/E1/E2/F2待验，不新增ID、人工领单、产品main合入。

## 20:12 | 第20批独验回件与增量返工（仅原任务，不另建VW号）
20:02 回件，[独立验收](https://github.com/handlast/vector-world/blob/4a4539bc80fbcc84c548f0f455465535a72e9204/reviewed-receipts/helium-20261229-2002-default-material-edit/INDEPENDENT.md)：7补丁8原件，292/292（原155+新137）、正逆树精确。真实默认手绘/桌面逐件拆除→空场→撤销→再建、模拟触屏新直接移动/删除/撤销通过；木材局部切端三组4/6面错、第三饰面真实入口不可达、三档真实手建玻璃6003px均无画风变化，继续返工，不勾完整美术待办。候选da34bdeb，不推产品main。
- 真实此次候选基线：be877b9b22679d4e270b4ed8cc42518af0345d64 → da34bdeb4d674ec84f37944408cbb4d72bb2c499。请按上一节真实基线重建，然后从[审查归档已核原件](https://github.com/handlast/vector-world/tree/4a4539bc80fbcc84c548f0f455465535a72e9204/reviewed-receipts/helium-20261229-2002-default-material-edit/original)顺序应用0001到0007，核对树，禁止使用review证据分支充当源码或已有旧main。返工增量依赖此树，正逆可回，产品main不动。
- **保留已验A1/E1/E2/E5**：从7件逐个真实拆至空场，Delete零写、撤销恢复、Backspace再清、玻璃重建；430×900真实模拟触摸连绘墙/新63×42移动按钮/拆除/撤销六缓冲正确。不得重新做这些功能或破坏新UI。原先的移动帧合并、组宿主、实际真机仍独立待验。
- **R1 / B1-B2 木材端纹**：真实4组局部grainAxis、yaw与tilt，世界Y判断导致x轴0/.47、y轴倾60°各4/6面错，y轴竖直正控全对。消费者已知本地轴和真实面，只在真实烘焙编码或可证明等价的共享几何语义提供切端标记，不用世界朝上或宽高比、不增加第二座权威。保持原局部UV/全部真实ID及旧城市全缓冲，必要字段在既有契约中验证。实际6面×有关轴/角度组合、移动/变长/倾斜/复原；横梁的垂直端面必须年轮、水平上面顺纹，斜柱依然同本地轴。屏幕真实近景正反例；仅字符串匹配不验收。
- **R2 / B3 饰面目录**：现有实际木目录只有natural_grain=0、planed_varnish=1，fi1在新shader被改作刨光而fi>=2无法通过真实材质接口。已有存档idx1原义清漆必须兼容，不悄悄改；新增独立刨光/清漆语义时在惟一目录、UI、真实aSem/加载验证、预览/撤销一致，拒绝未知及错材finish；实际三个选项/灰底材质/反角度粗糙度变化，保存/恢复（没实际存档测试就WAIT）。
- **R3 / D3 透明玻璃**：候选透明CREATIVE_GLASS_FS与finishCol函数原样，实际真实单片透明6003贡献像素在三时段realistic→cel_crisp均0变化，整个画布281296/281287/254526。接入实际透明路径的同风格、受控暖色光泽与可辨材质色（不改几何、不刷全场、不转实体）；共享1材质、alpha排序/Fresnel、透后景/金属框与大范围镜面不混，单片/多片不相交真实同机位A/B/A+显隐掩模，日/暮/夜均正控及失败反例；交叉OIT诚实WAIT。保留玩家默认唯一手绘与developer诊断。基准12张原图和实际面分类脚本已归档。
- **R4 / F1-F2 真消融**：A3已接真实uniform但尚未证明五材质同灰近中远×昼暮夜、木纹/噪声/阴影等各自收益。固定真实构件与机位，宏光阶/材质细节实测2×2，真实禁用/恢复，标局部材质失败而非假全PASS；保留六缓冲/原始色/构件拆除/move及Renderer程序链接，局部非全屏像素指标，预算及移动帧合并以真实消费者为准。仍需真实可看A/B/A截图和实机WAIT，Zero source-only PASS。
- 官方依据：[Godot spatial shader 4.4](https://docs.godotengine.org/en/4.4/tutorials/shaders/shader_reference/spatial_shader.html) 区分局部法线与世界/观察空间，给R1确定面身份；[Blender 4.3 Wave Texture](https://docs.blender.org/manual/en/4.3/render/shader_nodes/textures/wave.html) 同对象方向区分带状/年轮与噪声扭曲，给R1局部自然纹理；[Three ShaderMaterial](https://threejs.org/docs/pages/ShaderMaterial) 自定义shader的实际uniform与不同材质路径，给R3/R4真实消费者验收。不是照搬引擎或模型，不另增来源总数直到去重。仍按单包8正12反、联合6正8反最低要求；历史实证全重现，无新依据不重复做额外A/E工具。Helium先增量与真消融，Sol独验，再Astra收束。


22:44 新回件：B21/B22 8份增量、10原件逐字节归档，[独验](https://github.com/handlast/vector-world/blob/191153a940c64af8d50291b7f97fd3e26d68e6f9/reviewed-receipts/helium-20261229-2240-material-followups/INDEPENDENT.md)。同一 da34bdeb...分别精确正/逆/再正，B21 366/366，B22 362/366，4个旧合同失败须真实修订并保持兼容；两包玻璃代码重叠，不能盲叠。真实材料消费、视觉A/B/A及联合消融仍未过，未勾完整待办。用户对照小屋截图：瓦片/木板厚度真实、错位合理、接缝暗部、暖光与有色阴影，当前塑料感和规律条纹不足。用户明确要求用稳定随机噪声区分每一砖、木板等：从既有 stableSubpartSeed 身份取得非高频、可重现材质差异，受限微几何变化仅在真实结构和有效宿主开口/接合面/碰撞/尺寸不变时使用；避免每帧闪烁、规则条纹、固定建筑特例。以真正手绘近景和全屋画面验收，不以色值变化数冒充艺术。保持 79bb1d5d R2 玩家体验与旧测试。已启动云 Astra 6.3 High Standard 新增合装任务 CREATIVE-MATERIAL-CRAFT-2（thread 6b3381d8-c294-83e9-99af-f440816470c3，turn 01a2c242-f56d-72e5-9452-19bc8ef2282f），先验B21/B22真实三渲二、玻璃、木工、移动，与现有手势兼容；真实几何微瑕疵按可安全完成范围接入。原任务编号/优先级不变，不另派同义Helium。产品main不动。

22:49 用户补充：现画面缺乏体积感。把体积感作为现有材质光照验收而非新工具：同一木板/砖的顶、侧、正面应有清晰明暗和冷暖层次；实体厚边、受限倒角/错位且不破坏真实接合和洞口；接触处真实或明确标注的视觉阴影、暖日光与冷天空补光，暗部有颜色不糊成黑，避免用高频重复纹理、描边或全屏滤镜冒充。未通过真几何/接触阴影能力须诚实标后续。已向当前 CREATIVE-MATERIAL-CRAFT-2 同一在途任务追加验收（不扩大封装范围，不重复派单）。


## 22:50 体积感参考与后续独验（不另领在途工作）
用户新目标是能从近景感到木板、砖、瓦有厚度与层次，而非单纯颜色纹理。以下三篇一手资料已在当前 README/priority-index 及仓库 code search 查重，未找到完全匹配；不确定全历史索引是否遗漏，故暂不改来源总数/任务编号。
1. Gooch, A., Gooch, B., Shirley, P., Cohen, E. (1998), *A Non-Photorealistic Lighting Model for Automatic Technical Illustration*, SIGGRAPH, DOI 10.1145/280814.280950，[作者原文](https://users.cs.northwestern.edu/~ago820/SIG98/paper/)。其原理是表面方向通过明度和冷暖变化表达而不是把背光压黑。沿 A2/A3/F1：同底色木/砖/石三面，固定镜头与日照，分开观察真实 Ng 的宏光阶和微纹理 N；镜头转30/60度、太阳转向后面色响应正确；保留实际投影阴影，不能使背光全部同色，也不能由局部噪声触发宏观光阶。
2. Mitchell, J., Francke, M., Eng, D. (2007), *Illustrative Rendering in Team Fortress 2*, NPAR（[Valve 开发者原文](https://cdn.steamstatic.com/apps/valve/2007/NPAR07_IllustrativeRenderingInTeamFortress2.pdf)）。实时渲染在颜色、光照转折和有限的边缘高光中维持形体辨识；不是要复制此作品风格，而是借用光线下连续的形体阅读。沿 A2/A3/C2/F1/F2：画面不含高频轮廓描黑，厚边的亮/暗必须随光方向移动；同一平板和有真实厚边子件在三方向灯光下对照，别给远处每个砖边一条闪亮线；保持材质同底色可辨。优先测试已有真实几何而非额外做滤镜。
3. Google Filament [Materials: Ambient occlusion / multiBounceAmbientOcclusion](https://google.github.io/filament/main/materials.html)，官方引擎材质规范。间接光遮蔽与多次反射的有色暗部是不同于全局亮度调低的计算，砖材对照例尤其贴合目标；移动端默认开关有性能取舍。沿原 VW-299/306/EYE/F1/F2及C2：真实同一块砖靠近/远离另一块、墙脚与悬空两面对照；贴近处变暗且不全黑，移走恢复、无缝时不生成虚假暗线；阴影接收实际消费者明确。若只有AO近似显示则标 DISPLAY_APPROX，不称真实动态遮挡；保性能及远景稳定。
独验设计：同一真实场景四格（现有几何+旧光、同几何+方向色阶、真厚边/接触阴影+旧光、两者联合），A1/B/A2，固定相机/曝光/选择状态。检查形体正控和阴影反例，保持同源向量零写或仅受控可逆几何、门窗真洞及玻璃独立。Astra 已在途，当前只加后续验收参考，不新发同义任务，不声称这些技术已接入。

# 00:16 Helium 蜂群｜30个可独立验收的P0/P1/P2前置切片
所有者要求提前发几十任务、按任务ID并行分类；本批30个唯一切片号 `B25P-01..30` 绑定原VW，**不新增正式VW号，不重复已领取H4–H8/H10–H15，不重写B25的通过部分**。目标：早上集中回件时可给Astra真正可消费的前置，不是再造一套独立渲染器。用户可要求这一批提前发送；默认其余夜间补丁09点多统一回传。
- 精确玩家基线 `754fd43538a82a850921c900cc053cf67258cbfd`，沿[B23/B24](https://github.com/handlast/vector-world/tree/b0d37c4259a2028571bd712abccf13ffe34c0a99/reviewed-receipts/helium-20261229-2350-h9-volume-prep) 正向叠加得到148f869ffd25f4641f9a130300995a965e65fd10，再按[B25原件](https://github.com/handlast/vector-world/tree/ba6a80431a84b07657f0bd4483495e054ec214a5/reviewed-receipts/helium-20261230-0010-b25-revise) 顺序四patch得到 `78e1ebd0a182f90f2379eaeafdc9614136d29eeb`。所有切片先核对应实际文件/索引，禁止从产品main另起特例。仅候选前置，不改main、不替代App/正式合装。
- [根独验](https://github.com/handlast/vector-world/blob/ba6a80431a84b07657f0bd4483495e054ec214a5/reviewed-receipts/helium-20261230-0010-b25-revise/INDEPENDENT.md) 668/668，已证明真实12tri回退、canonical seed、3组不同实际顶点、同朝向0/.47/π/2接合、tile相位标记和稳定join ID。不重复这些作为新成果。
- **统一门槛**：每一个切片8正/12代表性反例（有意义、实际执行，不复制同一测试换数字凑数），联合每组6正/8反，包含历史真实失败。每组保留已通过功能。按独立可逆patch + 精确BASE/TREE/SHA256、命令、实测输出、失败/WAIT边界；对共享文件依赖先序列化再联测，其他分组并行。每个切片回报告，若数个切片改同文件可打一个组patch且列各切片覆盖编号，不制造30份冲突重复代码。真实app/headless软件WebGL2可跑则真实截图/交互；原生GPU和真人另列WAIT。不要猜色值或额外增加高频噪点，严禁固定小屋/特殊seed。每组最低消融：关闭新增功能A-B-A恢复原源/六属性/预算，测试实际真输入、真实输出，而非只看descriptor。
 
## A｜H1 实体厚边和受限倒角（5个，先A01，A02–A05基于合同并行；唯一文件owner subpart_bevel_geom）
- B25P-01 **P0 VW-635/671** 偏移限幅与输入验证：0.24m砖+X偏1m旧maxX=1.12m，必须拒绝或受显式物理/材质上限约束；NaN、Infinity、负厚、极小尺寸、错误face、外部参数不可穿界。失败不产生几何或账本写入。
- B25P-02 **P1 VW-621/635** 调整后的宽高厚安全域：变形/倒角合用时检查最终几何凸性、非零面积、无翻面、无退化三角；最窄0.002m与最大合法切角、负偏移后的尺寸边界；真正射线和有向三角检查。
- B25P-03 **P1 VW-635/637** 局部坐标：长轴、倾斜、旋转、平移后切角随构件转，原锚点/尺寸源不变；使用现有真实manualPart变换，不另造旋转函数。
- B25P-04 **P1 VW-671/431** 真实面元数据：六面UV方向、材料语义及切端真实传入；新增切面如何继承相邻面，0倒角路径六缓冲及12tri原值一致，禁止默认陶砖色覆盖原材。
- B25P-05 **P2 VW-503/504** 从真实三角计数验证普通与倒角成本，近处用有限倒角，远处回原几何不变源ID/拾取；产出可消费的预算合同/实测，不另做H6已有LOD全局实现。
 
## B｜H2 稳定逐件工艺（5个，owner subpart_stable_variation；与A04接口协定，不碰H4-H8在途shader）
- B25P-06 **P1 VW-187/393/430** 实际颜色消费：原探针3子件不同形变和luma但aCol SHA相同；由现有aCol/玩家基色输出稳定、低强度每件色差，原base色输入保留；同灰基色三材不抹成一色。
- B25P-07 **P1 VW-431/434** 粗糙度/光泽传递：复用真实材质工艺编码和现有消费者，有支持的材质才传不同粗糙度；不能凭空新增uniform或全屏改色。无实际入口则返回明确适配合同及WAIT，不假称生效。
- B25P-08 **P1 VW-393/430/637** 子件ID在移动、旋转、撤销、存档复开稳定；复制采用新父ID，原件不变，局部增删保留未涉子件自然差异，用真实deriveCreativeParts输出验证。
- B25P-09 **P1 VW-621/671** 洞口/薄玻璃/薄板/支撑的变形保护：实际裁片和真门窗孔不能被噪声堵塞，限制真实可见外边，保持原连通；玻璃不做随机翘曲。
- B25P-10 **P2 VW-431/434/671** 材料工艺差异校准：木材仅顺纹/轻微色差，砖石局部崩角，水泥温和不规则，金属不做木纹，玻璃平整；用既有材质库创建同底色五材近/中距对照，不把颜色噪声做成条纹，记录真实像素/顶点数据。仅现有候选接口。
 
## C｜H3 接触保护（6个，owner subpart_contact_integrity；先C11/12，13-16独立真实fixture）
- B25P-11 **P0 VW-175/176/621** 正交接合：两砖尺寸.24×.06×.12，center=(0,.03,0)/(.18,.03,0), yaw0/π/2，真实接触两方旧[]；识别换轴/正确face，不能仅跳过不同yaw。加入180度反向、90度互换宽深。
- B25P-12 **P0 VW-621/635/671** 真接触面重叠域与容差：世界AABB空角/边缘仅擦触/近而未贴、5mm故意缝隙、隔层、不同比例不得误锁；局部面法线和实际接触范围核对，不能因角度容差放大而过锁。
- B25P-13 **P1 VW-175/176/637** T接/不同长短与偏心：实际接触的局部面范围保留，无关暴露边可变化；不能为了贴合硬裁整面；记录局部锁区/能力边界。
- B25P-14 **P1 VW-635/638** 倾斜/不同高度：真实已编辑构件获取现有局部变换；支持可证明的共面情况，不支持就禁形变或明确WAIT，勿声称任意3D接触已解。
- B25P-15 **P1 VW-617/657/658/621** 真开洞残片邻接：门窗四周只保护实际接触和洞边、非开口区域允许微差；使用实际WALL-OPENING产物与洞心射线，不另做H10路径开门。
- B25P-16 **P2 VW-503/504/671** 密集砖/栏杆接触计算局部化成本：空间候选粗筛与正确窄相对照，实际1024子件、局部改一件不影响无关接合/源；给实测成本和精确一致性，勿改全局H6实现。
 
## D｜H9 墙角连续构件（8个，owner wall_corner_join/material_span；D17–19先约定实际属性，再D20–24）
- B25P-17 **P0 VW-175/176/637** 真实局部UV：已证同构整体平移(4,8) UV SHA改变，去world x+z，沿局部壁面/真实弧长与竖向连续；平移与任意yaw不改变相同局部纹理相位。
- B25P-18 **P0 VW-671/431/434** 角接子件继承真实相邻砖材料、aSem和aCol：默认[2,0,0,0]不能代替实际砖[1,seed,0,129]，用现有真实surfaceMode/颜色和稳定seed，分别检查木/砖/水泥/金属/玻璃。
- B25P-19 **P0 VW-175/176/181/613/671** 实际消费者适配前置：用隔离测试入口调用真实planGesture→deriveCreativeParts→bakeSector，原三外角射线0，接角后3个点有真实命中，外负控0，附sourceID+子件ID/三角预算/拾取映射；可提交最小适配函数供Astra，不直接改正式app/bake公共接口、不外挂无身份mesh。
- B25P-20 **P1 VW-637/638** 接角相邻源/版本关系：移动/旋转后的重建身份稳定；改厚/删段/重加/撤销/复制时身份变化规则明确，不能用世界坐标或错误段号。
- B25P-21 **P1 VW-175/176/621** 不同材质、玩家颜色与厚度交界：几何合法收口但不偷改原配色，不让材质相位跨不兼容界面；双材质及透明与实体真接口，对不同高度和宽度标有限范围。
- B25P-22 **P1 VW-181/613/637** 宿主实际弧长相位：直线多段、90°转、闭环首尾的真实砖排/木条连贯；实际UV首尾数值/图像对照，而非phase=true描述符。3cm/20cm/40cm厚度并非硬编码。
- B25P-23 **P1 VW-175/176/671** 接头与相邻砖实体合约：共同边界合法、内部重叠/空腔/角尖、自交要用真射线或实体检查；可清楚声明受限范围，保留故意缝隙；不重复B23已过角填几何。
- B25P-24 **P2 VW-503/636/638** 接头生命周期与局部重烘成本：L/闭环真实主体，加入/撤销/移走墙，接头随源消失；源关系/版本/拾取/6缓冲恢复，预算从真实新增tri算，不新增第二账本；供Astra联合。
 
## E｜联合消融、验收证据（6个；等A-D各相关slice，单独验收者并行不同fixture）
- B25P-25 **P1 VW-621/635/671** A+C联合，真实相邻两砖、T角及垂直支撑，关闭/打开/关闭受限倒角，接触正控、洞口负控、无渗漏无来源漂移。强调真实锁区而不是字段。
- B25P-26 **P1 VW-393/430/431/434** A+B联合，三不同seed真几何与真低强度色差、同seed稳定，禁随机色污染、真实工艺方向、六属性、长度变化与重放，输出A/B/A。
- B25P-27 **P1 VW-175/176/181/613/637/638** C+D联合，实际画L/闭环/反向/急角，局部贴合处可保护、源身份不丢，失败整笔无写，留出后续自动门窗与屋顶接口（不另做H10/H11）。
- B25P-28 **P2 VW-503/504/671** A-D共同内存/三角/重烘成本与旧版本对照；报告真实运行、实际变化位置、本地局部消融，预算不通过时降级而非偷删。
- B25P-29 **P2 VW-425/431/434/671** 实际同机位近/中/远观察：只看实际新几何及材质微差的开/关，保持同灯光同相机、阴影任务在途不改；供后续H8用真实眼睛/画面，不把图像SHA差数当美术好看。缺WebGL2就标WAIT，不伪造截图。
- B25P-30 **P2 VW-636/637/638/671** 独立组之间的正逆复跑与合装清单：依次核A→C→B→D→E（共享文件只由唯一owner合并），逐子包开关/逆向/重放；保留实际旧668回归，列可直接消费、仍REVISE、WAIT、冲突文件与精确树、Astra最小接入点。不能把工艺、几何测试通过冒充实际小屋完成。

执行：把切片号和绑定VW列在每份报告中，按P0优先，P1核心，P2联合；组内同源不能并发修改覆盖。每个蜂群先做相互独立fixture，共享源码由组owner串联；独立patch跨组可分别返回，全部回传尽量集中，产品main保持不动。已有11个关卡继续按原任务，不被本批打断。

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

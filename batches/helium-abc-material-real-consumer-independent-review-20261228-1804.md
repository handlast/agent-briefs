# 18:04 | A/B/C 三包四件独立复核：实际材料函数已出现，仍须接入并修面域
产品 ART 精确候选 60b086bf24ee2de539083231789032951184d3bb / tree9c7ac29492ce8518ccd5242b0c2521561c07c578。四份附件58681B，逐件 SHA256、字节、tree、正逆4/4吻合；联合tree 856d829e151b67291e6e6fe074327f3e47cc15d3，完整逆回ART。Node24 独验新增四套74/74，原 city/art 共15/15，合计89/89。仅虚构普通建筑可编辑显示，无产品main发布。

## 有效进展
- A/B 的 applyWallFinish→bakeSector 实际 aCol/aSem 发生变化且 position/normal不变，修复旧纯描述零变化；冻结角色数组和几何副本修复旧Set/引用错用。B真实木件局部水平平移6.25cm及yaw旋转原例通过。C新增墙漆16号的真实GLSL入口，原道路paint 8号默认路径未被主动改变；木图样加有限像素足迹消隐。5个许可参照元数据可作为候选，尚无真实素材接入。
- 真软件WebGL2 Chromium158，在 seed11/count10/terrace/day/corner，960×540，冻结时间2.5：原ART与候选未应用墙漆默认图像有35像素任一RGB通道变化>10（非完全一致）；真实临时测试在原render入口仅调用已交applyWallFinish并置换nw_01的113个合法材质构件，像素变18821，A/B/A还原逐像素相同。四次GL0、无错误。**此处是根隔离测试注入，不是对端补丁自身正常入口已完成**；现候选生产显示源码仅有applyWallFinish定义，没有正常生成或编辑入口调用。截图已给所有者，仅预览证据，非原生GPU。
 
## 必须返工
1. **面域未被消费**：三个seed实际墙分别 nw_01/core/main、nw_01/core/main、nw_01/gf/front/plinth。即使 faceDomain='interior' vs 'exterior'，实际 bakeSector 五缓冲位级完全一样，全部24顶点均sem16；一面涂层变成六面覆盖。需要真实内外面在同一构件的各自描述与面范围消费，避免厚度/几何/ID变化，不靠重复面；保旧621已经验收的有限范围。正常应用入口应使用该可验证合同，不能只手工置换。
2. **底层可绕开材质约束**：真实 road paint street/cw/ave_-1_-5.8，在三个seed直接向 bakeSector 传 semOverride=999/albedoOverride=[-2,2,999]，均被接收且实际缓冲含这组非法值；shader任何>15.5均落入墙漆路径。只冻结帮助函数不够，真实消费者必须校验受支持语义、数值域、来源角色/面域和正确的材质版本，旧道路标线保持。失败后不改变原资源。
3. **局部坐标仍缺竖直自由移动**：三个实际 canopyWood 的 poly 整体Y +.0625m，局部模式16个UV分量仍偏移0.0625m（横向 origin 与yaw例确实修）。当前 local y仍是既有世界高度，需明确定义真实物料原点、构件平移与缩放的语义；跨同一材质连续表面的世界锚为显式选择。另本轮90栋实际默认木/金属等全部自动切换局部UV，seed11/17/23实际分别107160/246894、105336/263022、111168/255612顶点的aUv改变，position/normal/aCol/aSem逐字相同。默认兼容须按明确开关或用户审美评审后决定，不能自报默认完全不变。
4. **PBR标杆不等于实证**：5个链接能直接打开。官方[Concrete Wall 006](https://polyhaven.com/a/concrete_wall_006)明确纹理宽2m，候选2.4m只是我方设定；[Red Brick](https://polyhaven.com/a/red_brick)宽1.4m，候选1.2m；[Wood051](https://ambientcg.com/view?id=Wood051)、[Plaster001](https://ambientcg.com/view?id=Plaster001)、[Metal032](https://ambientcg.com/view?id=Metal032)最低列出1K JPG ZIP约6/7/3MB，未验证候选512px/1MB目标是真实资源大小；金属“brushed”与URL仅描述平滑也不能默认等同。保留为候选目标，不下载，不虚称已接PBR贴图。woodAccent的sheen目前随UV驱动标量粗糙/高光，并非已实现依赖光方向的完整各向异性反射。后续需真实同几何材质对照和有界代价。
 
A/B/C 已实质跨到烘焙及shader，当前增量REVISE，但真实可用的底层函数/纹理方向/光照改善证据保留。D/E/F 原包仍待回。不临时合入产品或新建独立工具；针对上面四个真实缺口复用原号。后续重点转向真实可玩的建造Demo，不要求剩余所有研究完成才能体验。

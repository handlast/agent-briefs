# 13:50 三源｜公园绿地与植被不是随便多撒树
当前 LOOKDEV-1 云Astra High 正在接既有静态预览的晴日/暖斜阳真实显示，**不重复领它的显示改动**。本轮研究另一条聚落真实绿地消费者；只做虚构普通建筑环境，禁止复刻现实学校/现实地点或收集真实街区地理、现实工程或玩法作用。

## #348 Oliver Deussen, Pat Hanrahan, Bernd Lintermann, Radomír Měch, Matt Pharr, Przemyslaw Prusinkiewicz (1998)
*Realistic Modeling and Rendering of Plant Ecosystems*, SIGGRAPH '98, 275–286，[作者机构与DOI元数据](https://graphics.uni-konstanz.de/publikationen/Deussen1998RealisticModelingRendering/index.html)，[DOI 10.1145/280814.280898](https://doi.org/10.1145/280814.280898)，[原文](https://graphics.uni-konstanz.de/publikationen/Deussen1998RealisticModelingRendering/Deussen1998RealisticModelingRendering.pdf#page=3)，已读多层管线和代表性实例近似部分。作者按地表、分布、单株模型和渲染分离，允许手工和过程化混合；近似实例降低资源，但生物真实感及误差需额外评估。借鉴现有共享树干/树冠几何、逐实例参数与真实位置分离。其离线渲染性能不外推本引擎。

## #349 Till Niese, Sören Pirk, Matthias Albrecht, Bedrich Benes, Oliver Deussen (2022)
*Procedural Urban Forestry*, ACM TOG 41(2), art.20，[作者机构](https://graphics.uni-konstanz.de/publikationen/Niese2022ProceduralUrbanForestry/index.html)，[DOI 10.1145/3502220](https://doi.org/10.1145/3502220)，[作者全文§5.1–5.3](https://www.cs.purdue.edu/cgvlab/www/resources/papers/Niese-ACM_Trans_Graph-2022-Procedural_Urban_Forestry.pdf#page=5)。模型以地块的用途及可用区域区分有序道路树列、边界/簇状绿植等，邻地语义可以影响连续性；形态与位置参数分开。借鉴仅对虚构生成场景、可选园艺构图，不借真实卫星图/地籍、现实规范或面向真实地点数据。用户自由搭建不受美术偏好强制改写。

## #350 Gwyneth A. Bradbury, Kartic Subr, Charalampos Koniaris, Kenny Mitchell, Tim Weyrich (2015)
*Guided Ecological Simulation for Artistic Editing of Plant Distributions in Natural Scenes*, JCGT 4(4), 28–53, 2015-11-19，[出版页](https://jcgt.org/published/0004/04/02/)（正文入口本工具无可读行），[作者机构全文](https://studios.disneyresearch.com/wp-content/uploads/2019/03/Guided-Ecological-Simulation-For-Artistic-Editing-of-Plant-Distributions-In-Natural-Scenes.pdf#page=1)及[机构记录](https://studios.disneyresearch.com/2015/11/19/guided-ecological-simulation-for-artistic-editing-of-plant-distributions-in-natural-scenes/)。原文全局与局部编辑、空间可控分布，借鉴局部密度和区域编辑而非每次重随机整城。无需真的模拟植物竞争/气候土壤，无DOI证据不虚构，现有已读#216采样/#141实例复用即可。
 
## 根直接运行真实代码
固定 main c24d267/tree031f1e56，Node24.24、Three r180。调用 planDistrict(seed,count)→buildStreetscape，seed11/17/23×10/30真实6组，另实际createCity(11,30) 树冠实例几何。源：[streetscape.mjs L193–224](https://github.com/handlast/vector-world/blob/c24d267347167d932f0bc8b84139ff7ddfd53852/web/tw-buildings/city/streetscape.mjs#L193-L224)，[render.mjs L19–40](https://github.com/handlast/vector-world/blob/c24d267347167d932f0bc8b84139ff7ddfd53852/web/tw-buildings/city/render.mjs#L19-L40)。
- 6/6为16树干、64树冠簇、16格栅、137街景件；树根高度全0.16m，位置digest全部 a186c8f0511983cd，最近邻间距13.7–15m。树冠 scale全为一种，每株4冠簇，大小/朝向/颜色随机。不同种子树干和树冠完整hash都改变，但位置不变（合法的固定街道设计，不是错误）；10→30同seed三组位置/外观均一致，这个旧行为要保持。
- seed11 树冠中心高3.2894–5.2097m、半径0.8000–1.4852m；seed17高3.2821–5.2445/半径.8405–1.4955；seed23高3.3017–5.1543/半径.8274–1.4689。同一模板实际80三角×64冠簇=5120实例三角，独立共享实例几何、不做逐冠相机剔除。这只是 CPU几何信息，不是GPU耗时/真实屏幕效果。不急于大规模优化，16株在当前场景非常有限；真正不足是绿地与用途尚未驱动植被区域，不能通过道路上随意撒树伪装。
- 13:26两种676返回都绕过建筑生成，却没有真实地表几何，误用generateBuilding(lot)而非真实generateBuilding(lot,seed)，28/29周围建筑件数改变（真实sw_01原334件，回执455）。677的可伪造occupancy与匿名排除不放行。GROUND-STREET-1 已验真实坡街切片，不等于整块公园的高程源。正确顺序：真实用地→真正的地表消费→同源空地占用→小范围现有树干/树冠复用；无需新植被引擎。

## 现有编号精准前置（13:50，非新编号）
**676优先可领取**：从已回两份中选较好内核，仅修实际根seed错位，比较真实seed11 sw_01原334→0、同seed剩余29栋ID/真实全部几何缓冲逐字节不变、其他道路树位置不变；把ground descriptor变成原buildStreetscape/bakeSector真实消费的一部分，与原底板无空洞/重复重叠。用可选虚构静态范围，不碰默认和生产；只记录真实能走的入口。现有主线+原已验坡街的适用边界谨慎衔接，不为公园另造地形；无法做到标WAIT而非出假图。
**677待676真实地表**：借原工具判实际同版的真实空地/core/边界与合法表面；不信任传入coreBounds:null、空 buildingParts或excludeBuilding=true。先准备一处真实公共绿地和既有树干/冠、花坛/围栏若可实际表达；仅小范围成功夹具。拒挡入口、漂浮、范围超界、错源、未知地表。缺真实地表不继续扩散。
**643/现有167资料**：公园和住区可选“边界列、集中树簇、稀疏开放地”三类共用已有构件位置规则，区别街边固定行道树；用同seed同地块区域局部变密度/风格，邻区、已手动编辑的对象及原16树不变。与677共享唯一真实源，不独立重做植被放置校验器；真实区域没通过前WAIT。先明确真实候选接口，LOOKDEV-1仍处理显示不复制。
通用：只复用原编号，按真实依赖顺序领取；每个有变更包至少5实际正例+3适用独立反例、历史反例复跑、真实联合消费者、精确基线和逆回、资源成本，浏览器/GPU未验标WAIT。接收器最近一页只有已处理边界来信，没有看见更新；不要重验旧件。

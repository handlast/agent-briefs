# 17:50｜真实窗口分组、曲线构件及转角整体性

## 新研究231–233
1. Jennifer Chandler, Lei Yang, Liu Ren (2015), *Procedural Window Lighting Effects for Real-Time City Rendering*, ACM I3D, DOI [10.1145/2699276.2699290](https://doi.org/10.1145/2699276.2699290)，[作者全文](https://www.leiy.cc/publications/procwin/procwin.pdf#page=1) §3、5.1。以纹理域标识房间位置，亮灯覆盖比例、亮度和颜色分别调，跨转角虚拟室内可能不一致。借分组与可控制明暗，采用VW真实窗成员及显式显示分组，不用纹理虚构房间作为真实内景/空间权威，不照搬论文性能。
2. Johannes Edelsbrunner, Sven Havemann, Alexei Sourin, Dieter W. Fellner (2017), *Procedural modeling of architecture with round geometry*, Computers & Graphics 64:14–25, DOI [10.1016/j.cag.2017.01.004](https://doi.org/10.1016/j.cag.2017.01.004), [作者机构摘要](https://tugraz.elsevierpure.com/en/publications/procedural-modeling-of-architecture-with-round-geometry/)。常规直角语法扩展到柱/球坐标以及高层输入安排部分；目前只借独立曲线参数域，有限分片重用现有凸棱柱。不移植全套网格/布尔引擎，全文未独立取得。
3. Richard Herriott (2016), *The topological relations of corner buildings at street junctions*, Journal of Architecture and Urbanism 40(4):322–334, DOI [10.3846/20297955.2016.1246988](https://doi.org/10.3846/20297955.2016.1246988)，[期刊摘要](https://journals.vilniustech.lt/index.php/JAU/article/view/2390)。从街道关系与类型讨论转角连续性及可读性，不能只靠量化指标判断质量；借实际主次面/街道关系，不规定真实城市规划或强制统一美术口味。

## 根真实扩大样本
继续使用公开候选 `60b086bf24ee2de539083231789032951184d3bb` tree `9c7ac29492ce8518ccd5242b0c2521561c07c578`，Node24真实40 seed×30（110 houses），对实际 `generateBuilding` 中上层窗及背墙语义统计：
- 1393个实际win成员，571发光（40.99%，非屏幕亮窗比例）；865个按楼/楼层/面/bay对分组，528个有两个窗成员，528组占用状态完全相同（0不一致），但528组每组两成员的 room 字段全部不同。源码实际 room 是 warmFactor（暖/冷色值），不是室内房间ID；分组仅语义显示启发，不能说同一实际户。
- 背面实际326个win/solid槽位，163为solid，全部遵循(b+f)%2，零例外。26栋住宅双canopy，110 front及26 left，真实seed11 sw_05 固定两面canopy/emit/front/0 + emit/left/1。主次面独立可调及用途一致优先，数量不作为审美惩罚。
- 真曲线需求与已验615/616实际凸分片适配不同：先让一个通用有限弧形饰边/拱形门楣由明确半径、角域、厚度、锚点表达成现有合法凸片；不冒充真正可通行拱洞。若圆弧中心角每段Δθ，外圆弦高误差 r(1−cos(Δθ/2))，需由真实离散边核实误差/数量预算。
- 此为实际生成数据，不是实际像素/GPU或美术分数；无原生图不能宣布视觉效果通过。

## 执行
- 648补明确显示分组ID/冷暖字段语义和固定两bay的真实量测，按房间资料可用性区分真实与建议，避免按窗随机或自报像素；不新建任务。
- 643补转角实际双主面/道路语义观察，650已交 HOUSE-ART-2 不重派，后续再考虑跨面窗/檐口连续性，角色数量不是审美分数。
- 新653 P1 READY，有界弧形装饰剖面的真实凸片bake消费者，复用合法域与已有原件（615/616/183等），不造全新几何引擎。与当前 Astra 649–652 独立研究路径，不影响住宅增量；无实际弧面/可通行入口不能谎称实战。
- 646唯一任务17/117/291/221，233来源，402已回候选74/243/85不变；产品main c24d267不变，HOUSE-ART-2正在执行，不重复启动。

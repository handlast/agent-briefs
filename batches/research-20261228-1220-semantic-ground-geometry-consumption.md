# 12:20 三源：用途必须被实际几何消费

## #339 Oriol Rogla, Nuria Pelechano, Gustavo Patow (2017)
*Procedural Semantic Cities*, CEIG 2017。[Eurographics原始记录](https://diglib.eg.org/items/2b9bee9a-431f-47cc-891e-08cd92e447be)，[DOI 10.2312/ceig.20171217](https://doi.org/10.2312/ceig.20171217)，[作者全文§3](https://diglib.eg.org/server/api/core/bitstreams/34e3cdf2-d94e-4fd6-b631-36bce0247377/content#page=3)。已核出版元数据和方法段。来源先获得地块类型（含已有GIS属性或可说明的推断概率），再以规则生成地块与道路几何并保留语义。其简单方格生成只是研究示例，不代表非格网已解决。项目借鉴真实语义随几何派生以及缺失显式标明；不引入CGA、现实地理或行人仿真。676/664：实际调用的用途决定是否生成楼和哪些真实入口部件；不以标签或自报来源冒充。

## #340 Carlos A. Vanegas, Ignacio Garcia-Dorado, Daniel G. Aliaga, Bedrich Benes, Paul Waddell (2012)
*Inverse Design of Urban Procedural Models*, ACM TOG 31(6), art.168，2012-11。[作者机构](https://www.cs.purdue.edu/cgvlab/www/publications/Vanegas12ToG/)，[DOI 10.1145/2366145.2366187](https://doi.org/10.1145/2366145.2366187)，[全文§5.1–5.3](https://www.cs.purdue.edu/cgvlab/www/resources/papers/Vanegas-ACM_Trans_Graph-2012-Inverse_Design_of_Urban_Procedural_Models.pdf#page=6)。作者以区域类别及可调参数驱动道路、地块、公园和建筑，并可量化输出指标。借鉴配置参数独立与真实指标回读：同一seed调整公共空地比例或用途，实际建成对象数量及公共区域面积应发生可核变化；玩家自由编辑不受生成的偏好强制纠正，不在本阶段实现求解器或人口仿真。对应676、631与679；只准备最小真实平地边界例和输出，坡地与实际玩法仍WAIT。

## #341 Esri ArcGIS Pro 官方参考：Create TIN
[官方当前文档](https://doc.esri.com/en/arcgis-pro/latest/tool-reference/3d-analyst/create-tin.html)，非论文、无DOI。已查 Input Feature Class/Type 与 Constrained Delaunay 参数段。地表构建可以区分高度采样点、带高程的边界线、指定区域、空洞/平面与表面属性；几何边界与标签有不同责任。借鉴虚构游戏同源地表：用同一版本化记录定义地表及道路/绿地边界，再由显示、地块、道具、入口共同读取。仅抽象接口思路，不采用外部库/现实工程道路或桥梁规范；现有向量棱柱或真实已有网格接口可表达才接，否则WAIT。673/223/224/226/465/469/678既有编号，不另造TIN引擎。

## 新一轮实际证据
12:18两批共同树075895ef2c7417e3ad0407ac3c2b4a5da86dac4c、220/220原测、逆回基线。真实sw_01绿地标签仍产生334件；nw_01菜园中心在实际core；不同seed两条线(2,0)高差0.584553745m却均ATTACHED；同sourceId可因baseY改变5m。详[12:18回执根独验](helium-settlement-eleven-independent-review-20261228-1218.md)。本轮不加新编号，采用[聚落真实消费者前置批](helium-real-settlement-consumer-prep-20261228-1220.md)。

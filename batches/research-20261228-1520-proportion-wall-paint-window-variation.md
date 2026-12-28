# 15:20 三源与真实90+90栋｜先解决比例、独立墙漆、窗口节奏
沿所有者15:00已指派三个包（642、671/621、651/654），不新增编号、不重做旧工具；仅虚构一般建筑的视觉和自由搭建，不据此设计任何现实工程。
## #357 英国政府技术住房空间标准（2015，2016更新）
[官方文档](https://www.gov.uk/government/publications/technical-housing-standards-nationally-described-space-standard/technical-housing-standards-nationally-described-space-standard)，§1–10、Table 1。仅作为一类现代住宅尺度参考，并非东京/云南/欧式乡村通用规范或游戏的限制；内容区分总内部楼面面积、房间面积、楼层数、净高而非总层高。借鉴：不要把3.2m楼层高度直接当室内净高，也不要把外轮廓面积说成室内面积。没有真实内部楼板/房间数据时，内尺度明确UNKNOWN，不臆造或宣称建筑符合规范；仅在自动生成提供可选观感参数，玩家自由。
## #358 Khronos glTF KHR_materials_clearcoat
[正式扩展定义](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_materials_clearcoat/README.md)，实际层叠介质反射模型独立底层与涂层的强度、粗糙度；不是所有哑光墙漆都有透明清漆，不建议为普通墙全面引入clearcoat或把漆当金属。借鉴饰面与底材/几何身份独立、粗糙度和颜色不耦合。现有自研WebGL shader不是该BRDF，不声称兼容或搬代码；先用真实已有饰面接口，特殊涂层仅提案。
## #359 Wu, Yan, Dong, Zhang, Wonka (2014)
*Inverse Procedural Modeling of Facade Layouts*, ACM TOG33(4)，[DOI10.1145/2601097.2601162](https://doi.org/10.1145/2601097.2601162)，[作者机构](https://asu.elsevierpure.com/en/publications/inverse-procedural-modeling-of-facade-layouts/)，[作者原文§5–6](https://peterwonka.net/Publications/pdfs/2014.SG.Wu.InverseFacadeModeling.pdf#page=6)。层次分割、相对宽度但薄构件保留尺寸，根据区域编辑重复规则、窗位置尺寸保留有意识对齐。借鉴分组变化而非逐窗独立噪声；不引入新优化器/图像逆建，不扫描真实地点或复制受限作品。
## 独立真实源码运行
ART 60b086bf24ee2de539083231789032951184d3bb tree9c7ac29492ce8518ccd5242b0c2521561c07c578 clean, Node24。planDistrict(11/17/23,30,art)→generateBuilding(lot,seed)，stock与terrace各90栋。直接读取实际glass角色且id匹配 main/setback,fN,front/back/left/right,winN；排除首层商业玻璃、门及非标准窗，按同栋同tier同face相邻两非空上层比较真实局部沿立面窗宽/位置、窗高，量化到毫米，不比较楼层绝对Y或发光。该统计不是全窗墙面积或室内洞口检测。
|art|楼栋|真实上层win玻璃件|相邻层对|相同窗口尺寸及位置|
|---|---:|---:|---:|---:|
|stock|90|6431|1991|1506 (75.6%)|
|terrace|90|5294|1639|1245 (76.0%)|
terrace中8 house，层高3.2m、楼身总高6.4–9.6m（不含屋顶），外宽7.4–11.538m、深10.79–13.841m，玻璃窗宽2.4–4.6m、玻璃高全部1.92m，16个非空相邻层对中12相同；仅玻璃区域不是通行净洞尺寸。25 office层高3.458–3.728m、窗玻璃高2.525–2.721m；25 office的615相邻层对中474相同。以此证明用户感知的重复，不等于应把所有办公室窗打乱。
墙色：terrace实际8 house为2种主墙色且全部precast，13 curtain_wall仅1个主墙色；六类每类1–2种。各90栋实际生成构件中paint相关角色为0，不代表图像没有彩色墙。现有 [palette.mjs](https://github.com/handlast/vector-world/blob/60b086bf24ee2de539083231789032951184d3bb/web/tw-buildings/city/palette.mjs) CITY_ROLE_SEM.paint→8；[shaders.mjs](https://github.com/handlast/vector-world/blob/60b086bf24ee2de539083231789032951184d3bb/web/tw-buildings/city/shaders.mjs) 8号固定rough=.65/spec=.05，不是独立墙饰面；实际buildStreetscape(planDistrict(11,30))两art均96个paint件，仅白/黄，原源是道路标线。**不可为墙漆直接改全局paint分支导致道路标线一起变化。** 原有paint支持存在而没有墙漆真实消费者，优先复用隔离面饰面、役语义/材质，不另起新渲染器。
## Helium 三包追加验收（原号）
- 642 使用上述实际源作为基线，净高/内部面积区别总高/外包围；至少3类真实楼型和两种seed，对应的真实门窗尺度、人体参照仅作建议；无真实内部输入明确UNKNOWN。不同风格共享基础长度单位，比例建议可覆写，不静默强改玩家。
- 621/671 保持 road paint 96件角色/颜色及实际缓冲原样；墙漆可选择有界饰面颜色/光洁度，不改变结构材料/ID/几何/厚度，避免重复面、窗洞被填回。以既有墙面真实角色和实际消费为准，至少裸墙 vs 哑光 vs 不同色饰面同机位及跨楼型；无新角色或shader消费不能称通过，透明涂层只是提案。
- 651/654 不/maximize熵：保留规整办公与幕墙；住宅/底商相邻层组内有意对齐、不同层组允许合法尺寸/数量/位置差异，主次立面/后面独立，端部与柱、宿主/饰件匹配及旧默认不可变；房间标签真实才用。用同样90栋原/新统计对比，不设武断统一阈值，附真实样本画面而非最大化随机。原HOUSE-ART/后面联合工具有限通过勿重写。
真实用户图与硬件GPU尚未由本次统计验证。Helium可CPU先行，Dot按既有WebGL2交接实拍；三源均为新增研究条目，无新任务编号，原优先级/状态不动。

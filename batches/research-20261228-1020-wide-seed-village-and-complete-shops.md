# 10:20 用户要求世界种子扩容、城中村和可进入的特色小吃店
原始源：公开艺术基线60b086bf。flags.mjs Number.isSafeInteger，真实Node复验：123456789012345 与 9007199254740991 可成功生成30栋且首栋构件数284/440（seed11为336）；9007199254740992、9223372036854775807、-9223372036854775808、文字“城中村”均被解析回11；按钮 (seed+12)>>>0 把长种子123456789012345切为2249056133，最大安全integer下一变12。rng.mjs hash32/mulberry32仅32位状态；地块规划有不超过2^32初始hash状态，不等整个世界唯一数。实际30栋规划5种archetype；生成器明确core/main实心，以上样本存在真实core。用户要求后续可与其他游戏玩法合并，共用向量材质/尺寸/身份/命令，不做展示专用独立引擎。建议64位文本/BigInt+版本，不丢旧种子；风格作为独立字段，餐饮用途和材质为独立事实。
## 3份新一手资料
324. Melissa E. O'Neill (2014-09-05) 技术报告 PCG: A Family of Simple Fast Space-Efficient Statistically Good Algorithms for Random Number Generation [作者原文](https://www.pcg-random.org/pdf/hmc-cs-2014-0905.pdf#page=3)；64/128位状态和多流，支持独立用途域的设计，但文献周期不能当实际世界数量。配合以前Random123等研究，不把随机算法本身当种子系统。
325. Chunxiao Cui, Hang Ma, Jinqi Li, Mohan Wang (2023), Research on the Spatial Quality of Urban Village Main Streets in Shenzhen from the Perspective of Nighttime Pedestrian Demands, Land 12(10),1854, DOI10.3390/land12101854 [期刊全文](https://www.mdpi.com/2073-445x/12/10/1854)。实地问卷平山村90/南头92有效；实际主街宽度案例平山6–12m、南头3–6m，临街密集商业与使用差异。用于区分居民生活型与旅游型、巷道/主街、住宅底商和铺面，不外推通用标准或复制真实地点。
326. Tim Tutenel, Ruben M. Smelik, Ricardo Lopes, Klaas Jan de Kraker, Rafael Bidarra (2011), Generating Consistent Buildings: A Semantic Approach for Integrating Procedural Techniques, DOI10.1109/TCIAIG.2011.2162842 [作者全文](https://graphics.tudelft.nl/Publications-new/2011/TSLDB11a/TSLDB11a.pdf#page=3)。中央语义模型协调外立面、平面与家具共享事实；防元素交叉、功能不协调/缺必要构件。适合让现有构件工具真正消费店内区域，不用假店门或单独引擎。仅游戏显示/编辑，非生产和现实结构。
## 新任务
- VW-660 P1 READY：[世界长种子/文字种子的规范输入与兼容版本](../tasks/VW-660-world-seed-64bit-canonical-version.md)
- VW-661 P1 WAIT_INPUT：[64/128位随机底座与局部种子分域真实消费](../tasks/VW-661-world-seedwide-domain-stream-consumer.md)
- VW-662 P1 WAIT_INPUT：[长种子在网页选择、存档和再生成入口贯通](../tasks/VW-662-world-seedwide-url-recipe-browser.md)
- VW-663 P1 READY：[城中村街区语法与真实地块/道路生成](../tasks/VW-663-city-urban-village-district-morphology.md)
- VW-664 P1 READY：[混合用途楼体与特色餐饮/小吃商铺的类型目录](../tasks/VW-664-city-mixed-use-food-shop-role-catalog.md)
- VW-665 P1 WAIT_INPUT：[真实餐饮店室内壳、房间分区与门窗宿主](../tasks/VW-665-city-food-shop-real-room-host.md)
- VW-666 P2 WAIT_INPUT：[餐饮家具与小吃摆件的通用组合模板](../tasks/VW-666-city-food-shop-furnishing-catalog-consumer.md)
- VW-667 P1 WAIT_INPUT：[城中村及真实餐饮商铺的跨层种子联合预览](../tasks/VW-667-city-village-foodshop-seed-demo-joint.md)
现有双Demo优先：不让新研究挡原先演示；仅660/663/664前置READY可与其并行，其他WAIT真实条件，666 P2仅人工。8新编号是新用户需求明确差异，复用624/625/628/631/620/家具，不重领旧任务。产品main不变。

## 10:24 补充硬要求
**10:24 用户明确的强制合同：种子和类型是独立输入。** 生成配方至少含 `seedVersion/seed`、`scope`（单栋/街区）、`styleId/styleVersion`、`buildingType`（适用时）及显式选项；先由玩家选择类型/风格，再以任意合法 seed 在该类型内确定性生成。禁止按数字范围、阈值、取模或 seed 哈希自动分类，禁止切换类型时改写 seed。类型未知明确报错或标 WAIT，不偷偷回落都市；旧版链接的既有默认都市兼容须显式版本区分。类型内部的随机变体可以按 seed 选择。单栋与街区共享真实生成器/构件源，不另造工具。
验收：同一个 123456789012345 在都市、城中村（其他风格待实现）重复生成，切换风格不换 seed，保持同类型下独立变化。此合同覆盖660–664/667，不新增任务编号。

## 10:27 组合架构补充
**10:27 所有者补充：特色构件可以专门设计，但程序不得为每种风格、店铺或建筑单独造特例。** 采用公共参数化构件目录（墙、屋顶、门窗、柱、檐、栏杆、招牌、家具等），每件提供通用几何、尺寸/厚度、材质、稳定身份、角色及连接/放置接口。风格只由版本化数据配置表达：可用构件集合、权重、尺度比例、材质配色、布局/邻接/层次及组合约束；统一组合器按显式风格+seed 采样并组合，自动生成遵守审美和几何规则，玩家手动自由搭建不受风格限制。新增风格通过注册配置及共享目录扩充，无需新写整套生成器、按文化名称写专属分支、替换整栋预制模型或只换贴图。允许通用形状算子与特色部件模板新增，不把部件当独占风格的私有引擎。
本轮更新现有660–667相关任务，不新增编号；以后以公共目录新增构件模板和通用组合算子为主。

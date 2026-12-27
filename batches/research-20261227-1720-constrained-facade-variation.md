# 17:20｜从固定模板到受约束的真实立面变体

## 新来源228–230
- #228 Fan Bao, Michael Schwarz, Peter Wonka (2013), *Procedural Facade Variations from a Single Layout*, ACM TOG 32(1), Article 8, DOI [10.1145/2421636.2421644](https://doi.org/10.1145/2421636.2421644)。[作者页](https://michael-schwarz.com/research/publ/2013/facade/)、[作者全文](https://michael-schwarz.com/research/publ/files/facade-tog13.pdf#page=1)、[§9.1 跨立面约束](https://repository.kaust.edu.sa/server/api/core/bitstreams/67129ab7-7af8-4227-8d5c-602f98b5f6fb/content#page=10)。将设计分成语义区块后，选择仍应维持的对齐、尺寸、对称、数量和顺序关系，以组合选择和连续数值调整寻找不同布局。§9.1 的整楼入口约束与当前角地双主入口直接相关。只借参数选择及合法性思路，不移植优化器、不复制范例。
- #229 James Golding (Epic Games), GDC 2010 [Building Blocks: Artist Driven Procedural Buildings](https://gdcvault.com/play/1012219/Building-Blocks-Artist-Driven-Procedural)，产业报告正式页面摘要（未看片/未取完整讲义）。艺术家给规则、设计师给基本体块，立面按区域递归细分后填复用构件；夹角/遮挡/高度等用于条件选择。借角色/可用锚点及复用，不直接采用其低LOD贴图代替源构件。
- #230 Ke-Run Li, Ya-Qian Yang, Zhi-Qiang Zheng (2020; online 2019-11-28), *Research on color harmony of building façades*, Color Research & Application 45(1):105–119, DOI [10.1002/col.22448](https://doi.org/10.1002/col.22448)，[出版摘要](https://onlinelibrary.wiley.com/doi/10.1002/col.22448)。以台北万华街区28主色和11辅助色组合构成308模拟图，采用心理物理评价。区域结果不当作普世、美术硬约束；只用于区分颜色角色/明度差与色相变化，并检验独立选择。没有原始评分不能推导定量阈值或声称某色永远更好。

## 实际扩大样本
根在已批准公开候选 tree 9c7ac29492ce8518ccd5242b0c2521561c07c578 / commit 60b086bf24ee2de539083231789032951184d3bb，Node24真实 `planDistrict(seed,30,'terrace')→generateBuilding(lot,seed)` 执行seed0–39的1200栋；110栋house、1090其它。110栋house均如下：
- 57栋2F墙0xd6c6b7，53栋3F墙0xebd9b8，lobby/metal/spandrel/glass/sign五项一套；不是前8栋偶然现象。
- 110/110三件双坡、坡1:3；110/110每格固定5根screen；storefront角色2/3/6件的住宅各42/42/26栋；84栋1个canopy、26栋2个。总件数75–178。屏幕美术主观评分未做。
- 现源 `terraceBays(span,3.25,false)` 调用测点：7.4→2×2.8+2×0.9；7.8→2×2.8+2×1.1；9.071→2×3.6+2×0.9355；9.965→2×4+2×0.9825；11.538→3×3.2+2×0.969；14→4×2.8+2×1.4（m）。真实合同守住总宽且对称收头，但不能表达非均宽开间、明确锁定端点或偏好不共轴。该调用是有界输入诊断，不是全楼自由编辑或0.4m全引擎限制。
- 以上均只静态生成/读源数据；未接生产、GPU、手机触控/视觉验收。用户要求优化工具，不能做单栋特殊案例。

## 可执行工作
新651/652 P1 READY，源为真实公开候选，已封装模块有原件再复用，依赖缺失才WAIT：
- 651 真实立面异宽开间消费：区别177的共通约束草稿、460的编辑锚点、576的线性求解、543的有限候选，实际让原 terrace 的布局入口可选择多宽 bay 并消费到实际成员。硬边界不被审美偏好突破；固定用户要求与源身份；默认等宽输出兼容。验证固定取值的不同合法配置（同seed、同楼）真实position/aUv等变化且总宽等于原边界、无侵入端部/窗柱，独立A/B/A。
- 652 真实格栅/遮阳候选挂接：复用已有542角色挂接规则与真实主次立面region/窗格、现有木格生成函数。固定五根只能作为默认选项，允许合法范围内密度/位置选择及不装；不生成虚拟锚点，不要求填满设备、不做新资产库，不把真实家具与物理开口混同。与650入口、649屋面、645材质分开；主/次立面协调、源成员与真实位置核验。
- 既有645照真数据补角色选择与色阶独立：同seed固定楼层、同一角色不同合法颜色可实际aCol不同；用户锁及墙/窗金属角色不被改写，不把台北结果当硬限制。650补跨面唯一主要入口为可选默认（不是禁止合法其它入口）；542和543补已证受限源/真实候选、无解/锁定不假通过；576只保留必要约束与可选软偏好，不重新造求解器。
- 230来源、645=17/116/291/221唯一任务，398已回候选73/243/82不变，新2未回。产品main c24d267不动。

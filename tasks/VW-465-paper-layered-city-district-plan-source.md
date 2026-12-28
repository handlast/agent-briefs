# VW-465｜分层城市布局与自由建造：真实城区地块与街道的源数据合同

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Markus Lipp, Daniel Scherzer, Peter Wonka, Michael Wimmer (2011), *Interactive Modeling of City Layouts using Layers of Procedural Content*, Computer Graphics Forum 30(2):345–354，[DOI 10.1111/j.1467-8659.2011.01865.x](https://doi.org/10.1111/j.1467-8659.2011.01865.x)，[TU Wien 原文](https://www.cg.tuwien.ac.at/research/publications/2011/lipp2011a/)。借鉴布局分层、局部拓扑编辑和持久关联，不复制论文原文图或代码。与VW220–227道路生成、VW457–464单栋建筑局部语义修改不同：这一批专注真实街区级可编辑布局，兼容将来乡村经营建造但赛前不更改玩法。当前实际 district.mjs 的 planDistrict 使用固定30个地块模板、种子化缩进与朝向；不是已完成自由街区编辑。实际研究源可由 tools/vw_toolchain/capture_building.mjs 追溯。

## 独立工作
实际执行 district.mjs 的 planDistrict(seed,count)，分别采集11/17、10/30栋：lot id、block、priority、zone、frontYaw、cornerYaw、世界米坐标、轮廓与道路/人行道边界；结合真实 grammar.mjs、bake.mjs 及R3工具标明哪些已有实际几何，哪些只是参数，不把固定矩形描述冒充通用道路图。提供可独立读取的图/层候选输入。

## 验收与反例
重新运行真实生成器核验全字段；拒伪id、重复lot、错坐标系、错误seed、道路掩码错源、将未采几何标为真；至少两种seed及真实楼数。

## 交付
- 仅新增 `tools/vw_layered_city_465/`、`tests/test_vw_layered_city_465.*`、`docs/research/VW-465-LAYERED-CITY.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 固定真实基线，提供源文件hash与调用链、真实原始输入/输出字节和SHA、独立正反例、复跑命令和CPU数据。仅离线设计；实际游戏碰撞、导航、玩家UI、联机、硬件GPU未测明确WAIT_INPUT。任何显示诊断不能反写权威几何。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。


## 22:50 独立验收：REVISE
真实47地块、274街景、20672建筑构件；实际接口缺x、31个合法null cornerYaw被拒，须转换却伪造yaw和覆盖seed。伪ghost、illegal block、几何hash、道路来源、seed改999仍过。修复源绑定及原始字段适配，真实整区再测试。
独立候选树精确匹配，原样测试通过；未修改生产，GPU/实战 WAIT_INPUT。保留有用内核，以上差距未解决前不要宣称整项通过。

## 2026-12-28 01:50 C组实际独验（REVISE）
真实另一seed地块列表换入旧seed外壳仍3/3被接受。绑定实际源，区分合法编辑与未经验证的重签。 保留原7/7测试，见[三源与真反例](../batches/research-20261228-0150-city-identity-transform-topology.md)。既有编号等待共同封装，不重复领取，不改main。

## 2026-12-28 11:05 地形和道路新要求（原号增量）
先定向修真实当前30地块源字段cx/cz/frontageW/lotDepth/worldW/worldD/x0,x1,z0,z1/baseY与旧平地不变；同一图/地形版本、有限值，禁止663式不存在w/d及伪造道路source，旧反例保留。只读源核对可先做，非平地实际依赖673。 [实际取证和三源调研](../batches/research-20261228-1105-terrain-organic-street-source.md)

## 2026-12-28 11:25 根复核：REVISE
原14/14，实际30地块审计可保；ghost、非法block、NaN seed/cornerYaw、frontageW=-1全通过validateLotRecord。要真实ID/位置/朝向/尺度/来源派生合同；保留19字段检查和边界校正，旧历史错源反例不通过不得声称真源绑定。 [两批原件审查](../batches/helium-terrain-r2-twelve-intake-20261228-1125.md)

## 2026-12-28 11:53 rev2 独验：REVISE
16/16原测；真实11/23/47共90地块平地审计全过，可保只读证据。nw_99+非法zone/archetype/priority及真实nw_01整体平移1000m仍ok，ID正则不等实际真实来源。与469共享实际lot对象/记录版本、道路几何和真实源，改配置仅在合法编辑入口，拒纯自报。 [共同复核](../batches/helium-terrain-seven-rev2-independent-review-20261228-1153.md)。

## 2026-12-28 12:18 独验：REVISE
真实地块字段数值校验与基线取数保留；nw_99接受，真实nw_01平移1000m且expectedIds含旧ID仍ok；bindDistrictLots(NaN,100)输出ok/count30，真实输入参数被截断。上一版部分校验更强，后续一份真实记录/路网、同一版源索引。 [两批11项对照](../batches/helium-settlement-eleven-independent-review-20261228-1218.md)。

## 12:20 所有者明确继续派发（原号接入前置）
与469真实lot输入共享，拒源漂移，给实际源绑定。 [本批六包](../batches/helium-real-settlement-consumer-prep-20261228-1220.md)；[三源研究](../batches/research-20261228-1220-semantic-ground-geometry-consumption.md)。状态保持，不重复领在途任务。

## 13:20–26 三封回执根独验
A可改Map让1000m假平移通过；B自报getLot返回伪记录同过。实际绑定源仍REVISE。 [18份独立复验](../batches/helium-terrain-twin-and-visual-eighteen-review-20261228-1320.md)，原编号/旧有效结果/优先级保留。新候选未通过的不可视为已封装；无真实浏览器/GPU/生产证据保持WAIT，不重复首版。

## 2026-12-28 15:06 根独验新回执
WeakMap真实绑定已复验可拒伪getLot与错seed；有限静态地块来源可留，不等于共享地形/入口消费；PARTIAL。 [独验报告](../batches/helium-rev2-eight-and-mirror-selection-review-20261228-1506.md)。保持可证范围，原工具/主线不改，不重复任务。
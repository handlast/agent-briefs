# VW-469｜分层城市布局与自由建造：道路变化后地块、入口和建筑朝向重新关联

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Markus Lipp, Daniel Scherzer, Peter Wonka, Michael Wimmer (2011), *Interactive Modeling of City Layouts using Layers of Procedural Content*, Computer Graphics Forum 30(2):345–354，[DOI 10.1111/j.1467-8659.2011.01865.x](https://doi.org/10.1111/j.1467-8659.2011.01865.x)，[TU Wien 原文](https://www.cg.tuwien.ac.at/research/publications/2011/lipp2011a/)。借鉴布局分层、局部拓扑编辑和持久关联，不复制论文原文图或代码。与VW220–227道路生成、VW457–464单栋建筑局部语义修改不同：这一批专注真实街区级可编辑布局，兼容将来乡村经营建造但赛前不更改玩法。当前实际 district.mjs 的 planDistrict 使用固定30个地块模板、种子化缩进与朝向；不是已完成自由街区编辑。实际研究源可由 tools/vw_toolchain/capture_building.mjs 追溯。

## 独立工作
在真实30栋现行地块上，以实际边界与接入端口检查候选编辑后地块的道路边/人行道接触及前向；支持乡间通路和都市街区的同一二维规则，只以有真实边界的条件作结论，标出地块分割或合并后需重绑的楼体，不承诺真实步行导航。

## 验收与反例
独立footprint与道路/人行道多边形相交和距离；核验孤立地块、假入口、相切而不能净宽通过、重叠建筑、反向frontYaw、非有限坐标；真实不具备入口几何就WAIT。

## 交付
- 仅新增 `tools/vw_layered_city_469/`、`tests/test_vw_layered_city_469.*`、`docs/research/VW-469-LAYERED-CITY.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 固定真实基线，提供源文件hash与调用链、真实原始输入/输出字节和SHA、独立正反例、复跑命令和CPU数据。仅离线设计；实际游戏碰撞、导航、玩家UI、联机、硬件GPU未测明确WAIT_INPUT。任何显示诊断不能反写权威几何。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。


## 22:50 独立验收：REVISE
实际两seed60楼，坐标yaw sin/cos与候选cos/sin不一致，正确沿街45/60被拒；10km远路、相切与负宽仍connected。用实际入口/人行道关系、引擎yaw，拒绝无效距离/宽度，独立复核。
独立候选树精确匹配，原样测试通过；未修改生产，GPU/实战 WAIT_INPUT。保留有用内核，以上差距未解决前不要宣称整项通过。

## 2026-12-28 11:05 地形和道路新要求（原号增量）
实际道路和地块源可用后，入口/frontYaw、相邻路边、地表高差同一源，临街店面与真实地面相接；不可独立随机baseY，历史yaw/假可达反例必须保留。 [实际取证和三源调研](../batches/research-20261228-1105-terrain-organic-street-source.md)

## 2026-12-28 11:25 根复核：REVISE
原13/13；真实frontYaw+π被当合法前向，纯伪造{baseY:.16,frontYaw:1,frontageW:2,lotDepth:2,id:'fake'}也ok。正确sin/cos方向向量可保，需真实路边/入口锚点和实际高程source+revision，不能只验单位向量/常高。 [两批原件审查](../batches/helium-terrain-r2-twelve-intake-20261228-1125.md)

## 2026-12-28 11:53 rev2 独验：REVISE
13/13原测；90真实平地无失败，坡地明确WAIT。nw_01平移1000m仍ok（distToBlockEdge999.6），frontYaw π/4错误斜向仍ok，当前仅象限投影而非路边/入口。保留正确sin/cos，等真实路图、统一地表源及真实地块/入口关系。 [共同复核](../batches/helium-terrain-seven-rev2-independent-review-20261228-1153.md)。

## 12:20 所有者明确继续派发（原号接入前置）
与465共用真实对象/路边及入口方向证据；非平地保持WAIT依赖。 [本批六包](../batches/helium-real-settlement-consumer-prep-20261228-1220.md)；[三源研究](../batches/research-20261228-1220-semantic-ground-geometry-consumption.md)。状态保持，不重复领在途任务。

## 13:20–26 三封回执根独验
B错lotSeed仍ok；真实路边与入口绑定待共享源，A Map可变。保持REVISE。 [18份独立复验](../batches/helium-terrain-twin-and-visual-eighteen-review-20261228-1320.md)，原编号/旧有效结果/优先级保留。新候选未通过的不可视为已封装；无真实浏览器/GPU/生产证据保持WAIT，不重复首版。

## 2026-12-28 15:06 根独验新回执
同465真绑定改善；实际坡地路边与门入口尚未真实接入，WAIT_INPUT相关范围。 [独验报告](../batches/helium-rev2-eight-and-mirror-selection-review-20261228-1506.md)。保持可证范围，原工具/主线不改，不重复任务。
# VW-466｜分层城市布局与自由建造：自动生成底图与玩家可编辑图层

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Markus Lipp, Daniel Scherzer, Peter Wonka, Michael Wimmer (2011), *Interactive Modeling of City Layouts using Layers of Procedural Content*, Computer Graphics Forum 30(2):345–354，[DOI 10.1111/j.1467-8659.2011.01865.x](https://doi.org/10.1111/j.1467-8659.2011.01865.x)，[TU Wien 原文](https://www.cg.tuwien.ac.at/research/publications/2011/lipp2011a/)。借鉴布局分层、局部拓扑编辑和持久关联，不复制论文原文图或代码。与VW220–227道路生成、VW457–464单栋建筑局部语义修改不同：这一批专注真实街区级可编辑布局，兼容将来乡村经营建造但赛前不更改玩法。当前实际 district.mjs 的 planDistrict 使用固定30个地块模板、种子化缩进与朝向；不是已完成自由街区编辑。实际研究源可由 tools/vw_toolchain/capture_building.mjs 追溯。

## 独立工作
原创只读离线图层合成合同：区分程序生成街区、保留建筑与手动编辑层；确定同优先级冲突、保护区域、版本及局部影响范围。以实际planDistrict拷贝为底图，新增小街区编辑样本，支持保留区域与编辑层可撤销合成，输出唯一可解析布局，禁止层直接制造第二套权威实体。

## 验收与反例
测试层排序变化、可合法覆盖、相同优先冲突、空层、删除层恢复、错世界/版本、交错多边形、重复身份；所有基底未编辑构件不变，冲突明确拒绝。

## 交付
- 仅新增 `tools/vw_layered_city_466/`、`tests/test_vw_layered_city_466.*`、`docs/research/VW-466-LAYERED-CITY.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 固定真实基线，提供源文件hash与调用链、真实原始输入/输出字节和SHA、独立正反例、复跑命令和CPU数据。仅离线设计；实际游戏碰撞、导航、玩家UI、联机、硬件GPU未测明确WAIT_INPUT。任何显示诊断不能反写权威几何。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。


## 22:50 独立验收：REVISE
普通覆盖保留16/29未编辑、撤销可恢复；但受保护邻地重叠230.198822/228.565894m²仍通过，任意allow_override_protected绕过，重复layer ID和嵌套对象别名导致base变化。应验证实际空间拓扑和保护权限且隔离复制。
独立候选树精确匹配，原样测试通过；未修改生产，GPU/实战 WAIT_INPUT。保留有用内核，以上差距未解决前不要宣称整项通过。

## 2026-12-28 01:50 C组实际独验（REVISE）
nw_01编辑替换payload.id为保护ne_01，实际3/3产生重复ID，必须唯一身份及保护边界。 保留原7/7测试，见[三源与真反例](../batches/research-20261228-0150-city-identity-transform-topology.md)。既有编号等待共同封装，不重复领取，不改main。

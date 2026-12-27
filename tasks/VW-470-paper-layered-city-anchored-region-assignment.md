# VW-470｜分层城市布局与自由建造：街区再生成时地标与玩家编辑保留

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Markus Lipp, Daniel Scherzer, Peter Wonka, Michael Wimmer (2011), *Interactive Modeling of City Layouts using Layers of Procedural Content*, Computer Graphics Forum 30(2):345–354，[DOI 10.1111/j.1467-8659.2011.01865.x](https://doi.org/10.1111/j.1467-8659.2011.01865.x)，[TU Wien 原文](https://www.cg.tuwien.ac.at/research/publications/2011/lipp2011a/)。借鉴布局分层、局部拓扑编辑和持久关联，不复制论文原文图或代码。与VW220–227道路生成、VW457–464单栋建筑局部语义修改不同：这一批专注真实街区级可编辑布局，兼容将来乡村经营建造但赛前不更改玩法。当前实际 district.mjs 的 planDistrict 使用固定30个地块模板、种子化缩进与朝向；不是已完成自由街区编辑。实际研究源可由 tools/vw_toolchain/capture_building.mjs 追溯。

## 独立工作
对实际地块稳定身份定义边界锚点、相对位置和语义身份，候选地标/道路上层编辑跨真实seed及局部边界修改时重绑；与VW457–464单楼内部构件覆盖区别，处理的是城市层地块、街道环和区域归属，不靠数组下标或离最近就随意绑定。

## 验收与反例
输入来自真实seed11/17生成器并验证；地块消失、拆分、合并、同名跨block、候选多义、浮点误差及重新加载时必须确定性地恢复或显式冲突，不静默挪地标。

## 交付
- 仅新增 `tools/vw_layered_city_470/`、`tests/test_vw_layered_city_470.*`、`docs/research/VW-470-LAYERED-CITY.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 固定真实基线，提供源文件hash与调用链、真实原始输入/输出字节和SHA、独立正反例、复跑命令和CPU数据。仅离线设计；实际游戏碰撞、导航、玩家UI、联机、硬件GPU未测明确WAIT_INPUT。任何显示诊断不能反写权威几何。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。


## 22:50 独立验收：PARTIAL
30/30基本key绑定有用，但真实30锚位置改变最大.427m、16类变化，跨世界移动1000m仍BOUND、重复ID覆盖，分割静默；只部分可用，须约束源和拆迁身份。
独立候选树精确匹配，原样测试通过；未修改生产，GPU/实战 WAIT_INPUT。保留有用内核，以上差距未解决前不要宣称整项通过。

## 2026-12-28 01:50 C组实际独验（REVISE）
两条同ID真实地块记录后一条+.1m，3/3仍绑定；拒重复数据源/错代。 保留原7/7测试，见[三源与真反例](../batches/research-20261228-0150-city-identity-transform-topology.md)。既有编号等待共同封装，不重复领取，不改main。

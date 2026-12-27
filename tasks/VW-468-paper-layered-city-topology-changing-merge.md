# VW-468｜分层城市布局与自由建造：不同布局图层的局部拼接与拓扑变化

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Markus Lipp, Daniel Scherzer, Peter Wonka, Michael Wimmer (2011), *Interactive Modeling of City Layouts using Layers of Procedural Content*, Computer Graphics Forum 30(2):345–354，[DOI 10.1111/j.1467-8659.2011.01865.x](https://doi.org/10.1111/j.1467-8659.2011.01865.x)，[TU Wien 原文](https://www.cg.tuwien.ac.at/research/publications/2011/lipp2011a/)。借鉴布局分层、局部拓扑编辑和持久关联，不复制论文原文图或代码。与VW220–227道路生成、VW457–464单栋建筑局部语义修改不同：这一批专注真实街区级可编辑布局，兼容将来乡村经营建造但赛前不更改玩法。当前实际 district.mjs 的 planDistrict 使用固定30个地块模板、种子化缩进与朝向；不是已完成自由街区编辑。实际研究源可由 tools/vw_toolchain/capture_building.mjs 追溯。

## 独立工作
借鉴论文的图区间裁切及层间合并思想，原创小型二维平面图候选：在实际路网边界抽取或真实底图派生的可验证局部接缝上计算交点、分段并建立邻接，区分共有边、真实交叉、断头和冲突，不实现论文完整优化器；输出显式新增/保留/移除边和身份映射。

## 验收与反例
独立几何谓词核实T/X结点、共线重叠、点接触、洞、重复边、窄缝、自交和选择范围外改边；若原数据不足标WAIT，不能仅凭候选自报intersection_free确认。

## 交付
- 仅新增 `tools/vw_layered_city_468/`、`tests/test_vw_layered_city_468.*`、`docs/research/VW-468-LAYERED-CITY.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 固定真实基线，提供源文件hash与调用链、真实原始输入/输出字节和SHA、独立正反例、复跑命令和CPU数据。仅离线设计；实际游戏碰撞、导航、玩家UI、联机、硬件GPU未测明确WAIT_INPUT。任何显示诊断不能反写权威几何。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。


## 22:50 独立验收：REVISE
实际88/140边，普通Fraction独立13558对0差；共线端点误判重叠、1mm交叉误判分离、重复ID/NaN可过；缺真正的分割、邻接、增删及保留拓扑。须完整编辑实例和拓扑对照。
独立候选树精确匹配，原样测试通过；未修改生产，GPU/实战 WAIT_INPUT。保留有用内核，以上差距未解决前不要宣称整项通过。

## 2026-12-28 01:50 C组实际独验（REVISE）
真实地块边中点的T形端接3/3未检测；显式分类端点-内点并真实连接验证。 保留原7/7测试，见[三源与真反例](../batches/research-20261228-0150-city-identity-transform-topology.md)。既有编号等待共同封装，不重复领取，不改main。


## 2026-12-28 04:50 联合接缝/轮廓准备（非新派发）
同一实际地块平面中完整枚举端端/T/X、共线重叠、近邻和分离；交点实际按段参数分割，并核对源ID、覆盖和邻接，而非仅事件报告。用小域独立全对枚举验证遗漏，保持非选边；不同高度/世界投影不自动联结。 详[三源及复验方案](../batches/research-20261228-0450-noding-boundary-and-coverage.md)。旧状态、优先级不变，仅历史实测与资料核对，无新实测。

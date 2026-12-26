# VW-472｜分层城市布局与自由建造：真实城市分层编辑的一键独立验收

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Markus Lipp, Daniel Scherzer, Peter Wonka, Michael Wimmer (2011), *Interactive Modeling of City Layouts using Layers of Procedural Content*, Computer Graphics Forum 30(2):345–354，[DOI 10.1111/j.1467-8659.2011.01865.x](https://doi.org/10.1111/j.1467-8659.2011.01865.x)，[TU Wien 原文](https://www.cg.tuwien.ac.at/research/publications/2011/lipp2011a/)。借鉴布局分层、局部拓扑编辑和持久关联，不复制论文原文图或代码。与VW220–227道路生成、VW457–464单栋建筑局部语义修改不同：这一批专注真实街区级可编辑布局，兼容将来乡村经营建造但赛前不更改玩法。当前实际 district.mjs 的 planDistrict 使用固定30个地块模板、种子化缩进与朝向；不是已完成自由街区编辑。实际研究源可由 tools/vw_toolchain/capture_building.mjs 追溯。

## 独立工作
用真实planDistrict(11,30)和第二真实seed，在只读隔离候选中进行选区移动、接缝重建、局部保留、撤销与换seed，再独立重新生成A2；分别验证地块/边图/相邻路口、建筑完整身份和已采实际bake属性，清楚区分现有固定布局、候选编辑、未来真实玩家编辑；不依赖前七任务返回。

## 验收与反例
完整原始记录和验证器独立输出，非零覆盖、逐地块/边/构件检查、错基线和假A2拒，受保护区域/路面非法交叠及孤立端口负例；若缺游戏入口、真GPU或联机实测，明确WAIT_INPUT。

## 交付
- 仅新增 `tools/vw_layered_city_472/`、`tests/test_vw_layered_city_472.*`、`docs/research/VW-472-LAYERED-CITY.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 固定真实基线，提供源文件hash与调用链、真实原始输入/输出字节和SHA、独立正反例、复跑命令和CPU数据。仅离线设计；实际游戏碰撞、导航、玩家UI、联机、硬件GPU未测明确WAIT_INPUT。任何显示诊断不能反写权威几何。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。


## 22:50 独立验收：REVISE
真实A/B/A 12,641/13,311/12,641构件、151692/159732/151692三角，A1/A2独立6缓冲相同；但deepcopy伪A2、错base或垃圾B、零覆盖、NaN/零楼均PASS。须独立全过程、7缓冲/身份、源和负例门禁。
独立候选树精确匹配，原样测试通过；未修改生产，GPU/实战 WAIT_INPUT。保留有用内核，以上差距未解决前不要宣称整项通过。


## 2026-12-26 10:25 所有者安排 Helium 前置工作
[本轮批次及领取规则](../batches/helium-prep-20261226-1025.md)。仅按实际缺口做前置证据/小型离线修订，后续高等模型需积累充分材料后另行启用；先查该原编号是否已在执行/有新回执，不重复领取。原优先级与验收状态保持；不得自动推送或改生产。

缺失于PR #3的旧街区门禁，整理实际30栋静态自制街区双seed数据和当前A/B/A差异、明确合法可编辑输入。复现已知零覆盖/假A2/错base/垃圾B，记录最小反例及全部七个缓冲/真实构件适用边界。只有真正支持真实来源时交独立离线修订或数据夹具；缺接口WAIT，不能冒充已封装。供425公共门禁使用，不重复实现整套验收。


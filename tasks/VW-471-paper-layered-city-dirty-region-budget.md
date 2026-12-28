# VW-471｜分层城市布局与自由建造：城市局部编辑的重新生成范围与预算

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Markus Lipp, Daniel Scherzer, Peter Wonka, Michael Wimmer (2011), *Interactive Modeling of City Layouts using Layers of Procedural Content*, Computer Graphics Forum 30(2):345–354，[DOI 10.1111/j.1467-8659.2011.01865.x](https://doi.org/10.1111/j.1467-8659.2011.01865.x)，[TU Wien 原文](https://www.cg.tuwien.ac.at/research/publications/2011/lipp2011a/)。借鉴布局分层、局部拓扑编辑和持久关联，不复制论文原文图或代码。与VW220–227道路生成、VW457–464单栋建筑局部语义修改不同：这一批专注真实街区级可编辑布局，兼容将来乡村经营建造但赛前不更改玩法。当前实际 district.mjs 的 planDistrict 使用固定30个地块模板、种子化缩进与朝向；不是已完成自由街区编辑。实际研究源可由 tools/vw_toolchain/capture_building.mjs 追溯。

## 独立工作
基于真实10/30栋布局源、实际生成的成员ID与依赖关系定义编辑影响图；比较全量和局部候选的重建数据量、构件属性和CPU时间，跟已有R3真实捕获对接，不修改缓存原工具；目标减少重算而非仅减少标记数。

## 验收与反例
独立全量正确性对照、编辑跨边界触发邻居、重复编辑/撤销、错revision/seed、候选漏依赖、超预算退路；报告 p50/p95、原始输入与每轮实际重生成数量，无收益也诚实报告。

## 交付
- 仅新增 `tools/vw_layered_city_471/`、`tests/test_vw_layered_city_471.*`、`docs/research/VW-471-LAYERED-CITY.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 固定真实基线，提供源文件hash与调用链、真实原始输入/输出字节和SHA、独立正反例、复跑命令和CPU数据。仅离线设计；实际游戏碰撞、导航、玩家UI、联机、硬件GPU未测明确WAIT_INPUT。任何显示诊断不能反写权威几何。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。


## 22:50 独立验收：PARTIAL
实际10/30/30地块闭包1476/3123/3173与BFS一致；漏边丢388/388/579而不告警，NaN预算绕过，limit1仍遍历全部，未真实重建；仅遍历内核部分可用。
独立候选树精确匹配，原样测试通过；未修改生产，GPU/实战 WAIT_INPUT。保留有用内核，以上差距未解决前不要宣称整项通过。


## 08:50 研究补证（不改变原状态/优先级）
从已恢复C旧树真实运行原8正12反仍过。新探针 adjacency {'1':[]} seeds [1,'1'] 返回同一字典键两项闭包，布尔true同样接受；budget 1e20不安全整数仍OK；单一节点含100000重复自边、节点budget=1实际仍扫描100000边并ok（本轮单次约9.94ms，非性能基准）；不连通坏边未扫描也ok。需类型唯一、明确全图合法或只已验子图、区分真实依赖与地理邻接、节点/实际边/字节或工作量预算，超限不发布部分闭包为完整，不强行扫全图冒称局部。方向、锁和跨源拒绝，与当前源版本绑定；不更改真实生成源或生产。
[三源与原接口实际反例](../batches/research-20261228-0850-dependency-closure-and-work-budget.md)。仅现存任务备料。

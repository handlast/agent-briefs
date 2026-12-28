# VW-512｜实体网格排列与自由造型：组合模型规模、局部更新与独立A/B/A

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Qingnan Zhou, Eitan Grinspun, Denis Zorin, Alec Jacobson (2016), *Mesh Arrangements for Solid Geometry*, ACM TOG 35(4), Article 39，[DOI 10.1145/2897824.2925901](https://doi.org/10.1145/2897824.2925901)，[Columbia/NYU研究页](https://www.cs.columbia.edu/cg/mesh-arrangements/)。 借鉴分离几何交界处理与集合分类/边界抽取的思路，面向虚拟游戏建筑自由建造（门窗、窗框、墙角、檐口等一般3D造型），仅离线受限几何与眼睛/编译器数据合同。区别VW307–314精确谓词、489–496二维数值舍入、450单构件棱柱。不是物理结构分析、现实工程破坏、武器或实际伤害模拟；不复制论文代码，不声称支持论文全部PWN输入，也无生产修改。

## 独立工作
以两seed和1/30栋实际源数据研究选定有限构件子集的组合候选数量、拓扑检查和表面输出开销；记录全量和局部更新的真实CPU/内存、面/边数量，A1→改变虚拟造型组合B→独立重新计算A2，核对全部来源与属性。 不依赖其他候选回执。

## 验收与反例
真实记录来自独立运行，B必须有实际显示几何变化，A1/A2真实全量匹配；每轮验证正确性后才衡量收益；拒假源/空/伪A2/预算截断，原生GPU、真实游戏碰撞未运行不得PASS。

## 交付
- 仅新增 `tools/vw_mesh_arrangements_512/`、`tests/test_vw_mesh_arrangements_512.*`、`docs/research/VW-512-MESH-ARRANGEMENTS.md` 独立必要文件，不推远端，不改生产/原工具，不自行派代理。
- 提供真实调用链、实际源文件hash、完整输入输出SHA/字节、独立正反例、复跑命令与CPU/适用域；未经实测的GPU、浏览器、实战及联机均注明WAIT_INPUT。观察/衍生显示不能反写权威源。
- 每项独立纯文本patch、报告、SHA与字节；4–10项合并，由所有者人工确认发送，不打ZIP、不含私人文件。


## 2026-12-25 独立复验：REVISE
真实60件206→248局部全量hash一致，但A2仅deepcopy、B未实际生成烘焙，ghost/重复身份与局部预算未门禁。须独立真实采集和编译A1/B/A2，重签/非法输入拒绝且以实际成本核对预算。
仅虚拟建筑显示几何离线研究，保留已验证内核，不改生产，按原编号补文本补丁和独立证明。


## 2026-12-26 PR #3 替换返修独立复核：REVISE（P0）
- [替换候选PR #3](https://github.com/handlast/vector-world/pull/3)，head `218dec9e3306d1460468eb0c879743143a762e69`；该任务独立SHA/bytes/候选tree/新增文件manifest精确核对。
- 伪record_sha256='not-a-hash'、伪state_sha256='fake'、伪B='changed'、复制A1改run_id仍返回A1=A2/B不同/独立=True；必须真实完整重新捕获并绑定源/实际缓冲。
- 保留已修正功能、维持P0/REVISE；离线范围，GPU/实战WAIT_INPUT。不合入，不自动重新派发。


## 08:50 研究补证（不改变原状态/优先级）
已有REVISE。旧471证实单节点10万边仍在1节点预算通过，有限类型也可别名；工作负载不能仅数成员、不能隐含性能优越，需实际遍历边、三角及字节，完整独立A/B/A对应真实源；无真实输出不能靠任意state_hash/run_id补。若结果相同可停止下游重算，但必须有实际同一来源/值/版本等价与独立全量基准。
[三源与原接口实际反例](../batches/research-20261228-0850-dependency-closure-and-work-budget.md)。仅现存任务备料。

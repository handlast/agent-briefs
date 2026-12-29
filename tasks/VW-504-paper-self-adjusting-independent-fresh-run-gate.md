# VW-504｜自调整计算与向量编译：真实编辑序列与重算等价的独立验收

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与适用范围
Umut A. Acar, Guy E. Blelloch, Matthias Blume, Robert Harper, Kanat Tangwongsan (2009), *An Experimental Analysis of Self-Adjusting Computation*, ACM TOPLAS 32(1), Article 3, [DOI 10.1145/1596527.1596530](https://doi.org/10.1145/1596527.1596530)，[CMU 作者论文](https://www.cs.cmu.edu/~blelloch/papers/ABBHT09.pdf)。 借鉴执行时数据/分支依赖的维护与可重放计算片段的重用，只在实际都市建筑生成、编辑及衍生离线编译做原创原型。区别VW404–411文件依赖/任务产物cache以及VW457–464交互语义、VW471街区范围。本轮研究执行内部变更传播，不复制论文代码，不承诺任何理论界或生产收益。

## 独立工作
对真实 generator/bake 构建独立从头重跑参考，逐步执行A1、B单参数修改、C分支及拓扑改变、A2恢复；逐revision验证当前真实source/role/geometry/member/三角归属以及实际七属性数组。允许候选局部重算，不得只更新record或截图。 无需等待其他新候选回执。

## 验收和反例
A1/A2不同进程或独立状态；B与C有实际非零差；故意丢失动态依赖、伪读集、遗漏子枝、错误材料/索引、旧状态、重复A1冒A2和未完成更新一律拒绝。R3固定快照不能为编辑记录重签；真实生产、GPU、实机未运行标WAIT。

## 交付
- 只新增 `tools/vw_self_adjusting_504/`、`tests/test_vw_self_adjusting_504.*`、`docs/research/VW-504-SELF-ADJUSTING.md` 中必要独立文件。不得改生产或已归档工具、推远端、派其他代理，也不得反向修改权威源。
- 提交实际调用链、源hash、原始输入输出SHA与字节、完整独立正反例、命令与CPU实测；未实测浏览器、原生GPU、实际游戏和联机明确WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA与字节；4–10项合并一次由所有者人工确认发送，不打ZIP、不含私人文件。


## 2026-12-25 独立复验：REVISE
真实独立过程387/423/440/387，A摘要相等，但复制A1改token、双方伪source、ghost lot、错误seed、memberCount0、position.bytes=-1均PASS。须独立真实生成、核验全缓冲和来源、不可由自报token/摘要替代。
仅离线原型，不改生产，按原编号补独立文本补丁和实际复跑证明。


## 2026-12-26 PR #3 替换返修独立复核：REVISE（P0）
- [替换候选PR #3](https://github.com/handlast/vector-world/pull/3)，head `218dec9e3306d1460468eb0c879743143a762e69`；该任务独立SHA/bytes/候选tree/新增文件manifest精确核对。
- run_gate(sequence=[])返回passed=True/0 revisions；只A1也passed=True/1 revision。须拒缺B/C/A2、非法顺序、零覆盖和重复revision，验证真正四步。
- 保留已修正功能、维持P0/REVISE；离线范围，GPU/实战WAIT_INPUT。不合入，不自动重新派发。


## 08:50 研究补证（不改变原状态/优先级）
已有REVISE，不重复派。Bazel文档说明未登记真实读取的增量计算不可靠，必须从实际生成器→编译/眼睛/显示消费者追证依赖，只有真正恢复和独立全量重算对照才可认为等价；空/单阶段此前失效反例保留。A1/B/C/A2或明确合法序列须真实数据、变动耗费节点及实际边数、未选楼不动；不要引用新规划候选自报当源生成器执行。
[三源与原接口实际反例](../batches/research-20261228-0850-dependency-closure-and-work-budget.md)。仅现存任务备料。


## 2026-12-29 11:20｜回执真实消费返工与材料采样实证
[两批真实复验](../batches/helium-material-craft-opening-independent-20261229-1120.md)：凭空10项元数据、假pairings/布尔pixels通过，必须实际采集与真实独立A2。沿原号现有负责范围及依赖，保持旧优先级/状态/认领；无重复领取，不把原型当已接入，不推产品main。

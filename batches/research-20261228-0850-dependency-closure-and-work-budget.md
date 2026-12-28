# 08:50 三源：真实依赖闭包与工作预算
#315 MIT 6.006 Introduction to Algorithms, Spring 2020, Lecture 9 Breadth-First Search. https://live.ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/196a95604877d326c6586e60477b59d4_MIT6_006S20_lec9.pdf#page=2 。标准邻接表遍历复杂度含V和E，出入边方向不同。只计发现的新节点不能限制遍历开销；区分闭包规模与边扫描预算。

#316 Robert E. Tarjan (1972), Depth-First Search and Linear Graph Algorithms, SIAM Journal on Computing 1(2):146–160, DOI 10.1137/0201010, https://epubs.siam.org/doi/abs/10.1137/0201010 ; 原文 https://www.cs.cmu.edu/~cdm/resources/Tarjan1972-sccs.pdf#page=13 。强连通分量处理有向循环；闭包遍历不等价于可直接求值调度，循环依赖需明确拒绝、分组或另设求解策略。避免递归栈爆，非必要不引入新求解器。

#317 Bazel Skyframe 官方评估/增量文档 https://bazel.build/reference/skyframe 。不可变键和值、登记真实依赖、变更沿依赖逆向闭包失效、值不变才可裁剪；比对全量重算是保证。作为虚拟游戏静态数据流的设计证据，不引入Bazel、不复制源码、不直接宣布增量提速。

## 工作区恢复与真实旧原件检查
根从授权邮件恢复C、D两批16附件，独立应用后真实索引树 C df7f04228120dad1ff0cd420afe054cc60d5ca16、D a9986425601875fcb6fc67c592120d3a480339c9，均与旧已核树相同。产品main保持c24d267，C/D旧基线9b03fe4767bcee809bf2a7d79878bca23d84a215，不与当前共同前置混用。580恢复仍在同原Astra任务；25套已经安全入仓，未宣称第26套。

实际Node24执行C旧471原8正12反过，根直接调用5种额外情况：同一键1的数字/字符串被重复计数；布尔true作为节点被接受；1e20不安全预算仍OK；未触达的dangling边未校验（仅局部闭包可接受，不可称全图通过）；A单节点10万重复自边，预算1，旧返回closed一节点并ok，实测一次约9.94ms。这是实际旧接口，不是新联合通过。
- [VW-471](../tasks/VW-471-paper-layered-city-dirty-region-budget.md)：从已恢复C旧树真实运行原8正12反仍过。新探针 adjacency {'1':[]} seeds [1,'1'] 返回同一字典键两项闭包，布尔true同样接受；budget 1e20不安全整数仍OK；单一节点含100000重复自边、节点budget=1实际仍扫描100000边并ok（本轮单次约9.94ms，非性能基准）；不连通坏边未扫描也ok。需类型唯一、明确全图合法或只已验子图、区分真实依赖与地理邻接、节点/实际边/字节或工作量预算，超限不发布部分闭包为完整，不强行扫全图冒称局部。方向、锁和跨源拒绝，与当前源版本绑定；不更改真实生成源或生产。
- [VW-504](../tasks/VW-504-paper-self-adjusting-independent-fresh-run-gate.md)：已有REVISE，不重复派。Bazel文档说明未登记真实读取的增量计算不可靠，必须从实际生成器→编译/眼睛/显示消费者追证依赖，只有真正恢复和独立全量重算对照才可认为等价；空/单阶段此前失效反例保留。A1/B/C/A2或明确合法序列须真实数据、变动耗费节点及实际边数、未选楼不动；不要引用新规划候选自报当源生成器执行。
- [VW-512](../tasks/VW-512-paper-mesh-arrangements-bounded-work-and-ab.md)：已有REVISE。旧471证实单节点10万边仍在1节点预算通过，有限类型也可别名；工作负载不能仅数成员、不能隐含性能优越，需实际遍历边、三角及字节，完整独立A/B/A对应真实源；无真实输出不能靠任意state_hash/run_id补。若结果相同可停止下游重算，但必须有实际同一来源/值/版本等价与独立全量基准。

#307复核与#277同一CGAL URL，仅作补充，不新增独立来源；编号保留，317编号条目（已知一处重复，不宣称317个唯一来源），652唯一任务，25套归档。21页邮件无新增cursor不变。本轮不新增任务或重派，不改产品main。
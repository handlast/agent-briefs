# VW-533｜静态场景派生占用压缩：紧凑节点表与独立完整解码

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Viktor Kämpe, Erik Sintorn, Ulf Assarsson (2013), *High Resolution Sparse Voxel DAGs*, ACM Transactions on Graphics 32(4), Article 101, DOI 10.1145/2461912.2462024，[机构记录](https://research.chalmers.se/publication/182658)。借鉴二值占用树相同子结构共享，用于虚拟建筑静态显示/眼睛只读辅助采样。区别VW364–371三角包围层级、VW372–379显示几何共享、VW276–283连接压缩。本论文是二值采样表示的无损缩减，不是原始向量无损转化，也不含材质压缩。不得以体素取代原始向量几何、实体碰撞、游戏权威或视觉外观。仅静态自制建筑研究，不用于真实世界追踪、武器或目标控制。原创，不复制论文代码、图或原文。

## 独立工作
设计带版本、层级、子掩码、引用计数或显式长度的紧凑离线节点表，独立实现校验解码。真实占用样本与基线树完整重建对比；不将节点ID当原始构件ID。 不依赖其他候选回执。

## 验收与反例
截断、伪引用、循环、超界层级、非法掩码、重签被篡改数据和空集均拒；哈希比较之外独立逐格核查；分别记录实际序列化字节与内存。 实际源、版本及域须可独立验证。

## 交付
- 只新增 `tools/vw_sparse_voxel_dag_533/`、`tests/test_vw_sparse_voxel_dag_533.*`、`docs/research/VW-533-SPARSE-VOXEL-DAG.md` 等必要独立文件，不改原工具/生产，不推，不自行派代理。
- 真实源码链、源hash、实际输入输出SHA/字节、独立正反例、复跑及实际CPU；GPU/运行时未测标WAIT_INPUT。无生产或原始向量写回。
- 每项独立纯文本patch、报告、SHA和字节；4–10项合并一次由所有者人工确认发送，不打ZIP，不含私人文件。

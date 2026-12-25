# VW-529｜静态场景派生占用压缩：眼睛的真实静态建筑占用数据合同

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Viktor Kämpe, Erik Sintorn, Ulf Assarsson (2013), *High Resolution Sparse Voxel DAGs*, ACM Transactions on Graphics 32(4), Article 101, DOI 10.1145/2461912.2462024，[机构记录](https://research.chalmers.se/publication/182658)。借鉴二值占用树相同子结构共享，用于虚拟建筑静态显示/眼睛只读辅助采样。区别VW364–371三角包围层级、VW372–379显示几何共享、VW276–283连接压缩。本论文是二值采样表示的无损缩减，不是原始向量无损转化，也不含材质压缩。不得以体素取代原始向量几何、实体碰撞、游戏权威或视觉外观。仅静态自制建筑研究，不用于真实世界追踪、武器或目标控制。原创，不复制论文代码、图或原文。

## 独立工作
独立运行实际 R3 采集器，对不同seed真实楼的七缓冲、成员、位置、三角、源版本进行只读绑定。明确定义限定区域、栅格原点、边长、深度、采样规则、未知状态；对照现有眼睛数据，指出何种辅助观察能用几何二值占用表示。 不依赖其他候选回执。

## 验收与反例
至少两seed、含斜边与薄玻璃，真实完整缓冲；拒绝伪来源、换成员、错误LOD范围、无效index、非法分辨率；未观测/无数据不等于空。 实际源、版本及域须可独立验证。

## 交付
- 只新增 `tools/vw_sparse_voxel_dag_529/`、`tests/test_vw_sparse_voxel_dag_529.*`、`docs/research/VW-529-SPARSE-VOXEL-DAG.md` 等必要独立文件，不改原工具/生产，不推，不自行派代理。
- 真实源码链、源hash、实际输入输出SHA/字节、独立正反例、复跑及实际CPU；GPU/运行时未测标WAIT_INPUT。无生产或原始向量写回。
- 每项独立纯文本patch、报告、SHA和字节；4–10项合并一次由所有者人工确认发送，不打ZIP，不含私人文件。

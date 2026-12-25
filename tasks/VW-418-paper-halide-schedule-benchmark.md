# VW-418｜通用工具计算组织：真实工具计算组织方式的独立A/B/A验收

状态：READY（所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Jonathan Ragan-Kelley, Connelly Barnes, Andrew Adams, Sylvain Paris, Frédo Durand, Saman Amarasinghe (2013), *Halide: A Language and Compiler for Optimizing Parallelism, Locality, and Recomputation in Image Processing Pipelines*, PLDI 2013, pp.519–530, DOI [10.1145/2499370.2462176](https://doi.org/10.1145/2499370.2462176)，[MIT作者稿](https://dspace.mit.edu/entities/publication/a1eb8c3a-91fe-40d7-978d-16b31cf11178)。借鉴将算法语义与计算组织分离、局部性/并行/重复计算与存储的取舍；不依赖Halide框架，不复制论文源码/图。 先读[已归档工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。396–403为工具接口与单次串联，404–411为跨任务增量重跑和缓存，本批仅研究单次计算内的数据读取、分块、融合及CPU/内存成本。严格单一事实源：同一权威成员/真实几何/材质/UV/版本，衍生观测不得写回物理；禁止默认盒、重签固定源、假实测、跨快照混用。使用本基线真实已归档工具，不依赖未回执候选；缺真实输入标WAIT_INPUT，不以合成样本当真实。

## 独立工作
从当前已归档工具挑至少两条适合的有限数据计算路径，用原始算法作为固定语义，独立比较整图/逐构件、合法分块/融合/重新计算、可用情况下内部并行；不需要依赖412–417未回补丁。不替换工具、改合约或跨帧混数据。与411冷/热重跑区别，此处只比较同一批数据单次内部计算组织。

## 验收与反例
至少真实原工具的固定合法样本与变化的真实源两类，实际A/B/A重建、逐字段/真实成员和失败状态相等，独立保留halo边缘/近阈值/跨楼/非法来源负例。报告实测CPU、峰值内存、完整输入/输出字节及分配方法、并行硬件与线程数，无GPU/真实实战环境WAIT_INPUT，原论文性能不能当本引擎收益。

## 交付
- 只新增 `tools/vw_halide_418/`、`tests/test_vw_halide_418.*`、`docs/research/VW-418-HALIDE.md` 中必要文件。独立离线原型，不改生产、原工具、权威、碰撞、破坏或真实眼睛，不推送、不自行派代理。
- 基线/精确候选tree、真实来源路径及SHA/字节、原始输出和独立反例、复跑命令、实际CPU/内存及未知边界。保留原执行路径，优化失败安全回退，不用减检查换速度。
- 独立纯文本 `VW-418.patch` 附SHA256/实际字节、报告，4–10项合并一次所有者人工确认回执。不含ZIP、合并补丁、原始私人日志或配置。


## 2026-12-25 独立复核退回修订（REVISE｜Helium）
- **失败原因**：纯合成65²网格、只比较总和，A2复用同一源，反射错位2490/3969点但sum差仅2.91e−11仍ok；原A2已比B快，无法证明速度提升。
- **返工验收**：真实执行至少两个归档工具/等价阶段，同一合法源重新构建A1/B/A2，逐点数值、掩码/ID/状态对照，独立注入反射/错位/丢面反例必须拒绝；平衡随机交替预热及独立采样，报告CPU p50/p95、实际资源，不靠总和/同hash单独PASS。
- 沿原编号及原范围，旧测试和独立负例复跑，交新精确基线、候选tree、独立纯文本patch SHA256/实际字节及报告。遵守SSOT，不改生产、原工具或权威，不推送；真实GPU/实战缺输入WAIT_INPUT。
- [独立复验总账本](../README.md)，最新状态以账本为准。

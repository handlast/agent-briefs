# VW-416｜通用工具计算组织：确定性分块统计与并行归并

状态：READY（所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Jonathan Ragan-Kelley, Connelly Barnes, Andrew Adams, Sylvain Paris, Frédo Durand, Saman Amarasinghe (2013), *Halide: A Language and Compiler for Optimizing Parallelism, Locality, and Recomputation in Image Processing Pipelines*, PLDI 2013, pp.519–530, DOI [10.1145/2499370.2462176](https://doi.org/10.1145/2499370.2462176)，[MIT作者稿](https://dspace.mit.edu/entities/publication/a1eb8c3a-91fe-40d7-978d-16b31cf11178)。借鉴将算法语义与计算组织分离、局部性/并行/重复计算与存储的取舍；不依赖Halide框架，不复制论文源码/图。 先读[已归档工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。396–403为工具接口与单次串联，404–411为跨任务增量重跑和缓存，本批仅研究单次计算内的数据读取、分块、融合及CPU/内存成本。严格单一事实源：同一权威成员/真实几何/材质/UV/版本，衍生观测不得写回物理；禁止默认盒、重签固定源、假实测、跨快照混用。使用本基线真实已归档工具，不依赖未回执候选；缺真实输入标WAIT_INPUT，不以合成样本当真实。

## 独立工作
针对真实诊断输出的计数、最值、面积和误差统计，设计局部累积+稳定归并；整数严格一致，浮点按明确误差合同且不能跨越阈值、丢异常或掩盖失败。全局几何/拓扑操作不直接并行分割。不是405任务图调度，而是单一算法内部的数据遍历及归并。

## 验收与反例
对真实构件输出按多种随机分块和排列，以独立精准/高精度参考及原完整统计比对；测试接近门槛、巨大或很小有限值、负面积、NaN/Inf、空块、重复/缺成员、分块次序和失败取消；验证相同输入/稳定归并输出与源身份一致。记录实际数据与成本。

## 交付
- 只新增 `tools/vw_halide_416/`、`tests/test_vw_halide_416.*`、`docs/research/VW-416-HALIDE.md` 中必要文件。独立离线原型，不改生产、原工具、权威、碰撞、破坏或真实眼睛，不推送、不自行派代理。
- 基线/精确候选tree、真实来源路径及SHA/字节、原始输出和独立反例、复跑命令、实际CPU/内存及未知边界。保留原执行路径，优化失败安全回退，不用减检查换速度。
- 独立纯文本 `VW-416.patch` 附SHA256/实际字节、报告，4–10项合并一次所有者人工确认回执。不含ZIP、合并补丁、原始私人日志或配置。

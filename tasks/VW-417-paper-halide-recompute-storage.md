# VW-417｜通用工具计算组织：局部重复计算与中间存储取舍

状态：READY（所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Jonathan Ragan-Kelley, Connelly Barnes, Andrew Adams, Sylvain Paris, Frédo Durand, Saman Amarasinghe (2013), *Halide: A Language and Compiler for Optimizing Parallelism, Locality, and Recomputation in Image Processing Pipelines*, PLDI 2013, pp.519–530, DOI [10.1145/2499370.2462176](https://doi.org/10.1145/2499370.2462176)，[MIT作者稿](https://dspace.mit.edu/entities/publication/a1eb8c3a-91fe-40d7-978d-16b31cf11178)。借鉴将算法语义与计算组织分离、局部性/并行/重复计算与存储的取舍；不依赖Halide框架，不复制论文源码/图。 先读[已归档工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。396–403为工具接口与单次串联，404–411为跨任务增量重跑和缓存，本批仅研究单次计算内的数据读取、分块、融合及CPU/内存成本。严格单一事实源：同一权威成员/真实几何/材质/UV/版本，衍生观测不得写回物理；禁止默认盒、重签固定源、假实测、跨快照混用。使用本基线真实已归档工具，不依赖未回执候选；缺真实输入标WAIT_INPUT，不以合成样本当真实。

## 独立工作
用实际深度/法线等中间数组、构件诊断临时结构，比较同一执行过程保存中间结果、局部分块重算、流式释放的成本。与407–410跨次内容缓存/事务保留区别，本任务关注单次真实执行的临时内存/CPU，不跨不同源frame复用。

## 验收与反例
三种实测输入规模或合法真实子集，逐阶段记录真实峰值数组和过程内存、重复算量、CPU时间，独立核对输出/状态/来源完全一致；内存不足或超时返回原标准路径/WAIT_INPUT，不静默漏检。不能从Python对象理论大小推断GPU显存。

## 交付
- 只新增 `tools/vw_halide_417/`、`tests/test_vw_halide_417.*`、`docs/research/VW-417-HALIDE.md` 中必要文件。独立离线原型，不改生产、原工具、权威、碰撞、破坏或真实眼睛，不推送、不自行派代理。
- 基线/精确候选tree、真实来源路径及SHA/字节、原始输出和独立反例、复跑命令、实际CPU/内存及未知边界。保留原执行路径，优化失败安全回退，不用减检查换速度。
- 独立纯文本 `VW-417.patch` 附SHA256/实际字节、报告，4–10项合并一次所有者人工确认回执。不含ZIP、合并补丁、原始私人日志或配置。


## 2026-12-25 独立复核退回修订（REVISE｜Helium）
- **失败原因**：仅合成sqrt，无真实归档输入；A中间数组在B期间仍存活，源数据在trace外，非完整峰值；fsum对naive n262144差0.008159637，非法bool/float边界。独立真实depth unproject可相等但不是候选。
- **返工验收**：选择原深度/法线真实输入阶段，保持相同算法和求和，独立验证逐结果与来源，分别测完整峰值、实际内存存活/中间数组及真实CPU成本，正确释放各策略临时状态；明确非法输入与溢出，不能用synthetic收益当工具收益。
- 沿原编号及原范围，旧测试和独立负例复跑，交新精确基线、候选tree、独立纯文本patch SHA256/实际字节及报告。遵守SSOT，不改生产、原工具或权威，不推送；真实GPU/实战缺输入WAIT_INPUT。
- [独立复验总账本](../README.md)，最新状态以账本为准。

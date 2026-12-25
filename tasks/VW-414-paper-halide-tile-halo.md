# VW-414｜通用工具计算组织：局部深度/法线分块及邻域重叠

状态：READY（所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Jonathan Ragan-Kelley, Connelly Barnes, Andrew Adams, Sylvain Paris, Frédo Durand, Saman Amarasinghe (2013), *Halide: A Language and Compiler for Optimizing Parallelism, Locality, and Recomputation in Image Processing Pipelines*, PLDI 2013, pp.519–530, DOI [10.1145/2499370.2462176](https://doi.org/10.1145/2499370.2462176)，[MIT作者稿](https://dspace.mit.edu/entities/publication/a1eb8c3a-91fe-40d7-978d-16b31cf11178)。借鉴将算法语义与计算组织分离、局部性/并行/重复计算与存储的取舍；不依赖Halide框架，不复制论文源码/图。 先读[已归档工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。396–403为工具接口与单次串联，404–411为跨任务增量重跑和缓存，本批仅研究单次计算内的数据读取、分块、融合及CPU/内存成本。严格单一事实源：同一权威成员/真实几何/材质/UV/版本，衍生观测不得写回物理；禁止默认盒、重签固定源、假实测、跨快照混用。使用本基线真实已归档工具，不依赖未回执候选；缺真实输入标WAIT_INPUT，不以合成样本当真实。

## 独立工作
选择vw_depth_light/compose.py中已有纯邻域阶段，编写最小独立分块执行适配。每块除中心结果还读取所需重叠边（halo），处理奇数尺寸、跨块、边界有效性；完整输出与原算法一致，坐标及源修订不变。不同于413范围数学，研究可执行块计算及内存局部性。

## 验收与反例
实际固定真实深度/法线子集及独立合成偏斜面/不连续深度；对比全量与块16/32/64等可行大小，逐格验证数值和status/身份、边界，测试块小于邻域、NaN、空图、覆盖重复/漏输出及内存峰值；若原算法需全局完整图不可强行分块。

## 交付
- 只新增 `tools/vw_halide_414/`、`tests/test_vw_halide_414.*`、`docs/research/VW-414-HALIDE.md` 中必要文件。独立离线原型，不改生产、原工具、权威、碰撞、破坏或真实眼睛，不推送、不自行派代理。
- 基线/精确候选tree、真实来源路径及SHA/字节、原始输出和独立反例、复跑命令、实际CPU/内存及未知边界。保留原执行路径，优化失败安全回退，不用减检查换速度。
- 独立纯文本 `VW-414.patch` 附SHA256/实际字节、报告，4–10项合并一次所有者人工确认回执。不含ZIP、合并补丁、原始私人日志或配置。


## 2026-12-25 独立复核退回修订（REVISE｜Helium）
- **失败原因**：halo=1/16两次共8450次仍传完整65×65数组，未真正取tile输入；手写中心差分不等于原归档最近侧/视空间/同面掩码法线。真实原436 OK vs候选1038 OK，281共有法线全超0.001°（max57.135°），757额外、155遗漏，NaN阈值还允许。
- **返工验收**：真实归档法线计算及深度/面归属掩码作为语义，明确tile-local读取边界和halo内索引，逐格独立原始全量对照。所有有效状态和原436严格法线匹配；拒NaN、ragged及非法tile，不允许仅换循环或合成代替真实。
- 沿原编号及原范围，旧测试和独立负例复跑，交新精确基线、候选tree、独立纯文本patch SHA256/实际字节及报告。遵守SSOT，不改生产、原工具或权威，不推送；真实GPU/实战缺输入WAIT_INPUT。
- [独立复验总账本](../README.md)，最新状态以账本为准。

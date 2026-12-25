# VW-412｜通用工具计算组织：实际研发工具的数据循环与内存访问画像

状态：READY（所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Jonathan Ragan-Kelley, Connelly Barnes, Andrew Adams, Sylvain Paris, Frédo Durand, Saman Amarasinghe (2013), *Halide: A Language and Compiler for Optimizing Parallelism, Locality, and Recomputation in Image Processing Pipelines*, PLDI 2013, pp.519–530, DOI [10.1145/2499370.2462176](https://doi.org/10.1145/2499370.2462176)，[MIT作者稿](https://dspace.mit.edu/entities/publication/a1eb8c3a-91fe-40d7-978d-16b31cf11178)。借鉴将算法语义与计算组织分离、局部性/并行/重复计算与存储的取舍；不依赖Halide框架，不复制论文源码/图。 先读[已归档工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。396–403为工具接口与单次串联，404–411为跨任务增量重跑和缓存，本批仅研究单次计算内的数据读取、分块、融合及CPU/内存成本。严格单一事实源：同一权威成员/真实几何/材质/UV/版本，衍生观测不得写回物理；禁止默认盒、重签固定源、假实测、跨快照混用。使用本基线真实已归档工具，不依赖未回执候选；缺真实输入标WAIT_INPUT，不以合成样本当真实。

## 独立工作
在当前vw_depth_light/compose.py的raster/pyramid/combine/verify、facade_member_period_prep/audit.py的audit与extrusion_prep/compose.py的audit_member/overlap_pairs中，只读定位数据循环、重复解码、数组分配、读取范围及数据依赖；选择实际至少两个热循环，记录真实输入、阶段输出、数据访问次数和CPU/峰值实际内存，不重复404的依赖文件足迹。

## 验收与反例
使用真实归档工具固定输入（缺实际capture先保留合法固定样本并标明，Node版本不适用WAIT_INPUT），可复跑不同规模，独立计数核实全部数据读取、输出源身份，分开I/O、计算及分配；报告最值得改的两个循环与证据，不以代码行数或理论估算当实测。

## 交付
- 只新增 `tools/vw_halide_412/`、`tests/test_vw_halide_412.*`、`docs/research/VW-412-HALIDE.md` 中必要文件。独立离线原型，不改生产、原工具、权威、碰撞、破坏或真实眼睛，不推送、不自行派代理。
- 基线/精确候选tree、真实来源路径及SHA/字节、原始输出和独立反例、复跑命令、实际CPU/内存及未知边界。保留原执行路径，优化失败安全回退，不用减检查换速度。
- 独立纯文本 `VW-412.patch` 附SHA256/实际字节、报告，4–10项合并一次所有者人工确认回执。不含ZIP、合并补丁、原始私人日志或配置。

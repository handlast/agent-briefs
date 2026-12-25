# VW-415｜通用工具计算组织：真实构件数据单次遍历与中间数组缩减

状态：READY（所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Jonathan Ragan-Kelley, Connelly Barnes, Andrew Adams, Sylvain Paris, Frédo Durand, Saman Amarasinghe (2013), *Halide: A Language and Compiler for Optimizing Parallelism, Locality, and Recomputation in Image Processing Pipelines*, PLDI 2013, pp.519–530, DOI [10.1145/2499370.2462176](https://doi.org/10.1145/2499370.2462176)，[MIT作者稿](https://dspace.mit.edu/entities/publication/a1eb8c3a-91fe-40d7-978d-16b31cf11178)。借鉴将算法语义与计算组织分离、局部性/并行/重复计算与存储的取舍；不依赖Halide框架，不复制论文源码/图。 先读[已归档工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。396–403为工具接口与单次串联，404–411为跨任务增量重跑和缓存，本批仅研究单次计算内的数据读取、分块、融合及CPU/内存成本。严格单一事实源：同一权威成员/真实几何/材质/UV/版本，衍生观测不得写回物理；禁止默认盒、重签固定源、假实测、跨快照混用。使用本基线真实已归档工具，不依赖未回执候选；缺真实输入标WAIT_INPUT，不以合成样本当真实。

## 独立工作
对 facade_member_period_prep/audit.py 或 extrusion_prep/compose.py 的可独立每构件读/验/聚合，分析能否一次遍历同时产生多个诊断而不是反复扫描、复制整个列表；保留原工具严格源检查、全部字段/局限/错误，不能把不同工具的旧快照混用，不能跳过任何验收。仅独立原型，不动生产。

## 验收与反例
真实至少一栋与30栋可合法读取样本；比较原逐工具/逐阶段调用和新融合遍历的语义输出、失败类别、成员身份及A/B/A，独立检查非法尺寸、重复ID、缺材质、旋转、乱序、同源版本变化。测真实读取次数、分配字节、CPU p50/p95与峰值；无法安全融合就报告原因及原路径。

## 交付
- 只新增 `tools/vw_halide_415/`、`tests/test_vw_halide_415.*`、`docs/research/VW-415-HALIDE.md` 中必要文件。独立离线原型，不改生产、原工具、权威、碰撞、破坏或真实眼睛，不推送、不自行派代理。
- 基线/精确候选tree、真实来源路径及SHA/字节、原始输出和独立反例、复跑命令、实际CPU/内存及未知边界。保留原执行路径，优化失败安全回退，不用减检查换速度。
- 独立纯文本 `VW-415.patch` 附SHA256/实际字节、报告，4–10项合并一次所有者人工确认回执。不含ZIP、合并补丁、原始私人日志或配置。


## 2026-12-25 独立复核退回修订（REVISE｜Helium）
- **失败原因**：真实facade3892/3892与extrusion30/30被MISSING_MATERIAL（实际字段role/poly/z），两种候选均未调用原工具，独立投影4→1读取仅局部近似；不同ID/位置/角度同hash，假来源、布尔尺寸、Inf体积仍accepted，实际owner/退化边/yaw错误漏检。
- **返工验收**：真实原合约输入、实际原工具输出与融合结果逐字段/源身份/失败类别核对；不能发明material字段、删掉原几何/所有者/方向验证；真实三栋及30栋，计真实读/内存/CPU，独立反例与A/B/A全字段。未获真实合法结果就保留原路径。
- 沿原编号及原范围，旧测试和独立负例复跑，交新精确基线、候选tree、独立纯文本patch SHA256/实际字节及报告。遵守SSOT，不改生产、原工具或权威，不推送；真实GPU/实战缺输入WAIT_INPUT。
- [独立复验总账本](../README.md)，最新状态以账本为准。

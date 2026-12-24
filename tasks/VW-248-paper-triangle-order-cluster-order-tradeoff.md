# VW-248｜论文拆解：三角批内重排时缓存复用与过绘折中

状态：READY（Helium；论文研究第09批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Pedro V. Sander, Diego Nehab, Joshua Barczak (2007), *Fast Triangle Reordering for Vertex Locality and Reduced Overdraw*, ACM Transactions on Graphics 26(3), Article 89, DOI [10.1145/1276377.1276489](https://doi.org/10.1145/1276377.1276489)，[作者出版记录](https://w3.impa.br/~diego/publications/index.html)，[HKUST发表页](https://researchportal.hkust.edu.hk/en/publications/fast-triangle-reordering-for-vertex-locality-and-reduced-overdraw/)。借鉴改变索引三角形排列以提高顶点复用并减少不必要的覆盖着色，几何与三角数不变；不是网格简化或区域剔除。只读合法资料，原创转述与实现，不复制受保护图文代码。

原创离线分组排序草稿，把自建不透明模型三角形分为局部邻接组，比较多机位平均重复覆盖与模拟缓存复用成本。固定原三角形集合、材料批/真实索引，包含密集遮挡、开窗、细长曲面和分散构件反例；报告两指标权衡/失败条件，收益不足则不改排序，不宣称改变材质或减少几何。

交付：独立 docs/data/tools/tests 草稿，精确base/tree/SHA256、可复跑正反例、实际测量环境及未测项。仅研究显示索引副本/隔离探针，不改生产、真实向量构件、碰撞/物理、眼睛与权威地图，不推产品/远端分支/PR/自行派代理。无真实硬件或数据明确WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立及哈希，保持原人工发送确认。

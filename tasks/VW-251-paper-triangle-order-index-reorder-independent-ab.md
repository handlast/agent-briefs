# VW-251｜论文拆解：真实三角顺序优化的独立性能和画面A/B

状态：READY（Helium；论文研究第09批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他候选。论文：Pedro V. Sander, Diego Nehab, Joshua Barczak (2007), *Fast Triangle Reordering for Vertex Locality and Reduced Overdraw*, ACM Transactions on Graphics 26(3), Article 89, DOI [10.1145/1276377.1276489](https://doi.org/10.1145/1276377.1276489)，[作者出版记录](https://w3.impa.br/~diego/publications/index.html)，[HKUST发表页](https://researchportal.hkust.edu.hk/en/publications/fast-triangle-reordering-for-vertex-locality-and-reduced-overdraw/)。借鉴改变索引三角形排列以提高顶点复用并减少不必要的覆盖着色，几何与三角数不变；不是网格简化或区域剔除。只读合法资料，原创转述与实现，不复制受保护图文代码。

自建固定网格、固定材质批、多个视点及可访问真实只读样本，比较原顺序、局部缓存优化、覆盖优化组合；分别提交索引多重集等价、实际CPU重排p50/p95/max、模拟缓存/覆盖以及绘制请求/实际缓冲上传字节。能运行独立浏览器时核对同机位像素和实际 GPU timer 可用性，不能混淆GPU/CPU，且透明及有序批次必须保持相同。无真实GPU或实际入口写未测，不承诺原生FPS。

交付：独立 docs/data/tools/tests 草稿，精确base/tree/SHA256、可复跑正反例、实际测量环境及未测项。仅研究显示索引副本/隔离探针，不改生产、真实向量构件、碰撞/物理、眼睛与权威地图，不推产品/远端分支/PR/自行派代理。无真实硬件或数据明确WAIT_INPUT。每批4–10项可一次汇总回执，各补丁独立及哈希，保持原人工发送确认。

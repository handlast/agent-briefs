# VW-377｜论文拆解：确证重复部件的模板共享资源预算

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与边界
Niloy J. Mitra、Leonidas J. Guibas、Mark Pauly (2006), *Partial and Approximate Symmetry Detection for 3D Geometry*, ACM Transactions on Graphics 25(3):560–568. DOI [10.1145/1141911.1141924](https://doi.org/10.1145/1141911.1141924)，[作者页面与论文](https://graphics.stanford.edu/~niloy/research/approx_symmetry/approx_symm_sig_06.html)，[ETH机构](https://www.research-collection.ethz.ch/items/543b5798-5c7a-45a0-be9e-3669d18b048e)。借鉴局部签名匹配、变换聚类及空间验证形成结构关系图，用于眼睛/编译器理解现代都市建筑重复构件与精确模板共享研究。不移植论文代码/图片；近似对称不是实际等价或可见事实。严禁用猜测补齐未知几何，不改产品渲染/碰撞/破坏/技能/物理或成员权威。

## 独立工作
只做独立可逆显示副本序列化研究：同一几何且属性/UV/绕序合法的部件可能共享模板，保存各自真实身份与变换；近似或未确证禁止替换。输出原buffer、模板、实例表、identity旁路、对齐与索引的完整字节，不把CPU模型当GPU/网络。

## 独立验收、正反例
1000独立合法回退往返、重复不同材质/法线/UV、镜像绕序、位型不同、负/非有限变换、非法索引、超过预算自动保留原始；真实1/10/30栋或明确实际静态子集列出payload总字节、编码解码及重建误差，不能假造模板共享。

## 交付
- 只新增 `tools/vw_geometry_symmetry_377/`、`tests/test_vw_geometry_symmetry_377.*`、`docs/research/VW-377-GEOMETRY-SYMMETRY.md` 中必要文件。独立任务，不依赖其他未回执候选，不自行派代理、不推送、不改生产。
- 精确基线和候选tree、实际源码及数据SHA/字节、明确合同、独立真值/反例原始输出、复跑命令与成本实测。缺真实源或硬件标WAIT_INPUT，合成夹具和实际数据分开。
- 每项独立纯文本 `VW-377.patch` 同时附SHA256/实际字节和测试报告，4–10项合并一次用户人工确认回执；不含ZIP、私人配置和原始敏感日志。

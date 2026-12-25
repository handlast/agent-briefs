# VW-376｜论文拆解：部分对称关系图与不可合并身份

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与边界
Niloy J. Mitra、Leonidas J. Guibas、Mark Pauly (2006), *Partial and Approximate Symmetry Detection for 3D Geometry*, ACM Transactions on Graphics 25(3):560–568. DOI [10.1145/1141911.1141924](https://doi.org/10.1145/1141911.1141924)，[作者页面与论文](https://graphics.stanford.edu/~niloy/research/approx_symmetry/approx_symm_sig_06.html)，[ETH机构](https://www.research-collection.ethz.ch/items/543b5798-5c7a-45a0-be9e-3669d18b048e)。借鉴局部签名匹配、变换聚类及空间验证形成结构关系图，用于眼睛/编译器理解现代都市建筑重复构件与精确模板共享研究。不移植论文代码/图片；近似对称不是实际等价或可见事实。严禁用猜测补齐未知几何，不改产品渲染/碰撞/破坏/技能/物理或成员权威。

## 独立工作
原创只读关系图，边记录两个实际成员、变换、局部/完整、误差、来源frame/revision和证据；部分对称允许关联、不能填补被遮挡或不存在的成员；循环一致性与不同路径变换合成作为诊断，任何矛盾明确拆分/未知。

## 独立验收、正反例
至少1000独立关系图含重复窗组、循环旋转、非传递近似链A≈B≈C但A与C不同、错材质、重复owner/instance、断边、跨版本和拆除；验证复原完整成员/关系无幽灵，拒把近似边闭包压成等价类，内存/元数据上限。

## 交付
- 只新增 `tools/vw_geometry_symmetry_376/`、`tests/test_vw_geometry_symmetry_376.*`、`docs/research/VW-376-GEOMETRY-SYMMETRY.md` 中必要文件。独立任务，不依赖其他未回执候选，不自行派代理、不推送、不改生产。
- 精确基线和候选tree、实际源码及数据SHA/字节、明确合同、独立真值/反例原始输出、复跑命令与成本实测。缺真实源或硬件标WAIT_INPUT，合成夹具和实际数据分开。
- 每项独立纯文本 `VW-376.patch` 同时附SHA256/实际字节和测试报告，4–10项合并一次用户人工确认回执；不含ZIP、私人配置和原始敏感日志。

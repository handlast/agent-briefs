# VW-372｜论文拆解：真实构件重复来源、身份和属性审计

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与边界
Niloy J. Mitra、Leonidas J. Guibas、Mark Pauly (2006), *Partial and Approximate Symmetry Detection for 3D Geometry*, ACM Transactions on Graphics 25(3):560–568. DOI [10.1145/1141911.1141924](https://doi.org/10.1145/1141911.1141924)，[作者页面与论文](https://graphics.stanford.edu/~niloy/research/approx_symmetry/approx_symm_sig_06.html)，[ETH机构](https://www.research-collection.ethz.ch/items/543b5798-5c7a-45a0-be9e-3669d18b048e)。借鉴局部签名匹配、变换聚类及空间验证形成结构关系图，用于眼睛/编译器理解现代都市建筑重复构件与精确模板共享研究。不移植论文代码/图片；近似对称不是实际等价或可见事实。严禁用猜测补齐未知几何，不改产品渲染/碰撞/破坏/技能/物理或成员权威。

## 独立工作
查找真实CPU烘焙TW city/finish建筑窗框、梁柱、阳台、楼梯、外墙及家具等重复组件的原始索引、原顶点位型、owner/member/instance、变换、材质与UV来源；用现main实际源码和运行CPU捕获，清楚区分几何相似、已有实例化与真正独立构件。不可把生成器名字相同或形状相似当统一身份。

## 独立验收、正反例
至少3种实际建筑/部件、两个种子和机位或真实已可取得静态数据；检查原始位型、实例变换、四边形不同索引、材料差异、局部缺损、门窗缺失；分别统计输入覆盖和未观测，动态实战WAIT_INPUT。

## 交付
- 只新增 `tools/vw_geometry_symmetry_372/`、`tests/test_vw_geometry_symmetry_372.*`、`docs/research/VW-372-GEOMETRY-SYMMETRY.md` 中必要文件。独立任务，不依赖其他未回执候选，不自行派代理、不推送、不改生产。
- 精确基线和候选tree、实际源码及数据SHA/字节、明确合同、独立真值/反例原始输出、复跑命令与成本实测。缺真实源或硬件标WAIT_INPUT，合成夹具和实际数据分开。
- 每项独立纯文本 `VW-372.patch` 同时附SHA256/实际字节和测试报告，4–10项合并一次用户人工确认回执；不含ZIP、私人配置和原始敏感日志。

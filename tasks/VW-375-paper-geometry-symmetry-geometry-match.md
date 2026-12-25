# VW-375｜论文拆解：候选变换的几何一致性独立核对

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与边界
Niloy J. Mitra、Leonidas J. Guibas、Mark Pauly (2006), *Partial and Approximate Symmetry Detection for 3D Geometry*, ACM Transactions on Graphics 25(3):560–568. DOI [10.1145/1141911.1141924](https://doi.org/10.1145/1141911.1141924)，[作者页面与论文](https://graphics.stanford.edu/~niloy/research/approx_symmetry/approx_symm_sig_06.html)，[ETH机构](https://www.research-collection.ethz.ch/items/543b5798-5c7a-45a0-be9e-3669d18b048e)。借鉴局部签名匹配、变换聚类及空间验证形成结构关系图，用于眼睛/编译器理解现代都市建筑重复构件与精确模板共享研究。不移植论文代码/图片；近似对称不是实际等价或可见事实。严禁用猜测补齐未知几何，不改产品渲染/碰撞/破坏/技能/物理或成员权威。

## 独立工作
建立独立双向表面/对应点比对，固定范围、精确有限容差与最少覆盖，拆分位置、法线、拓扑、UV、材料；只能将确证的完整几何匹配列为潜在共享模板，局部或近似匹配仅观测关系。可复用当前精确几何、深度等已归档离线工具做对照，不依赖本批候选。

## 独立验收、正反例
至少1000独立真值匹配含旋转、镜像、截去角/门洞增删、一顶点移位、重复/并列、两侧不同法线、混合材质、缝UV/反向绕序、仅相同bbox、NaN；实际建筑抽样按原始buffer和成员验证，明确双向覆盖/误差，不用一向近邻平均值掩盖缺面。

## 交付
- 只新增 `tools/vw_geometry_symmetry_375/`、`tests/test_vw_geometry_symmetry_375.*`、`docs/research/VW-375-GEOMETRY-SYMMETRY.md` 中必要文件。独立任务，不依赖其他未回执候选，不自行派代理、不推送、不改生产。
- 精确基线和候选tree、实际源码及数据SHA/字节、明确合同、独立真值/反例原始输出、复跑命令与成本实测。缺真实源或硬件标WAIT_INPUT，合成夹具和实际数据分开。
- 每项独立纯文本 `VW-375.patch` 同时附SHA256/实际字节和测试报告，4–10项合并一次用户人工确认回执；不含ZIP、私人配置和原始敏感日志。


## 2026-12-25 独立复核退回修订（REVISE｜Helium）
- **未通过原因**：24个真实成员自比全部误判PARTIAL；拓扑缺失、重复及非刚体变形仍能EXACT。
- **返工验收**：按实际原始mesh进行双向覆盖、面/索引关联和刚性变换约束，真实自比全部可信EXACT，缺面/重复/非刚体/属性不符明确非精确；独立确认UV法线和材质、稳定ID，不能用bbox或近邻平均误差替代。
- 继续原编号，保留原范围与旧测试，交新独立文本patch、实际SHA256/字节、精确基线/候选tree及独立反例复跑。遵守单一事实源：实际几何、材质、UV、成员及修订版本必须可追溯；禁止重签旧快照或拿自报值当独立真值。不改生产、不推送。
- [原独立复验记录与任务状态](../README.md)；最新状态以README为准。

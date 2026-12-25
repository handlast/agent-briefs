# VW-364｜论文拆解：真实显示空间索引与幂等输入合同

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与边界
Tero Karras (2012), *Maximizing Parallelism in the Construction of BVHs, Octrees, and k-d Trees*, High-Performance Graphics 2012, 33–37. DOI [10.2312/EGGH/HPG12/033-037](https://doi.org/10.2312/EGGH/HPG12/033-037)，[出版方](https://diglib.eg.org/items/71edb707-2be1-4d84-8e25-9162cd9a59e9)，[作者机构](https://research.nvidia.com/publication/2012-06_maximizing-parallelism-construction-bvhs-octrees-and-k-d-trees)。参考先按空间键组织图元再构建前缀层级的思路，作为眼睛和编译器只读空间查询研究；区别于已做的遮挡剔除与射线边界，不改生产空间索引/碰撞/技能/物理、不移植论文源码或图、不承诺GPU或Rust收益。

## 独立工作
只读追踪现有眼睛、向量编译器、TW city/finish 的显示几何空间查询；查清相机拾取、图元包围盒、区块、成员ID、变换、版本、显示候选的实际来源，而不是静态文件词匹配。用固定源码与实际 CPU 烘焙顶点/索引/矩阵形成具有原始SHA和分母的不可变快照，拒不合法/重复身份；不改实战索引。

## 反例与验收
至少两类实际构件及两个区块，独立由顶点计算包围盒；旋转/镜像、细碎/退化、共享实例、不同索引偏移、LOD和跨区变化反例。记录来源覆盖；若未取得动态/playtest则WAIT_INPUT，不称完整场景。

## 交付
- 仅新增 `tools/vw_linear_bvh_364/`、`tests/test_vw_linear_bvh_364.*`、`docs/research/VW-364-LINEAR-BVH.md` 中必要文件；不依赖其他未回执任务，不推送、不自行派代理、不改生产。
- 精确基线和候选 tree、真实源码及输入SHA/字节、受限合同、独立参考/反例实际结果、复跑命令、实测环境。真实帧、GPU或源缺输入时明确WAIT_INPUT；别用合成夹具冒充真实世界。
- 每项独立纯文本 `VW-364.patch` 附件、SHA256与字节、测试报告，4–10项合并一次用户确认回执；不含ZIP、私人配置及日志。

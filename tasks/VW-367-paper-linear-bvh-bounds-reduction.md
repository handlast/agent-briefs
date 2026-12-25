# VW-367｜论文拆解：自底向上合并真实包围盒

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与边界
Tero Karras (2012), *Maximizing Parallelism in the Construction of BVHs, Octrees, and k-d Trees*, High-Performance Graphics 2012, 33–37. DOI [10.2312/EGGH/HPG12/033-037](https://doi.org/10.2312/EGGH/HPG12/033-037)，[出版方](https://diglib.eg.org/items/71edb707-2be1-4d84-8e25-9162cd9a59e9)，[作者机构](https://research.nvidia.com/publication/2012-06_maximizing-parallelism-construction-bvhs-octrees-and-k-d-trees)。参考先按空间键组织图元再构建前缀层级的思路，作为眼睛和编译器只读空间查询研究；区别于已做的遮挡剔除与射线边界，不改生产空间索引/碰撞/技能/物理、不移植论文源码或图、不承诺GPU或Rust收益。

## 独立工作
独立有限静态空间包围盒归并契约，每叶对应真实图元/实例世界范围、父范围为子集保守并集；量化只排序而不得缩窄几何。模拟不同节点完成顺序及不可修改快照，不使用虚假完成计数。

## 反例与验收
至少3000独立闭合盒和实际烘焙真实组，逐轴核对高精度 min/max 参考，负数/点盒/退化/旋转/巨大有限/非有限/错索引/重复完成/孩子缺失均验证；父必须包含每个后代；效率与内存仅实际CPU，保守不意味着可见或碰撞。

## 交付
- 仅新增 `tools/vw_linear_bvh_367/`、`tests/test_vw_linear_bvh_367.*`、`docs/research/VW-367-LINEAR-BVH.md` 中必要文件；不依赖其他未回执任务，不推送、不自行派代理、不改生产。
- 精确基线和候选 tree、真实源码及输入SHA/字节、受限合同、独立参考/反例实际结果、复跑命令、实测环境。真实帧、GPU或源缺输入时明确WAIT_INPUT；别用合成夹具冒充真实世界。
- 每项独立纯文本 `VW-367.patch` 附件、SHA256与字节、测试报告，4–10项合并一次用户确认回执；不含ZIP、私人配置及日志。

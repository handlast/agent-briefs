# VW-370｜论文拆解：层次索引查询候选正确性

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与边界
Tero Karras (2012), *Maximizing Parallelism in the Construction of BVHs, Octrees, and k-d Trees*, High-Performance Graphics 2012, 33–37. DOI [10.2312/EGGH/HPG12/033-037](https://doi.org/10.2312/EGGH/HPG12/033-037)，[出版方](https://diglib.eg.org/items/71edb707-2be1-4d84-8e25-9162cd9a59e9)，[作者机构](https://research.nvidia.com/publication/2012-06_maximizing-parallelism-construction-bvhs-octrees-and-k-d-trees)。参考先按空间键组织图元再构建前缀层级的思路，作为眼睛和编译器只读空间查询研究；区别于已做的遮挡剔除与射线边界，不改生产空间索引/碰撞/技能/物理、不移植论文源码或图、不承诺GPU或Rust收益。

## 独立工作
从独立构造合法盒树（无需依赖同批候选）研究只读射线或视锥候选遍历、队列/栈预算和未知回退；比较同一世界包围盒的独立穷举。本文只研究层次构建和查询负担，使用明确参考条件避免重做射线相交论文；不能将近似盒候选当真实像素或击中。

## 反例与验收
至少3000独立范围/射线候选查询含近平行/相机在盒内/切触/极端尺度/预算耗尽/坏拓扑/无命中/重复ID；参考可用独立 rational/slab 或精确盒重合，报告漏候选与额外候选及节点访问。任何未证明范围UNKNOWN保留候选，不准用全部命中冒充性能优化。

## 交付
- 仅新增 `tools/vw_linear_bvh_370/`、`tests/test_vw_linear_bvh_370.*`、`docs/research/VW-370-LINEAR-BVH.md` 中必要文件；不依赖其他未回执任务，不推送、不自行派代理、不改生产。
- 精确基线和候选 tree、真实源码及输入SHA/字节、受限合同、独立参考/反例实际结果、复跑命令、实测环境。真实帧、GPU或源缺输入时明确WAIT_INPUT；别用合成夹具冒充真实世界。
- 每项独立纯文本 `VW-370.patch` 附件、SHA256与字节、测试报告，4–10项合并一次用户确认回执；不含ZIP、私人配置及日志。

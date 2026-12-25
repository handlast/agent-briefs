# VW-369｜论文拆解：显示变化时重建/有限节点更新

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与边界
Tero Karras (2012), *Maximizing Parallelism in the Construction of BVHs, Octrees, and k-d Trees*, High-Performance Graphics 2012, 33–37. DOI [10.2312/EGGH/HPG12/033-037](https://doi.org/10.2312/EGGH/HPG12/033-037)，[出版方](https://diglib.eg.org/items/71edb707-2be1-4d84-8e25-9162cd9a59e9)，[作者机构](https://research.nvidia.com/publication/2012-06_maximizing-parallelism-construction-bvhs-octrees-and-k-d-trees)。参考先按空间键组织图元再构建前缀层级的思路，作为眼睛和编译器只读空间查询研究；区别于已做的遮挡剔除与射线边界，不改生产空间索引/碰撞/技能/物理、不移植论文源码或图、不承诺GPU或Rust收益。

## 独立工作
在独立原型研究固定拓扑的包围盒更新与重新排序构树区别：成员变换时沿祖先重新计算，删除或增加成员、身份变化与跨区先明确全量重建/安全回退。帧、源摘要和树版本保持同一不可变快照；禁止修改碰撞/游戏权威。

## 反例与验收
至少1000次独立变换/添加/删除/空场景/同ID多实例/版本重置，和完整树/独立盒遍历对照：要么正确更新覆盖且无幽灵叶，要么显式重建。用实际有限静态源衍生变更、比较全量与受限更新的CPU/访问/额外存储；线程并行只做实测可验证的部分。

## 交付
- 仅新增 `tools/vw_linear_bvh_369/`、`tests/test_vw_linear_bvh_369.*`、`docs/research/VW-369-LINEAR-BVH.md` 中必要文件；不依赖其他未回执任务，不推送、不自行派代理、不改生产。
- 精确基线和候选 tree、真实源码及输入SHA/字节、受限合同、独立参考/反例实际结果、复跑命令、实测环境。真实帧、GPU或源缺输入时明确WAIT_INPUT；别用合成夹具冒充真实世界。
- 每项独立纯文本 `VW-369.patch` 附件、SHA256与字节、测试报告，4–10项合并一次用户确认回执；不含ZIP、私人配置及日志。

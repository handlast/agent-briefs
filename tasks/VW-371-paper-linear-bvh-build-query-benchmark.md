# VW-371｜论文拆解：真实建筑规模构树和查询成本对照

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与边界
Tero Karras (2012), *Maximizing Parallelism in the Construction of BVHs, Octrees, and k-d Trees*, High-Performance Graphics 2012, 33–37. DOI [10.2312/EGGH/HPG12/033-037](https://doi.org/10.2312/EGGH/HPG12/033-037)，[出版方](https://diglib.eg.org/items/71edb707-2be1-4d84-8e25-9162cd9a59e9)，[作者机构](https://research.nvidia.com/publication/2012-06_maximizing-parallelism-construction-bvhs-octrees-and-k-d-trees)。参考先按空间键组织图元再构建前缀层级的思路，作为眼睛和编译器只读空间查询研究；区别于已做的遮挡剔除与射线边界，不改生产空间索引/碰撞/技能/物理、不移植论文源码或图、不承诺GPU或Rust收益。

## 独立工作
固定真实CPU烘焙数据及原始SHA，建立独立可复跑的评估，同一套静态1/10/30栋构件或明确可取得子集；穷举、简单中分树与自行独立空间码树比较（不依赖未回执候选）。构建、排序、范围归并、查询、序列化分别计量。

## 反例与验收
至少不同种子和相机三组，验证独立候选集合和叶覆盖，分别列构建冷/暖、稳态查询、节点访问/树深/内存实际上限及大规模性能。拒绝空数据、伪自报、输入不同、假GPU或只列节点数不算实际耗时；真实浏览器/GPU不具备就WAIT_INPUT。不能将论文GPU结果当本引擎收益。

## 交付
- 仅新增 `tools/vw_linear_bvh_371/`、`tests/test_vw_linear_bvh_371.*`、`docs/research/VW-371-LINEAR-BVH.md` 中必要文件；不依赖其他未回执任务，不推送、不自行派代理、不改生产。
- 精确基线和候选 tree、真实源码及输入SHA/字节、受限合同、独立参考/反例实际结果、复跑命令、实测环境。真实帧、GPU或源缺输入时明确WAIT_INPUT；别用合成夹具冒充真实世界。
- 每项独立纯文本 `VW-371.patch` 附件、SHA256与字节、测试报告，4–10项合并一次用户确认回执；不含ZIP、私人配置及日志。

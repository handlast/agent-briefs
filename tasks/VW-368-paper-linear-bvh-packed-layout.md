# VW-368｜论文拆解：可序列化BVH节点和身份表

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 来源与边界
Tero Karras (2012), *Maximizing Parallelism in the Construction of BVHs, Octrees, and k-d Trees*, High-Performance Graphics 2012, 33–37. DOI [10.2312/EGGH/HPG12/033-037](https://doi.org/10.2312/EGGH/HPG12/033-037)，[出版方](https://diglib.eg.org/items/71edb707-2be1-4d84-8e25-9162cd9a59e9)，[作者机构](https://research.nvidia.com/publication/2012-06_maximizing-parallelism-construction-bvhs-octrees-and-k-d-trees)。参考先按空间键组织图元再构建前缀层级的思路，作为眼睛和编译器只读空间查询研究；区别于已做的遮挡剔除与射线边界，不改生产空间索引/碰撞/技能/物理、不移植论文源码或图、不承诺GPU或Rust收益。

## 独立工作
原创有限连续数组布局：明确节点类型、子索引/叶ID、范围、根、版本、字节序与边界长度；允许独立反序列化恢复树拓扑与世界盒，完整身份映射的字节/成本一同报告。不把内存布局当实际网络/硬件上传。

## 反例与验收
至少1000随机合法往返与恶意截断、负索引、循环、超大声明、重复叶、越界、排序错误、NaN/Inf、字节序、虚假父盒和过长ID。按真实1/10/30栋静态披露节点与身份表总字节/编码解码CPU；无真实来源则标未测，必须有总内存上限和拒绝路径。

## 交付
- 仅新增 `tools/vw_linear_bvh_368/`、`tests/test_vw_linear_bvh_368.*`、`docs/research/VW-368-LINEAR-BVH.md` 中必要文件；不依赖其他未回执任务，不推送、不自行派代理、不改生产。
- 精确基线和候选 tree、真实源码及输入SHA/字节、受限合同、独立参考/反例实际结果、复跑命令、实测环境。真实帧、GPU或源缺输入时明确WAIT_INPUT；别用合成夹具冒充真实世界。
- 每项独立纯文本 `VW-368.patch` 附件、SHA256与字节、测试报告，4–10项合并一次用户确认回执；不含ZIP、私人配置及日志。

# VW-446｜同帧批量观察：同帧观察射线分组的相关性与实际成本

状态：READY（由所有者指派后领取）
产品固定基线：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源与范围
Ingo Wald, Solomon Boulos, Peter Shirley (2007), *Ray Tracing Deformable Scenes using Dynamic Bounding Volume Hierarchies*, ACM Transactions on Graphics 26(1), DOI [10.1145/1189762.1206075](https://doi.org/10.1145/1189762.1206075)，[作者提供的论文](https://www.sci.utah.edu/~wald/Publications/2007/BVH/download/togbvh.pdf)。借鉴对相近射线分组共享访问与保守排除的思路，不复制论文原文/原图/伪代码或源码。区别既有VW356–363单射线真值和VW364–371线性BVH建树/节点更新；本批只研究真实数据同帧批量只读观察，绝不更改碰撞、游戏技能、破坏、物理或生产渲染/眼睛权威。主线现有 [单栋R3工具链](https://github.com/handlast/vector-world/blob/9b03fe4767bcee809bf2a7d79878bca23d84a215/docs/VW_SINGLE_BUILDING_TOOLCHAIN.md)，如采集必须记录可信源/身份/全局LOD与所有必要属性，避免假输入。

## 独立工作
把同机位相邻采样、跨方向分散采样和不同起点分开，评估组大小及失配时退路，只测代码上实际CPU ray-box/ray-triangle次数、内存/运行耗时，明确包遍历可能慢于逐条。不能虚假以减少node个数代替实际毫秒或GPU。

## 验收与反例
真实新封装记录或真实城的可重复相机采样，至少三规模/三个packet大小；选择规则独立可解释，记录每条hit/身份一致、重复多轮、p50/p95和成本含分组；负例随机方向、全miss、单hit、极端位置、无收益时回退。

## 交付
- 仅新增 `tools/vw_coherent_ray_446/`、`tests/test_vw_coherent_ray_446.*`、`docs/research/VW-446-COHERENT-RAY.md` 必要独立文件；不改生产/旧工具、不推产品、不依赖未回候选、不自行派代理。
- 精确基线及候选tree、实际输入和输出SHA/字节、独立正反例及适用域/回退/实际CPU成本；未证屏幕/GPU/实战标WAIT_INPUT。
- 单独纯文本 VW-446.patch 附SHA256/字节和报告，4–10项联合一次人工确认回执、不打ZIP、不含私人文件。

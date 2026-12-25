# VW-443｜同帧批量观察：多射线包与空间盒的保守全未命中判定

状态：REVISE（独立验收后定向返工；仅原编号）
产品固定基线：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源与范围
Ingo Wald, Solomon Boulos, Peter Shirley (2007), *Ray Tracing Deformable Scenes using Dynamic Bounding Volume Hierarchies*, ACM Transactions on Graphics 26(1), DOI [10.1145/1189762.1206075](https://doi.org/10.1145/1189762.1206075)，[作者提供的论文](https://www.sci.utah.edu/~wald/Publications/2007/BVH/download/togbvh.pdf)。借鉴对相近射线分组共享访问与保守排除的思路，不复制论文原文/原图/伪代码或源码。区别既有VW356–363单射线真值和VW364–371线性BVH建树/节点更新；本批只研究真实数据同帧批量只读观察，绝不更改碰撞、游戏技能、破坏、物理或生产渲染/眼睛权威。主线现有 [单栋R3工具链](https://github.com/handlast/vector-world/blob/9b03fe4767bcee809bf2a7d79878bca23d84a215/docs/VW_SINGLE_BUILDING_TOOLCHAIN.md)，如采集必须记录可信源/身份/全局LOD与所有必要属性，避免假输入。

## 独立工作
设计原创只读多射线分组包络与有限距离区间推导，借鉴保守区间排除无交集的机制。分清可能命中与必定未命中；未知/混符号/近零方向/不同起点保守走逐射线，不使用包络可能命中当真正命中。

## 验收与反例
与独立精确或可信有限域逐射线 slab oracle 比较至少1000合成反例加实际nw_01的真实三角AABB、多个相机方向；触边/平行/边界/非单位的明确规范，端点/远近距、空包、混符号、负零、NaN/Inf拒。严格零漏检/允许保守多查。

## 交付
- 仅新增 `tools/vw_coherent_ray_443/`、`tests/test_vw_coherent_ray_443.*`、`docs/research/VW-443-COHERENT-RAY.md` 必要独立文件；不改生产/旧工具、不推产品、不依赖未回候选、不自行派代理。
- 精确基线及候选tree、实际输入和输出SHA/字节、独立正反例及适用域/回退/实际CPU成本；未证屏幕/GPU/实战标WAIT_INPUT。
- 单独纯文本 VW-443.patch 附SHA256/字节和报告，4–10项联合一次人工确认回执、不打ZIP、不含私人文件。


## 2026-12-25 18:24 独立复验定向返工
原4/4通过，独立Fraction两seed/965真构件×32包每楼共30880盒查0漏135保守误报7451快速剪；但真实单位方向(5e−16,1,0)从实际边界外一ULP起77个命中全部漏掉，普通精确切点t=3/5（盒[6,0,-1]到[7,9,1]、ray(10,15,0)）因0.6与0.6000000000000001误剪，有限1e308溢出。必须将近零非零方向与真零区分、保守带外向舍入的区间下上界、合法切边/切角接触独立精确真值；明确有限域或回退，绝不能以普通样本0漏宣称全域保守。
固定原基线9b03fe4，继续仅独立离线补丁，真实GPU/实战WAIT_INPUT。不重复创建新任务。

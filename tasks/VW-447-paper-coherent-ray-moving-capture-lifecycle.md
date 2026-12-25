# VW-447｜同帧批量观察：相邻帧观察索引的身份边界和失效策略

状态：REVISE（独立验收后定向返工；仅原编号）
产品固定基线：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源与范围
Ingo Wald, Solomon Boulos, Peter Shirley (2007), *Ray Tracing Deformable Scenes using Dynamic Bounding Volume Hierarchies*, ACM Transactions on Graphics 26(1), DOI [10.1145/1189762.1206075](https://doi.org/10.1145/1189762.1206075)，[作者提供的论文](https://www.sci.utah.edu/~wald/Publications/2007/BVH/download/togbvh.pdf)。借鉴对相近射线分组共享访问与保守排除的思路，不复制论文原文/原图/伪代码或源码。区别既有VW356–363单射线真值和VW364–371线性BVH建树/节点更新；本批只研究真实数据同帧批量只读观察，绝不更改碰撞、游戏技能、破坏、物理或生产渲染/眼睛权威。主线现有 [单栋R3工具链](https://github.com/handlast/vector-world/blob/9b03fe4767bcee809bf2a7d79878bca23d84a215/docs/VW_SINGLE_BUILDING_TOOLCHAIN.md)，如采集必须记录可信源/身份/全局LOD与所有必要属性，避免假输入。

## 独立工作
研究固定拓扑位移的显示副本、真实删除成员和LOD切换为不同类别，先只读查 VEC1 序号/scene/detached revision。可比较重新捕获的same-frame数据，避免旧packet活跃状态串帧；引用VW369 refit研究而不另造同类BVH更新算法。

## 验收与反例
用真实源构件重采集和受控实际显示快照的变化区分原生/模拟，逐帧验证切换/删除/重新加载/相同名称异seed、读回身份与当前可见数组，frame-local fracture不能伪造owner。变更拓扑必须重建/待输入，不能透支物理状态。

## 交付
- 仅新增 `tools/vw_coherent_ray_447/`、`tests/test_vw_coherent_ray_447.*`、`docs/research/VW-447-COHERENT-RAY.md` 必要独立文件；不改生产/旧工具、不推产品、不依赖未回候选、不自行派代理。
- 精确基线及候选tree、实际输入和输出SHA/字节、独立正反例及适用域/回退/实际CPU成本；未证屏幕/GPU/实战标WAIT_INPUT。
- 单独纯文本 VW-447.patch 附SHA256/字节和报告，4–10项联合一次人工确认回执、不打ZIP、不含私人文件。


## 2026-12-25 18:23 独立复验定向返工
原5/5通过；真实seed11独立重采reuse，rev1→2同几何invalidate、seed17 rebuild，但rev2→1仅invalidate，真实 index 绕序、triangle_member归属、role/sem/source_geometry、成员world/building/rev、camera/frame改动仍reuse。NaN bounds refit、unknown mode/空members/同假源reuse。必须重新核验两帧真实采集及world/owner/epoch、单调revision，所有实际索引与三角归属/属性hash绑定，未知mode及未观测动态几何fail-closed，旧世代绝不冒充新快照。
固定原基线9b03fe4，继续仅独立离线补丁，真实GPU/实战WAIT_INPUT。不重复创建新任务。

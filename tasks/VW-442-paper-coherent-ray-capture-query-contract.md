# VW-442｜同帧批量观察：眼睛同帧多射线真实输入合同

状态：REVISE（独立验收后定向返工；仅原编号）
产品固定基线：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源与范围
Ingo Wald, Solomon Boulos, Peter Shirley (2007), *Ray Tracing Deformable Scenes using Dynamic Bounding Volume Hierarchies*, ACM Transactions on Graphics 26(1), DOI [10.1145/1189762.1206075](https://doi.org/10.1145/1189762.1206075)，[作者提供的论文](https://www.sci.utah.edu/~wald/Publications/2007/BVH/download/togbvh.pdf)。借鉴对相近射线分组共享访问与保守排除的思路，不复制论文原文/原图/伪代码或源码。区别既有VW356–363单射线真值和VW364–371线性BVH建树/节点更新；本批只研究真实数据同帧批量只读观察，绝不更改碰撞、游戏技能、破坏、物理或生产渲染/眼睛权威。主线现有 [单栋R3工具链](https://github.com/handlast/vector-world/blob/9b03fe4767bcee809bf2a7d79878bca23d84a215/docs/VW_SINGLE_BUILDING_TOOLCHAIN.md)，如采集必须记录可信源/身份/全局LOD与所有必要属性，避免假输入。

## 独立工作
只读核对 typed_shape_eye.js capture/read/page、vec1_scene_snapshot_gate.js 与 vec1_visible_instances.js 的真实场景、序号、版本、相机、提交数据与动态位置，和已入主线 tools/vw_toolchain capture_building 的七缓冲及真实 memberAt 全局身份对照。设计同源同帧射线包输入，明确相邻视线和随机方向的适用条件；不把实际眼睛只读区域统计说成已有raytracer。

## 验收与反例
真实 nw_01 与多栋/不同LOD真实输入，抽样可见查询，记录源hash/帧/真实ID/方向/单位。跨帧、混场景、旧身份、截断分页、未知fracture member frame-local、伪相机均拒或WAIT。

## 交付
- 仅新增 `tools/vw_coherent_ray_442/`、`tests/test_vw_coherent_ray_442.*`、`docs/research/VW-442-COHERENT-RAY.md` 必要独立文件；不改生产/旧工具、不推产品、不依赖未回候选、不自行派代理。
- 精确基线及候选tree、实际输入和输出SHA/字节、独立正反例及适用域/回退/实际CPU成本；未证屏幕/GPU/实战标WAIT_INPUT。
- 单独纯文本 VW-442.patch 附SHA256/字节和报告，4–10项联合一次人工确认回执、不打ZIP、不含私人文件。


## 2026-12-25 18:24 独立复验定向返工
原7/7通过，真实387构件4644三角631584B及原full6504B/delta90B与基线JS头校验一致。frame_seq=-999/Inf/None/bool、无关联伪camera、同改source摘要、两件或零件截断、伪2件、重签index[0]=UINT32_MAX仍OK（R3原验证INDEX_OUT_OF_RANGE，候选extract崩）。必须调用真实R3源/索引及完整缓冲验证，明确绑定真实frame/camera/revision与眼睛实际观测而非自报，核验全源覆盖、合法索引、伪造和混帧拒绝。
固定原基线9b03fe4，继续仅独立离线补丁，真实GPU/实战WAIT_INPUT。不重复创建新任务。

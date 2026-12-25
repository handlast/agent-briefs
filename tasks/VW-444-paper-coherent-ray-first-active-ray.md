# VW-444｜同帧批量观察：首个活跃射线与共享节点访问候选

状态：REVISE（独立验收后定向返工；仅原编号）
产品固定基线：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源与范围
Ingo Wald, Solomon Boulos, Peter Shirley (2007), *Ray Tracing Deformable Scenes using Dynamic Bounding Volume Hierarchies*, ACM Transactions on Graphics 26(1), DOI [10.1145/1189762.1206075](https://doi.org/10.1145/1189762.1206075)，[作者提供的论文](https://www.sci.utah.edu/~wald/Publications/2007/BVH/download/togbvh.pdf)。借鉴对相近射线分组共享访问与保守排除的思路，不复制论文原文/原图/伪代码或源码。区别既有VW356–363单射线真值和VW364–371线性BVH建树/节点更新；本批只研究真实数据同帧批量只读观察，绝不更改碰撞、游戏技能、破坏、物理或生产渲染/眼睛权威。主线现有 [单栋R3工具链](https://github.com/handlast/vector-world/blob/9b03fe4767bcee809bf2a7d79878bca23d84a215/docs/VW_SINGLE_BUILDING_TOOLCHAIN.md)，如采集必须记录可信源/身份/全局LOD与所有必要属性，避免假输入。

## 独立工作
独立实现一组真实同帧射线共享层次节点访问的最小原型：先测活跃射线，可能命中才下探，保证每条射线自己的命中候选不被错误共享；无结论必逐射线退路。保持真实 triangle_member/LOD全局索引，不复写现有LBVH建树。

## 验收与反例
以独立简单树或真实构件bounds为输入，父/子包含验证，混方向、父阴性子阳性不允许、单个射线命中不应让其余射线虚假命中、叶子漏三角及重复返回检测。对照每射线独立真值，输出实际访问节点计数。

## 交付
- 仅新增 `tools/vw_coherent_ray_444/`、`tests/test_vw_coherent_ray_444.*`、`docs/research/VW-444-COHERENT-RAY.md` 必要独立文件；不改生产/旧工具、不推产品、不依赖未回候选、不自行派代理。
- 精确基线及候选tree、实际输入和输出SHA/字节、独立正反例及适用域/回退/实际CPU成本；未证屏幕/GPU/实战标WAIT_INPUT。
- 单独纯文本 VW-444.patch 附SHA256/字节和报告，4–10项联合一次人工确认回执、不打ZIP、不含私人文件。


## 2026-12-25 18:24 独立复验定向返工
原2/2通过；实际127/255节点以及256普通真实选择射线产798成员候选无漏无串。但同77个真实近零单位方向命中全漏、普通切点错，NaN/零向量报告命中、NaN子盒与叶遗漏全部构件的validate_containment仍True。需保守slab及切边/切角精确真值、合法有限射线和盒、叶子来源/全部真实成员及索引身份完整覆盖；共享遍历不能删真命中。
固定原基线9b03fe4，继续仅独立离线补丁，真实GPU/实战WAIT_INPUT。不重复创建新任务。

# VW-448｜同帧批量观察：真实城市批量观察与逐射线独立 A/B 验收

状态：REVISE（独立验收后定向返工；仅原编号）
产品固定基线：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源与范围
Ingo Wald, Solomon Boulos, Peter Shirley (2007), *Ray Tracing Deformable Scenes using Dynamic Bounding Volume Hierarchies*, ACM Transactions on Graphics 26(1), DOI [10.1145/1189762.1206075](https://doi.org/10.1145/1189762.1206075)，[作者提供的论文](https://www.sci.utah.edu/~wald/Publications/2007/BVH/download/togbvh.pdf)。借鉴对相近射线分组共享访问与保守排除的思路，不复制论文原文/原图/伪代码或源码。区别既有VW356–363单射线真值和VW364–371线性BVH建树/节点更新；本批只研究真实数据同帧批量只读观察，绝不更改碰撞、游戏技能、破坏、物理或生产渲染/眼睛权威。主线现有 [单栋R3工具链](https://github.com/handlast/vector-world/blob/9b03fe4767bcee809bf2a7d79878bca23d84a215/docs/VW_SINGLE_BUILDING_TOOLCHAIN.md)，如采集必须记录可信源/身份/全局LOD与所有必要属性，避免假输入。

## 独立工作
独立比较固定当前真实向量数据中逐射线参考 A、原创只读packet原型B、独立A2真实重跑。可用刚入main的单栋采集R3提供真实七缓冲；不依赖未返回本批任务、无实际packet算法时标WAIT。CPU阶段不宣称屏幕像素和GPU收益，不用同一函数自证。

## 验收与反例
真实源 hash、单独采集、同帧相机、全部ray数量及UID、逐条最近成员/深度/可见候选的差值，真实同源R3及已知源变化负例，三次独立运行无假A2；完整日志p50/p95、访问量、所有miss/hit和遗漏/重复/失配；GPU/实战WAIT。

## 交付
- 仅新增 `tools/vw_coherent_ray_448/`、`tests/test_vw_coherent_ray_448.*`、`docs/research/VW-448-COHERENT-RAY.md` 必要独立文件；不改生产/旧工具、不推产品、不依赖未回候选、不自行派代理。
- 精确基线及候选tree、实际输入和输出SHA/字节、独立正反例及适用域/回退/实际CPU成本；未证屏幕/GPU/实战标WAIT_INPUT。
- 单独纯文本 VW-448.patch 附SHA256/字节和报告，4–10项联合一次人工确认回执、不打ZIP、不含私人文件。


## 2026-12-25 18:23 独立复验定向返工
原2/2通过；实际独立A1(seed11)/A2全七缓冲和record一致、144 ray105 hit与独立oracle两路0差，seed17全144有119差。仅一个高空miss时异seed A1/B/A2却PASS；新rev B/A2、假world/source/hash、复用A1冒A2、重复ray_id、0 ray、NaN ray仍PASS。必须提供真实独立采集与完整 source/world/building/seed/revision/camera/7 buffer绑定、有覆盖且有实际命中的有效观测序列，逐射线独立真值、拒绝复用A1与假声明，不得仅以相同错误结果验证。
固定原基线9b03fe4，继续仅独立离线补丁，真实GPU/实战WAIT_INPUT。不重复创建新任务。


## 2026-12-25 18:24 独立复验定向返工
追加独立真实共享对角线50条射线反例：50/50 A/B同样错误但PASS，例如core/main同t=5.00000075 face4/5应取4却5，front/cornerL face28变成left/cornerR 988。根因是在tie比较前先圆整t，必须保留原精度求全局nearest、固定tie (member_id,face_idx)，仅输出时圆整；独立oracle须核实每一真实共享边，不得只A/B相等。
固定原基线9b03fe4，继续仅独立离线补丁，真实GPU/实战WAIT_INPUT。不重复创建新任务。

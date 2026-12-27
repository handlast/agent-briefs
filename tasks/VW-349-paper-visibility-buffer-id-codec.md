# VW-349｜论文拆解：紧凑可见身份编码与完整代价

状态：PREP_REVIEWED（北京13:40最新根独验；仅离线工具）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 方法来源及边界
Christopher A. Burns、Warren A. Hunt (2013), *The Visibility Buffer: A Cache-Friendly Approach to Deferred Shading*, JCGT 2(2):55–69，[出版方](https://jcgt.org/published/0002/02/04/)，[原文](https://jcgt.org/published/0002/02/04/paper.pdf)。借鉴先记录可见图元身份、再从几何恢复属性的思想。本任务针对 Vector World 眼睛的证据效率，不移植其完整延迟渲染器；仅做原创、受限离线或隔离诊断，不复制论文源码/图、不改变生产、碰撞/技能/引擎权威。与已归档遮挡和深度法线工具互补，并不等于新的运行时眼睛。

## 独立工作
原创小型纯函数，对明确限制的 frame-local triangle/instance 字段提供32位或64位无损编码，保留背景/未知状态，定义位序、字节序、最大容量、溢出时显式拒绝或升级。维护外部稳定映射而非把哈希冲突当相等。输出实际缓冲字节与映射表的真实开销。

## 反例与验收
至少1万组独立编码/解码参考；边界0/最大、背景、重复、越界、负值、浮点、NaN、截断、非法类型、字节序反例。32×18、128×72、720p的实际载荷分别列，区分每样本与总字节，记录编码解码时间，不将未传输的数组当网络成本。

## 交付
- 仅新增独立的 `tools/vw_visibility_349/`、配套 `tests/test_vw_visibility_349.*`、`docs/research/VW-349-VISIBILITY.md` 中必要文件。不依赖本批未回执任务，不改生产，不自行派代理、不推产品或手稿仓。
- 固定精确基线及候选 tree；实际调用链与原输入来源/字节/SHA、受限合同、可直接复跑命令、独立参考与反例原始结果、性能实测环境和范围分开列。不要用由候选自身生成的期望值当独立验收，不用假数据填源缺口。
- 单独发送纯文本 `VW-349.patch`，报告 SHA256、字节数、测试通过/失败、PREP候选范围或PARTIAL/WAIT_INPUT原因；与其他任务4–10项批量回执，所有者手动确认发送。不用ZIP、不包含私人配置/日志。


## 2026-12-27 13:40 根独验
VW-349 PREP_REVIEWED：实际 R3 seed11 nw_01（position SHA72c2a4664aa303f1c704fe167d9bc90f3ffd3b8cac238c3584ef9c92e266e0fe）真实4644个triangle_member与三角序号32位编码往返全一致，387不同owner；仅静态身份codec，不证实际可见像素。。详[20项独验](../batches/helium-20-rework-g3-20261227-1340.md)；保持真实GPU/UI/生产WAIT，不推产品main，不重复派现有号。

## 2026-12-27 15:50 EYE-STATIC-1 及属性域证据
已被 EYE-STATIC-1 真静态消费，nw/ne两个地块独立 A/B/A；32位局部编码word=1跨楼相同，须搭配真实来源/地块/修订。不重复派该号。 详[独验与三源](../batches/eye-static-1-review-20261227-1550.md)。

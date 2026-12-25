# VW-353｜论文拆解：同帧可见性快照与失效合同

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 方法来源及边界
Christopher A. Burns、Warren A. Hunt (2013), *The Visibility Buffer: A Cache-Friendly Approach to Deferred Shading*, JCGT 2(2):55–69，[出版方](https://jcgt.org/published/0002/02/04/)，[原文](https://jcgt.org/published/0002/02/04/paper.pdf)。借鉴先记录可见图元身份、再从几何恢复属性的思想。本任务针对 Vector World 眼睛的证据效率，不移植其完整延迟渲染器；仅做原创、受限离线或隔离诊断，不复制论文源码/图、不改变生产、碰撞/技能/引擎权威。与已归档遮挡和深度法线工具互补，并不等于新的运行时眼睛。

## 独立工作
设计并实现独立小型有限状态机，快照键包含 scene/frame/view/projection/draw/geometry/material revisions，绑定实际数据摘要；明确断线、窗口resize、LOD切换、构件拆除/重建及异步读取返回的处理。所有记录提供捕获范围/未观测状态，明确只读不影响世界。缓存和版本元数据均有上限。

## 反例与验收
独立事件序列参考检查至少1000随机+确定性反例：迟到、重复、跨键、未签发、ABA、相机改变、同帧并发、缓存淘汰后旧结果、重置；原子同帧提交，过期不得覆盖；5万不同键验证内存实际有界，拒绝不能丢失真实已确认状态，不用声明式布尔作为真值。

## 交付
- 仅新增独立的 `tools/vw_visibility_353/`、配套 `tests/test_vw_visibility_353.*`、`docs/research/VW-353-VISIBILITY.md` 中必要文件。不依赖本批未回执任务，不改生产，不自行派代理、不推产品或手稿仓。
- 固定精确基线及候选 tree；实际调用链与原输入来源/字节/SHA、受限合同、可直接复跑命令、独立参考与反例原始结果、性能实测环境和范围分开列。不要用由候选自身生成的期望值当独立验收，不用假数据填源缺口。
- 单独发送纯文本 `VW-353.patch`，报告 SHA256、字节数、测试通过/失败、PREP候选范围或PARTIAL/WAIT_INPUT原因；与其他任务4–10项批量回执，所有者手动确认发送。不用ZIP、不包含私人配置/日志。

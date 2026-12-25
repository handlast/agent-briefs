# VW-348｜论文拆解：真实绘制三角形与构件身份溯源

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 方法来源及边界
Christopher A. Burns、Warren A. Hunt (2013), *The Visibility Buffer: A Cache-Friendly Approach to Deferred Shading*, JCGT 2(2):55–69，[出版方](https://jcgt.org/published/0002/02/04/)，[原文](https://jcgt.org/published/0002/02/04/paper.pdf)。借鉴先记录可见图元身份、再从几何恢复属性的思想。本任务针对 Vector World 眼睛的证据效率，不移植其完整延迟渲染器；仅做原创、受限离线或隔离诊断，不复制论文源码/图、不改变生产、碰撞/技能/引擎权威。与已归档遮挡和深度法线工具互补，并不等于新的运行时眼睛。

## 独立工作
从 /tw-buildings/finish/、/tw-buildings/city/ 与 /playtest 实际存在的显示路径查清 draw/index/instance 数据，与 docs/RESEARCH_TOOL_INDEX.md 中已归档眼睛/深度法线工具对照。对实际静态城市构件及动态多边形（可取得则采集）建立只读 draw revision、索引区间、实例、owner/member、局部三角形编号映射。记录文件/函数/行号与真实运行捕获区别；不能把数组槽当稳定身份。

## 反例与验收
独立程序从原始索引/顶点与构件记录重建映射，逐条核对至少两种实际构件；重排序、共享几何多实例、LOD、拆除后槽复用、重复ID、缺失身份和未绘制对象分别负例。动态/实战输入缺失须 WAIT_INPUT，不将预览假称实战；读回所有支持的实际 draw 的覆盖分母。

## 交付
- 仅新增独立的 `tools/vw_visibility_348/`、配套 `tests/test_vw_visibility_348.*`、`docs/research/VW-348-VISIBILITY.md` 中必要文件。不依赖本批未回执任务，不改生产，不自行派代理、不推产品或手稿仓。
- 固定精确基线及候选 tree；实际调用链与原输入来源/字节/SHA、受限合同、可直接复跑命令、独立参考与反例原始结果、性能实测环境和范围分开列。不要用由候选自身生成的期望值当独立验收，不用假数据填源缺口。
- 单独发送纯文本 `VW-348.patch`，报告 SHA256、字节数、测试通过/失败、PREP候选范围或PARTIAL/WAIT_INPUT原因；与其他任务4–10项批量回执，所有者手动确认发送。不用ZIP、不包含私人配置/日志。

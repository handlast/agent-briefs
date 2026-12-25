# VW-354｜论文拆解：WebGL2整数身份缓冲能力与读回成本

状态：READY（由所有者指派后领取）
产品固定基线：`149ce7a9807f399219a0905b68eff081053c9367`（handlast/vector-world）。

## 方法来源及边界
Christopher A. Burns、Warren A. Hunt (2013), *The Visibility Buffer: A Cache-Friendly Approach to Deferred Shading*, JCGT 2(2):55–69，[出版方](https://jcgt.org/published/0002/02/04/)，[原文](https://jcgt.org/published/0002/02/04/paper.pdf)。借鉴先记录可见图元身份、再从几何恢复属性的思想。本任务针对 Vector World 眼睛的证据效率，不移植其完整延迟渲染器；仅做原创、受限离线或隔离诊断，不复制论文源码/图、不改变生产、碰撞/技能/引擎权威。与已归档遮挡和深度法线工具互补，并不等于新的运行时眼睛。

## 独立工作
只在隔离独立探针用真实浏览器创建整数颜色附件（例如 R32UI/RGBA8UI，必须查实际实现），查询 framebuffer completeness、读回格式、深度/遮罩，以及可用异步 fence。不要改变生产shader/WebGL上下文；实际捕获GPU驱动字符串、分辨率、格式、读回字节和错误码，软件渲染与原生GPU分别记。

## 反例与验收
真实绘制边界ID及重叠三角，读回逐字节同独立预期；测冷/暖、不同窗口和读回尺寸、context loss/恢复、unsupported format。分别报告CPU提交、同步等待、可合法获得GPU timer值；无环境/缺依赖时 WAIT_INPUT，不以静态 typeof 或自填成功率代替实际能力。

## 交付
- 仅新增独立的 `tools/vw_visibility_354/`、配套 `tests/test_vw_visibility_354.*`、`docs/research/VW-354-VISIBILITY.md` 中必要文件。不依赖本批未回执任务，不改生产，不自行派代理、不推产品或手稿仓。
- 固定精确基线及候选 tree；实际调用链与原输入来源/字节/SHA、受限合同、可直接复跑命令、独立参考与反例原始结果、性能实测环境和范围分开列。不要用由候选自身生成的期望值当独立验收，不用假数据填源缺口。
- 单独发送纯文本 `VW-354.patch`，报告 SHA256、字节数、测试通过/失败、PREP候选范围或PARTIAL/WAIT_INPUT原因；与其他任务4–10项批量回执，所有者手动确认发送。不用ZIP、不包含私人配置/日志。
